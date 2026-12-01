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

Bài tập có đáp án ở [ví dụ giả lập](05-synthetic-example.md); mẫu từ điển ở [templates](06-templates.md).
