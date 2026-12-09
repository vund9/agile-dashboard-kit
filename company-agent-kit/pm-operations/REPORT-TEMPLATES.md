# Mẫu PM dùng ngay

Các khối dưới đây là **bản nháp**, chưa gửi/chưa ghi nguồn. Điền `chưa biết` thay vì tự suy dữ liệu thiếu. Dùng ID task từ nguồn đã chốt; ID action/quyết định mới chỉ là đề xuất cho đến khi lưu và đọc lại. Đưa kết luận ngắn trước; chi tiết đủ để người nhận quyết định.

## Đầu báo cáo — áp dụng mọi kỳ

```text
Dự án / Sprint / kỳ: [chưa xác nhận]
Trạng thái: NHÁP — người duyệt: [người có thẩm quyền]
Cutoff dữ liệu + múi giờ: [...] — tạo báo cáo lúc: [...]
Nguồn đã đọc + phiên bản/snapshot: [...]
Coverage: [phạm vi dự kiến] / [phạm vi thực đọc]; loại trừ: [...]
Nguồn chính theo nội dung: task [...]; actual [...]; quyết định [...]
Cấp đếm + mapping trạng thái/ID: [một cấp; không cộng cha và con; trùng chéo nguồn đã xử lý/chưa biết]
Chưa biết / dữ liệu cũ / chênh nguồn: [...]
Người nhận + kênh + hạn gửi đã được duyệt: [...]
```

Không tự viết tỷ lệ coverage nếu chưa biết mẫu số. Cutoff của từng nguồn khác nhau phải ghi riêng; không ghi chung “realtime”.

## Brief/ngày — một trang

```text
Kết luận (3 dòng): [tiến triển hướng tới Goal] / [nguy cơ lớn nhất] / [cần ai làm gì]
Mục tiêu và mốc kế tiếp: [...]
Đã DONE: [ID — đầu ra — bằng chứng nghiệm thu]
Đang REVIEW: [ID — reviewer — hạn phản hồi]
Ngoại lệ: [ID — quá hạn/blocked/thiếu owner/chờ quyết định/aging — tác động]
Hôm nay/tiếp theo: [ID — hành động — owner — hạn]
WIP / limit đã thống nhất: [...] / [...]; chưa cấu hình thì ghi rõ
Capacity/estimate/actual: [kỳ + đơn vị + nguồn]; không đủ dữ liệu: [...]
```

Chọn tối đa 5–10 dòng quan trọng trong bảng hành động; việc còn lại giữ ở register:

| ID task/quyết định | Vấn đề hoặc lựa chọn cần chốt | Đề nghị hành động | Một owner | Hạn + múi giờ | Nguồn/bằng chứng | Lần kiểm tới |
|---|---|---|---|---|---|---|
| [ID] | [...] | [...] | [cần chốt] | [cần chốt] | [...] | [...] |

## Báo cáo tuần/khách hàng

```text
Tiêu đề nháp: [Dự án] Báo cáo tuần [từ–đến] — cutoff [...]
1. Kết luận: [mục tiêu/mốc nào có nguy cơ; cần quyết định gì trước khi nào]
2. Kết quả tuần: [ID — đầu ra — bằng chứng]; thay đổi so kế hoạch và nguyên nhân
3. Tuần tới: [đầu ra/ID — owner — mốc — phụ thuộc]
4. Rủi ro/vướng mắc: [sự kiện/tác động — ứng phó — owner — trigger]
5. Khách hàng cần chốt: [câu hỏi — lựa chọn — tác động nếu chậm — người/hạn]
6. Flow: [WIP, throughput trong kỳ, cycle time/aging nếu đủ dữ liệu]
7. Effort: [capacity/estimate/actual theo kỳ, đơn vị và nguồn]; chưa đối soát [...]
8. Thay đổi phạm vi/hạn: [đã duyệt hay đang đề xuất — nguồn quyết định]
```

