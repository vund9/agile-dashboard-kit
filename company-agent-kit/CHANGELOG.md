# Thay đổi

## Visual kiến trúc Roo — 09/12/2026

- Thêm sơ đồ khối xem trên GitHub và canvas HTML offline chọn khối để đọc chi tiết; bốn góc nhìn toàn cảnh/mode/tool/lifecycle.
- Bản xuất được sinh từ evidence đã lọc và mẫu, phân biệt cơ chế đã đọc trong code với sender/adapter chưa xác minh.

## Audit Roo modified — 09/12/2026

- Thay mô tả Roo tổng quát bằng kiến trúc từ bundle/source map/cấu hình cài thật: 5 built-in + 2 custom modes; bridge nhận 5 mode.
- Bổ sung AIShop/model catalog, tool loop, parent/subtask, approval và các lớp metadata model khác nhau.
- Ghi schema ready/status, lifecycle receiver 0.1.2, provenance VSIX khớp source và giới hạn sender/restart/event/Monitor.
- Có mẫu mode bỏ tên cá nhân, evidence được lọc và Mermaid; không phát hành secret/queue body/VSIX hay tự thay cấu hình máy.

## Hướng dẫn sử dụng — 09/12/2026

- Làm rõ sau giải nén: tạo/lưu vai trong Gemini một lần, sau đó chọn vai theo việc; không chạy tuần tự cả đội.
- Phân biệt Gems chuyển packet thủ công, Skills kết hợp chỉ dẫn, và Desk theo dõi local.
- Bổ sung lệnh demo PowerShell từ đúng thư mục; chưa cài hay kiểm tài khoản/máy công ty.
- Chốt Skills làm hướng dẫn chính theo giao diện người dùng xác nhận; thêm kiến trúc Roo/VS Code, bài thử và các phần chưa có bridge/Monitor event.

## 1.5 — 08/12/2026

- Gom Knowledge về root và Monitor về một implementation; Workday dùng chuyển tiếp.
- Gom ba hướng dẫn chồng chéo vào README/packet; host đọc AGENTS chung.
- Thêm generator kiểm bản xuất Gemini/Copilot/dashboard để tránh lệch nguồn.
- Bổ sung PM/SM Operations, hai vai Mail–Báo cáo và Họp–Lịch, Sprint 2 tuần trên stack Outlook/Calendar/Teams.
- Desk 1.4.0 thống kê setup theo biên bản và snapshot task 20/40/80; chưa kết nối nguồn hay tạo lịch thật.
- Kiểm lại link, manifest và các đường chạy sau thay đổi; giới hạn native giữ nguyên.

## 1.4 — 08/12/2026

- Thêm Gemini Team 1.0: 9 vai Điều phối/PM/BA/Kỹ thuật/Reviewer/Anh/Nhật/PMP/Claude.
- Có role instructions cho Gems và 9 adapter SKILL.md cho Skills, chọn theo giao diện thực tế.
- Thêm quy tắc chung, mẫu đầu ra, bối cảnh/hồ sơ/câu sai trống, handoff và bài thử.
- Thêm cửa vào HTML offline và một file TXT để Gemini đọc cấu trúc đội.
- Kiểm cấu trúc và forward test local; chưa cài/kiểm native trên tài khoản Gemini công ty.

## 1.3 — 08/12/2026

- Thêm Company Desk cho PowerShell: bảng task, thanh số lượng, blocker/owner, mở launcher/task/Skill/bối cảnh.
- Thêm backend Python chỉ đọc với JSON/TOON, Doctor, demo riêng và kiểm thử.
- Dùng Monitor0.6.4-review có UTF-8 nhất quán từ Workday Toolkit, bỏ bản0.6.2 khỏi cửa vào mới.
- Phân biệt lệnh thoát0 với nghiệm thu task; giữ nguồn/cutoff và capability chưa xác minh.
- Bản public dùng bối cảnh mẫu tổng quát, không phát hành cấu hình riêng của tổ chức.
- Giữ bản kiến thức Agile và Workday riêng theo mục đích; toàn repo là gói tải đầy đủ.

## 1.0–1.2 — 08/12/2026

Bộ điều phối bằng file, ba vai trò cho Copilot/client tương thích Claude Code, Skill, handoff Gemini, Monitor và hướng dẫn kiểm công cụ. Bản thử local; không coi adapter là tích hợp đã hoạt động.
