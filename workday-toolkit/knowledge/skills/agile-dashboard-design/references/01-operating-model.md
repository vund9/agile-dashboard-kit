# 01 · Agile và cách vận hành team

## Đọc để quyết định điều gì?
Chọn nhịp làm việc theo dòng việc và mức bất định; làm rõ ai có quyền ưu tiên, thế nào là hoàn thành và khi nào cần phản hồi. Dashboard chỉ hữu ích sau khi những điều này đủ rõ.

## Phần có căn cứ từ hướng dẫn chính thức
Agile coi trọng tương tác con người, sản phẩm chạy được, cộng tác khách hàng và thích ứng; quy trình, tài liệu, hợp đồng và kế hoạch vẫn có giá trị. Đây là lựa chọn ưu tiên khi có đánh đổi. [Agile Manifesto](https://agilemanifesto.org/).

Các nguyên tắc nhấn mạnh giao giá trị sớm, phản hồi thường xuyên, cộng tác, đội được hỗ trợ và tin cậy, nhịp bền vững, chất lượng kỹ thuật, đơn giản hóa và tự điều chỉnh. Không đồng nhất Agile với họp nhiều hoặc bỏ tài liệu. [12 nguyên tắc](https://agilemanifesto.org/principles.html).

Scrum có Product Owner, Scrum Master, Developers; Sprint và các sự kiện Planning, Daily, Review, Retrospective. Ba cặp artifact/commitment là Product Backlog/Product Goal, Sprint Backlog/Sprint Goal, Increment/Definition of Done. PM không phải accountability riêng trong Scrum. Nếu chỉ dùng vài nghi thức, hãy mô tả đúng phần đã chọn. [Scrum Guide 2020](https://scrumguides.org/scrum-guide.html).

## Gợi ý chọn cách làm — thiết kế vận hành của bộ này
| Dòng việc | Cách khởi đầu gợi ý | Điều cần kiểm chứng sau vài nhịp |
| --- | --- | --- |
| Xây sản phẩm với mục tiêu ngắn hạn, cần phản hồi tích hợp | Scrum đầy đủ nếu tổ chức hỗ trợ các accountability | Kết quả có dùng được? Sprint Goal có giúp ra quyết định? |
| Ticket hỗ trợ đến liên tục, loại việc rất khác nhau | Kanban với điểm bắt đầu/kết thúc và chính sách kéo rõ | WIP có bị dồn? Ticket già có được xử lý? |
| Đội sản phẩm vừa phát triển vừa trực hỗ trợ | Giữ mục tiêu sản phẩm, thêm chính sách flow và kênh khẩn | Khẩn có nuốt hết thời gian? Forecast có phản ánh việc phát sinh? |
| Nguồn lực, trách nhiệm và quyền quyết định còn mơ hồ | Làm working agreement và làm rõ mục tiêu trước | Ai gỡ blocker và ai quyết định bỏ bớt scope? |

Có thể bổ sung Kanban vào Scrum; không gọi mọi cách phối hợp là Scrum. Chọn một thay đổi nhỏ có quan sát được thay vì đổi tên toàn bộ cuộc họp.

## Trách nhiệm cần rõ trước khi lập board
- Người quyết định thứ tự giá trị: nhận phản hồi, chốt trade-off và giải thích vì sao việc này đứng trước.
- Người thực hiện: cùng thiết kế cách làm và báo sớm điều chưa biết; tên một PIC không thay thế cộng tác.
- Người hỗ trợ dòng việc: làm rõ chính sách, giúp giải quyết phụ thuộc và giữ không khí trao đổi an toàn.
- PM trong bối cảnh hợp đồng: quản lý rủi ro, ngân sách, bên liên quan và cam kết bên ngoài; thỏa thuận ranh giới với PO/SM thay vì mặc định kiểm soát mọi quyết định kỹ thuật.

Với dự án mới, viết rõ ai có quyền thay đổi scope, ngày cam kết, tiêu chí nghiệm thu và thứ tự ưu tiên. Không suy quyền hạn từ chức danh.

## Backlog và goal
Một mục backlog tốt làm rõ vấn đề, người hưởng lợi, giá trị kỳ vọng, cách kiểm tra kết quả và điều chưa biết. Không bắt buộc mọi loại việc phải viết thành user story. Phân biệt điều tra, tính năng, lỗi, nợ kỹ thuật và việc hỗ trợ để không trộn số đo.

Ví dụ giả lập: thay vì “làm API”, viết “người trực hỗ trợ tra được trạng thái yêu cầu bằng mã tham chiếu; thử với ba tình huống: tìm thấy, chưa có, không đủ quyền”. Chia việc theo một lát cắt có thể kiểm tra đầu-cuối, không chỉ chia theo tầng giao diện/API/database.

Goal diễn tả kết quả muốn tạo ra, không phải danh sách ticket. Ví dụ: “Nhóm trực có thể tự xác định yêu cầu đang chờ bước nào mà không hỏi developer”. Khi đổi thứ tự việc, dùng goal để đánh giá tác động.

## Planning và capacity — không biến con người thành tổng giờ
Gợi ý chuẩn bị: goal, thứ tự backlog, nghỉ phép, trực hỗ trợ, phụ thuộc, thiếu kỹ năng và bằng chứng hoàn thành. Ước tính capacity để nhận diện ràng buộc, không để ép toàn bộ thời gian vào ticket.

Ví dụ giả lập: 4 người × 5 ngày × 6 giờ tập trung dự kiến = 120 giờ. Trừ 18 giờ trực và 12 giờ onboarding còn 90 giờ dùng để thảo luận mức nhận việc. Con số 90 không là cam kết throughput; người có chuyên môn hiếm vẫn có thể thành nút thắt. Nếu cơ sở “6 giờ” chưa có thì ghi giả định, đo lại sau.

Không cộng cả effort của epic và các task con. Không coi giờ log là lượng giá trị tạo ra. Nếu có story point, giữ quy ước nội bộ; không đổi cứng một point thành số giờ rồi so người.

## Daily và blocker
Daily Scrum là 15 phút của Developers để kiểm tra tiến tới Sprint Goal và điều chỉnh kế hoạch; cấu trúc do họ chọn. Nó không bắt buộc là vòng báo cáo ba câu cho quản lý. [Scrum.org — Daily Scrum](https://www.scrum.org/resources/what-is-a-daily-scrum).

Một cách thực hành tùy chọn: đi từ việc gần Done ngược về Ready; hỏi “cần phối hợp gì để hoàn tất?”, “việc nào già lên mà không tiến?”, “quyết định nào còn thiếu?”. Tách trao đổi kỹ thuật dài ra sau daily. Với Kanban, tập trung cả dòng việc và các item đang chờ.

Mỗi blocker có nguyên nhân, thời điểm bắt đầu, người giúp tháo gỡ, hành động tiếp theo và mốc xem lại. “Chờ khách” chưa đủ cụ thể; cần ghi khách phải xác nhận điều gì và nếu chưa trả lời thì phần nào vẫn làm được. Không suy một người không làm việc từ việc chưa gửi report.

## Review và retrospective
Sprint Review kiểm tra kết quả với stakeholder để cùng điều chỉnh bước tiếp; không nên chỉ trình chiếu báo cáo. Review không phải cổng bắt buộc chặn release. [Scrum.org — Sprint Review](https://www.scrum.org/resources/what-is-a-sprint-review), [Scrum Guide](https://scrumguides.org/scrum-guide.html).

Gợi ý review: cho người dùng thao tác lát cắt đã hoàn tất; ghi phản hồi, giả định bị bác bỏ và quyết định sửa backlog. Gợi ý retro: chọn một trở ngại có bằng chứng, thử một thay đổi, có người theo dõi và ngày đánh giá. Review sản phẩm và cải tiến cách làm phục vụ hai câu hỏi khác nhau; một cuộc demo đẹp không thay thế retro.

## Việc khẩn
Thỏa thuận trước ai có quyền gọi “khẩn”, điều kiện phân loại và giới hạn số item khẩn cùng lúc. Nếu nhận thêm một việc, ghi việc nào bị đẩy ra hoặc goal nào có rủi ro. Giữ dấu vết quyết định; đừng âm thầm đổi baseline. Khi khẩn xuất hiện thường xuyên, đo tỷ lệ phát sinh và tìm nguyên nhân, không chỉ tăng tốc mọi người.

## Bài tập tự học
Một đội đang nhận thêm ticket hỗ trợ giữa tuần. Hãy viết: goal tuần, chính sách nhận việc khẩn, người được quyết định trade-off và ba tín hiệu dashboard cần hiển thị. Đáp án tốt phải nói được sẽ bỏ/đổi việc gì khi nhận thêm, không chỉ thêm cột “Urgent”. Dùng [bộ mẫu thực hành](06-templates.md).
