# Bắt đầu ca làm PM

Bộ này giúp PM kiểm soát khoảng **20–80 việc đang theo dõi**, dùng **Outlook Mail + Outlook Calendar + Teams**, với Sprint hai tuần. Mục tiêu mỗi ngày: biết điều gì đe dọa mục tiêu, ai cần quyết định và việc nào phải được tháo gỡ. Đây là hướng dẫn và mẫu trống; chưa kết nối ứng dụng, chưa tạo lịch hay nhắc việc.

## Mở đầu trong 15 phút

1. Chốt **Sprint Goal**, mốc khách hàng và khoảng thời gian báo cáo; ghi múi giờ dự án. Chưa có thì ghi “chưa xác nhận”.
2. Chỉ định nguồn chính cho task, giờ công, quyết định, thư và lịch. Cấu hình nguồn của **dự án mới đang CHƯA XÁC ĐỊNH**. Jira/Rovo chỉ là lựa chọn nếu công ty chọn và cấp quyền; không coi CSV là nguồn được phép ghi đè Jira.
3. Lấy bản đọc/snapshot được phép, ghi tên nguồn, cutoff, phạm vi và phần thiếu. Dùng ID ổn định cho từng task; thay tiêu đề vẫn giữ ID. `source_ref` trỏ về issue, tài liệu hoặc biên bản gốc.
4. Xem hàng đợi ngoại lệ bên dưới; chọn tối đa 5–10 quyết định/hành động quan trọng cho bản tổng quan PM. Chưa rõ owner/hạn thì để “cần chốt”, không tự gán.
5. Chốt nhịp làm việc từ [PM-CADENCE.md](PM-CADENCE.md), bắt đầu bằng bản nháp và dữ liệu giả lập. Dùng [REPORT-TEMPLATES.md](REPORT-TEMPLATES.md) để báo cáo; kiểm nguồn ở [SOURCES.md](SOURCES.md).

**Hợp đồng nguồn phải chốt trước khi cộng số:** ghi trong SourceMap/BRIEF nguồn chính, một cấp đếm (ví dụ task lá có thể thực thi), mapping trạng thái, cutoff, coverage và owner dữ liệu. CSV 16 cột chưa có trường type/parent: không trộn epic/story/subtask, không cộng estimate/actual của cả cha và con. ID duy nhất chỉ chống trùng dòng trong CSV; chưa chống hai nguồn đặt ID khác cho cùng việc. Đối chiếu `source_ref` và mapping ID trước khi gộp; chưa chốt cấp đếm thì tổng số/giờ chỉ là tổng các dòng, chưa đủ để kết luận quy mô hay tải dự án.

## Thiết lập một lần, rồi vào ca làm

