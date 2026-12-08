# Hợp đồng tác vụ và cách phối hợp

## Gói bối cảnh gửi một agent
- Task ID, mục tiêu, đầu ra, tiêu chí đạt và phần chưa rõ.
- Các file/nguồn cụ thể cần đọc; cutoff/version nếu có.
- Phần sở hữu: được sửa file nào; phần agent khác đang làm.
- Công cụ thực có và hành động đã được ủy quyền.
- Nơi trả kết quả, kiểm tra phải thực hiện, giới hạn cần công bố.

Agent trả: đã làm gì; file tạo/sửa; bằng chứng kiểm tra; phần chưa xong; quyết định cần owner. Không trả toàn bộ log hoặc lặp lại mọi tài liệu vào context chính.

## Trạng thái
PLANNED: chưa bắt đầu. DOING: có hoạt động cụ thể. BLOCKED: phụ thuộc/đầu vào/công cụ còn thiếu. REVIEW: có artifact chờ kiểm. DONE: acceptance được xác nhận trong phạm vi đã nêu.
Không tự lấy mã task chạy nền là bằng chứng agent vẫn hoạt động. Một task chỉ có một người ghi trạng thái tổng; handoff ghi thời điểm và owner mới.

## Dùng Monitor tùy chọn
Chạy CLI local với dữ liệu của workspace mới; không nhập DB hoặc log cá nhân từ nhà. Đăng ký/cập nhật bằng CLI được mô tả trong tools/monitor/USE.txt, rồi đọc lại show/history. Monitor hiện chỉ biết task được đăng ký; không tự gọi Claude, Copilot, Rovo hoặc Gemini.
Nếu Monitor không chạy được, file task vẫn là sổ chính; báo rõ chưa ghi vào Monitor, không chặn việc nhỏ chỉ vì thiếu dashboard.

## Kiểm soát chi phí và đầu ra
Việc nhỏ không cần tranh biện nhiều model. Context chung ngắn; source dài đọc theo phần cần. Lỗi lặp cùng nguyên nhân thì đổi phương án có bằng chứng, không gọi lại vô hạn. Không tự công bố phần trăm tiết kiệm token khi chỉ đo một payload.
Mỗi sản phẩm/định dạng có một bản phát hành chính. Lần publish phải lưu version, nơi đích, link/ID quan sát được và readback; không xem xuất hiện ở folder sync là đã lên cloud.
