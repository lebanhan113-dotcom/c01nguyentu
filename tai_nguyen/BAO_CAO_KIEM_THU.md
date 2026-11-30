# BÁO CÁO KIỂM THỬ ATOM ACADEMY 2.0

Kiểm tra bản cập nhật Hóa học 10 – Cấu tạo nguyên tử, gồm 5 game và chức năng hồ sơ, lưu bài, Đúng/Sai, thống kê.

## Đã kiểm tra

- Kiểm tra cú pháp JavaScript với Node.js `--check`: đạt.
- Python server.py `py_compile`: đạt.
- Chromium Playwright: 5 game × 15 câu, tổng 75 lượt trả lời; điểm tối đa 150, Game 3 dùng 1 gợi ý được 147; cả 5 kết thúc bình thường và có xem lại câu hỏi. Không có lỗi JavaScript.
- Luyện Đúng/Sai: chọn hình thức, nhận 10 câu có 2 lựa chọn, nộp, hiện lời giải, lưu bản chụp 10 câu để xem lại; đạt.
- Hướng dẫn: có 14 mục có thể mở/đóng.
- Giáo viên: mở danh sách 60 Đúng/Sai, thêm câu thứ 61 trong kiểm thử, giao diện chỉnh sửa hoạt động.
- Hồ sơ 2 học sinh chung trình duyệt: sau khi đổi hồ sơ, tiến độ cá nhân riêng; giáo viên xem được 2 lượt nộp trong bảng báo cáo cùng thiết bị.
- Giao diện: Chromium 1280/1440, điện thoại 390 px và 320 px, không tràn ngang trong các màn hình đã thử.
- REST API trên máy chủ Python: `/api/health`, `/api/visit`, `/api/submissions`, `/api/stats`, `/api/export.csv`. Kiểm tra một lượt truy cập, một bài nộp, gửi lại cùng ID không tăng số bài; các số thống kê trả về đúng. Đọc thống kê cần mã quản trị.

## Giới hạn kiểm thử và triển khai

- Kiểm thử Chromium dùng HTML nhúng vào trang trình duyệt để tránh hạn chế của môi trường đối với việc mở `file://` và địa chỉ loopback. Bộ nhớ localStorage trong một số kiểm thử được mô phỏng ở bộ nhớ phiên. Vì vậy khả năng lưu thật khi dùng tệp `file://` phụ thuộc trình duyệt và cần thử trên máy sử dụng thực tế.
- API máy chủ được kiểm thử bằng yêu cầu HTTP trong Python; luồng trình duyệt → máy chủ chưa được thử end-to-end trong môi trường hiện tại vì trình duyệt chặn yêu cầu tới địa chỉ nội bộ.
- Chưa triển khai server lên Internet và chưa xác nhận tính bền vững, chịu tải lớn, sao lưu tự động, HTTPS hay xác thực người dùng. `server.py` là ví dụ khả thi dùng cho máy tính trường học hoặc mạng LAN tin cậy, không phải sản phẩm dịch vụ Internet hoàn thiện.
- Vai trò Giáo viên/Học sinh của HTML không phải cơ chế xác thực. Mã quản trị API phải được giữ kín; không đặt mã quản trị trong HTML phát cho học sinh.
- Bộ đếm người dùng ước lượng theo mã trình duyệt và mã hồ sơ, không phải xác minh danh tính chính thức.
- 194 câu A–D hiện có và 60 câu Đúng/Sai biên soạn bổ sung là ngân hàng tuyển chọn, chưa chuyển hết toàn bộ câu trong 14 tệp Word nguồn.
