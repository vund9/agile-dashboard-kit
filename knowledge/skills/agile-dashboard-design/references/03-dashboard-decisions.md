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
Hãy điền mẫu dashboard brief trong [templates](06-templates.md), chọn tối đa ba quyết định quan trọng đầu tiên, phác view trên giấy và thử bằng dữ liệu giả lập. Người dùng phải chỉ ra được hành động sau khi nhìn từng thẻ. Nếu chưa biết sẽ làm gì khác đi, chưa cần thêm chart.
