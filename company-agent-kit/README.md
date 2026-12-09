# Company Agent Kit v1.5

Dùng Gemini web: bắt đầu với [đội 11 vai trò](gemini-team/START-HERE-GEMINI-TEAM.md). Dùng PowerShell/CLI: đọc phần dưới. Tài khoản, công cụ và runtime phải được kiểm riêng tại máy đích.

## PM/SM Operations

Mở [playbook](pm-operations/START-HERE-PM.md) để chốt nguồn task, setup Outlook/Calendar/Teams và nhịp Sprint 2 tuần. Có vai Mail–Báo cáo và Họp–Lịch; task/report dùng cùng ID và cutoff. Bảng setup chỉ tính VERIFIED khi có biên bản kiểm, chưa tự nhận đã kết nối tài khoản.

## PowerShell Desk

Giải nén toàn repo, chuyển vào `company-agent-kit` rồi chạy bằng Python3.9+ và PowerShell được phép:

```powershell
.\Start-CompanyDesk.ps1 -Demo -Once
.\Start-CompanyDesk.ps1 -Action Doctor
.\Start-CompanyDesk.ps1 -Action Ops -Demo -Once
.\Start-CompanyDesk.ps1
```

Desk hiển thị task/blocker, mở bối cảnh, Skill và launcher hiện có. Nút L khởi chạy `claude-launcher` trong phiên PowerShell; chưa tự điều khiển mọi model. Không thay cấu hình API, profile hay execution policy của máy.

## Thành phần

| Phần | Tài liệu |
|---|---|
| Gemini Team: 7 vai công việc, 4 mentor | [Setup Skills; Gems tương thích](gemini-team/START-HERE-GEMINI-TEAM.md) |
| Roo modified trong VS Code | [Audit bản cài thật: 7 mode, AIShop, bridge 0.1.2 và lifecycle](../roo-architecture/README.md) |
| Company Desk | [Cách dùng](setup/COMPANY-DESK.txt) |
| Monitor — nguồn duy nhất của repo | [CLI và DB](tools/monitor/USE.txt) |
| Điều phối nhiều phần | [Skill](.claude/skills/company-orchestrator/SKILL.md), [quy tắc chung](AGENTS.md) |
| Ba vai CLI | [.claude](.claude/agents/), [adapter Copilot](.github/agents/) |
| Bối cảnh và task | [BRIEF](context/BRIEF.md), [task mẫu](tasks/TEMPLATE.md) |
| Bàn giao một phần cho Gemini/chuyên gia | [Packet và prompt nhận việc](gemini-team/HANDOFF-PACKET.txt) |
| Browser/desktop | [Khả năng và điều kiện](setup/COMPUTER-USE.txt) |

## Thử một việc đầu-cuối

Kiểm workspace và khả năng thật của host, rồi gửi prompt:

> Đọc AGENTS.md, context/BRIEF.md, context/CAPABILITIES.md và tasks/DEMO-001.md. Dùng quy trình company-orchestrator trong .claude/skills/company-orchestrator/SKILL.md. Hãy làm DEMO-001 trong phạm vi được giao, chỉ gọi subagent khi có công cụ thật. Bàn giao phần có owner rõ, đọc chéo artifact, ghi trạng thái và bằng chứng. Không nối nguồn ngoài, cài hệ thống hoặc gửi dữ liệu. Tóm tắt vài câu dễ hiểu khi xong.

Adapter .claude cần client tương thích; không suy từ tên launcher. Copilot là host khác và cần kiểm agent tools. Gemini web dùng hướng dẫn riêng theo Gems/Skills; chưa có luồng tự gọi chéo được kiểm chứng trong bộ.

## Đọc đúng trạng thái

LIVE là snapshot local; RUNNING là nhãn đã ghi. PROCESS_OK chỉ là lệnh thoát0; DONE của task còn cần acceptance. Thanh trạng thái thể hiện số task, không phải quota hoặc % hoàn thành. Monitor và task Markdown chưa tự đồng bộ.

Workday có một wrapper Monitor để giữ lệnh cũ hoạt động; code và DB mặc định vẫn ở `tools/monitor/`. Nếu dùng `WORKDAY_MONITOR_HOME`, đọc giới hạn của Desk trong hướng dẫn Monitor. Không tự merge dữ liệu đã triển khai.

Xem [kết quả kiểm](VALIDATION.txt), [thiết lập Windows](setup/WINDOWS.txt) và [bảo trì nguồn](../MAINTENANCE.md). Chưa chạy native Windows/PowerShell hoặc cài Gemini công ty. Dữ liệu mẫu không phải tiến độ thật; dữ liệu sử dụng sau này cần nằm trong workspace nội bộ được phép.
