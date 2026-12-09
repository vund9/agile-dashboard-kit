# Kiến trúc bản Roo modified đang cài trong VS Code

**Kiểm tra trực tiếp ngày 09/12/2026, giờ Việt Nam.** Nguồn là extension đã cài, source map, hai mode tùy chỉnh, cấu hình được phép đọc và code cầu nối. Không gửi request model, không giao task mới và không thay cấu hình máy trong lần kiểm tra này.

Bản thực tế gồm **Roo Code 3.55.1 + provider AIShop có trong bundle + 2 custom modes + extension Qwen to Roo Handoff 0.1.2**. Roo có **5 mode có sẵn + 2 mode riêng = 7 mode**; cầu nối chỉ nhận **5 trong số đó**. Đây là một host Roo dùng nhiều chế độ làm việc, chưa phải bảy model hay bảy tiến trình độc lập.

Tài liệu này thay phần mô tả tổng quát trước đây tại cùng URL. [Snapshot cấu hình đã lọc và fingerprint](roo-reference/observed-architecture.json) · [Hai mode tham chiếu](roo-reference/custom-modes.example.json).

## 1. Các lớp tạo nên hệ thống

```mermaid
flowchart TD
    U[Người dùng / bên chuẩn bị việc] --> B[Bionic hoặc Qwen — tùy đường giao việc]
    U --> UI[Chat Roo trong VS Code]
    B -. Sender chưa xác minh trong lần rà .-> Q[File ready trong thư mục handoff]
    Q --> H[Qwen to Roo Handoff 0.1.2]
    H --> A[API extension Roo]
    UI --> R[Roo Task + mode + bối cảnh + approval]
    A --> R
    R --> P[Provider AIShop / OpenAI-compatible adapter]
    P --> G[Gateway và model đã cấu hình]
    G -->|Text / reasoning / tool call / usage| R
    R --> T[File / terminal / webfetch / MCP nếu có]
    T --> W[Workspace + test + artifact]
    W --> R
    R -->|Events và completion result| H
    H --> S[File status và result]
    S -. Phía nhận kết quả cần kiểm riêng .-> B
    S -. Chưa có adapter tự động .-> M[Desk / Monitor của repo]
```

Nếu không render Mermaid: **file ready → bridge → Roo → provider/model → công cụ → artifact → event/result → file status**. Bionic/Qwen là phía giao việc đã bàn trước đây; chưa tìm được sender trong phạm vi source lân cận đã rà, nên nhánh tự ghi/nhận file đó chưa được xác minh hiện tại. Người dùng cũng có thể giao trực tiếp trong chat Roo. Gemini Skills là nhánh phân tích/bàn giao khác, chưa có đường tự gọi Roo trong bộ này.

| Lớp | Trách nhiệm thực tế | Không được suy thêm |
|---|---|---|
| VS Code | Chạy extension host, cung cấp workspace và trạng thái trust | Có VS Code chưa là Roo/bridge đã activate |
| Roo Code | Ghép prompt/mode/context, gọi model, quản lý tool approval và task/subtask | Mode không tự là model hay container riêng |
| Provider AIShop | Nối cấu hình model với API tương thích Chat Completions | Không tự bảo đảm mọi model/giao thức đều tương thích |
| Gateway/model | Trả suy luận, yêu cầu gọi công cụ và usage theo dịch vụ | Không trực tiếp chạy lệnh trên máy chỉ từ một tool call |
| Bridge | Nhận file yêu cầu, kiểm điều kiện, gọi API Roo, ghi trạng thái | Không tự gọi gateway, không phải bộ nhớ hay scheduler bền vững |
| Workspace/artifact | Chứa đầu vào, thay đổi, test và kết quả | Có file đầu ra chưa tự đạt nghiệm thu |
| Desk/Monitor | Công cụ local riêng của repo để theo dõi ledger/snapshot | Chưa subscribe event hay tự đếm chat/task Roo |

## 2. Bản modified được cấu thành và đóng gói ra sao?

Hai extension được VS Code ghi nhận nguồn cài là **VSIX**:

