# Đội Gemini — 11 vai trò cho công việc và học tập

**Đây là bộ cấu hình trợ lý cho Gemini web.** Bắt đầu ở file này khi muốn có đội làm việc giống cách vận hành Monis. Bộ kiến thức Agile của repo là tài liệu tham khảo thêm.

Phiên bản đội: **1.2 — 08/12/2026**. Chưa tạo/cài trên tài khoản công ty; chưa khôi phục tiến độ cá nhân. Có instructions, kiến thức chung, hồ sơ mẫu và bài thử để thiết lập, kiểm tra rồi cải thiện qua phản hồi.

**Môi trường đích đã chốt ngày 09/12/2026: Gemini ở công ty dùng Skills.** Làm nhánh **B**; Gems ở nhánh A là hướng dẫn tương thích cho tài khoản khác. Việc có menu Skills do người dùng xác nhận, chưa chứng minh các Skill trong bộ đã được import/kiểm. Tên model người dùng nhắc là “Carbon” chưa được xác minh; không dùng tên đó để suy quyền API, công cụ hay khả năng điều phối.

## Mục tiêu vận hành đã chốt

Đội hỗ trợ PM/SM quản lý 20–80 item theo dõi, dùng Outlook + Microsoft365Calendar + Teams và Sprint 2 tuần. Bắt đầu [PM Operations](../pm-operations/START-HERE-PM.md) để biết quản lý gì, nguồn nào, mỗi ngày/tuần/tháng làm gì, và kiểm bao nhiêu phần đã cài. Tên vai/Skill có sẵn chưa là kết nối mail/lịch hay lịch nhắc đã bật.

Mentor học tập vẫn được giữ; khi đang xử lý công việc PM thì ưu tiên nhánh vận hành.

## Sau khi tải ZIP: cài một lần, chọn vai khi dùng

**Cách dùng là chọn vai cần thiết, không chạy lần lượt cả 11 vai.** ZIP chứa hướng dẫn, cấu hình vai và công cụ local; giải nén chưa tự tạo agent trong Gemini. Hướng dẫn sử dụng cập nhật **09/12/2026**.

### Lần đầu trên máy công ty

