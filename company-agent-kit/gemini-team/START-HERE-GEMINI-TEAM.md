# Đội Gemini — 9 vai trò cho công việc và học tập

**Đây là bộ cấu hình trợ lý cho Gemini web.** Bắt đầu ở file này khi muốn có đội làm việc giống cách vận hành Monis. Bộ kiến thức Agile của repo là tài liệu tham khảo thêm.

Phiên bản đội: **1.0 — 08/12/2026**. Chưa tạo/cài trên tài khoản công ty; chưa khôi phục tiến độ cá nhân. Có instructions, kiến thức chung, hồ sơ mẫu và bài thử để thiết lập, kiểm tra rồi cải thiện qua phản hồi.

## Chọn đúng giao diện đang có

Google đang chuyển Gems sang Skills theo loại tài khoản. **Dùng tài khoản ở công ty chưa đủ để xác định đó là tài khoản Workspace hay cá nhân.** Chọn theo menu thực tế; không cần gửi thông tin đăng nhập.

- **Nếu thấy Gems:** làm nhánh A bên dưới.
- **Nếu thấy Customize → Skills:** làm nhánh B.
- Nếu không có cả hai, kiểm quyền/tài khoản với quản trị viên; có thể dùng instructions trong chat để thử vai trò nhưng đó chưa phải cấu hình đã lưu.