| Extension | ID | Phiên bản | Entrypoint |
|---|---|---|---|
| Roo Code | `RooVeterinaryInc.roo-cline` | `3.55.1` | `dist/extension.js` |
| Qwen to Roo Handoff | `vu-local.qwen-roo-handoff` | `0.1.2` | `extension.js` |

Manifest Roo vẫn trỏ repo upstream `RooCodeInc/Roo-Code`. Bản cài có bundle, webview và source maps; chưa có full source tree/build commit hoặc diff upstream được xác minh. Vì vậy **không gọi cả năm mode built-in là phần tự viết**, cũng chưa kết luận toàn bộ module AIShop là một patch riêng so với tag upstream. Người dùng xác nhận đây là bản modified; lần rà này mô tả các thành phần thực sự có trong bản đó.

```mermaid
flowchart LR
    S[TypeScript / provider / tool / mode source] --> E[Build bundle extension]
    V[Webview và UI provider] --> F[Build webview]
    E --> K[Đóng gói VSIX]
    F --> K
    K --> I[Cài vào VS Code]
    C[Custom mode config riêng của người dùng] --> I
    H[Bridge extension riêng] --> I
```

Manifest có script liên quan `esbuild.mjs`, `pnpm bundle --production`, `vsce package --no-dependencies`. Đây là dấu vết quy trình build được khai báo, **chưa phải bộ lệnh rebuild đã kiểm** trong thư mục extension đã cài. Source maps giúp truy module; không thay thế repo gốc, lockfile và toolchain đầy đủ.

Dấu vết module quan trọng:

- Webview source map có `packages/types/src/mode.ts`: năm mode built-in.
- Source map có `shared/tools.ts`: nhóm công cụ và công cụ dùng chung.
- Source map có `packages/types/src/providers/aishop.ts` và UI `Aishop.tsx`.
- Bundle có handler AIShop, router `case "aishop"` và OpenAI-compatible base class.
- Bridge là extension độc lập, không phải một mode hoặc một model mới trong Roo.

## 3. Bảy mode và vì sao cầu nối chỉ hiện năm lựa chọn

| Mode / slug | Nguồn | Nhóm công cụ trong định nghĩa | Bridge nhận? |
|---|---|---|---|
| Architect / `architect` | Built-in | `read`, sửa file `.md`, `mcp` | Có |
| Code / `code` | Built-in | `read`, `edit`, `command`, `mcp` | Có |
| Ask / `ask` | Built-in | `read`, `mcp` | Không |
| Debug / `debug` | Built-in | `read`, `edit`, `command`, `mcp` | Có |
| Orchestrator / `orchestrator` | Built-in | `groups: []`; vẫn có công cụ chung | Không |
| Team Operations / `vu-team-ops` | Custom | `read` | Có |
| Engineering Reviewer / `vu-reviewer` | Custom | `read` | Có |

Hai custom mode nằm trong global settings `custom_modes.yaml` của extension; file hiện chứa đối tượng JSON hợp lệ dù tên có đuôi YAML. Có thêm bản mode trong state VS Code. Nội dung nghiệp vụ chính:

- **Team Operations:** đọc dữ liệu trước khi tổng hợp trạng thái/phụ thuộc/handoff; không bịa owner, tiến độ hoặc deadline; trả nguồn khi nhận subtask.
- **Engineering Reviewer:** báo lỗi có thể hành động, vị trí/tác động; phân biệt quan sát/giả định; chú ý coroutine, lifecycle và test khi liên quan.

[File mode tham chiếu](roo-reference/custom-modes.example.json) giữ slug, nhóm công cụ và chỉ dẫn, chỉ bỏ tên hiển thị cá nhân. Đây là ví dụ để kiểm/nhập theo phiên bản Roo, không tự thay global settings hoặc coi là đã import ở máy công ty.

### Mode chọn quyền làm việc, không tự chọn model riêng

