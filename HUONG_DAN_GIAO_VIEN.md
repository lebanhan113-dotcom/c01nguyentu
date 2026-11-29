# HƯỚNG DẪN GIÁO VIÊN – ATOM ACADEMY 2.0

**Tác giả giải pháp: Giáo viên Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang).**

## 1. Bố trí hoạt động

- Khởi động: chọn Game 1 hoặc 2 trong 5–8 phút; mỗi đội giải 1–2 chặng.
- Hình thành kiến thức: cho học sinh đọc Kiến thức cần nắm, xem sơ đồ tư duy, so sánh cấu tạo nguyên tử.
- Luyện tập: tạo bài theo chủ đề, một trong 4 mức độ, câu A–D/Đúng-Sai/hỗn hợp.
- Vận dụng: Game 4 (lắp nguyên tử và ion), Game 5 (phổ khối lượng), luyện bài nâng cao.
- Củng cố: dùng Flashcards và đề 10–15 câu, yêu cầu học sinh trình bày một câu sai sau khi đọc lời giải.

## 2. Sử dụng chức năng quản lý

Chuyển vai trò **Giáo viên** → Góc giáo viên. Tab **Ngân hàng câu hỏi** cho phép biên tập câu A–D; nút **Quản lý Đúng/Sai** mở danh sách 60 phát biểu, có thể thêm, sửa, xóa và khôi phục bộ gốc. Tab **Biên tập bài học** cho phép sửa Kiến thức cần nắm, ví dụ và phương pháp giải. Sao lưu JSON trước khi thay ngân hàng. Chỉ dữ liệu ở trình duyệt đang dùng thay đổi; bản HTML khác không tự được cập nhật.

## 3. Thu bài và thống kê

**Offline:** Lưu tại từng hồ sơ, truy cập trên cùng trình duyệt. Giáo viên có thể xem tổng lượt bài đã nộp trên thiết bị, tên, lớp, điểm và xuất CSV. Số người dùng offline không thể tổng hợp giữa nhiều máy.

**Máy chủ chung:** Triển khai `server.py` theo README; học sinh phải mở cùng URL máy chủ, lưu hồ sơ và đồng ý chia sẻ. Giáo viên nhập mã quản trị ở Báo cáo & dữ liệu để xem lượt mở trang, mã trình duyệt, số hồ sơ đã nộp và số lượt bài nộp; xuất CSV tập trung; bấm chi tiết một bài để xem từng câu, phương án đã chọn, đáp án và lời giải.

## 4. Quy ước chấm

- Luyện tập: câu đúng lần đầu 10 điểm; sai 0 điểm.
- Năm game: mỗi game có 15 câu; đúng lần đầu 10 điểm, mở gợi ý đúng 7 điểm, sai lần đầu 0 điểm. Thử lại phục vụ ôn tập, không cộng điểm lần hai.
- Game 4 và 5 có nhiệm vụ thực hành lắp hạt hoặc giải mã phổ trước khi vào câu hỏi. Các huy hiệu thực hành độc lập với điểm trắc nghiệm.
- Câu Đúng/Sai là phát biểu với hai lựa chọn (Đúng/Sai), không giả làm câu bốn phương án.
- Hệ thống gợi ý bài ôn từ các lỗi sai; đây là phương pháp theo quy tắc, không phải AI hội thoại trực tuyến.

## 5. Giới hạn chuyên môn và kỹ thuật

Ngân hàng gồm 194 câu A–D đã có và 60 câu Đúng/Sai mới biên soạn theo nội dung tài liệu. 14 Word nguồn có hơn 500 mục cần rà soát riêng; không giả định mọi câu đã được chuyển vào WebApp. Không đồng nhất số khối với nguyên tử khối trung bình. Các bài phổ khối dựa trên số khối và tỷ lệ % gần đúng. 

Vai trò giáo viên trong HTML không có xác thực; máy chủ chỉ kiểm soát quyền xem báo cáo tập trung bằng mã bí mật. Bản server mẫu dành cho thử nghiệm/LAN tin cậy; để dùng chính thức trên Internet cần HTTPS, kiểm soát tài khoản và chính sách bảo vệ dữ liệu học sinh.
