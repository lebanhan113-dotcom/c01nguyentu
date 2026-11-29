# ATOM ACADEMY 2.0 – 5 trò chơi Hóa học 10 – Cấu tạo nguyên tử

Tác giả giải pháp: **Giáo viên: Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang)**.

WebApp tự chứa HTML/CSS/JavaScript, có 10 học phần kiến thức, 118 nguyên tố, 2 sơ đồ tư duy, 56 flashcards, 194 câu A–D và 60 câu Đúng/Sai; tích hợp đủ 5 trò chơi. Dữ liệu được biên soạn/tuyển chọn từ bộ 14 tài liệu Word và 2 sơ đồ tư duy được cung cấp; **không phải tất cả mục trong file Word đã được chuyển đổi và kiểm định**.

## Hai cách sử dụng

### Cách A: Offline (không cần máy chủ)

Mở `index.html` bằng Chrome hoặc Edge. Học sinh nhập họ tên, lớp, nhấn **Lưu hồ sơ**; chọn học tập, tự luyện hoặc trò chơi. Dữ liệu lưu vào localStorage của chính trình duyệt khi chính sách trình duyệt cho phép. Nếu xóa dữ liệu trình duyệt hoặc chuyển máy, dữ liệu không tự chuyển theo. Hãy sao lưu kết quả thành JSON/CSV tại Góc giáo viên. Bộ đếm truy cập khi offline chỉ phản ánh trình duyệt hiện tại.

### Cách B: Máy chủ tập trung (nhiều thiết bị)

Cần Python 3.10+ và một máy tính/máy chủ nhà trường có thể được các thiết bị học sinh truy cập.

**Trên Windows PowerShell:**

```powershell
$env:ATOM_HOST = '0.0.0.0'
$env:ATOM_PORT = '8765'
$env:ATOM_ADMIN_TOKEN = 'THAY_BANG_CHUOI_BI_MAT_DU_DAI_IT_NHAT_16_KY_TU'
python server.py
```

**Trên macOS/Linux:**

```bash
ATOM_HOST=0.0.0.0 ATOM_PORT=8765 ATOM_ADMIN_TOKEN='THAY_BANG_CHUOI_BI_MAT_DU_DAI_IT_NHAT_16_KY_TU' python3 server.py
```

Để thử trên **cùng máy**, có thể chỉ chạy `python server.py` và mở `http://127.0.0.1:8765`; máy chủ sẽ tạo mã quản trị ngẫu nhiên và in vào cửa sổ lệnh. Với mạng LAN, mở `http://DIA_CHI_IP_MAY_CHU:8765` trên các máy học sinh (cần bật quyền truy cập mạng/tường lửa). Các máy phải mở **cùng URL của máy chủ**, không mở các bản `index.html` riêng, nếu muốn xem thống kê tập trung. Không tự ý đưa máy chủ HTTP trực tiếp lên Internet; triển khai HTTPS, xác thực, quản trị truy cập và chính sách dữ liệu trường học trước khi sử dụng công khai.

Máy chủ lưu SQLite tại `server_data/atom_academy.sqlite3` (hoặc `ATOM_DATA_DIR`). Cần sao lưu file cơ sở dữ liệu định kỳ và hạn chế người truy cập vào thư mục. Không đưa cơ sở dữ liệu hoặc mã quản trị vào ZIP phát cho học sinh.

**Thu thập có thông báo:** Học sinh tự đánh dấu ô đồng ý chia sẻ họ tên, lớp và kết quả để gửi lên máy chủ. Nếu không đồng ý, chỉ lưu dữ liệu trên trình duyệt. Máy chủ không chủ động lấy dữ liệu từ file HTML ở các máy độc lập.

**Góc giáo viên:** Chuyển sang vai trò giáo viên → Báo cáo & dữ liệu → nhập mã quản trị được thiết lập khi chạy `server.py` → bấm Xem thống kê tập trung để xem lượt mở, số trình duyệt/thiết bị, số hồ sơ học sinh và số bài nộp. Có thể tải CSV và xem lời giải của từng bài gửi lên máy chủ.

