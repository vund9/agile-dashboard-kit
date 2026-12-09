# Chọn một file để Gemini đọc

Chọn theo việc cần làm, tải **đúng một TXT** và đưa cho Gemini. Không cần đưa cả repo/folder để hiểu kiến thức; không có một file gộp mọi môn.

Mỗi TXT bắt đầu bằng **GEMINI — ĐỌC VÀ BẮT ĐẦU TỪ ĐÂY**: mục tiêu, việc đầu tiên và cách phản hồi. Đính kèm TXT rồi nhắn: **Làm theo chỉ dẫn đầu file, bắt đầu việc đầu tiên.**

Đóng gói 2026-12-09. Đây không phải lần xác minh lại mọi nguồn; cutoff và giới hạn nằm đầu mỗi file. File TXT là tài liệu đọc, không phải gói import native Skill.

| Khi cần | File đọc trực tiếp | Phạm vi |
|---|---|---|
| Agile và tư duy thiết kế Dashboard | [01-AGILE-DASHBOARD.txt](gemini-input/01-AGILE-DASHBOARD.txt) | Giá trị Agile, Scrum/Kanban, flow metrics, quyết định dashboard, data model, template và bài tập giả lập. |
| Vận hành PM/SM · Sprint hai tuần | [02-PM-SM-OPERATIONS.txt](gemini-input/02-PM-SM-OPERATIONS.txt) | Quản lý 20–80 tracked items, Sprint hai tuần, nguồn task, Outlook/Calendar/Teams, báo cáo và checklist setup. |
| Đội trợ lý · thư viện và chọn đúng vai | [03-TEAM-BOOTSTRAPPING.txt](gemini-input/03-TEAM-BOOTSTRAPPING.txt) | Tham chiếu đủ 11 vai, router chọn vai, quy tắc chung, bối cảnh/handoff, mẫu đầu ra và ca thử; không chạy cả đội. |
| Windows · VS Code · điều phối công việc | [04-WINDOWS-VSCODE-ORCHESTRATION.txt](gemini-input/04-WINDOWS-VSCODE-ORCHESTRATION.txt) | Cách kiểm host/runtime, launcher, Copilot/CLI, browser/desktop, capability và quy trình chia việc/handoff/review. |
| Monitor và Workday · bản tin Ngày mới | [05-MONITOR-WORKDAY.txt](gemini-input/05-MONITOR-WORKDAY.txt) | Monitor ledger, snapshot, cutoff/freshness, mô hình bản tin Ngày mới, hợp đồng dữ liệu và đầy đủ fixture giả lập. |
| English Mentor | [06-ENGLISH-MENTOR.txt](gemini-input/06-ENGLISH-MENTOR.txt) | Vai trò/phương pháp English Mentor; chẩn đoán nhỏ, sửa bài, active recall, ca thử và mẫu tiến độ trống. |
| Japanese Mentor | [07-JAPANESE-MENTOR.txt](gemini-input/07-JAPANESE-MENTOR.txt) | Vai trò/phương pháp Japanese Mentor; chẩn đoán nhỏ, sửa bài, active recall, ca thử và mẫu tiến độ trống. |
| PMP Mentor · kiến thức quản lý dự án | [08-PMP-MENTOR.txt](gemini-input/08-PMP-MENTOR.txt) | Vai trò/phương pháp PMP Mentor · kiến thức quản lý dự án; chẩn đoán nhỏ, sửa bài, active recall, ca thử và mẫu tiến độ trống. |
| Claude Mentor · kiến trúc và phát triển agent | [09-CLAUDE-MENTOR.txt](gemini-input/09-CLAUDE-MENTOR.txt) | Vai trò/phương pháp Claude Mentor · kiến trúc và phát triển agent; chẩn đoán nhỏ, sửa bài, active recall, ca thử và mẫu tiến độ trống. |
| AI · T&M · định giá và hiệu quả delivery | [10-AI-TM-PRICING.txt](gemini-input/10-AI-TM-PRICING.txt) | Giờ thực làm/được duyệt/billable, reserved capacity, giá đầu ra, invoice, economics theo tháng, công thức, đầu vào và kết quả mặc định đầy đủ, cùng bốn CSV mẫu. |

## Roo có bộ riêng — dùng bản hiện có

[TXT Roo một file](roo-architecture/ROO-READ-FIRST-GEMINI.txt) · [PDF Roo](roo-architecture/Roo-Architecture-for-Gemini.pdf) · [Canvas offline](roo-architecture/architecture-canvas.html)

Canvas: tải ZIP rồi mở HTML local; trang GitHub blob chỉ hiển thị source. Không sao chép Roo vào các gói chủ đề khác.

## Nếu cần import Skill native

Chỉ dùng các link sau khi muốn tạo Skill thật trên giao diện được tài khoản cung cấp. Đọc TXT không tự cài, chọn hay chạy Skill.

- [Agile Dashboard — SKILL.md](knowledge/skills/agile-dashboard-design/SKILL.md)
- [Điều phối — SKILL.md](company-agent-kit/gemini-team/skills/coordinate-work-and-study/SKILL.md)
- [PM — SKILL.md](company-agent-kit/gemini-team/skills/plan-project-work/SKILL.md)
- [BA — SKILL.md](company-agent-kit/gemini-team/skills/analyze-business-requirements/SKILL.md)
- [Kỹ thuật — SKILL.md](company-agent-kit/gemini-team/skills/develop-technical-solutions/SKILL.md)
- [Reviewer — SKILL.md](company-agent-kit/gemini-team/skills/review-delivery-evidence/SKILL.md)
- [Mail & Reporting — SKILL.md](company-agent-kit/gemini-team/skills/triage-mail-and-report-work/SKILL.md)
- [Meetings & Calendar — SKILL.md](company-agent-kit/gemini-team/skills/summarize-meetings-and-plan-calendar/SKILL.md)
- [Mentor Anh — SKILL.md](company-agent-kit/gemini-team/skills/coach-workplace-english/SKILL.md)
- [Mentor Nhật — SKILL.md](company-agent-kit/gemini-team/skills/coach-workplace-japanese/SKILL.md)
- [Mentor PMP — SKILL.md](company-agent-kit/gemini-team/skills/learn-project-management/SKILL.md)
- [Mentor Claude — SKILL.md](company-agent-kit/gemini-team/skills/learn-claude-agent-design/SKILL.md)

Các gói Windows/Monitor dạy cách vận hành. Muốn chạy lệnh cần project/code/runtime được phép; TXT không mang theo executable, account hay dữ liệu thật.

Metadata nguồn: [PACKET-CATALOG.json](gemini-input/PACKET-CATALOG.json). Bảng này dành cho người chọn file; không yêu cầu Gemini tự truy cập folder/link để hiểu gói đã chọn.

Metadata SHA-256: `10c839d5f01b0b584ed29cccc1d98048f7253d9ae8fc245b485c64cd7db17850`
