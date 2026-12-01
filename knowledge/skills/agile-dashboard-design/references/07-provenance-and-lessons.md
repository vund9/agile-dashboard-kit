# 07 · Nguồn gốc và bài học thiết kế

Tài liệu này được biên soạn mới từ kinh nghiệm thiết kế tổng quát và các nguồn chính thức ở chương 08. Ví dụ CSV/JSON được tạo giả lập; không chuyển workbook, dữ liệu nguồn, cấu hình bot hoặc lịch sử công việc thật vào repo.

Dashboard trong thư mục dashboard là bản offline đã được tách khỏi gói giao diện bàn giao trước đó: giữ thiết kế và các màn hình, thay toàn bộ dữ liệu bằng 60 job giả lập, bỏ server và kết nối nguồn. Không chứa mã chương trình nghiệp vụ hay bộ chuyển đổi workbook của dự án cũ. Đây không phải một ứng dụng đã triển khai cho team mới.

## Bốn lỗi thành bốn câu hỏi thiết kế
1. Revision check rời rạc: hai writer có thể cùng vượt kiểm tra. Hỏi: storage có bảo đảm atomic conditional commit không? Test phải gửi đồng thời, không chỉ tuần tự.
2. Backend chấp nhận schema frontend từ chối: hỏi field nào renderer bắt buộc, và validator hợp đồng có dùng chung không?
3. Builder mới trên nguồn cũ: hỏi đang so thời gian build hay thời gian dữ kiện? Giữ provenance riêng từng nguồn.
4. Tài liệu output path lệch pipeline: hỏi artifact ở cuối có thực sự được app đọc không? Chạy một ví dụ nhỏ từ hướng dẫn đến readback.

Đây là bài học chuyển ngữ cảnh, không là khẳng định hệ thống cũ đã được sửa hoặc có thể đem vận hành ở nơi khác. Bài kiểm tra tổng quát có tại [kiến trúc](04-data-and-architecture.md).

## Phạm vi tái sử dụng

Giữ cách đặt câu hỏi, quy tắc dữ liệu, giao diện minh họa và kiểm chứng. Không suy dữ liệu giả lập là tiến độ thật hoặc mặc định có quyền truy cập hệ thống khác. Xem phạm vi và nguồn ở [README](../../../README.md).

Không tự gắn giấy phép open-source cho gói. Các nguồn chính thức được diễn giải và dẫn liên kết, không kèm nguyên sách hoặc tài liệu có bản quyền để phát lại.
