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
