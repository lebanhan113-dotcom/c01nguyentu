#!/usr/bin/env python3
"""Optional same-origin centralized backend for Atom Academy; Python standard library only.

Start: ATOM_ADMIN_TOKEN='a-long-private-token' python server.py
Database: SQLite (tai_nguyen/atom_academy.sqlite3); file database is NOT served over HTTP.
"""
import csv
import hmac
import io
import json
import os
from pathlib import Path
import secrets
import sqlite3
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs

BASE = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get('ATOM_DATA_DIR', BASE / 'tai_nguyen')).resolve()
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / 'atom_academy.sqlite3'
HOST = os.environ.get('ATOM_HOST', '127.0.0.1')
PORT = int(os.environ.get('ATOM_PORT', '8765'))
ADMIN = os.environ.get('ATOM_ADMIN_TOKEN') or secrets.token_urlsafe(25)
if len(ADMIN) < 16:
    raise SystemExit('ATOM_ADMIN_TOKEN phải dài ít nhất 16 ký tự.')
LOCK = threading.RLock()

def db():
    c = sqlite3.connect(DB_PATH, timeout=15)
    c.execute('PRAGMA busy_timeout=10000')
    c.execute('PRAGMA journal_mode=WAL')
    return c

with db() as c:
    c.executescript('''
    CREATE TABLE IF NOT EXISTS visits (
        id TEXT PRIMARY KEY,
        visitor_id TEXT NOT NULL,
        at TEXT NOT NULL);
    CREATE INDEX IF NOT EXISTS idx_visits_visitor ON visits(visitor_id);
    CREATE TABLE IF NOT EXISTS submissions (
        id TEXT PRIMARY KEY,
        student_id TEXT NOT NULL,
        student_name TEXT NOT NULL,
        class_name TEXT NOT NULL,
        visitor_id TEXT NOT NULL,
        at TEXT NOT NULL,
        activity TEXT NOT NULL,
        mode TEXT,
        total INTEGER NOT NULL,
        correct INTEGER NOT NULL,
        score INTEGER NOT NULL,
        seconds INTEGER NOT NULL,
        details_json TEXT NOT NULL);
    CREATE INDEX IF NOT EXISTS idx_submissions_student ON submissions(student_id);
    CREATE INDEX IF NOT EXISTS idx_submissions_date ON submissions(at);
    ''')

def stamp(): return datetime.now(timezone.utc).isoformat(timespec='seconds')
def safe_csv_cell(value):
    value = str(value if value is not None else '')
    return chr(39) + value if value.lstrip().startswith(('=','+','-','@')) else value
def str_field(v, maxlen): return str(v if v is not None else '').strip()[:maxlen]