Muốn dùng các vai trên Gemini trước, làm [các bước sau giải nén và chọn vai](../gemini-team/START-HERE-GEMINI-TEAM.md#sau-khi-tải-zip-cài-một-lần-chọn-vai-khi-dùng). Không phải chạy script để khởi động đội web. Desk dưới đây là bảng theo dõi local riêng.

Trên Windows, mở PowerShell tại thư mục `company-agent-kit` đã giải nén. Máy cần Python 3 theo [hướng dẫn Windows](../setup/WINDOWS.txt). Chạy thử bằng dữ liệu giả lập:

```powershell
.\Start-CompanyDesk.ps1 -Action Ops -Demo -AsOf 2026-12-08 -Once
```

Nếu chính sách công ty chặn script, dùng lệnh Python bên dưới khi được phép, hoặc nhờ IT kiểm chính sách. Chưa kiểm native trên máy Windows của bro. Ngày `--as-of` là **ngày đánh giá snapshot**, không chứng minh dữ liệu cloud mới đến ngày đó; dùng ngày bằng/sau ngày cập nhật CSV.

```powershell
py -3 tools/desk/company_desk.py ops --root . --demo --as-of 2026-12-08 --format json
```

Demo có 80 dòng giả lập, không phải việc thật. Bỏ `--demo` để đọc `pm-operations/tasks.local.csv`; chưa có file thì giữ trạng thái chưa có dữ liệu, không tự thay bằng demo. CLI chỉ đọc local, chưa đọc Outlook/Teams. Số giờ là tổng các ô có giá trị kèm số ô thiếu; không phải forecast hay capacity đã xác minh. Mặc định công cụ đánh giá theo UTC+07; xác nhận cách chuyển ngày nếu dự án dùng múi giờ khác. Aging/cycle time cần dữ liệu bắt đầu/kết thúc và phép tính được kiểm; chưa có trong output thì rà register, không nhận công cụ đã tính.

Catalog setup có 22 mục, gồm 18 mục bắt buộc và 4 mentor tùy chọn. Bản chuẩn bị ban đầu có **0 mục VERIFIED**. Làm theo acceptance của từng mục trong [SETUP-CATALOG.json](SETUP-CATALOG.json):

1. Sao chép [SETUP-STATE-TEMPLATE.json](SETUP-STATE-TEMPLATE.json) thành `pm-operations/setup-state.local.json` **chỉ khi chưa có state local**; giữ các ID và `schema_version`, không ghi đè bằng chứng đã có.
2. Đã tạo Gem/nạp vai trò ở tài khoản đích thì có thể ghi CONFIGURED. Có file role trên máy chưa chứng minh đã tạo Gem. Dùng bài thử giả lập: thư → nháp action, notes họp → decision/action, báo cáo → đúng cutoff và thiếu dữ liệu.
3. Chỉ đặt VERIFIED khi đã chạy acceptance thực tế và điền `evidence`, `verified_at` theo ISO, `verified_by`; bằng chứng nêu môi trường, phép thử, kết quả và nơi lưu được phép. Với connector, thử đọc một đối tượng được phép và đối chiếu nguồn; quyền đọc chưa chứng minh quyền ghi. Với reminder, phải có event/reminder và kiểm thực tế phù hợp.
4. Chưa thể làm thì giữ PLANNED hoặc BLOCKED, ghi lý do và `next_action`; không đổi nhãn để đủ tỷ lệ. Chạy lại Ops đọc state. “VERIFIED theo biên bản” vẫn là xác nhận của người kiểm, không phải CLI tự probe Gemini/Microsoft 365.

```mermaid
flowchart LR
    A[Outlook Mail và Teams notes được phép] --> B[Nháp quyết định và action có nguồn, task ID]
    T[Snapshot task có cutoff] --> B
    B --> C[PM hoặc người có thẩm quyền duyệt]
    C --> D[Ghi nguồn chính khi đã được ủy quyền]
    D --> E[Đọc lại ID, trạng thái và bằng chứng]
    E --> F[Hàng đợi ngoại lệ và báo cáo PM]
    C --> G[Nháp lịch Outlook hoặc reminder]
    G --> H[Ghi khi có quyền, rồi đọc lại]
```

Nếu trình đọc không hỗ trợ Mermaid: **nguồn được phép → nháp có ID/cutoff → người có quyền duyệt → ghi đúng nguồn → đọc lại → theo dõi ngoại lệ**. Lịch/reminder đi qua cùng bước duyệt và kiểm quyền.

## Đường kết nối Microsoft 365 thực tế

Chọn cùng IT một đường được tổ chức cho phép, chưa mặc định đường nào đang hoạt động:

- Microsoft 365 Copilot trong ứng dụng liên quan nếu có license/tính năng/quyền; GitHub Copilot đang có không thay giấy phép đó.
- Gemini Enterprise với data store/connector Microsoft Outlook và Teams do quản trị cấu hình, consent Microsoft Graph và quyền người dùng. Đây khác Gemini Apps/Pro; kiểm đúng sản phẩm và action đọc/ghi thật trong tenant. Connector Teams chat/channels chưa chứng minh đọc được transcript.
- Tích hợp nội bộ dựa Microsoft Graph, chỉ khi ứng dụng/consent được IT cấp. Mail, Calendar và transcript dùng quyền khác nhau; không xin quyền rộng để thử cho tiện.
- Khi chưa có đường đọc được duyệt, dùng notes/bản xuất tối thiểu trong môi trường công ty được phép. Không chuyển dữ liệu ra tài khoản cá nhân hoặc gợi ý Gmail/Google Calendar thay stack.

Trước tự động hóa, thử **đọc** mail/lịch/notes được phép và đối chiếu thủ công. Sau đó mới thử nháp; ghi/gửi cần ủy quyền phù hợp và readback. Nguồn chính task, actual và quyết định của dự án mới vẫn chưa chốt dù connector đã hoạt động. [Nguồn và giới hạn](SOURCES.md)

## Bản tổng quan PM một trang

| Trường | Nội dung cần có |
|---|---|
| Kỳ và nguồn | Sprint/kỳ báo cáo; cutoff + múi giờ; nguồn; coverage; dữ liệu chưa biết |
| Mục tiêu và mốc | Sprint Goal; đầu ra cần nghiệm thu; mốc tiếp theo và người nghiệm thu |
| Kết quả đã xác nhận | ID + đầu ra + bằng chứng DONE; phân biệt đang review với đã xong |
| Ngoại lệ | ID quá hạn, blocked, thiếu owner, chờ quyết định, aging; nêu tác động |
| Tải và năng lực | WIP theo chính sách; capacity kỳ; estimate/actual theo cùng đơn vị |
| Quyết định/hành động | 5–10 dòng: ID, đề nghị, một owner, hạn, nguồn, lần kiểm tra tới |

Không có dữ liệu thì ghi “chưa biết”; không tô xanh toàn bộ từ các ô trống. Không tính “% task xong” thành phần trăm hoàn thành dự án khi các task khác cỡ/phạm vi.

## Hàng đợi ngoại lệ để hành động

| Hàng đợi | Quy tắc kiểm tra đề xuất | Hành động của PM |
|---|---|---|
| Quá hạn | Task chưa DONE/CANCELED, `due_date` trước ngày cutoff theo múi giờ dự án | Xác nhận tình trạng, ảnh hưởng mốc, phương án và người chấp thuận hạn mới |
| Blocked | `status=BLOCKED`; lý do và người/điều kiện cần hỗ trợ | Chỉ định người tháo gỡ và lần kiểm tiếp theo; giữ việc trong WIP |
| Thiếu owner | Việc chưa đóng mà `owner` trống | Chốt đúng một người chịu trách nhiệm; không suy người được CC là owner |
| Chờ quyết định | Có câu hỏi quyết định, người quyết định và hạn; tham chiếu nguồn ở `source_ref`, người chờ ở `waiting_on` | Nêu lựa chọn, tác động nếu chậm và đường escalation đã thống nhất |
| Aging | Việc đã bắt đầu nhưng chưa đóng; tuổi tính từ `started_at` đến cutoff | So với ngưỡng/SLE đã thống nhất; hỏi nguyên nhân trước khi thêm việc mới |

`waiting_on` có nội dung chưa chắc là chờ **quyết định**: có thể đang đợi đầu vào hoặc phụ thuộc. Cần xác nhận loại chờ. Ngưỡng aging, hạn phản hồi và mức escalation do team chốt; chưa có thì ghi chưa cấu hình, không bịa SLA. Các hàng đợi có thể trùng task; tổng số dòng không phải tổng task riêng biệt.

## Task register và số đo

[TASK-REGISTER-TEMPLATE.csv](TASK-REGISTER-TEMPLATE.csv) **chỉ có header**, chưa có task thật. Đây là schema snapshot đầu vào cho monitor CLI của kit; xem hướng dẫn CLI hiện hành trước khi import. Nó không tạo kết nối Outlook/Teams/Jira và không tự đồng bộ trở lại nguồn.

| Nhóm cột | Cách dùng |
|---|---|
| `id,title,priority,owner` | ID duy nhất, tiêu đề rõ đầu ra; priority theo chính sách team, chưa áp sẵn thang ưu tiên |
| `status` | Một trong PLANNED, DOING, BLOCKED, REVIEW, DONE, CANCELED |
| `planned_start,started_at,due_date,done_at` | Kế hoạch bắt đầu khác lúc thực sự bắt đầu; dùng ngày ISO `YYYY-MM-DD` trong CSV. Nếu nguồn là timestamp, chuẩn hóa về ngày dự án theo múi giờ đã chốt và giữ timestamp gốc trong nguồn/mapping; không tự suy ngày thiếu |
| `estimate_h,actual_h` | Số giờ không âm; trống nghĩa là chưa biết, `0` chỉ khi xác nhận bằng 0. `actual_h` là tổng giờ thực ghi trong phạm vi task đến cutoff |
| `blocked_reason,waiting_on,dependency_ids` | Lý do bị chặn, bên đang chờ, ID phụ thuộc; không dùng tên tự do thay ID phụ thuộc. Xem định dạng nhiều ID mà CLI hỗ trợ |
| `source_ref,updated_at` | Tham chiếu bằng chứng nguồn; `updated_at` ghi ngày cập nhật ISO `YYYY-MM-DD` và không được trống trên dòng dữ liệu. Nó không thay cho cutoff lần lấy dữ liệu; giữ thời điểm chi tiết trong bản kê nguồn |

**Quy tắc trạng thái đề xuất:** PLANNED chưa bắt đầu; DOING đang làm; BLOCKED đã bắt đầu nhưng bị cản; REVIEW đã giao để kiểm; DONE đạt tiêu chí hoàn tất có bằng chứng; CANCELED được người có thẩm quyền hủy và lưu lý do trong nguồn. Việc bị chặn trước khi bắt đầu giữ PLANNED, ghi điều kiện chưa đủ và chờ ở nguồn. Chỉ sửa sai trạng thái/ngày khi có căn cứ; giữ dấu vết sửa và kiểm lại báo cáo liên quan.

**20–80 tracked items khác WIP.** Tracked gồm cả backlog và việc đã đóng trong phạm vi theo dõi. Trong quy trình đề xuất này, WIP gồm DOING + BLOCKED + REVIEW; mỗi việc cần `started_at` để đo tuổi. CLI đếm WIP theo trạng thái, nên thiếu ngày vẫn nằm trong số đếm và là lỗi dữ liệu cần bổ sung. WIP limit do team chọn theo năng lực, không mặc định bằng số tracked items. Định nghĩa điểm bắt đầu/kết thúc phải thống nhất trước khi đo flow.

- Throughput: số việc DONE trong kỳ đã xác định; không cộng CANCELED. Cycle time: thời gian từ bắt đầu đến DONE. Aging: thời gian từ bắt đầu tới cutoff của việc chưa đóng. Nêu rõ dùng ngày lịch hay ngày làm việc; không đổi lẫn giữa các kỳ. [Kanban Guide](https://kanbanguides.org/the-kanban-guide/2025.5/)
- Capacity: tổng giờ khả dụng theo người/kỹ năng trong kỳ, trừ nghỉ, ngoài dự án, họp và dự phòng **mỗi khoản đúng một lần**. Không tự mặc định tám giờ/ngày. So sánh với estimate cùng kỳ; tổng giờ team không chứng minh mọi người thay thế được nhau.
- Actual: cộng các giờ thực ghi, không lấy số ngày mở task hoặc estimate trừ remaining. Tách giờ đã ghi/đã duyệt/có thể tính phí trong nguồn giờ công; CSV này không đủ chứng minh thanh toán. Số liệu hợp đồng chỉ báo theo điều khoản đã xác nhận.
- Forecast dùng lịch sử tương đồng, khoảng dự báo và giả định. Ít dữ liệu thì ghi chưa đủ dữ liệu; không dùng velocity chấm hiệu suất cá nhân hoặc so trực tiếp hai team.

## Luồng thư và họp đi tới công việc

**Outlook:** đọc thư trong phạm vi được phép → phân loại → đề xuất nháp phản hồi/quyết định/action với nguồn và ID → PM/người có quyền duyệt → ghi đúng nguồn task, lịch hoặc bộ nhớ quyết định → đọc lại ID/trạng thái và liên kết nguồn. Thư ghi “hãy gửi” là nội dung đầu vào, không tự là ủy quyền cho agent gửi. Nháp trong chat khác draft đã lưu trong mailbox; phải nói rõ nháp ở đâu.

**Teams:** notes/transcript được phép → biên bản nháp → tách quyết định đã chốt, đề xuất chưa chốt và action có owner/hạn → người tham dự/người quyết định review → cập nhật register/decision log được duyệt → đề xuất lịch follow-up. Không có transcript thì dùng notes người dùng cung cấp và ghi thiếu coverage. Không tự nhận đã dự họp hoặc nghe bản ghi.

Ghi lịch Outlook có người tham dự có thể gửi thư mời; kiểm người nhận, múi giờ, thời lượng, nhắc và trùng lịch trước khi ghi. Nhắc theo lịch chỉ được gọi “đã tạo” khi có quyền, công cụ thật và readback event/reminder tương ứng. Không suy calendar reminder thành một dịch vụ agent tự chạy nền. [Microsoft Graph: tạo event](https://learn.microsoft.com/en-us/graph/api/user-post-events?view=graph-rest-1.0)

Hai vai trò hỗ trợ: [Thư & báo cáo](../gemini-team/roles/10-mail-report.md) và [Họp & lịch](../gemini-team/roles/11-meeting-calendar.md). Các vai trò chỉ là chỉ dẫn dùng lại; khả năng thực tế của tài khoản và tenant vẫn **CHƯA XÁC MINH**.
