# Phụ lục: extension giao việc vào Roo

Đây là tích hợp bên ngoài Roo, được giữ để tra cứu. [Kiến trúc Roo chính](README.md).

## 7. Cầu nối Bionic/Qwen → Roo

Bridge không chứa API gateway client hay khóa; nó gọi API của extension Roo trong VS Code. Nó activate ở `onStartupFinished`, chưa đăng ký command/menu/settings riêng. Thư mục handoff dùng `os.homedir()` cộng `Library/Application Support/Bionic-Roo`: **đường hiện tại thiên về macOS, chưa phải cấu hình portable Windows**.

Bridge scan mỗi **5.000 ms**, một lượt xử lý tối đa một request. Nó yêu cầu workspace trusted, đúng một workspace `file`, realpath workspace khớp yêu cầu; mode nằm trong whitelist. Profile phải tên `default` và provider phải `aishop`.

Claim dùng hardlink độc quyền từ `.ready.json` sang `.claimed.json` rồi xóa ready; có file tạm và rename khi ghi status. Thư mục mới dùng mode 0700, file tạm 0600. Các quyền này của code trên nền tảng hỗ trợ, chưa được kiểm tương đương trên Windows.

### Hợp đồng file yêu cầu

Ví dụ mô tả protocol, không phải dữ liệu/task thật:

```json
{
  "workspace": "<canonical-workspace-realpath>",
  "mode": "vu-team-ops",
  "prompt": "<yêu cầu có scope và acceptance>"
}
```

Tên file được chấp nhận theo regex `^[a-f0-9-]{36}\.ready\.json$`: 36 ký tự hex thường/dấu gạch, **chưa kiểm UUID đúng cấu trúc**. ID trong nội dung JSON không được đọc/đối chiếu với filename. `workspace` cần bằng realpath; `mode` thuộc whitelist; `prompt` là string không rỗng sau trim. Extra fields bị bỏ qua. Chưa có giới hạn kích thước file/prompt hoặc guard JSON object khác null.

Thứ tự đáng chú ý: kiểm trust/workspace và đọc/khớp workspace trước claim; sau claim, lỗi mode/profile/task đang mở có thể chuyển thành `needs_attention`. Một request khác workspace không được coi là task đã dispatch.

### API mà bridge gọi

- Tìm extension `RooVeterinaryInc.roo-cline`, gọi `activate()`.
- Đăng ký/gỡ listener bằng `on` / `removeListener`.
- Đọc `getActiveProfile()`, `getProfileEntry(profile)?.apiProvider`.
- Kiểm `getCurrentTaskStack()`; chỉ nhận trường hợp rỗng hoặc trạng thái own-completed phù hợp trong map RAM.
- Gọi `startNewTask({text: prompt, configuration: {mode}, newTab: false})`.
- Không gọi clear/resume/cancel API; không có command riêng cho người dùng để điều khiển lifecycle.

### State machine của receiver

```mermaid
stateDiagram-v2
    [*] --> ready
    ready --> claimed: Hardlink claim thành công
    ready --> ready: Lỗi trước claim chưa được quarantine
    claimed --> needs_attention: Sai mode/profile hoặc task đang mở
    claimed --> dispatching: Qua điều kiện
    dispatching --> running: startNewTask trả task ID
    dispatching --> needs_attention: Dispatch phát sinh lỗi
    running --> running: completion_result chỉ thêm result
    running --> completed: taskCompleted
    running --> aborted: taskAborted
```

Status schema thay đổi theo nhánh, không phải mọi file đều đủ cùng cột:

| Nhánh | Trường được ghi |
|---|---|
| `dispatching` | `status`, `workspace` |
| `running` | `taskId`, `status`, `mode`, `workspace`, `updated` ISO |
| `completion_result` | Thêm `result`, cập nhật `updated`, giữ status |
| `completed` / `aborted` | Đổi status/cập nhật thời điểm, giữ trường đang có |
| `needs_attention` | `status`, `detail` |

`updated` chỉ được ghi khi có thao tác/event, **không phải heartbeat**. `jobs` lưu trong RAM, không phải job store bền vững.

### Provenance receiver và phần sender còn thiếu

Đã tìm được VSIX receiver 0.1.2 cũ: **2.822 byte**, SHA256 `bfccb55cdbf32f3c21152891d73e90a068f874f5e732f7715e1dddd3ad0c6ad7`. `extension.js` trong VSIX, source cạnh archive và bản đang cài **giống nguyên byte**. `package.json` bản cài chỉ thêm `__metadata`; manifest VSIX cũng khai báo 0.1.2.

Điều này tái hiện đúng **receiver** đang cài; không chứng minh đã có đầy đủ sender Bionic/Qwen. Tìm có phạm vi trong output gốc và script work lân cận chưa thấy writer tạo `.ready.json`; không kết luận sender không tồn tại ở nơi khác. Lần rà không khởi chạy Bionic, không tạo queue request và không đọc prompt/result riêng.

## 8. Trạng thái, artifact và Monitor

Roo có API/event lifecycle riêng; bridge nghe message, taskCompleted và taskAborted. Message `completion_result` ghi phần result nhưng **không tự đặt completed**; completed phụ thuộc event riêng. Có output nhưng nhãn running chưa đủ kết luận lỗi model.

Trong thư mục handoff được kiểm, có 0 ready, 1 claimed và 1 status; status lưu `running`, có result, cập nhật cuối **12/11/2026 16:30 giờ Việt Nam**. Không đọc nội dung prompt/result hay đưa ID/workspace thật vào repo. Đây là file lịch sử, không xác nhận task đang chạy hôm nay.

Bridge hiện không có adapter Roo → Monitor. Cách dùng tạm là ghi task/acceptance/artifact vào ledger theo quy trình được giao. Một tích hợp sau này cần task ID, parent/child, event timestamp, lưu bền vững, chống trùng và đối soát sau crash; chưa triển khai trong bộ này.

## 9. Giới hạn đã xác định từ code

| Phát hiện | Bằng chứng/mức chắc chắn | Tác động |
|---|---|---|
| Mapping job nằm trong RAM | Quan sát code `jobs` | Restart mất mapping; claimed không được scan lại để phục hồi |
| Không có heartbeat/timeout/reconciliation | Quan sát receiver | Nhãn running cũ không được tự đối soát |
| Roo đang bận → needs_attention, không tự retry | Quan sát nhánh task stack | Đây chưa phải hàng đợi chờ được phục hồi tự động |
| JSON hợp lệ `null` gây truy cập `req.workspace` trước claim/inner catch | Lỗi static thấy trong code, chưa tái hiện runtime | File ready có thể lặp lỗi và chặn các request đứng sau; chưa có quarantine |
| Event có thể đến trước lúc đăng ký job sau dispatch | Rủi ro từ thứ tự `await startNewTask` rồi `jobs.set` | Có khả năng bỏ sót event sớm; chưa tái hiện runtime |
| Mode read vẫn có switch/subtask | Quan sát tool chung + approval | Cần xét toàn workflow và công cụ của mode kế tiếp |
| Metadata model khác nhau giữa các lớp | Quan sát bundle và state | Không dùng cached context/price làm cam kết thật |
| Queue path/provider/profile cố định | Quan sát receiver | Chưa copy sang công ty/Windows là chạy được |
| Bộ cài/source maps chưa có full source tree/tag diff | Giới hạn điều tra | Chưa thể tuyên bố rebuild được nguyên binary từ repo bàn giao |

Phần này ghi nhận hiện trạng; chưa sửa bridge hay đổi quyền/model. Không coi rủi ro static đã được chứng minh xảy ra trong mọi phiên.