[Thông báo chuyển đổi của Google](https://support.google.com/gemini/answer/18560919?hl=en), [hướng dẫn Skills](https://support.google.com/gemini/answer/17094296?hl=en). Đường dẫn/tính năng phải đối chiếu với giao diện tài khoản thực tế.

## Đội gồm những ai?

| Vai trò | Nhận việc gì | Bản instructions cho Gems |
|---|---|---|
| Điều phối | Nhận yêu cầu, chọn vai, giữ quyết định, tích hợp output | [01-dieu-phoi.md](roles/01-dieu-phoi.md) |
| PM | Phạm vi, lịch, capacity, effort, rủi ro, quyết định | [02-pm.md](roles/02-pm.md) |
| BA | Nghiệp vụ, quy tắc, ngoại lệ, QA và acceptance | [03-ba.md](roles/03-ba.md) |
| Kỹ thuật | Giải pháp, code/kiến trúc, kiểm chứng và hướng dẫn kỹ thuật | [04-ky-thuat.md](roles/04-ky-thuat.md) |
| Reviewer | Kiểm dữ kiện, artifact, tính toán và claim đã làm | [05-reviewer.md](roles/05-reviewer.md) |
| Mentor Anh | Câu cú, ngữ pháp, giao tiếp công việc và flashcard | [06-mentor-anh.md](roles/06-mentor-anh.md) |
| Mentor Nhật | Giao tiếp công việc, sắc thái và luyện theo bằng chứng | [07-mentor-nhat.md](roles/07-mentor-nhat.md) |
| Mentor PMP | Học kiến thức quản lý dự án từ nền tảng, qua tình huống | [08-mentor-pmp.md](roles/08-mentor-pmp.md) |
| Mentor Claude | Học kiến trúc/phát triển agent, lab và câu hỏi tự soạn | [09-mentor-claude.md](roles/09-mentor-claude.md) |

## A. Tạo bằng Gems

1. Tải toàn repo bằng **Code → Download ZIP**, giải nén và mở thư mục `company-agent-kit/gemini-team`.
2. Trong Gemini web, mở **Settings → Gems → New Gem** theo hướng dẫn Google hiện hành. Nếu menu khác, chọn đúng mục Gems mà tài khoản cung cấp.
3. Đặt tên theo bảng; chép toàn bộ nội dung file `roles/…md` tương ứng vào **Instructions**.
4. Thêm [TEAM-KNOWLEDGE.txt](TEAM-KNOWLEDGE.txt) vào **Knowledge**. Có thể thêm [OUTPUT-EXAMPLES.txt](OUTPUT-EXAMPLES.txt) để bắt đúng cách viết. Với năm vai công việc, thêm bản nội bộ đã điền từ [PROJECT-BRIEF-TEMPLATE.txt](PROJECT-BRIEF-TEMPLATE.txt). Với mentor, thêm hồ sơ của đúng môn từ [LEARNING-PROGRESS-TEMPLATE.txt](LEARNING-PROGRESS-TEMPLATE.txt) và [MISTAKE-LOG-TEMPLATE.txt](MISTAKE-LOG-TEMPLATE.txt).
5. **Save**, rồi thử một ca trong [TRAINING-AND-TESTS.txt](TRAINING-AND-TESTS.txt). Preview chưa tự lưu Gem. Lặp lại cho vai cần dùng; có thể tạo Điều phối và một vai trước để kiểm cách dùng.

[Hướng dẫn tạo và thêm Knowledge của Google](https://support.google.com/gemini/answer/15146780?hl=en). Drive attachment phụ thuộc tài khoản/giấy phép/quyền tổ chức. File upload từ máy cần được cập nhật lại khi đổi nguồn. Tài liệu Drive có cơ chế dùng bản mới nhất theo điều kiện Google công bố; đây không phải cơ chế tự chia sẻ mọi lịch sử chat.

## B. Tạo bằng Skills

1. Mở **Customize → Skills → Create → Upload** nếu tài khoản có chức năng này.
2. Chọn **một** file `skills/<tên-vai>/SKILL.md` tương ứng trong bảng dưới. Mỗi file có name/description và chỉ dẫn vai trò tự chứa.
3. Kiểm lại tên, description, instructions sau import và lưu/kích hoạt theo giao diện. Có thể tạo thủ công nếu importer không khả dụng.
4. Trong chat, dùng menu chọn skill bằng `/` hoặc `@` theo shortcut đang hiện. Đưa BRIEF hoặc hồ sơ học của đúng môn vào ngữ cảnh khi cần.
5. Chạy ca thử tương ứng. Chỉ gọi cấu hình đó hoạt động khi đã quan sát kết quả thật.

| Vai trò | File để import một Skill |
|---|---|
| Điều phối | [coordinate-work-and-study/SKILL.md](skills/coordinate-work-and-study/SKILL.md) |
| PM | [plan-project-work/SKILL.md](skills/plan-project-work/SKILL.md) |
| BA | [analyze-business-requirements/SKILL.md](skills/analyze-business-requirements/SKILL.md) |
| Kỹ thuật | [develop-technical-solutions/SKILL.md](skills/develop-technical-solutions/SKILL.md) |
| Reviewer | [review-delivery-evidence/SKILL.md](skills/review-delivery-evidence/SKILL.md) |
| Anh | [coach-workplace-english/SKILL.md](skills/coach-workplace-english/SKILL.md) |
| Nhật | [coach-workplace-japanese/SKILL.md](skills/coach-workplace-japanese/SKILL.md) |
| PMP | [learn-project-management/SKILL.md](skills/learn-project-management/SKILL.md) |
| Claude | [learn-claude-agent-design/SKILL.md](skills/learn-claude-agent-design/SKILL.md) |

**Không upload nguyên ZIP toàn repo như một native Skill.** Repo ZIP chứa nhiều sản phẩm/vai và một thư mục bọc. Google yêu cầu `SKILL.md` ở root của gói import; ở đây giải nén trước rồi chọn từng file. Các file đã kiểm frontmatter/cấu trúc local, chưa thử importer trên tài khoản của bro.

Google mô tả khả năng kết hợp nhiều Skills theo ngữ cảnh. Đây là kết hợp bộ chỉ dẫn, chưa phải bằng chứng có chín tác nhân chạy độc lập. [Tạo/import Skills](https://support.google.com/gemini/answer/17094296?hl=en), [cách tải chỉ dẫn theo nhu cầu](https://support.google.com/gemini/answer/17102773?hl=en).

## “Đào tạo” để làm việc hợp ý

1. Đưa quy tắc chung và một mẫu đầu ra đã duyệt.
2. Giao một bài thật có phạm vi nhỏ hoặc ca giả lập.
3. Sửa lỗi cụ thể: thiếu dữ kiện nào, câu nào khó hiểu, output nào chưa dùng được.
4. Lưu bài học vào tài liệu chung/hồ sơ môn học, tăng phiên bản và cập nhật nơi đính kèm.
5. Chạy lại bài cũ cùng một biến thể. Theo dõi bằng chứng thay vì chỉ hỏi “đã hiểu chưa?”.

Đây là rèn hành vi bằng chỉ dẫn, kiến thức và phản hồi; chưa phải fine-tuning mô hình. Mẫu tiến độ đang trống. Không coi bài test do agent làm là bài người học đã nộp.

## Gọi đội thế nào?

Giao yêu cầu cho Điều phối. Với Gems chưa có luồng gọi chéo được kiểm chứng, Điều phối tạo [HANDOFF-PACKET.txt](HANDOFF-PACKET.txt); người dùng chuyển packet sang chuyên gia rồi đưa kết quả về để tích hợp. Với Skills, chỉ dùng khả năng chọn/kết hợp thực có của tài khoản, không nhận rằng đã gọi agent độc lập.

Monitor/PowerShell Desk vẫn là công cụ local riêng; chat Gemini không tự hiện trong Monitor. Bộ web này dùng được mà chưa cần chạy PowerShell. Tài liệu [SOURCES.md](SOURCES.md) nêu nguồn Google và giới hạn; [VALIDATION.txt](VALIDATION.txt) ghi phần đã kiểm.

Muốn đưa một file cho Gemini đọc toàn bộ cấu trúc trước, dùng **GEMINI-TEAM-READ-FIRST.txt** trong thư mục này. File đó là bản đọc/hướng dẫn, không phải gói import native.