1. Giải nén **toàn bộ repo**, giữ các thư mục cạnh nhau. Mở `company-agent-kit/gemini-team/index.html` bằng trình duyệt để đọc hướng dẫn và chọn vai. Trang này mở offline; nó không đăng nhập hay điều khiển Gemini.
2. Mở Gemini bằng tài khoản công ty được phép. **Ở môi trường đã chốt, dùng Skills: làm nhánh B trong [hướng dẫn đầy đủ](START-HERE-GEMINI-TEAM.md#b-tạo-bằng-skills).** Chưa cần chạy PowerShell để dùng đội trên web. Nhánh Gems chỉ dành cho tài khoản còn giao diện đó.
3. Import/lưu Skill **Điều phối** và **PM** trước, thêm bối cảnh dự án đã được phép dùng. Giao một bài nhỏ và kiểm kết quả. Sau đó thêm Mail/Báo cáo, Họp/Lịch, Reviewer khi bắt đầu các việc đó; BA, Kỹ thuật và mentor chọn khi cần. Có thể cài đủ 11 vai một lần, nhưng không phải gọi cả 11 mỗi lượt.
4. Lưu bối cảnh, quyết định và kết quả đã duyệt ở nơi nội bộ đã chọn. Khi đổi chat/vai, đính kèm bản hiện hành hoặc mang [packet bàn giao](HANDOFF-PACKET.txt); lịch sử chat của vai trước chưa tự thành bộ nhớ chung.
5. Nếu cần thống kê setup/công việc, mở [PM Operations](../pm-operations/START-HERE-PM.md) để cấu hình **PowerShell Desk riêng**. Desk đọc biên bản setup và snapshot task local; không tự tạo, gọi hay xác minh các vai Gemini.

### Mỗi lần giao việc: chọn option nào?

| Bro cần làm gì? | Chọn vai |
|---|---|
| Chưa rõ giao ai; việc có nhiều phần | Điều phối, yêu cầu đề xuất vai cần dùng và đầu ra |
| Lập Sprint, phân bổ năng lực, xử lý rủi ro | PM |
| Đọc thư được phép, lọc action, soạn báo cáo | Mail/Báo cáo |
| Tóm tắt notes họp, quyết định, action và lịch | Họp/Lịch |
| Làm rõ yêu cầu/acceptance hoặc giải pháp/code | BA hoặc Kỹ thuật |
| Kiểm một kết quả trước khi dùng | Reviewer |
| Học Anh/Nhật/PMP/Claude | Một mentor đúng môn |

**Với Gems:** chọn Gem cần dùng trong Gemini. Điều phối có thể đề xuất chuyên gia và soạn packet; bro chuyển packet sang Gem đó, rồi đưa output về Điều phối nếu cần tổng hợp. Đây là bước chuyển thủ công, chưa có luồng tự gọi chéo được kiểm chứng.

**Với Skills:** chọn Skill từ menu `/` hoặc `@` nếu giao diện cung cấp. Có thể kết hợp các Skill phù hợp trong cùng chat; chúng bổ sung chỉ dẫn cho phiên đó, chưa phải các agent chạy riêng/song song. Để kiểm chất lượng rõ ràng, yêu cầu tạo bản nháp trước rồi kiểm bản nháp ở một lượt tiếp theo.

Ví dụ một buổi sáng: đưa thư/notes được phép cùng snapshot task có cutoff → **Mail/Báo cáo** tạo action nháp → **PM** chọn việc cần quyết định → **Reviewer** kiểm nguồn và số liệu → bro duyệt đầu ra. Chỉ chuyển qua các vai có ích; câu hỏi nhỏ có thể giải quyết trong một chat.

Không có bước “bật tất cả agent chạy nền” trong bộ này. Lịch làm việc PM là đề xuất; gửi thư, ghi lịch và nhắc tự động cần kết nối/quyền/công cụ thực tế và kiểm lại riêng.

Muốn có host thực thi trong VS Code: xem [kiến trúc Roo](../setup/ROO-VSCODE.md). Gemini Skills và Roo modes là hai cơ chế khác nhau; bộ này chưa có cầu nối tự động giữa hai bên.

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
| Mail và báo cáo | Triage Outlook, action và báo cáo từ cùng nguồn task | [10-mail-report.md](roles/10-mail-report.md) |
| Họp và lịch | Minutes Teams, quyết định/action và kế hoạch Calendar | [11-meeting-calendar.md](roles/11-meeting-calendar.md) |
| Mentor Anh | Câu cú, ngữ pháp, giao tiếp công việc và flashcard | [06-mentor-anh.md](roles/06-mentor-anh.md) |
| Mentor Nhật | Giao tiếp công việc, sắc thái và luyện theo bằng chứng | [07-mentor-nhat.md](roles/07-mentor-nhat.md) |
| Mentor PMP | Học kiến thức quản lý dự án từ nền tảng, qua tình huống | [08-mentor-pmp.md](roles/08-mentor-pmp.md) |
| Mentor Claude | Học kiến trúc/phát triển agent, lab và câu hỏi tự soạn | [09-mentor-claude.md](roles/09-mentor-claude.md) |

## A. Tạo bằng Gems

1. Tải toàn repo bằng **Code → Download ZIP**, giải nén và mở thư mục `company-agent-kit/gemini-team`.
2. Trong Gemini web, mở **Settings → Gems → New Gem** theo hướng dẫn Google hiện hành. Nếu menu khác, chọn đúng mục Gems mà tài khoản cung cấp.
3. Đặt tên theo bảng; chép toàn bộ nội dung file `roles/…md` tương ứng vào **Instructions**.
4. Thêm [TEAM-KNOWLEDGE.txt](TEAM-KNOWLEDGE.txt) vào **Knowledge**. Có thể thêm [OUTPUT-EXAMPLES.txt](OUTPUT-EXAMPLES.txt) để bắt đúng cách viết. Với bảy vai công việc, thêm bản nội bộ đã điền từ [PROJECT-BRIEF-TEMPLATE.txt](PROJECT-BRIEF-TEMPLATE.txt). Với mentor, thêm hồ sơ của đúng môn từ [LEARNING-PROGRESS-TEMPLATE.txt](LEARNING-PROGRESS-TEMPLATE.txt) và [MISTAKE-LOG-TEMPLATE.txt](MISTAKE-LOG-TEMPLATE.txt).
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
| Mail/Báo cáo | [triage-mail-and-report-work/SKILL.md](skills/triage-mail-and-report-work/SKILL.md) |
| Họp/Lịch | [summarize-meetings-and-plan-calendar/SKILL.md](skills/summarize-meetings-and-plan-calendar/SKILL.md) |
| Anh | [coach-workplace-english/SKILL.md](skills/coach-workplace-english/SKILL.md) |
| Nhật | [coach-workplace-japanese/SKILL.md](skills/coach-workplace-japanese/SKILL.md) |
| PMP | [learn-project-management/SKILL.md](skills/learn-project-management/SKILL.md) |
| Claude | [learn-claude-agent-design/SKILL.md](skills/learn-claude-agent-design/SKILL.md) |

**Không upload nguyên ZIP toàn repo như một native Skill.** Repo ZIP chứa nhiều sản phẩm/vai và một thư mục bọc. Google yêu cầu `SKILL.md` ở root của gói import; ở đây giải nén trước rồi chọn từng file. Các file đã kiểm frontmatter/cấu trúc local, chưa thử importer trên tài khoản của bro.

Google mô tả khả năng kết hợp nhiều Skills theo ngữ cảnh. Đây là kết hợp bộ chỉ dẫn, chưa phải bằng chứng có mười một tác nhân chạy độc lập. [Tạo/import Skills](https://support.google.com/gemini/answer/17094296?hl=en), [cách tải chỉ dẫn theo nhu cầu](https://support.google.com/gemini/answer/17102773?hl=en).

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

Nguồn role ở `roles/`; các adapter và trình đọc được sinh bằng `tools/rebuild_exports.py` tính từ root repo. Xem [bảo trì](../../MAINTENANCE.md).
