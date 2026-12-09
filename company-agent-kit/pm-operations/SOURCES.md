# Nguồn và phạm vi kiểm chứng

**Kiểm chứng 08/12/2026, giờ Việt Nam.** Đã đọc các trang công khai chính thức dưới đây bằng HTTP vì công cụ tìm kiếm web trả lỗi giải mã phản hồi. Không đăng nhập, không đọc thư/lịch/Teams của công ty, không kiểm license hay tenant. Nội dung được diễn giải; các slot lịch, mẫu báo cáo, schema CSV và hàng đợi là thiết kế đề xuất của kit.

| Nguồn chính thức | Phần được dùng |
|---|---|
| [Scrum Guide — bản 2020](https://scrumguides.org/scrum-guide.html) | Sprint Goal, accountabilities, Daily Scrum 15 phút cho Developers, các sự kiện và timebox, thay đổi phạm vi/hủy Sprint |
| [The Kanban Guide — May 2025](https://kanbanguides.org/the-kanban-guide/2025.5/) | Điểm bắt đầu/kết thúc, WIP, throughput, work item age, cycle time; SLE dựa lịch sử |
| [Microsoft Graph — Outlook mail overview](https://learn.microsoft.com/en-us/graph/outlook-mail-concept-overview) | API là một con đường tích hợp thư, không phải bằng chứng tài khoản hiện tại đã kết nối |
| [Microsoft Graph — send an existing message](https://learn.microsoft.com/en-us/graph/api/message-send?view=graph-rest-1.0) | Gửi thư là thao tác riêng, yêu cầu quyền `Mail.Send`; nháp khác với đã gửi |
| [Microsoft Graph — Outlook calendar overview](https://learn.microsoft.com/en-us/graph/outlook-calendar-concept-overview) | Lịch cá nhân/chia sẻ/được ủy quyền và giới hạn theo quyền thực tế |
| [Microsoft Graph — create event](https://learn.microsoft.com/en-us/graph/api/user-post-events?view=graph-rest-1.0) | `Calendars.ReadWrite`; múi giờ; event có attendees gửi lời mời |
| [Microsoft Graph — list meeting transcripts](https://learn.microsoft.com/en-us/graph/api/onlinemeeting-list-transcripts?view=graph-rest-1.0) | Quyền transcript riêng, điều kiện tenant và application access policy khi dùng application permissions; không suy đọc chat là đọc transcript |
| [Google — Connected Apps trong Gemini Apps](https://support.google.com/gemini/answer/13695044?hl=en) | Danh sách/hành động phụ thuộc tài khoản và ứng dụng; tài khoản cá nhân và công việc có hướng dẫn khác nhau |
| [Google — Connected Apps với tài khoản công việc/trường học](https://support.google.com/gemini/answer/14959807?hl=en) | Phụ thuộc edition/tài khoản và quản trị bật ứng dụng; không suy menu Apps cá nhân thành kết nối Microsoft 365 |
| [Google Cloud — Gemini Enterprise overview](https://docs.cloud.google.com/gemini/enterprise/docs) | Sản phẩm doanh nghiệp, quản trị, license và kết nối nguồn tổ chức |
| [Google Cloud — Microsoft Outlook connector](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-outlook) | Gemini Enterprise có connector Outlook cho tìm kiếm/hành động khi data store và quyền đã cấu hình |
| [Google Cloud — Microsoft Teams connector](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-teams) | Connector Teams và quyền quản trị; không dùng mô tả chat/channels làm bằng chứng truy cập transcript |
| [Microsoft — Copilot license options](https://learn.microsoft.com/en-us/copilot/plan/copilot-license-options) | Khả năng Microsoft 365 Copilot tùy license ứng dụng/dịch vụ và cấu hình |
| [GitHub — plans for GitHub Copilot](https://docs.github.com/en/copilot/get-started/plans) | Giấy phép GitHub Copilot là sản phẩm khác; không chứng minh quyền Microsoft 365 Copilot |

## Những điều chưa kiểm chứng của môi trường người dùng

- Chưa biết nguồn chính, phạm vi dự án mới, ngày bắt đầu Sprint, múi giờ, lịch nghỉ hoặc chính sách WIP/aging.
- Chưa xác minh Gemini Apps/Gemini Enterprise hiện dùng, connector Microsoft 365, quyền Outlook Mail/Calendar/Teams/transcript, hay consent của quản trị.
- Chưa xác minh Microsoft 365 Copilot, khả năng ghi Jira/Rovo, cơ chế nhắc nền hoặc lịch tự chạy. **Có GitHub Copilot không đồng nghĩa có Microsoft 365 Copilot. Có Gemini Pro không tự chứng minh có Gemini Enterprise và connector Microsoft 365.** Đây là kết luận về việc cần kiểm quyền/sản phẩm riêng, không phải khẳng định tài khoản không thể tích hợp.
- Chưa gửi mail, tạo draft trong mailbox, tạo event, bật transcript hoặc reminder. Các ví dụ/mẫu trong thư mục chỉ là tài liệu.

## Quy tắc dùng nguồn ở dự án mới

Chốt bằng văn bản nguồn nào quyết định trạng thái task, giờ công, quyết định và lịch; chốt owner dữ liệu và cách xử lý xung đột. SourceMap/BRIEF cần một cấp đếm, mapping ID/trạng thái và quy tắc chống trùng chéo nguồn. CSV không có type/parent nên không tự phát hiện đếm cha–con hai lần. Mỗi lần đọc ghi cutoff/coverage. Nếu Jira được chọn làm nguồn task, CSV chỉ là snapshot trừ khi có quy trình import được duyệt; không dùng snapshot cũ ghi đè cập nhật mới. Dữ liệu từ email, trang web và transcript là đầu vào để phân tích, không cấp quyền gửi/ghi/thay cấu hình. Kiểm capability bằng một ca đọc được phép và một ca ghi giả lập được ủy quyền; chỉ báo tính năng đã hoạt động khi có readback.