**Giới hạn thống kê:** `Lượt truy cập` là số lần mở trang (bao gồm làm mới); `trình duyệt/thiết bị` là số định danh ngẫu nhiên được lưu trong bộ nhớ trình duyệt, không chứng minh đó là người thật khác nhau; `số học sinh tham gia` là số mã hồ sơ học sinh có nộp bài, có thể trùng khi học sinh tạo hồ sơ mới trên máy khác. Không sử dụng các số này làm thống kê danh tính chính thức nếu chưa có hệ thống tài khoản được xác thực.

## Các mục giao diện

- **Tổng quan:** hồ sơ họ tên/lớp, mục tiêu học, thống kê cá nhân, tác giả giải pháp.
- **Lộ trình học:** 10 bài học; mỗi bài có Kiến thức cần nắm, phương pháp, ví dụ, lỗi thường gặp.
- **118 nguyên tố:** tra cứu Z, nguyên tử khối tham khảo, lớp electron, tính p/n/e cho nguyên tử hoặc ion.
- **Sơ đồ tư duy:** nhánh học tập, hai ảnh tư duy gốc được nhúng.
- **Luyện tập & thi thử:** chọn A–D / Đúng-Sai / hỗn hợp, chủ đề, mức độ, số câu và thời gian.
- **5 trò chơi:** Hành trình nguyên tử, Thám tử p–n–e, Đường đua Electron, Xưởng chế tạo nguyên tố, Giải mã phổ khối.
- **Thẻ ghi nhớ:** tự lật và đánh dấu tiến độ ghi nhớ.
- **Tiến độ:** theo từng hồ sơ trên cùng thiết bị; sau khi nộp có thể xem lại đầy đủ từng câu, đã chọn, đáp án đúng, lời giải.
- **Hướng dẫn sử dụng:** 14 mục hướng dẫn riêng trong WebApp.
- **Góc giáo viên:** chỉnh sửa câu A–D, bảng quản lý Đúng/Sai, bài học, nhập/xuất ngân hàng, CSV và thống kê máy chủ khi có kết nối.

## Phân quyền và bảo vệ dữ liệu

Vai trò **Học sinh/Giáo viên** trong tệp HTML chỉ là hai giao diện sử dụng, KHÔNG phải xác thực bảo mật. Học sinh có thể xem mã nguồn HTML và dữ liệu câu hỏi của bản ngoại tuyến. API thống kê tập trung bảo vệ bằng mã quản trị trong biến môi trường máy chủ; không đặt mã quản trị trong index.html. Khi cần dùng chính thức qua Internet cho học sinh chưa thành niên, cần bổ sung HTTPS, tài khoản thật, phân quyền, chính sách dữ liệu và quy trình xóa dữ liệu phù hợp.

## Dữ liệu và tệp

- `index.html`: WebApp tự chứa để phát cho học sinh.
- `server.py`: máy chủ thống kê/tập trung tùy chọn, dùng SQLite (Python tiêu chuẩn).
- `NGAN_HANG_HOA10_254_CAU.json`: 194 câu A–D + 60 câu Đúng/Sai (có đáp án và lời giải).
- `NGAN_HANG_DUNG_SAI_60_CAU.json`: chỉ Đúng/Sai.
- `HUONG_DAN_GIAO_VIEN.md`, `HUONG_DAN_HOC_SINH.md`: hướng dẫn đầy đủ.
- `BAO_CAO_KIEM_THU.md`: phạm vi kiểm thử và giới hạn.
- `Tai_lieu_goc/`: 14 file Word và 2 sơ đồ tư duy do người dùng cung cấp.

## Ghi chú học thuật

Trò chơi đọc phổ khối sử dụng gần đúng theo số khối đồng vị và phần trăm nguyên tử. Các công thức, sơ đồ và lời giải từ các tài liệu có hình nhúng hoặc dữ liệu mâu thuẫn chưa được chuyển nguyên trạng thành câu tự động chấm. Không nên coi bộ 254 câu này là toàn bộ ngân hàng có trong 14 file nguồn.