Metric cần nêu loại việc/cấp đếm/phạm vi và cách tính. Không cộng effort cha và con hoặc gộp hai nguồn chỉ vì ID khác nhau. Không cộng dồn báo cáo ngày thành báo cáo tuần vì dễ đếm DONE trùng. Không kết luận “đúng hạn” chỉ vì không có due date. Báo cáo tuần 2 có thể dùng chung báo cáo Sprint sau Review nếu người nhận/phạm vi phù hợp.

## Báo cáo tháng/quản lý

```text
Kết luận và 1–3 quyết định cần duyệt: [...]
Đầu ra/mốc đã đạt: [ID/nguồn nghiệm thu]; mốc bị ảnh hưởng: [...]
Capacity kỳ và tháng tới: [giờ/người/kỹ năng; nghỉ, họp, hỗ trợ, dự phòng]
Effort: [estimate / actual ghi / actual duyệt — nguồn và cutoff từng loại]
Ngân sách/hợp đồng: [baseline, đã duyệt, dự báo — đơn vị tiền/nguồn]; thiếu [...]
Flow/chất lượng: [xu hướng + định nghĩa + coverage; mẫu ít ghi rõ]
Rủi ro/phụ thuộc/phạm vi: [thay đổi, tác động, owner, phương án]
Roadmap/forecast: [khoảng, giả định, dữ liệu sử dụng, lần cập nhật tới]
Cải tiến tháng tới: [hành động — owner — hạn — phép kiểm]
```

Không suy giờ tính phí từ actual chưa duyệt; không suy số tiền khi chưa có rate/cap/quy tắc hợp đồng.

## Agenda và biên bản Teams

```text
Agenda NHÁP: [mục tiêu/cuộc họp] — [ngày, giờ, múi giờ, thời lượng]
Người quyết định / người cần tham dự / người ghi: [...]
Nguồn cần đọc trước + cutoff: [...]
Câu hỏi cần chốt (theo thứ tự): [...]
Đầu ra mong muốn: [quyết định/action]; phần nào xử lý bất đồng bộ: [...]

Biên bản NHÁP: [cuộc họp + nguồn notes/transcript + phạm vi đã đọc]
Thời gian/múi giờ; người tham dự đã xác nhận: [...]
Kết luận đã được người có quyền chốt: [nội dung — người — nguồn/mốc transcript]
Đề xuất chưa chốt / ý kiến khác: [...]
Action: [ID đề xuất/task ID — đầu ra — một owner — hạn — acceptance — nguồn]
Câu hỏi còn mở: [người quyết định — hạn — tác động nếu chậm]
Reviewer/ngày duyệt: [...]; phần transcript thiếu/không rõ: [...]
```

Quyết định và action là hai loại khác nhau: “chọn phương án” không tự chứng minh công việc triển khai đã xong. Notes không có bằng chứng đồng thuận thì giữ nhãn “đề xuất/cần xác nhận”.

## Phiếu chuyển thư/họp thành action và lịch

| Nguồn | ID hiện có/mới đề xuất | Thay đổi nháp | Người duyệt/phạm vi ủy quyền | Nơi ghi đích | Bằng chứng đọc lại |
|---|---|---|---|---|---|
| [message/meeting ref] | [ID] | [task/decision/event; trước → sau] | [chưa có nếu chưa được phép] | [nguồn chính đã chốt] | [chưa ghi / ID+trạng thái sau ghi] |

Trước tạo event Outlook: kiểm tiêu đề, mục đích, ngày/giờ/múi giờ, thời lượng, attendees, chuỗi lặp/ngày kết thúc, trùng lịch, reminder, link/task ID. Có attendees thì việc tạo event qua Graph gửi lời mời; cần ủy quyền gồm việc mời người nhận. Khi retry, tra event/action đã tồn tại theo ID nguồn để tránh tạo trùng. Nếu chỉ có file/chat, trả nháp để người có quyền đưa vào ứng dụng; không báo đã lưu hay đã gửi.
