# Agile Dashboard — Kiến thức tổng hợp cho Gemini

Bản kiến thức 24/11/2026, đóng gói 01/12/2026. Tám chương và dữ liệu bài tập dưới đây hoàn toàn tự chứa; không có dữ liệu dự án thật. Đây là bản đọc gộp từ các chương Markdown chuẩn, không phải nội dung riêng cần chỉnh hai nơi.

---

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
Một đội đang nhận thêm ticket hỗ trợ giữa tuần. Hãy viết: goal tuần, chính sách nhận việc khẩn, người được quyết định trade-off và ba tín hiệu dashboard cần hiển thị. Đáp án tốt phải nói được sẽ bỏ/đổi việc gì khi nhận thêm, không chỉ thêm cột “Urgent”. Dùng [bộ mẫu thực hành](skills/agile-dashboard-design/references/06-templates.md).

---

# 02 · Metric, flow và forecast

## Điểm tựa từ Kanban Guide
Kanban tập trung vào dòng giá trị: làm rõ workflow, chủ động quản lý item và cải tiến workflow. Bốn số đo tối thiểu là WIP, throughput, work item age và cycle time; điểm bắt đầu/kết thúc phải được định nghĩa trong workflow. [The Kanban Guide, May 2025](https://kanbanguides.org/the-kanban-guide/2025.5/).

## Từ điển metric của ví dụ giả lập
Các quy ước bên dưới là lựa chọn của bài tập, không phải quy tắc chung cho mọi team. Dùng ngày lịch, múi giờ UTC, khoảng thời gian [bắt đầu, kết thúc); điểm bắt đầu là chuyển sang Doing, điểm kết thúc là đáp ứng Done và có bằng chứng. Canceled không phải Done.

| Metric | Cách tính trong ví dụ | Dữ liệu tối thiểu | Quyết định hỗ trợ |
| --- | --- | --- | --- |
| WIP tại t | Số item đã bắt đầu, chưa Done/Cancel tại t | Event bắt đầu/kết thúc | Có nên bắt đầu thêm hay hỗ trợ hoàn tất? |
| Throughput | Đếm item vào Done trong cửa sổ, theo loại việc | Completion event duy nhất | Tốc độ giao hàng của hệ thống ra sao? |
| Cycle time | finished_at − started_at của item Done | Hai timestamp hợp lệ | Lát cắt/đường xử lý nào quá lâu? |
| Aging | t − started_at của item đang mở | Timestamp bắt đầu và as_of | Item nào cần hỏi trước? |
| Waiting time | Tổng thời gian trong các khoảng chờ, không đếm trùng khoảng | Lịch sử blocker/queue | Có thể bỏ bước chờ hay tăng quyền quyết định? |
| Unplanned share | Item nhận sau thời điểm chốt kế hoạch / item nhận trong cửa sổ | Baseline và acceptance event | Có cần capacity trực hoặc thay chính sách nhận việc? |
| Data freshness | as_of − thời điểm nguồn được quan sát thành công | Provenance riêng từng nguồn | Có đủ tin cậy để kết luận? |

## Quy tắc tránh số đẹp nhưng sai
Đếm đơn vị cùng cấp. Không cộng epic với task con; không so “5 lỗi nhỏ” và “5 tính năng lớn” mà bỏ loại việc. Ready chưa vào WIP trong bài tập. Review và Waiting vẫn trong WIP nếu item đã bắt đầu. Item đang blocked vẫn già đi; không dừng đồng hồ để chart đẹp hơn. Có thể báo thêm active time riêng nhưng phải đặt tên khác cycle time.

Một snapshot hiện tại không cho biết throughput tuần trước hoặc thời gian ở từng trạng thái. Muốn tính lịch sử cần event log hoặc snapshot lịch sử có quy tắc suy ra rõ. Bản dữ liệu mới được build hôm nay không chứng minh nguồn được cập nhật hôm nay.

Nếu item reopen, chọn chính sách trước: đo completion đầu, completion cuối, hoặc tạo vòng xử lý mới. Bài tập này chỉ dùng completion đầu và tách reopen thành chỉ số chất lượng; không đếm mỗi lần bấm Done như một kết quả giao hàng mới.

## Forecast có điều kiện
Ví dụ lịch sử giả lập của các cửa sổ 5 ngày gần nhau: throughput = 3, 4, 2, 5, 4 item. Với 8 item còn lại, phép tính thô 8 / 3,6 ≈ 2,2 cửa sổ chỉ dùng định hướng, không phải ngày hứa chắc. Hỏi: scope ổn định chưa, loại việc tương đương chưa, đội/DoD có đổi không, còn phụ thuộc nào không?

Nếu dùng mô phỏng: lấy mẫu có hoàn lại throughput từng cửa sổ cho tới khi tổng đạt scope, lặp nhiều lần rồi báo phân vị thời gian và giả định. Đừng gọi “85% chắc chắn” chỉ vì lấy P85 của cycle time từng item; đó là bài toán khác với xác suất hoàn thành cả backlog trước một ngày. Năm mẫu quá ít để có khoảng tin cậy mạnh; giữ dự báo thô và điều chỉnh khi có dữ liệu.

Một service level expectation nên nói rõ loại việc, mốc đo và mức xác suất dựa trên mẫu phù hợp. Nó phục vụ trao đổi và phát hiện ngoại lệ, không bảo đảm mọi ticket phải xong ở đúng mốc đó. Ngưỡng cảnh báo ban đầu là giả thuyết, cần xem lại cùng đội.

## Phân vị và mẫu nhỏ
Với cycle time đã sắp 2, 2, 3, 4 ngày, median = 2,5. Nếu dùng nearest-rank, P85 là phần tử thứ ceil(0,85 × 4) = 4, tức 4 ngày. Bốn mẫu chỉ đủ minh họa cách tính. Khi so chart, ghi phương pháp phân vị, cửa sổ, số mẫu và việc có loại outlier hay không. Không âm thầm loại việc lâu nhất vì “không điển hình”.

## Các bẫy quản lý
- Velocity của một đội không là thước chấm hiệu suất cá nhân hoặc bảng xếp hạng giữa các đội.
- Utilization cao có thể làm queue chờ dài; đừng tối ưu mọi người luôn bận rồi ngạc nhiên khi giao chậm.
- Burn-down đẹp có thể do giảm scope hoặc đổi estimate; hiển thị scope change bên cạnh.
- Tỷ lệ Done cần denominator, loại item và cutoff; “80%” không nói được phần rủi ro còn lại.
- Thiếu actual là unknown, không phải zero. Effort tăng không tự chứng minh năng suất giảm.
- Làm thêm nhiều ticket không chứng minh outcome của người dùng được cải thiện.

## Hành động thử nghiệm
Nếu Review đông và Doing tăng, thử ưu tiên review trước khi kéo thêm. Nếu Waiting tăng do quyết định bên ngoài, thử một cửa sổ trả lời với người có thẩm quyền. Nếu cycle time biến động theo loại việc, tách lớp trước khi đặt mục tiêu. Mỗi thử nghiệm ghi giả thuyết, thời gian quan sát, metric và điều kiện dừng; không quy lỗi cá nhân từ một biểu đồ.

Bài tập có đáp án ở [ví dụ giả lập](skills/agile-dashboard-design/references/05-synthetic-example.md); mẫu từ điển ở [templates](skills/agile-dashboard-design/references/06-templates.md).

---

# 03 · Thiết kế dashboard từ quyết định

## Chuỗi thiết kế
Câu hỏi quản lý → quyết định cần đưa ra → bằng chứng cần có → metric và dữ liệu → view → hành động và người chịu trách nhiệm. Chỉ thêm chart khi nó làm rõ một quyết định. Gói này là cẩm nang thiết kế, chưa phải ứng dụng dashboard mới.

## Năm view có mục đích
| View | Câu hỏi | Tín hiệu gợi ý | Hành động sau khi xem |
| --- | --- | --- | --- |
| Jobs | Việc nào đang đi qua hệ thống? | Item, loại việc, state, tuổi, liên kết bằng chứng | Tách nhỏ, làm rõ acceptance hoặc cập nhật dữ kiện |
| Manage | Đội nên phối hợp vào đâu? | WIP theo bước, nhu cầu review, phụ thuộc, capacity đã xác nhận | Hỗ trợ nút thắt; thỏa thuận lại mức nhận việc |
| Timeline | Mốc nào có rủi ro và vì sao? | Baseline, forecast theo khoảng, scope change, dependency | Thay scope/thứ tự hoặc thảo luận lại cam kết |
| Attention | Cần quyết định gì ngay? | Aging cao, blocker chưa có next action, thiếu dữ kiện | Gán người giải quyết, mốc xem lại, ghi quyết định |
| Sources | Số này đáng tin tới đâu? | Source cutoff, lần đọc thành công/thất bại, coverage, mapping | Refresh đúng nguồn hoặc hạ mức chắc chắn |

Tên view có thể đổi. Chúng là năm lăng kính của cùng một mô hình, không phải năm bộ số tự tính độc lập. Một item xuất hiện ở nhiều view vẫn chỉ có một định danh.

## Ánh xạ vận hành → metric → view → hành động
| Tình huống | Metric/quan sát | View | Quyết định và cách kiểm tra tác dụng |
| --- | --- | --- | --- |
| Daily thấy nhiều việc gần xong | WIP Review, tuổi queue, số review chưa có người | Manage + Attention | Ghép reviewer, hoãn kéo thêm; xem queue giảm mà lỗi không tăng |
| Khách đổi scope giữa nhịp | Item phát sinh và thay đổi baseline | Timeline | PO/đầu mối ưu tiên chọn trade-off; giữ log việc bị đẩy ra |
| Review nhận phản hồi khác dự kiến | Acceptance evidence, outcome proxy | Jobs | Sửa backlog, không đổi ngược lịch sử đã Done để che feedback |
| Retro thấy chờ quyền truy cập | Waiting interval theo nguyên nhân | Attention | Thử cấp quyền sớm; kiểm tra waiting time ở cửa sổ kế tiếp |
| Tổng giờ hai báo cáo lệch nhau | Grain, period, missing actual, tổng/leaf | Sources | Kiểm tra mapping và kỳ báo cáo trước khi gọi là overrun |
| Dữ liệu một nguồn cũ | Source observed_at và coverage | Sources + banner | Giữ last-good, báo phần thiếu; không nâng cutoff toàn hệ thống |

## Mỗi thẻ cần trả lời gì?
Ghi rõ câu hỏi, phép tính, phạm vi lọc, thời gian, số mẫu, nguồn, drill-down và người có thể hành động. Ví dụ thẻ “3 WIP” cần nói tính đến thời điểm nào, có tính Waiting không, việc Canceled xử lý thế nào. Một màu đỏ phải có lý do và next action; đừng dùng đỏ cho mọi thứ đang chưa Done.

## Drill-down và báo cáo cho từng đối tượng
Tầng đầu để ra quyết định: goal, rủi ro, cần hỗ trợ gì. Tầng hai để kiểm chứng: item và dependency. Tầng ba là chứng cứ nguồn, thời điểm đọc và quy tắc mapping. Người quản lý không cần mở 10 sheet để hiểu một cảnh báo, nhưng người kiểm tra phải lần ngược được.

Với member: cần công việc, tiêu chí Done và điều đang chờ. Với stakeholder: cần kết quả, thay đổi phạm vi và quyết định. Với lãnh đạo: cần tác động, lựa chọn và rủi ro cam kết. Đây là các cách trình bày cùng bằng chứng, không phải ba sự thật khác nhau.

## Khả dụng và giao diện
Ưu tiên cột nhận diện khi cuộn, nhãn trạng thái bằng chữ, ngày rõ định dạng, bảng có header, tương phản đọc được và nội dung dài có thể mở. Không chỉ dựa vào màu. Với điện thoại, hiển thị tóm tắt item rồi mở chi tiết; đừng ép toàn bộ bảng rộng vào màn hình nhỏ.

Ẩn dữ liệu không làm mất trách nhiệm giải thích: filter hiện hành phải nhìn thấy, tổng sau lọc phải rõ, empty state phân biệt “không có item” với “không đọc được nguồn”. Export giữ các trường provenance và filter/cutoff để người nhận hiểu phạm vi.

## Bản brief trước khi viết code
Hãy điền mẫu dashboard brief trong [templates](skills/agile-dashboard-design/references/06-templates.md), chọn tối đa ba quyết định quan trọng đầu tiên, phác view trên giấy và thử bằng dữ liệu giả lập. Người dùng phải chỉ ra được hành động sau khi nhìn từng thẻ. Nếu chưa biết sẽ làm gì khác đi, chưa cần thêm chart.

---

# 04 · Dữ liệu, độ tin cậy và kiến trúc

## Grain và định danh
Một hàng phải nói rõ đại diện cho chương trình, màn hình, executable, task, issue hay log thời gian. Tên gần nhau không đủ chứng minh hai hàng là một. Dùng khóa ổn định: work_item_id, parent_id và source_refs. Lưu mapping nhiều-một/nhiều-nhiều thay vì nối mù theo tên.

Ví dụ giả lập: một feature có hai executable, ba task kỹ thuật và hai issue. Feature Done chỉ khi đáp ứng quy tắc tổng hợp và bằng chứng; một issue Done không tự đóng feature. Effort ở task leaf không được cộng lại lần nữa ở feature summary.

## Mô hình tối thiểu gợi ý
| Entity | Trường quan trọng | Kiểm tra |
| --- | --- | --- |
| Work item | id, parent, type, title, goal, state, assignee_role, acceptance | Khóa duy nhất, parent tồn tại, không vòng phụ thuộc |
| State event | event_id, item_id, from, to, occurred_at | Thứ tự hợp lệ, duplicate event không tăng completion |
| Blocker | item, reason, opened, resolved, action, review_at | Khoảng thời gian hợp lệ, không cộng chồng thời gian |
| Plan baseline | version, captured_at, item_ids, due, assumptions | Thay đổi tạo version mới, không xóa baseline cũ |
| Actual log | log_id, item, work_date, duration, unit | Đơn vị thống nhất, duplicate log không cộng hai lần |
| Source manifest | source_key, observed_at, retrieved_at, hash, coverage, error | Mỗi nguồn giữ cutoff riêng, lỗi không giả thành thành công |
| Snapshot | schema_version, revision, as_of, built_at, synthetic, items, events | UI đọc được toàn bộ schema trước khi publish |

Mẫu CSV là tập event để học tính metric. Nó không là schema production; source manifest trong JSON chỉ minh họa đường đi dữ liệu, không có đường dẫn hay nguồn dự án thật.

## State và Done
Đề xuất cho ví dụ: Backlog → Ready → Doing → Review → Done. Blocked là thuộc tính/interval, không bắt buộc thay thế state tiến trình. Canceled là terminal khác Done. Product acceptance, internal review, chờ xác nhận và release là các khái niệm cần model riêng nếu khác nhau trong thực tế.

Quy tắc bài tập: Ready cần acceptance và phụ thuộc đã nêu; Doing tạo started_at; Done cần kiểm tra đạt acceptance và bằng chứng xác minh. Không nhập progress 100% rồi tự suy Done. Khi nguồn xung đột, giữ cả observed state, normalized state, mapping version và cảnh báo cần xác nhận.

## Pipeline đề xuất
Nạp → parse → chuẩn hóa → validate schema → kiểm tra nghiệp vụ → tính metric → lưu snapshot → render/export. Mỗi bước có input/output và lỗi rõ. Renderer chỉ dùng snapshot đã qua kiểm tra, không tự đọc nguồn khác rồi âm thầm tính lại.

Giữ last-known-good nếu nguồn mới không hợp lệ; trên màn hình nêu lý do lỗi, cutoff cũ và coverage. Không dùng built_at làm freshness. Một nguồn chưa đọc được làm báo cáo partial, không làm toàn bộ dữ liệu khác biến thành realtime.

## Schema dùng chung
Server, builder và client cần cùng hợp đồng dữ liệu hoặc cùng bộ fixture kiểm tra. “Lưu thành công” chưa đủ nếu client không render được trường bắt buộc. Gắn schema_version; nếu version mới không hỗ trợ thì báo rõ, không coi trường thiếu là zero. Kiểm tra array, enum, timestamp, đơn vị và null trước khi publish; kiểm tra business invariants sau schema.

Bộ JSON Schema đi kèm là mô hình minh họa cho bản snapshot giả lập. JSON Schema không kiểm được mọi quan hệ chéo; cần kiểm tra duy nhất id, tham chiếu item và logic thời gian ở bước nghiệp vụ.

## Đồng thời và idempotency
Lỗi mẫu: request A và B cùng đọc revision 7, cùng thấy hợp lệ, rồi cùng ghi revision 8; thay đổi cuối đè thay đổi trước. Đọc-so-sánh-ghi bằng các bước rời không tạo atomic compare-and-swap.

Chọn conditional write được storage bảo đảm, transaction hoặc coordinator tuần tự hóa theo cùng tài nguyên. Nếu dùng HTTP, If-Match giúp ngăn mất cập nhật khi precondition được thực thi đúng ở phía server/storage; chỉ thêm header vào client không tạo tính nguyên tử. [RFC 9110, If-Match](https://www.rfc-editor.org/rfc/rfc9110.html#name-if-match).

Ghi thất bại do xung đột cần tải lại version, merge theo quy tắc đã chốt rồi quyết định thử lại; không retry mù với expected_revision cũ. Chỉ một writer tập trung là một lựa chọn phù hợp cho bản offline nhỏ, không nhất thiết cần hệ phân tán.

Một import có request_id/source_hash. Cùng một request gửi lại không được tạo thêm completion, actual log hoặc thông báo. Phân biệt trạng thái failed với unknown: nếu timeout sau khi server có thể đã nhận, đọc lại receipt trước khi gửi tiếp. Đây là quy ước kỹ thuật của bộ mẫu, cần điều chỉnh theo storage thật.

## Freshness và rollback
Kiểm tra thời điểm nguồn và coverage bên cạnh thời điểm build. Rebuild dữ liệu cũ với clock mới không được tự thay snapshot mới hơn. Source clock có thể lệch, nên quy tắc so phải ghi đơn vị/múi giờ và căn cứ. Nếu rollback có chủ đích, tạo audit event, ghi lý do và để UI nhận ra đang xem bản cũ; không lén nâng cutoff.

## Offline portable
HTML nhúng CSS/JavaScript, không CDN/font/icon ngoài, không gọi fetch; nguồn chính thức là link mở khi người đọc chủ động có mạng. Markdown và CSV đọc được bằng công cụ thông thường. Đường dẫn tương đối, tên file ASCII cho cấu trúc gói và UTF-8 cho nội dung. ZIP giữ một thư mục gốc; kiểm tra giải nén ở vị trí khác.

Không đóng gói cache app, cookie, OAuth, token, database chat, profile trình duyệt hoặc connector. Không sao chép dữ liệu thật dưới nhãn “demo”. Dùng tập dữ liệu được sáng tác độc lập; nếu tương lai dùng dữ liệu công ty, tuân theo phạm vi và kênh mà công ty cho phép.

## Kiểm tra chấp nhận trước khi triển khai thật
- Bỏ một trường UI bắt buộc: backend phải từ chối snapshot, giữ last-good.
- Hai writer cùng revision: không thể cùng commit thành công gây mất thay đổi.
- Import cùng event hai lần: tổng completion/actual không đổi.
- Nguồn cũ build mới: freshness không tăng sai và không tự ghi đè dữ liệu mới hơn.
- Unknown actual: UI hiện thiếu dữ liệu, không biến thành 0 giờ.
- Lệnh hướng dẫn build: output phải nằm đúng đường dẫn pipeline đọc, có readback artifact cuối.
- Nguồn thất bại một phần: UI hiện partial/cutoff riêng; không xóa mất lịch sử thành công.

---

# 05 · Bài thực hành giả lập có đáp án

## Bối cảnh tự tạo
Đội giả lập đang làm cổng yêu cầu hỗ trợ nội bộ. Goal: người trực tự xem được yêu cầu đang chờ bước nào. Không sử dụng mã công việc, tên thành viên, ngày mốc hoặc dữ liệu nguồn của dự án cũ.

Dữ liệu ở [work-items.csv](examples/work-items.csv), [events.csv](examples/events.csv), [snapshot.json](examples/snapshot.json). Tất cả là synthetic. as_of = 2026-01-11T00:00:00Z. Đơn vị: ngày lịch; đây chỉ là ngày mô phỏng.

## Các item
| Item | Nội dung | Bắt đầu | Kết thúc | State tại cutoff |
| --- | --- | --- | --- | --- |
| DEMO-01 | Tra cứu yêu cầu | 02-01 00:00 | 04-01 00:00 | Done |
| DEMO-02 | Hiển thị bước chờ | 03-01 00:00 | 06-01 00:00 | Done |
| DEMO-03 | Bộ lọc trạng thái | 05-01 00:00 | 07-01 00:00 | Done |
| DEMO-04 | Nội dung lỗi dễ hiểu | 04-01 00:00 | 08-01 00:00 | Done |
| DEMO-05 | Phân quyền thao tác | 06-01 00:00 | Chưa kết thúc | Review |
| DEMO-06 | Hướng dẫn đầu vào | 08-01 00:00 | Chưa kết thúc | Doing, đang blocked |
| DEMO-07 | Thông báo xác nhận | Chưa bắt đầu | Chưa kết thúc | Ready |
| DEMO-08 | Thử cách trình bày cũ | 03-01 00:00 | Cancel 05-01 | Canceled |

## Tự tính trước khi đọc đáp án
1. WIP tại cutoff là bao nhiêu? Có tính Ready, Review, blocked và Canceled không?
2. Throughput trong [04-01, 09-01) là bao nhiêu?
3. Median cycle time của các item Done? P85 nearest-rank có ý nghĩa gì với mẫu này?
4. Item mở nào cần chú ý trước và cần thêm dữ kiện gì?
5. Nếu thêm hai hàng parent summary, có được tính chúng thành hai kết quả giao hàng nữa không?

## Đáp án kiểm chứng được
WIP = 2: DEMO-05 và DEMO-06. Ready chưa bắt đầu; Canceled kết thúc bằng hủy nên không ở WIP. Review và blocked không làm item tự ra khỏi WIP.

Throughput = 4 trong cửa sổ đã chọn. Bốn completion ở 04, 06, 07, 08-01. Cancel không được tính như delivery. Nếu đổi cửa sổ thành [05-01, 09-01), kết quả là 3; do vậy nhãn thời gian phải rõ.

Cycle time = 2, 3, 2, 4 ngày; median = 2,5 ngày, P85 nearest-rank = 4 ngày trên n=4. Đây không là SLA hay dự báo chắc chắn cho team thật.

Aging của DEMO-05 = 5 ngày; DEMO-06 = 3 ngày. DEMO-06 blocked từ 09-01, tức đã chờ 2 ngày tại cutoff. Ưu tiên hỏi hành động gỡ blocker và reviewer của DEMO-05; đừng kết luận người làm chậm khi chưa biết nguyên nhân queue, độ lớn và phụ thuộc.

Parent summary không được cộng thêm; nó giúp điều hướng và kiểm tra goal/acceptance tổng hợp. Throughput của leaf item khác throughput của feature, không trộn hai grain.

## Phác quyết định, chưa viết ứng dụng
- Jobs: liệt kê cả tám item, lọc type/state, mở acceptance và event.
- Manage: thấy 1 Doing, 1 Review; thảo luận review trước khi nhận thêm Ready.
- Timeline: ghi forecast cần dữ liệu lịch sử tương đương, không tự đặt deadline từ 4 mẫu.
- Attention: hỏi ai giúp tháo phụ thuộc của DEMO-06, ai review DEMO-05 và khi nào xem lại.
- Sources: cho thấy synthetic=true, as_of và khác biệt với built_at.

## Thử các lỗi dữ liệu
Tạo bản sao bài tập rồi thử trùng DEMO-01, completion trước started_at, Done thiếu evidence hoặc event tham chiếu item không tồn tại. Ghi pipeline phải từ chối ở đâu. Đổi as_of lùi nhưng built_at tiến: lý do nào khiến bản build mới không chứng minh nguồn mới?

## Hai kịch bản dùng Skill
1. “Đội giả lập có 4 developer, hỗ trợ phát sinh nhiều. Hãy giúp chọn nhịp làm việc, chính sách khẩn và ba quyết định dashboard.” Output tốt: nêu giả định, trade-off, metric có định nghĩa và bước kiểm chứng.
2. “Sếp muốn dùng số ticket/người để xếp hạng.” Output tốt: giải thích grain, độ lớn, cộng tác và chất lượng; đề xuất số đo hệ thống gắn quyết định, không chuyển máy móc sang bảng chấm người.

---

# 06 · Mẫu thực hành dùng ngay

## Cách dùng
Sao chép phần cần vào tài liệu nội bộ được phép dùng. Mỗi ô “chưa rõ” là một câu cần trao đổi, không phải chỗ để AI tự điền. Các mẫu là gợi ý vận hành, không phải artifact bắt buộc thêm của Scrum.

## A. Team working agreement
| Nội dung | Điền khi thống nhất |
| --- | --- |
| Giá trị/kết quả đội đang phục vụ | ... |
| Người quyết định ưu tiên và người thay thế | ... |
| Workflow, điểm started/finished | ... |
| Điều kiện kéo item vào Doing | ... |
| Tiêu chí Done và bằng chứng | ... |
| WIP control/giới hạn thử nghiệm | ... |
| Loại việc khẩn; ai duyệt; việc bị đẩy ra | ... |
| Cách báo blocker và mốc escalation | ... |
| Giờ cộng tác, trực, nghỉ và bàn giao | ... |
| Kênh cập nhật chính và nguồn sự thật | ... |
| Ngày xem lại thỏa thuận; người ghi quyết định | ... |

## B. Planning
- Goal và cách quan sát kết quả: ...
- Cửa sổ kế hoạch; cutoff dữ liệu: ...
- Item theo ưu tiên; acceptance; loại việc: ...
- Capacity đã xác nhận: nghỉ/trực/onboarding/chuyên môn hiếm: ...
- Phụ thuộc; chủ thể quyết định; điều chưa biết: ...
- Phần chọn nhận; phần chưa nhận; giả định: ...
- Nếu phát sinh khẩn: ai chọn trade-off, scope nào bị ảnh hưởng: ...
- Forecast theo khoảng; baseline version; ngày xem lại: ...

## C. Daily và blocker
| Item | Quan sát mới | Cần phối hợp/quyết định | Người giúp | Hành động tiếp | Xem lại lúc |
| --- | --- | --- | --- | --- | --- |
| DEMO-... | ... | ... | Vai trò giả lập | ... | ... |

Đi từ việc sắp hoàn tất và việc già. Chỉ ghi quan sát có căn cứ; thiếu report không chứng minh không làm việc. Daily log không thay state event nếu muốn tính metric lịch sử.

## D. Review
- Goal muốn kiểm chứng: ...
- Kết quả dùng được và bằng chứng: ...
- Phần chưa Done, lý do và tác động: ...
- Phản hồi người dùng; giả định thay đổi: ...
- Quyết định giữ/đổi/bỏ; người có thẩm quyền: ...
- Backlog thay đổi và câu hỏi còn mở: ...

## E. Retrospective
- Vấn đề quan sát được, không quy kết cá nhân: ...
- Dữ kiện/cửa sổ/nguồn hỗ trợ: ...
- Giả thuyết nguyên nhân; giải thích thay thế: ...
- Một thay đổi nhỏ muốn thử: ...
- Người hỗ trợ; ngày bắt đầu/kết thúc thử: ...
- Chỉ số mong thay đổi và tác động phụ cần theo dõi: ...
- Kết quả đánh giá; giữ/điều chỉnh/dừng: ...

## F. Metric dictionary
| Trường | Ví dụ điền |
| --- | --- |
| Tên và câu hỏi | Aging — item đang mở nào cần xem trước? |
| Grain | Leaf work item, không gồm epic |
| Formula | as_of − started_at |
| Đơn vị, timezone | Ngày lịch, UTC trong bài tập |
| State tính/không tính | Doing/Review/blocked; bỏ Ready/terminal |
| Cửa sổ và cutoff | As-of cụ thể, không dùng built_at |
| Null và lỗi | Thiếu started_at → unknown + cảnh báo |
| Nguồn và field mapping | Event log giả lập, mapping v1 |
| Người hành động và next action | Đội phối hợp, hỏi phụ thuộc/review |
| Ngưỡng và căn cứ | Tạm thử, chưa đủ mẫu để gọi SLA |
| Phiên bản và ngày duyệt | v1, ... |

## G. Dashboard brief
- Người đọc và ba quyết định ưu tiên: ...
- Goal/outcome; điều chưa cần đo: ...
- Hành động dự kiến sau mỗi thẻ: ...
- Grain/ID; quan hệ cha-con; state rules: ...
- Nguồn được phép; cutoff; coverage; owner nguồn: ...
- Metric dictionary và ngưỡng: ...
- View, filter, drill-down, empty/error state: ...
- Quyền đọc/ghi và dữ liệu không được hiển thị: ...
- Kiến trúc import/validate/store/render: ...
- Schema/version; concurrency; duplicate request: ...
- Kiểm thử dữ liệu giả và tiêu chí chấp nhận: ...
- Cách rollback; receipt; cách người không có AI dùng: ...

## H. Decision log và freshness
| Ngày | Quyết định | Căn cứ/cutoff | Trade-off | Người có quyền | Khi xem lại |
| --- | --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... | ... |

| Source key | Observed at | Retrieved at | Coverage | Last good | Error/limitation |
| --- | --- | --- | --- | --- | --- |
| demo-source | ... | ... | ... | ... | ... |

Giữ nhật ký sửa quyết định, không sửa ngược một dòng cũ để trông như kế hoạch luôn đúng.

---

# 07 · Nguồn gốc và bài học thiết kế

Tài liệu này được biên soạn mới từ kinh nghiệm thiết kế tổng quát và các nguồn chính thức ở chương 08. Ví dụ CSV/JSON được tạo giả lập; không chuyển workbook, dữ liệu nguồn, cấu hình bot hoặc lịch sử công việc thật vào repo.

Dashboard trong thư mục dashboard là bản offline đã được tách khỏi gói giao diện bàn giao trước đó: giữ thiết kế và các màn hình, thay toàn bộ dữ liệu bằng 60 job giả lập, bỏ server và kết nối nguồn. Không chứa mã chương trình nghiệp vụ hay bộ chuyển đổi workbook của dự án cũ. Đây không phải một ứng dụng đã triển khai cho team mới.

## Bốn lỗi thành bốn câu hỏi thiết kế
1. Revision check rời rạc: hai writer có thể cùng vượt kiểm tra. Hỏi: storage có bảo đảm atomic conditional commit không? Test phải gửi đồng thời, không chỉ tuần tự.
2. Backend chấp nhận schema frontend từ chối: hỏi field nào renderer bắt buộc, và validator hợp đồng có dùng chung không?
3. Builder mới trên nguồn cũ: hỏi đang so thời gian build hay thời gian dữ kiện? Giữ provenance riêng từng nguồn.
4. Tài liệu output path lệch pipeline: hỏi artifact ở cuối có thực sự được app đọc không? Chạy một ví dụ nhỏ từ hướng dẫn đến readback.

Đây là bài học chuyển ngữ cảnh, không là khẳng định hệ thống cũ đã được sửa hoặc có thể đem vận hành ở nơi khác. Bài kiểm tra tổng quát có tại [kiến trúc](skills/agile-dashboard-design/references/04-data-and-architecture.md).

## Phạm vi tái sử dụng

Giữ cách đặt câu hỏi, quy tắc dữ liệu, giao diện minh họa và kiểm chứng. Không suy dữ liệu giả lập là tiến độ thật hoặc mặc định có quyền truy cập hệ thống khác. Xem phạm vi và nguồn ở [README](README.md).

Không tự gắn giấy phép open-source cho gói. Các nguồn chính thức được diễn giải và dẫn liên kết, không kèm nguyên sách hoặc tài liệu có bản quyền để phát lại.

---

# 08 · Nguồn và cách tra cứu

## Nguồn đã kiểm tra ngày 24/11/2026
Đây là diễn giải và thiết kế thực hành bằng lời riêng, không phải bản dịch nguyên sách hoặc tài liệu chứng nhận. Link là nguồn tham chiếu; mở link cần mạng, nhưng toàn bộ nội dung của bộ này đọc offline được.

| Mã | Nguồn chính thức | Dùng để kiểm chứng |
| --- | --- | --- |
| A1 | [Agile Manifesto](https://agilemanifesto.org/) — 2001 | Bốn lựa chọn giá trị và việc hai phía đều có giá trị |
| A2 | [Twelve Principles](https://agilemanifesto.org/principles.html) — 2001 | Giá trị sớm, phản hồi, cộng tác, nhịp bền vững, kỹ thuật và cải tiến |
| S1 | [Scrum Guide HTML](https://scrumguides.org/scrum-guide.html) — bản November 2020 | Accountability, events, artifacts, commitments và Done |
| S2 | [Scrum.org — Daily Scrum](https://www.scrum.org/resources/what-is-a-daily-scrum) | Mục đích, 15 phút và quyền chọn cấu trúc |
| S3 | [Scrum.org — Sprint Review](https://www.scrum.org/resources/what-is-a-sprint-review) | Phản hồi và điều chỉnh, không chỉ thuyết trình |
| K1 | [The Kanban Guide](https://kanbanguides.org/the-kanban-guide/2025.5/) — May 2025 | Workflow, quản lý flow, cải tiến và bốn flow metric |
| T1 | [RFC 9110 — If-Match](https://www.rfc-editor.org/rfc/rfc9110.html#name-if-match) — June 2022 | Conditional request giúp tránh lost update khi thực thi đúng |

Đã đọc trực tiếp các trang trên, không chỉ snippet tìm kiếm. Phiên bản ghi theo trang tại ngày kiểm tra, không mặc định mọi tài liệu sẽ giữ nguyên sau này. Hai URL K1 dạng current và versioned cùng là một nguồn, không tính như hai chứng cứ độc lập.

## Cách đọc có hiệu quả
- Hỏi “đây là quy tắc framework hay lựa chọn triển khai?” trước khi chép vào working agreement.
- Nếu cần áp dụng Scrum đầy đủ, đọc Guide chính thức; phần tóm tắt trong bộ không thay thế Guide.
- Nếu thay đổi điểm started/finished, sửa metric dictionary và ghi version; đừng so số trước/sau như cùng một phép đo.
- Với chính sách tổ chức, nguồn nội bộ được phép và quyết định có thẩm quyền mới xác nhận cách áp dụng; bộ này không tạo quyền truy cập hay quyền sử dụng dữ liệu.
- Các template, ngưỡng, loại view, CSV và thiết kế kiến trúc là đề xuất thực hành của bộ, không được các nguồn trên “chứng nhận”.

## Thuật ngữ tra nhanh
| Từ | Nghĩa trong bộ |
| --- | --- |
| Grain | Đơn vị của một hàng hoặc phép đếm |
| Goal / outcome | Kết quả muốn tạo ra cho người dùng/bên liên quan |
| Output | Thứ đội làm ra; chưa tự chứng minh outcome |
| WIP | Việc đã bắt đầu nhưng chưa kết thúc |
| Throughput | Số item hoàn tất trong một đơn vị thời gian |
| Cycle time / aging | Thời gian của việc đã xong / tuổi của việc đang mở |
| Cutoff / as_of | Mốc mà dữ liệu mô tả, không phải lúc build |
| Coverage | Phạm vi nguồn/hàng/kỳ đã thực sự đọc được |
| Baseline | Kế hoạch đã chốt ở một phiên bản cụ thể |
| Revision / schema version | Phiên bản nội dung / phiên bản hợp đồng cấu trúc |
| Idempotency | Gửi lặp cùng thao tác không tạo thêm tác dụng ngoài ý muốn |

# Dữ liệu bài tập giả lập

## events.csv

```csv
event_id,item_id,to_state,occurred_at
EV-01-START,DEMO-01,Doing,2026-01-02T00:00:00Z
EV-01-END,DEMO-01,Done,2026-01-04T00:00:00Z
EV-02-START,DEMO-02,Doing,2026-01-03T00:00:00Z
EV-02-END,DEMO-02,Done,2026-01-06T00:00:00Z
EV-03-START,DEMO-03,Doing,2026-01-05T00:00:00Z
EV-03-END,DEMO-03,Done,2026-01-07T00:00:00Z
EV-04-START,DEMO-04,Doing,2026-01-04T00:00:00Z
EV-04-END,DEMO-04,Done,2026-01-08T00:00:00Z
EV-05-START,DEMO-05,Doing,2026-01-06T00:00:00Z
EV-05-REVIEW,DEMO-05,Review,2026-01-09T00:00:00Z
EV-06-START,DEMO-06,Doing,2026-01-08T00:00:00Z
EV-08-START,DEMO-08,Doing,2026-01-03T00:00:00Z
EV-08-END,DEMO-08,Canceled,2026-01-05T00:00:00Z
```

## snapshot.json

```json
{
  "schema_version": "1.0",
  "revision": 1,
  "synthetic": true,
  "as_of": "2026-01-11T00:00:00Z",
  "built_at": "2026-01-12T00:00:00Z",
  "limitations": [
    "Ví dụ tự tạo; không suy ra năng suất hoặc deadline thật."
  ],
  "sources": [
    {
      "source_key": "synthetic-events",
      "observed_at": "2026-01-11T00:00:00Z",
      "retrieved_at": "2026-01-12T00:00:00Z",
      "coverage": "8 invented items; first completion policy",
      "error": null
    }
  ],
  "items": [
    {
      "id": "DEMO-01",
      "parent_id": null,
      "type": "feature",
      "title": "Tra cứu yêu cầu",
      "state": "Done",
      "started_at": "2026-01-02T00:00:00Z",
      "finished_at": "2026-01-04T00:00:00Z",
      "canceled_at": null,
      "blocked_since": null,
      "assignee_role": "demo-team",
      "evidence": "synthetic-check-passed"
    },
    {
      "id": "DEMO-02",
      "parent_id": null,
      "type": "feature",
      "title": "Hiển thị bước chờ",
      "state": "Done",
      "started_at": "2026-01-03T00:00:00Z",
      "finished_at": "2026-01-06T00:00:00Z",
      "canceled_at": null,
      "blocked_since": null,
      "assignee_role": "demo-team",
      "evidence": "synthetic-check-passed"
    },
    {
      "id": "DEMO-03",
      "parent_id": null,
      "type": "feature",
      "title": "Bộ lọc trạng thái",
      "state": "Done",
      "started_at": "2026-01-05T00:00:00Z",
      "finished_at": "2026-01-07T00:00:00Z",
      "canceled_at": null,
      "blocked_since": null,
      "assignee_role": "demo-team",
      "evidence": "synthetic-check-passed"
    },
    {
      "id": "DEMO-04",
      "parent_id": null,
      "type": "feature",
      "title": "Nội dung lỗi dễ hiểu",
      "state": "Done",
      "started_at": "2026-01-04T00:00:00Z",
      "finished_at": "2026-01-08T00:00:00Z",
      "canceled_at": null,
      "blocked_since": null,
      "assignee_role": "demo-team",
      "evidence": "synthetic-check-passed"
    },
    {
      "id": "DEMO-05",
      "parent_id": null,
      "type": "feature",
      "title": "Phân quyền thao tác",
      "state": "Review",
      "started_at": "2026-01-06T00:00:00Z",
      "finished_at": null,
      "canceled_at": null,
      "blocked_since": null,
      "assignee_role": "demo-team",
      "evidence": null
    },
    {
      "id": "DEMO-06",
      "parent_id": null,
      "type": "feature",
      "title": "Hướng dẫn đầu vào",
      "state": "Doing",
      "started_at": "2026-01-08T00:00:00Z",
      "finished_at": null,
      "canceled_at": null,
      "blocked_since": "2026-01-09T00:00:00Z",
      "assignee_role": "demo-team",
      "evidence": null
    },
    {
      "id": "DEMO-07",
      "parent_id": null,
      "type": "feature",
      "title": "Thông báo xác nhận",
      "state": "Ready",
      "started_at": null,
      "finished_at": null,
      "canceled_at": null,
      "blocked_since": null,
      "assignee_role": "demo-team",
      "evidence": null
    },
    {
      "id": "DEMO-08",
      "parent_id": null,
      "type": "experiment",
      "title": "Thử cách trình bày cũ",
      "state": "Canceled",
      "started_at": "2026-01-03T00:00:00Z",
      "finished_at": null,
      "canceled_at": "2026-01-05T00:00:00Z",
      "blocked_since": null,
      "assignee_role": "demo-team",
      "evidence": null
    }
  ],
  "events": [
    {
      "event_id": "EV-01-START",
      "item_id": "DEMO-01",
      "to_state": "Doing",
      "occurred_at": "2026-01-02T00:00:00Z"
    },
    {
      "event_id": "EV-01-END",
      "item_id": "DEMO-01",
      "to_state": "Done",
      "occurred_at": "2026-01-04T00:00:00Z"
    },
    {
      "event_id": "EV-02-START",
      "item_id": "DEMO-02",
      "to_state": "Doing",
      "occurred_at": "2026-01-03T00:00:00Z"
    },
    {
      "event_id": "EV-02-END",
      "item_id": "DEMO-02",
      "to_state": "Done",
      "occurred_at": "2026-01-06T00:00:00Z"
    },
    {
      "event_id": "EV-03-START",
      "item_id": "DEMO-03",
      "to_state": "Doing",
      "occurred_at": "2026-01-05T00:00:00Z"
    },
    {
      "event_id": "EV-03-END",
      "item_id": "DEMO-03",
      "to_state": "Done",
      "occurred_at": "2026-01-07T00:00:00Z"
    },
    {
      "event_id": "EV-04-START",
      "item_id": "DEMO-04",
      "to_state": "Doing",
      "occurred_at": "2026-01-04T00:00:00Z"
    },
    {
      "event_id": "EV-04-END",
      "item_id": "DEMO-04",
      "to_state": "Done",
      "occurred_at": "2026-01-08T00:00:00Z"
    },
    {
      "event_id": "EV-05-START",
      "item_id": "DEMO-05",
      "to_state": "Doing",
      "occurred_at": "2026-01-06T00:00:00Z"
    },
    {
      "event_id": "EV-05-REVIEW",
      "item_id": "DEMO-05",
      "to_state": "Review",
      "occurred_at": "2026-01-09T00:00:00Z"
    },
    {
      "event_id": "EV-06-START",
      "item_id": "DEMO-06",
      "to_state": "Doing",
      "occurred_at": "2026-01-08T00:00:00Z"
    },
    {
      "event_id": "EV-08-START",
      "item_id": "DEMO-08",
      "to_state": "Doing",
      "occurred_at": "2026-01-03T00:00:00Z"
    },
    {
      "event_id": "EV-08-END",
      "item_id": "DEMO-08",
      "to_state": "Canceled",
      "occurred_at": "2026-01-05T00:00:00Z"
    }
  ]
}
```

## snapshot.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Synthetic learning snapshot v1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "revision",
    "synthetic",
    "as_of",
    "built_at",
    "limitations",
    "sources",
    "items",
    "events"
  ],
  "properties": {
    "schema_version": {
      "const": "1.0"
    },
    "revision": {
      "type": "integer",
      "minimum": 1
    },
    "synthetic": {
      "const": true
    },
    "as_of": {
      "type": "string",
      "format": "date-time"
    },
    "built_at": {
      "type": "string",
      "format": "date-time"
    },
    "limitations": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "sources": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": [
          "source_key",
          "observed_at",
          "retrieved_at",
          "coverage",
          "error"
        ],
        "additionalProperties": false,
        "properties": {
          "source_key": {
            "type": "string"
          },
          "observed_at": {
            "type": "string",
            "format": "date-time"
          },
          "retrieved_at": {
            "type": "string",
            "format": "date-time"
          },
          "coverage": {
            "type": "string"
          },
          "error": {
            "type": [
              "string",
              "null"
            ]
          }
        }
      }
    },
    "items": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "id",
          "parent_id",
          "type",
          "title",
          "state",
          "assignee_role",
          "evidence",
          "started_at",
          "finished_at",
          "canceled_at",
          "blocked_since"
        ],
        "additionalProperties": false,
        "properties": {
          "id": {
            "type": "string",
            "pattern": "^DEMO-[0-9]{2}$"
          },
          "parent_id": {
            "type": [
              "string",
              "null"
            ]
          },
          "type": {
            "enum": [
              "feature",
              "experiment"
            ]
          },
          "title": {
            "type": "string",
            "minLength": 1
          },
          "state": {
            "enum": [
              "Backlog",
              "Ready",
              "Doing",
              "Review",
              "Done",
              "Canceled"
            ]
          },
          "assignee_role": {
            "type": "string"
          },
          "evidence": {
            "type": [
              "string",
              "null"
            ]
          },
          "started_at": {
            "type": [
              "string",
              "null"
            ],
            "format": "date-time"
          },
          "finished_at": {
            "type": [
              "string",
              "null"
            ],
            "format": "date-time"
          },
          "canceled_at": {
            "type": [
              "string",
              "null"
            ],
            "format": "date-time"
          },
          "blocked_since": {
            "type": [
              "string",
              "null"
            ],
            "format": "date-time"
          }
        }
      }
    },
    "events": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "event_id",
          "item_id",
          "to_state",
          "occurred_at"
        ],
        "additionalProperties": false,
        "properties": {
          "event_id": {
            "type": "string"
          },
          "item_id": {
            "type": "string"
          },
          "to_state": {
            "enum": [
              "Doing",
              "Review",
              "Done",
              "Canceled"
            ]
          },
          "occurred_at": {
            "type": "string",
            "format": "date-time"
          }
        }
      }
    }
  }
}
```

## work-items.csv

```csv
id,parent_id,type,title,state,started_at,finished_at,canceled_at,blocked_since,assignee_role,evidence
DEMO-01,,feature,Tra cứu yêu cầu,Done,2026-01-02T00:00:00Z,2026-01-04T00:00:00Z,,,demo-team,synthetic-check-passed
DEMO-02,,feature,Hiển thị bước chờ,Done,2026-01-03T00:00:00Z,2026-01-06T00:00:00Z,,,demo-team,synthetic-check-passed
DEMO-03,,feature,Bộ lọc trạng thái,Done,2026-01-05T00:00:00Z,2026-01-07T00:00:00Z,,,demo-team,synthetic-check-passed
DEMO-04,,feature,Nội dung lỗi dễ hiểu,Done,2026-01-04T00:00:00Z,2026-01-08T00:00:00Z,,,demo-team,synthetic-check-passed
DEMO-05,,feature,Phân quyền thao tác,Review,2026-01-06T00:00:00Z,,,,demo-team,
DEMO-06,,feature,Hướng dẫn đầu vào,Doing,2026-01-08T00:00:00Z,,,2026-01-09T00:00:00Z,demo-team,
DEMO-07,,feature,Thông báo xác nhận,Ready,,,,,demo-team,
DEMO-08,,experiment,Thử cách trình bày cũ,Canceled,2026-01-03T00:00:00Z,,2026-01-05T00:00:00Z,,demo-team,
```