Cấu hình lưu được quan sát: mode `vu-team-ops`, provider `aishop`, profile `default`, model field `x-ai/grok-4.5`, reasoning `medium`. Metadata profile có model ID ngắn `grok-4.5`; không âm thầm coi mọi lớp metadata là cùng một chuỗi request. Đây là **cấu hình được lưu**, chưa phải capture request đang chạy hôm nay.

Các mode dùng chung host/provider theo cấu hình được chọn; chưa có bằng chứng mỗi mode được gắn một model khác. Muốn routing model riêng phải xác nhận tính năng và mapping thật của bản đang dùng.

### Nhóm công cụ và công cụ chung

| Nhóm | Công cụ thấy trong source |
|---|---|
| `read` | `read_file`, `regex_search_files`, `list_files`, `codebase_search`, `webfetch` |
| `edit` | `apply_diff`, `write_to_file`, `generate_image` |
| `command` | `execute_command`, `read_command_output` |
| `mcp` | `use_mcp_tool`, `access_mcp_resource` |
| Dùng chung | Hỏi, hoàn tất, `switch_mode`, `new_task`, todo, slash command, `skill` |

Do có `switch_mode`/`new_task`, một mode `read` **không phải sandbox chỉ đọc cho toàn quy trình**. Khi đổi/giao việc, mode và approval của công cụ kế tiếp vẫn áp dụng; không được suy chuyển mode tự bỏ qua mọi quyền ghi. Tool `skill` của Roo cũng chưa chứng minh tương thích trực tiếp với file native Skill Gemini.

## 4. Provider AIShop và luồng request/response

Handler AIShop kế thừa base provider tương thích OpenAI. Nó dùng các trường `aishopBaseUrl`, `aishopApiKey`, `apiModelId`; fallback URL trong code là `https://aishop24h.com/v1`. Đây là URL mặc định của mã, không xác nhận secret profile đang override ra sao. Lần rà không đọc API key hay kho SecretStorage.

```text
Provider router: aishop
    → AIShop handler
    → OpenAI-compatible base client
    → model catalog + cấu hình lượt gọi
    → chat.completions.create(...)
```

**Catalog:** gọi `/models` với Bearer authentication, đọc `response.data.data`, map ID/capability. Có memory cache TTL **300 giây** và disk cache. UI provider có chọn model, refresh catalog và reasoning.

**Hội thoại:** adapter xây system instructions của Roo/mode và conversation rồi gọi `client.chat.completions.create`. Streaming là mặc định; có nhánh JSON một lần khi `openAiStreamingEnabled === false`.

Khung JSON minh họa, **không phải request capture** và không liệt kê đầy đủ tool schema:

```json
{
  "model": "<configured-model-id>",
  "messages": [
    {"role": "system", "content": "<Roo + mode + instructions>"},
    {"role": "user", "content": "<task và ngữ cảnh được cấp>"}
  ],
  "stream": true,
  "reasoning_effort": "medium"
}
```

`tools`, `tool_choice`, `parallel_tool_calls`, `reasoning_effort`, `max_tokens` được xây theo cấu hình/capability của lượt gọi; không mặc định mọi model nhận mọi trường. Tool schema do host cung cấp. `parallel_tool_calls` chưa có nghĩa nhiều task/agent Roo chạy song song.

| Phần response | Xử lý trong adapter/host |
|---|---|
| Text delta | Ghép/hiển thị nội dung trả lời |
| Reasoning delta hoặc nội dung reasoning được hỗ trợ | Tách phần suy luận theo adapter |
| Tool call delta | Ghép tên/arguments rồi đưa vào vòng thực thi công cụ |
| Finish reason | Nhận biết trạng thái kết thúc/lượt gọi công cụ theo response |
| Usage | Token/cache lấy từ response khi có; adapter tính cost từ model pricing metadata, chưa phải invoice/quota của gateway |

```mermaid
sequenceDiagram
    participant R as Roo Task
    participant P as Provider / gateway
    participant T as Tool được cấp
    R->>P: System + conversation + tools
    P-->>R: Text hoặc tool call
    R->>R: Kiểm mode và approval
    R->>T: Thực hiện tool nếu được phép
    T-->>R: Tool result / error
    R->>P: Hội thoại kèm tool result
    P-->>R: Kết quả tiếp theo / completion
```

