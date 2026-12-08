CÁCH GHÉP CÁC THÀNH PHẦN

Bạn -> host điều phối chính -> planner / implementer / reviewer -> file output + trạng thái task.
                                |                         |
                       nguồn được phép             bằng chứng kiểm tra

Copilot và client tương thích Claude Code có adapter nhưng CLI mod phải kiểm tính tương thích; chỉ chọn một host owner mỗi task. Các account không tự được nối. Rovo có thể cung cấp tri thức qua Atlassian MCP nếu được bật. Gemini web nhận BRIEF/task/output qua đính kèm và trả review; chưa có luồng gọi tự động nếu chưa xác minh CLI/API. Tên model trong menu có thể là alias; cần kiểm mapping được tổ chức công bố thay vì suy nhà cung cấp hay năng lực.

COMPUTER USE
- File/terminal: host agent thao tác trực tiếp theo quyền.
- Web: ưu tiên browser tools Copilot nếu tenant bật. CLI mod chỉ dùng browser/MCP khi đã có tích hợp được kiểm chứng; không mặc định dùng Claude in Chrome qua API.
- App Windows: Claude Desktop computer use nếu plan/version/tổ chức cho phép; không suy từ Claude CLI.
MCP là cách nối tool/data, không tự là bộ điều phối hoặc quyền điều khiển toàn máy.

XEM OUTPUT
Các file DEMO được tạo trong outputs/ khi chạy thử tại công ty. Gói phân phối không ghi giả rằng demo đã chạy trên tài khoản đó. Validator/CLI chạy ở nhà không thay native integration test trên Windows.
