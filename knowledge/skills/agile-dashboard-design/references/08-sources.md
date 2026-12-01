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