class Handler(BaseHTTPRequestHandler):
    server_version = 'AtomAcademy/2.0'
    def log_message(self, fmt, *args):
        print('[WEB]', fmt % args)

    def respond(self, status, data):
        body = json.dumps(data, ensure_ascii=False, separators=(',', ':')).encode('utf8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.end_headers(); self.wfile.write(body)

    def body_json(self, max_bytes):
        n = int(self.headers.get('Content-Length', '0'))
        if n < 1 or n > max_bytes: raise ValueError('Dữ liệu trống hoặc quá kích thước.')
        d = json.loads(self.rfile.read(n).decode('utf8'))
        if not isinstance(d, dict): raise ValueError('Phải là đối tượng JSON.')
        return d

    def require_admin(self):
        raw = self.headers.get('Authorization', '')
        if not hmac.compare_digest(raw, 'Bearer ' + ADMIN):
            self.respond(403, {'error': 'Mã quản trị không chính xác.'})
            return False
        return True

    def do_GET(self):
        target = urlsplit(self.path)
        path = target.path
        if path == '/api/health':
            return self.respond(200, {'app':'atom-academy', 'connected': True, 'storage': 'central-sqlite-v2'})
        if path == '/api/stats':
            if not self.require_admin(): return
            with LOCK, db() as c:
                page_views, unique_visitors = c.execute('SELECT COUNT(*),COUNT(DISTINCT visitor_id) FROM visits').fetchone()
                submissions, participants = c.execute('SELECT COUNT(*),COUNT(DISTINCT student_id) FROM submissions').fetchone()
                rows = c.execute('''SELECT id,student_name,class_name,at,activity,mode,total,correct,score,seconds,details_json
                                    FROM submissions ORDER BY at DESC LIMIT 250''').fetchall()
            items = [dict(id=r[0],student_name=r[1],class_name=r[2],at=r[3],activity=r[4],mode=r[5],total=r[6],correct=r[7],score=r[8],seconds=r[9],details=json.loads(r[10])) for r in rows]
            return self.respond(200, {'page_views':page_views,'unique_visitors':unique_visitors,'submissions':submissions,'participants':participants,'items':items,'count_type':'unique_visitors là trình duyệt/thiết bị có định danh, không xác nhận danh tính người thật; participants là hồ sơ học sinh trên thiết bị.'})
        if path == '/api/export.csv':
            if not self.require_admin(): return
            buf = io.StringIO(newline='')
            w = csv.writer(buf)
            w.writerow(['Mã bài nộp','Ngày UTC','Mã học sinh','Họ tên','Lớp','Hoạt động','Game','Tổng câu','Đúng','Điểm','Giây'])
            with LOCK, db() as c:
                for r in c.execute('SELECT id,at,student_id,student_name,class_name,activity,mode,total,correct,score,seconds FROM submissions ORDER BY at DESC'):
                    w.writerow([safe_csv_cell(v) for v in r])
            body = ('\ufeff' + buf.getvalue()).encode('utf8')
            self.send_response(200)
            self.send_header('Content-Type','text/csv; charset=utf-8')
            self.send_header('Content-Disposition','attachment; filename="atom-academy-ket-qua.csv"')
            self.send_header('Content-Length',str(len(body)))
            self.send_header('Cache-Control','no-store')
            self.end_headers(); self.wfile.write(body); return
        if path in ('/','/index.html'):
            html = (BASE / 'index.html').read_bytes()
            self.send_response(200)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Content-Length',str(len(html)))
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.end_headers(); self.wfile.write(html); return
        # Only explicitly allowed images are exposed; never serve database, documents, source or tokens.
        if path.startswith('/tai_nguyen/'):
            from urllib.parse import unquote
            import mimetypes
            name = unquote(path.split('/')[-1])
            target = (BASE / 'tai_nguyen' / name).resolve()
            allowed = (BASE / 'tai_nguyen').resolve()
            if target.parent == allowed and target.is_file() and target.suffix.lower() in {'.png','.gif','.jpg','.jpeg','.webp','.svg'}:
                raw = target.read_bytes()
                self.send_response(200)
                self.send_header('Content-Type', mimetypes.guess_type(str(target))[0] or 'application/octet-stream')
                self.send_header('Content-Length', str(len(raw)))
                self.send_header('Cache-Control', 'public, max-age=3600')
                self.send_header('X-Content-Type-Options','nosniff')
                self.end_headers()
                self.wfile.write(raw)
                return
        return self.respond(404, {'error':'Không tìm thấy đường dẫn.'})

    def do_POST(self):
        path = urlsplit(self.path).path
        try:
            if path == '/api/visit':
                d = self.body_json(3000)
                rid = str_field(d.get('id'), 120)
                visitor = str_field(d.get('visitor_id'), 120)
                if len(rid)<12 or len(visitor)<12: raise ValueError('Thiếu mã lượt truy cập hợp lệ.')
                with LOCK, db() as c:
                    c.execute('INSERT OR IGNORE INTO visits(id,visitor_id,at) VALUES(?,?,?)',(rid,visitor,stamp()))
                return self.respond(200,{'ok':True})
            if path == '/api/submissions':
                d = self.body_json(200000)
                if d.get('consent') is not True: raise ValueError('Chưa đồng ý gửi thông tin bài làm lên máy chủ.')
                rid = str_field(d.get('id'), 120)
                uid = str_field(d.get('student_id'), 120)
                name = str_field(d.get('student_name'), 90)
                cl = str_field(d.get('class_name'), 40)
                visitor = str_field(d.get('visitor_id'), 120)
                total = int(d.get('total',0)); correct = int(d.get('correct',0))
                score = int(d.get('score',0)); seconds = int(d.get('seconds',0))
                details = d.get('details')
                if not rid or len(uid)<12 or not name or not cl or len(visitor)<12: raise ValueError('Thiếu tên, lớp hoặc mã học sinh.')
                if not isinstance(details,list) or len(details)>100: raise ValueError('Chi tiết câu trả lời không hợp lệ.')
                if not(0<=correct<=total<=100 and 0<=score<=3000 and 0<=seconds<=1000000): raise ValueError('Điểm hoặc số câu không hợp lệ.')
                details_json=json.dumps(details,ensure_ascii=False)
                if len(details_json)>150000: raise ValueError('Chi tiết quá dài.')
                with LOCK, db() as c:
                    c.execute('''INSERT OR IGNORE INTO submissions
                                (id,student_id,student_name,class_name,visitor_id,at,activity,mode,total,correct,score,seconds,details_json)
                                VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)''',
                              (rid,uid,name,cl,visitor,stamp(),str_field(d.get('activity'),50),str_field(d.get('mode'),50),total,correct,score,seconds,details_json))
                return self.respond(200,{'ok':True,'saved':'server'})
        except (ValueError,TypeError,UnicodeError,json.JSONDecodeError) as ex:
            return self.respond(400,{'error':str(ex)})
        except sqlite3.Error:
            return self.respond(500,{'error':'Lỗi cơ sở dữ liệu máy chủ.'})
        return self.respond(404,{'error':'Không tìm thấy đường dẫn.'})

if __name__ == '__main__':
    print('ATOM ACADEMY SERVER (SQLite)')
    print('URL local:',f'http://127.0.0.1:{PORT}')
    print('ADMIN TOKEN (giữ kín, dùng trong Góc giáo viên):',ADMIN)
    print('DB:',DB_PATH)
    if HOST == '0.0.0.0':
        print('CHÚ Ý: Đang lắng nghe mạng LAN. Truy cập qua HTTP chỉ nên trong mạng tin cậy; dùng HTTPS khi đưa lên Internet.')
    try:
        ThreadingHTTPServer((HOST,PORT),Handler).serve_forever()
    except KeyboardInterrupt:
        print('\nDừng máy chủ.')
