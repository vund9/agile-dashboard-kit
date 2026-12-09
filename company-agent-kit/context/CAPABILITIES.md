# Khả năng: phải kiểm tra tại công ty

Tất cả trạng thái bên dưới khởi đầu CHƯA XÁC MINH. Tên sản phẩm không chứng minh feature đã được bật cho tenant.

| Khả năng | Cách kiểm | Bằng chứng để ghi hoạt động |
|---|---|---|
| Copilot Agent/subagent | VS Code, agent picker, chạy task giả lập | Vai trò được nhận và artifact đúng |
| claude-launcher/API/subagent | Mở bằng PowerShell, kiểm workspace và runtime/help thật; không giả định có /agents | Tool calling, đọc/ghi fixture và một delegation chạy thật nếu runtime hỗ trợ |
| Bộ nhớ chung | Mở BRIEF và đúng file task ở host mới | Host nêu đúng mục tiêu, giới hạn và phần thiếu |
| Browser tools Copilot | Kiểm tra Tools của phiên, trang thử | Đọc được nội dung trang thử và screenshot phù hợp |
| Claude in Chrome chính thức, tùy chọn riêng | Chỉ kiểm nếu có account/plan được công ty cho phép; không suy từ API của CLI mod | Trạng thái connected và tác vụ đọc trang thử |
| Claude Desktop computer use, tùy chọn riêng | Plan/desktop/quyền tổ chức độc lập với API của CLI mod | Chỉ app được phép được thao tác; kiểm thử giả lập |
| Atlassian MCP | Tenant cho phép, OAuth, kiểm quyền | Đọc đúng một issue/trang được phép, không suy mọi dữ liệu live |
| Gemini web | Đính kèm BRIEF/task/artifact | Nêu rõ các file thực đọc; không giả có quyền shell/local |
| Gemini Skills | Người dùng xác nhận có giao diện Skills ngày 09/12/2026; import rồi chạy một ca thử | Có menu chưa là đã cài; cần quan sát Skill được áp dụng và output đúng |
| Roo VS Code | Đã audit static bản cài 3.55.1/bridge 0.1.2 ngày 09/12; vẫn cần kiểm tool loop/subtask trên fixture tại máy đích | Static code/config chưa là phiên chạy mới thành công; chưa tích hợp sự kiện với Monitor |
| Monitor portable | py -3 tools/monitor/test_handoff.py | Test pass với DB tạm và đọc lại status |

Copilot và Claude là hai host độc lập, không đồng thời sửa cùng task/file. Gemini web và Rovo không tự trở thành subagent của host chỉ vì người dùng đăng nhập. MCP cung cấp tool/data; không tự chia sẻ lịch sử hay quyền giữa các tài khoản. API/quota theo cơ chế xác thực và chính sách, không suy từ gói web.