### Ba lớp metadata model đang cần phân biệt

1. Default model trong module AIShop là `anthropic/claude-sonnet-4.5`; không phải bằng chứng đó là model đang chọn.
2. Module có known override cho `x-ai/grok-4.5`, gồm context 500K, output 65.536 và reasoning low/medium/high.
3. Cached custom model info trong state được đọc có context 128.000, `maxTokens: -1`, input/output price `0`.

Các lớp này **không khớp hoàn toàn**. Chưa chạy request trong lần rà nên chưa kết luận metadata nào được resolve cuối cùng cho một phiên. Adapter tính `totalCost` từ metadata đơn giá qua hàm xử lý usage; đây không phải số tiền invoice đã được gateway xác nhận. Giá `0` không chứng minh dùng miễn phí; context override không chứng minh giới hạn thực của gateway. Quota, giá và invoice phải kiểm bằng dịch vụ/tài khoản đúng môi trường. Tên “Carbon” người dùng nhắc ở Gemini chưa có mapping trong cấu hình Roo được kiểm.

## 5. Orchestrator và task cha/con thực sự làm gì?

Trong bundle, `new_task` kiểm mode/message/todo, tìm mode, đi qua approval rồi gọi `delegateParentAndOpenChild`. `switch_mode` kiểm mode/approval rồi gọi `handleModeSwitch`. Hoàn tất child đi qua cơ chế mở lại parent, lưu summary vào tool result/hội thoại và khôi phục task cha.

```mermaid
sequenceDiagram
    participant P as Parent / Orchestrator
    participant H as Roo host
    participant C as Child trong mode được chọn
    P->>H: new_task(mode, message, todo)
    H->>H: Kiểm mode và approval
    H->>C: Mở subtask với ngữ cảnh được truyền
    C-->>H: Completion / summary
    H->>P: Khôi phục parent và trả summary
    P->>P: Kiểm/tổng hợp kết quả
```

Có cơ chế parent/subtask trong code, nhưng chưa kiểm một phiên delegation mới hôm nay. Không nhận child tự có toàn bộ chat của parent hoặc các sibling; ngữ cảnh phải được truyền. **Gemini chọn nhiều Skills** là kết hợp chỉ dẫn trong chat; **Roo Orchestrator** là host có công cụ tạo task con — hai cơ chế khác nhau.

## 6. Approval thực tế được lưu

Các giá trị dưới đây là snapshot kiểm ngày 09/12, **không phải cấu hình đề xuất bật cho mọi máy**:

| Nhóm | Giá trị quan sát | Cách hiểu đúng |
|---|---|---|
| Auto approval / read / read ngoài workspace | `true` | Phải xét nhóm công cụ và đường approval tương ứng |
| Ghi file / ghi ngoài workspace / ghi protected | `false` | Không được nhận đã bật tự duyệt ghi file |
| Execute | `true` | Shell command vẫn kiểm allow/deny list |
| Allow commands | `git log`, `git diff`, `git show` | Prefix/chuỗi lệnh còn qua logic kiểm; lệnh không khớp cần hỏi |
| Deny commands | `[]` | Không có deny riêng chưa làm mọi lệnh được auto-approve |
| Switch mode / subtasks | `true` | Có thể tự duyệt chuyển/giao mode theo nhánh này |
| MCP auto approval | `true` | Tool/server còn cần cấu hình riêng; hiện không có MCP server |
| Giới hạn request/cost local | `null`, `null` | Code dùng Infinity ở hai trường này; không chứng minh quota dịch vụ vô hạn |

Trong nhánh `fetchUrl`, code dùng cờ execute theo đường riêng; không lấy shell allowlist làm bằng chứng đã giới hạn mọi truy cập mạng. `mcpEnabled=true` nhưng `mcp_settings.json` có **0 server**. Bật công tắc MCP chưa là kết nối thật.

