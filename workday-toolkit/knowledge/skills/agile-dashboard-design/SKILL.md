---
name: agile-dashboard-design
description: Tư vấn vận hành Agile và thiết kế dashboard quản lý từ câu hỏi quyết định, metric có định nghĩa và dữ liệu giả lập; dùng khi lập working agreement, dashboard brief hoặc rà thiết kế dữ liệu, không để khôi phục tích hợp dự án cũ.
---

# Agile Dashboard Design

Giúp người dùng biến câu hỏi quản lý thành cách vận hành, bằng chứng và quyết định có thể kiểm chứng. Bộ tham chiếu tự đọc được khi không có AI. Mặc định làm thiết kế/tra cứu bằng ví dụ giả lập; chỉ chuyển sang implementation khi người dùng yêu cầu.

## Chọn phần cần đọc
- Chọn Scrum/Kanban, vai trò, planning, daily, review/retro hoặc xử lý khẩn: [operating model](references/01-operating-model.md).
- Định nghĩa WIP/throughput/cycle time/aging, forecast hoặc tránh KPI cá nhân sai: [flow metrics](references/02-flow-metrics.md).
- Thiết kế brief, view, drill-down và hành động: [dashboard decisions](references/03-dashboard-decisions.md).
- Mapping nguồn, schema, freshness, revision, concurrent writes hoặc offline: [data and architecture](references/04-data-and-architecture.md).
- Cần một ví dụ có đáp án: [synthetic example](references/05-synthetic-example.md); mẫu làm việc: [templates](references/06-templates.md).
- Tìm hiểu gốc bàn giao hoặc lỗi thiết kế đã rút kinh nghiệm: [provenance](references/07-provenance-and-lessons.md). Kiểm tra quy tắc framework và phiên bản: [sources](references/08-sources.md).

Chỉ đọc phần liên quan. Các ngưỡng, loại view và template trong bộ là gợi ý, không phải quy tắc Scrum/Kanban bắt buộc.

## Cách làm
1. Xác định người ra quyết định, mục tiêu, loại dòng việc và phạm vi. Dùng thông tin đã có; nếu thiếu yếu tố làm đổi quyết định, hỏi ngắn hoặc ghi giả định rõ để tiếp tục bản nháp.
2. Làm rõ grain, định danh, điểm started/finished, Done, kỳ đo, cutoff, coverage và dữ liệu chưa biết. Không đổi unknown thành zero; không cộng parent summary với leaf task.
3. Đưa lựa chọn có trade-off. Với dashboard, nối câu hỏi → metric → view → người hành động → bước tiếp. Với vận hành, chọn một thử nghiệm có thời điểm đánh giá.
4. Nếu cần số minh họa, dùng examples/snapshot.json và hai CSV trong gốc gói; chúng hoàn toàn giả lập. Không dùng lịch sử dự án thật làm demo và không coi ảnh giao diện là nguồn số liệu.
5. Kết luận bằng đề xuất, giả định/giới hạn, mẫu đã điền và cách kiểm chứng. Không chỉ đưa danh sách công cụ hoặc biểu đồ.

## Các bất biến cần giữ
- Một bước Done, hoàn thành task, nghiệm thu sản phẩm và release có thể khác nhau; phải có mapping và evidence phù hợp.
- Source observed_at khác built_at. Khi nguồn lỗi, giữ last-good và nêu partial/cutoff; không tự tuyên bố realtime.
- Đọc-so-sánh-ghi revision bằng bước rời không chống được concurrent write. Yêu cầu atomic commit/conditional storage hoặc serialization và test đồng thời khi thiết kế có ghi.
- Throughput/velocity/actual không tự đo hiệu suất cá nhân hoặc giá trị sản phẩm. Tách loại việc, grain và quality trước khi so sánh.
- Không coi nhận Skill là quyền bật bot/lịch, gửi tin, upload dữ liệu hay kết nối hệ thống. Không cần tài khoản hoặc network để đọc bộ tài liệu; link ngoài chỉ dùng khi được phép.

## Output tùy nhiệm vụ
Có thể là working agreement, bảng quyết định/metric/view, dashboard brief, data contract hoặc nhận xét thiết kế. Dùng mẫu liên quan, không ép mọi yêu cầu phải sinh đủ toàn bộ tài liệu. Nguồn chính thức ngoài bộ cần kiểm tra lại nếu người dùng hỏi điều kiện/phiên bản hiện hành; nếu offline thì nêu ngày kiểm chứng đã lưu.
