# Claude workspace instructions

Đọc [AGENTS.md](AGENTS.md) để nhận quy tắc chung; không dùng file host này thay bản chung.

## Dùng với CLI công ty / client tương thích Claude Code
Đọc .claude/skills/company-orchestrator/SKILL.md khi được giao điều phối nhiều bước.
Các vai trò tại .claude/agents/ là adapter theo định dạng Claude Code, CHƯA được xác minh với bản mod công ty. Chỉ dùng /agents nếu help của client có lệnh đó. Không suy client hỗ trợ subagent, MCP, skill hoặc model: inherit chỉ vì tên giống Claude. Nếu không hỗ trợ adapter, gửi prompt vai trò như văn bản và xử lý tuần tự; không coi đó là đã chạy subagent.
Nếu dùng Monitor, đọc tools/monitor/USE.txt; Monitor không tự tạo agent và chỉ biết task đã đăng ký.
