# ATOM ACADEMY – 5 GAME VÀ 3 ĐỀ THI CHƯƠNG 1 (HÓA HỌC 10)

## Cấu trúc đúng yêu cầu

- `index.html` – **tệp duy nhất ở thư mục ngoài cùng**, chạy ngoại tuyến.
- `tai_nguyen/` – **toàn bộ các tệp còn lại ở chung một folder**, gồm tệp máy chủ, tài liệu, dữ liệu, hình minh họa, hướng dẫn.

```text
ATOM_ACADEMY_CHUONG1/
├── index.html                  ← Tệp mở WebApp (ngoài cùng)
└── tai_nguyen/                 ← THƯ MỤC DUY NHẤT (không có thư mục con)
    ├── server.py
    ├── DE_THI_GOC_3_DE_CO_DAP_AN.json
    ├── NGAN_HANG_HOA10_254_CAU.json
    ├── HUONG_DAN_3_DE_THI_VA_DAP_AN.md
    ├── README.md
    ├── de1_...gif / de2_...gif / de3_...png
    ├── 14 tài liệu Word chuyên đề và 3 đề Word
    └── 2 sơ đồ tư duy PNG và các tệp hỗ trợ
```

## Hướng dẫn học sinh
1. Mở `index.html` bằng Chrome hoặc Edge. Không chuyển tệp `index.html` vào trong `tai_nguyen`.
2. Nhập **Họ tên, Lớp**, nhấn **Lưu hồ sơ** ở màn hình Tổng quan / Đề thi.
3. Chọn **📝 3 đề thi gốc** → **BẮT ĐẦU ĐỀ 1/2/3**. Mỗi đề có 50 phút: Phần I 18 câu A–D; Phần II 4 câu, mỗi câu 4 ý đúng/sai; Phần III 6 câu trả lời ngắn.
4. Chọn đáp án, chuyển câu; có nút hiển thị câu đã điền. Không hiện đáp án trước khi nộp.
5. Nhấn **NỘP BÀI**, xem **điểm trên thang 10**, đáp án và lời giải kèm hình/công thức từ tài liệu. Lịch sử được lưu theo hồ sơ trên máy.
6. Phần trắc nghiệm A–D có thể được chọn bằng bốn nút A/B/C/D dưới nguyên văn câu hỏi và phương án nguồn.

### Quy tắc chấm
- Phần I: đúng 0,25 điểm / câu, tối đa 4,5.
- Phần II: một câu gồm 4 ý; đúng 1,2,3,4 ý lần lượt 0,1;0,25;0,5;1,0 điểm, tối đa 4,0.
- Phần III: đúng 0,25 điểm / câu, tối đa 1,5. Câu trả lời ngắn so khớp số với độ chính xác theo chữ số thập phân đáp án nguồn. Tổng 10,00.

## Dùng cho nhiều máy – server.py (tùy chọn)
1. Cần Python 3 (SQLite nằm trong thư viện chuẩn).
2. Trên máy chủ, chạy `python tai_nguyen/server.py` từ thư mục gốc hoặc dùng `tai_nguyen/CHAY_MAY_CHU_LAN.bat` trên Windows.
3. Truy cập địa chỉ máy chủ hiển thị. Mở `/` hoặc `/index.html` được phục vụ đúng; hình trong `tai_nguyen/` cũng được phục vụ.
4. Chỉ khi học sinh **đồng ý** và máy chủ kết nối mới gửi bài nộp và thống kê tập trung. Máy chủ mẫu chưa được gia cố cho triển khai công khai (cần HTTPS, xác thực và cấu hình bảo vệ dữ liệu).
5. Nếu sử dụng ngoại tuyến, mọi dữ liệu chỉ lưu trên trình duyệt đã sử dụng. Không có bộ đếm tập trung ảo.

## Kiểm định nguồn
- 3 tệp gốc có tổng 84 câu, gồm 54 A–D, 12 Đúng/Sai 4 ý và 18 trả lời ngắn (120 vị trí nhập đáp án).
- Lời giải và ảnh từ 3 tệp Word được lưu và chèn vào màn hình **sau nộp**.
- Số liệu và đáp án có nguồn nhưng có thể có lỗi gốc; nên rà soát các câu có định dạng phức tạp trước khi sử dụng làm bài kiểm tra chính thức.
- Giữ toàn bộ 5 game, 10 học phần, 118 nguyên tố, 254 câu ngân hàng cũ và thẻ ghi nhớ.

Tác giả: **Giáo viên Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang)**.


## Cấu trúc một thư mục (bản đã sửa)

- `index.html` ở ngoài cùng; **mọi tệp khác** nằm trực tiếp trong `tai_nguyen/`; không tạo `hinh_de/`, `tai_lieu_goc/` hay bất kỳ thư mục con nào.
- Giữ nguyên tên của các hình khi chép tệp; đường dẫn trong trang HTML và trong dữ liệu JSON đã được cập nhật.
- Các lệnh chạy máy chủ nằm trong `tai_nguyen/CHAY_MAY_CHU_LAN.bat` hoặc `.sh`. Cơ sở dữ liệu SQLite mặc định được đặt trực tiếp ở `tai_nguyen/atom_academy.sqlite3` khi chạy máy chủ, không tạo thư mục phụ. API chỉ cho tải các hình ảnh, không cho tải cơ sở dữ liệu.
- **Khi giải nén**, chọn chế độ giải nén giữ cấu trúc sẵn có và **không** tạo thêm thư mục lồng nhau thủ công.
