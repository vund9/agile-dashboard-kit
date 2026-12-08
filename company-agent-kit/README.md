# Company Agent Kit v1.4

Bắt đầu với [đội Gemini 9 vai](gemini-team/START-HERE-GEMINI-TEAM.md) nếu dùng Gemini web: có Instructions cho Gems, adapter SKILL.md, kiến thức chung, mẫu đầu ra và hồ sơ học.

Company Desk là cửa vào PowerShell cho task, Monitor và Skill. Bộ này chuyển cách điều phối bằng file; tài khoản, quyền và runtime được kiểm riêng tại máy đích.

```powershell
.\Start-CompanyDesk.ps1 -Demo -Once
.\Start-CompanyDesk.ps1 -Action Doctor
.\Start-CompanyDesk.ps1
```

Giải nén toàn bộ trước khi chạy. Cần Python >=3.9 đã được phép sử dụng. Nếu chính sách không cho chạy script, dùng phương án được IT duyệt. Không thay launcher hoặc cấu hình API đang có.

| Thành phần | Dùng để làm gì |
|---|---|
| [Gemini Team 9 vai](gemini-team/START-HERE-GEMINI-TEAM.md) | Điều phối, PM, BA, Kỹ thuật, Reviewer và bốn mentor Anh/Nhật/PMP/Claude |
| [Company Desk](setup/COMPANY-DESK.txt) | Bảng có màu, thanh số lượng theo trạng thái, blocker; phím mở task, bối cảnh, Skill và launcher |
| [Monitor](tools/monitor/USE.txt) | Đăng ký job, lịch sử, bằng chứng và lệnh được quản lý; không tự theo dõi mọi chat |
| [Skill điều phối](.claude/skills/company-orchestrator/SKILL.md) | Một owner, chia việc có phạm vi, review artifact thật |
| Adapter [.claude](.claude/agents/) / [.github](.github/agents/) | Planner, implementer, reviewer; cần runtime hỗ trợ thật |
| [Bối cảnh chung](context/BRIEF.md), [task mẫu](tasks/TEMPLATE.md) | Bàn giao giữa host; không giả định lịch sử chat được chia sẻ |
| [Handoff Gemini](HANDOFF-GEMINI.txt) | Đính kèm đúng bối cảnh/task/output để đọc chéo |
| [Computer use](setup/COMPUTER-USE.txt) | Phân biệt file/terminal, browser và desktop; nguồn kiểm chứng |

```mermaid
flowchart LR
  U[Người dùng] --> D[Company Desk]
  D --> L[Launcher được cấu hình]
  L --> H[Host đã kiểm chứng]
  H --> P[Planner]
  H --> I[Implementer]
  H --> R[Reviewer]
  P --> F[Task và artifact]
  I --> F
  R --> F
  M[Monitor local] --> D
  F --> D
```

Sơ đồ mô tả cách tổ chức; Desk không tự điều khiển ba agent. Nút L chỉ khởi chạy launcher hiện có. Adapter Claude-Code-compatible chưa chứng minh client tùy biến hỗ trợ chúng.

LIVE là snapshot local, RUNNING là nhãn đã ghi. PROCESS_OK chỉ là lệnh thoát0; DONE của task còn cần acceptance. Các thanh thể hiện số lượng task, không phải quota hoặc % hoàn thành. Monitor và task Markdown là hai ledger chưa tự đồng bộ; Desk ưu tiên DB mặc định khi có.

Đã có kiểm thử backend và Monitor bằng dữ liệu tạm trên macOS; **chưa chạy native PowerShell/Windows**. Xem [VALIDATION.txt](VALIDATION.txt). Tài liệu [START-HERE](START-HERE.txt) có prompt thử đầu-cuối.

Repo phát hành public chỉ chứa mẫu giả lập. Khi dùng dữ liệu công việc, tạo workspace nội bộ được phép, không đẩy task/bối cảnh/output thật vào repo public này. Không có tài khoản, khóa API hoặc dữ liệu dự án thật trong mẫu.
