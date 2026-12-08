# Nguồn và giới hạn

Kiểm chứng ngày **08/12/2026, giờ Việt Nam** từ nguồn chính thức Google. Nguồn mô tả sản phẩm; bộ vai trò, rubric, handoff và quy tắc học là thiết kế đề xuất của bộ kit. Chưa đăng nhập hoặc kiểm môi trường Gemini công ty của người dùng.

| Nội dung | Nguồn |
|---|---|
| Gem là bộ chỉ dẫn tùy chỉnh dùng lại | [How to use Gems](https://support.google.com/gemini/answer/15236405?hl=en) |
| Tạo Gem, Knowledge và file Drive | [Use Gems in Gemini Apps](https://support.google.com/gemini/answer/15146780?hl=en) |
| Viết chỉ dẫn và lưu cấu hình | [Tips for creating custom Gems](https://support.google.com/gemini/answer/15235603?hl=en) |
| Chuyển Gems sang Skills theo loại tài khoản | [Transition from Gems to skills](https://support.google.com/gemini/answer/18560919?hl=en) |
| Tạo/import/chọn Skills | [Create & manage skills](https://support.google.com/gemini/answer/17094296?hl=en) |
| Name/description, nạp chỉ dẫn khi cần | [How skills work](https://support.google.com/gemini/answer/17102773?hl=en) |
| File/context và quyền quản trị | [Attach & analyze files](https://support.google.com/gemini/answer/14903178?hl=en) |
| Giấy phép và tài khoản công việc/trường học | [Work or school Google Account](https://support.google.com/gemini/answer/14620100?hl=en) |
| Chia sẻ Gem | [Share a Gem](https://support.google.com/gemini/answer/16504957?hl=en) |
| YAML frontmatter để trao đổi Skill | [Gemini CLI: creating skills](https://geminicli.com/docs/cli/creating-skills/) |
| Subagent CLI, khác với các vai trên web | [Gemini CLI: subagents](https://geminicli.com/docs/core/subagents/) |

Google mô tả rollout khác nhau giữa tài khoản cá nhân và Workspace. Hãy dùng nhánh tương ứng với menu thực tế, không suy từ chữ Pro hoặc việc đang dùng ở công ty. Khi tài khoản đổi giao diện, đối chiếu tài liệu mới trước khi cài tiếp.

Importer Skills trên web được Google xác nhận; ví dụ YAML name/description được đối chiếu thêm với tài liệu CLI. Cấu trúc này đã kiểm local, chưa phải thử nghiệm native importer hay cam kết mọi tài khoản hỗ trợ như nhau. Không đem adapter .claude/.github trong bộ cũ coi là định dạng native của Gemini.

Chưa kiểm chứng Gems tự gọi nhau hoặc chia sẻ toàn bộ chat. Không suy từ việc Skills có thể kết hợp chỉ dẫn thành chín agent tự chạy độc lập. Không gắn khả năng shell/desktop/MCP/API cho Gemini web khi chưa kiểm đúng công cụ của phiên.