State còn bật checkpoints và auto-condense; giá trị condense được lưu là 100%. Đây chỉ là cấu hình, chưa đo hiệu quả nén hay tiết kiệm token. Không tự sửa cờ, chi phí cap hoặc quyền trong lần điều tra này.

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

## 10. Mang kiến trúc sang máy công ty

1. **Skills ở Gemini:** import/lưu vai cần dùng; chọn theo task. Chưa có bridge tự gọi Roo từ chat web.
2. **Roo trong VS Code:** kiểm extension/fork được duyệt, provider/model ID, quyền và giao thức thật. Gói Gemini web không tự cấp API/quota cho Roo.
3. **Modes:** đối chiếu mode có sẵn và tạo custom modes từ mẫu nếu phù hợp. Giữ các slug bridge cần hoặc sửa mapping có kiểm; chưa import ví dụ trong gói là chưa cài.
4. **Bridge:** cần source/version phù hợp API Roo, queue path theo nền tảng, profile/provider mapping, lifecycle bền vững. Bản receiver đang cài không phải launcher Windows đã đóng gói trong repo này.
5. **Bài thử:** đọc fixture → tạo một artifact được phép → test/readback → thử subtask → thử event hoàn tất → thử khởi động lại giữa chừng. Dùng repo giả lập; kiểm token/cost thực nếu gọi dịch vụ.
6. **Monitor:** chỉ ghi VERIFIED sau khi nhận đúng event/result/acceptance và có bằng chứng. Hiện chưa có event adapter, không tự tăng số agent đang chạy.

Bộ public có tài liệu, ví dụ mode và evidence đã lọc. **Không chứa VSIX đã sửa, full provider source, secret profile hay source extension bridge để cài lại nguyên hệ thống.** Tài liệu kiến trúc không thay gói deploy/rebuild; phần nào chưa có được ghi đúng ở trên.

## 11. Nguồn, vị trí mã và cách kiểm lại

Fingerprint chính: Roo bundle SHA256 `dea080222e73cc34752a7d1a19c68ceee0fc6bb396edfb0e9dbceac957f6df73`; bridge source SHA256 `ac84c2b36cc4a8c3726e5acc5cb5a50d7417d465482c7a71c40cf2838568f6a6`. [Evidence đầy đủ đã lọc](roo-reference/observed-architecture.json).

| Mã được đọc | Vị trí/symbol trong đúng bản được fingerprint |
|---|---|
| Mode built-in | Webview source map: `packages/types/src/mode.ts`, dòng 168–227 |
| Tool groups/common tools | Source map: `shared/tools.ts`, dòng 307–337 |
| AIShop handler | `dist/extension.js`, dòng 3853; marker `var hV=class extends yT`; char 13.986.100 |
| Provider router | Bundle dòng 4287; `case"aishop":return new hV(r)`; char 14.965.848 |
| OpenAI-compatible base | Bundle dòng 3853; `var yT=class`; char 13.980.743 |
| New task / switch mode | Bundle dòng 5017 / 5015; `new_task`, `switch_mode` |
| Approval | Bundle dòng 5378; `JEi`, command checker `jEi` |
| Parent restore | Bundle dòng 5459; `reopenParentFromDelegation` |
| Bridge receiver | Extension bridge `extension.js`, dòng 1–88; manifest `package.json` |
| Custom modes / selected state | Roo settings `custom_modes.yaml` và selected non-secret state fields của VS Code |

Các line/offset trên chỉ áp dụng đúng bundle có SHA đó; không dùng để kết luận bản khác giống hệt. Raw state DB, API key, task prompt/result, đường dẫn máy cá nhân và dữ liệu dự án không được phát hành.

Nguồn upstream đọc ngày 09/12/2026 để đối chiếu khái niệm: [Custom Modes](https://roocodeinc.github.io/Roo-Code/features/custom-modes/), [Boomerang Tasks](https://roocodeinc.github.io/Roo-Code/features/boomerang-tasks/), [OpenAI-compatible provider](https://roocodeinc.github.io/Roo-Code/providers/openai-compatible/). Các nguồn này không thay bằng chứng installed build và chưa chứng minh gateway/tenant công ty hoạt động.
