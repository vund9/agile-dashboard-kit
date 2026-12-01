# 05 · Bài thực hành giả lập có đáp án

## Bối cảnh tự tạo
Đội giả lập đang làm cổng yêu cầu hỗ trợ nội bộ. Goal: người trực tự xem được yêu cầu đang chờ bước nào. Không sử dụng mã công việc, tên thành viên, ngày mốc hoặc dữ liệu nguồn của dự án cũ.

Dữ liệu ở [work-items.csv](../../../examples/work-items.csv), [events.csv](../../../examples/events.csv), [snapshot.json](../../../examples/snapshot.json). Tất cả là synthetic. as_of = 2026-01-11T00:00:00Z. Đơn vị: ngày lịch; đây chỉ là ngày mô phỏng.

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
