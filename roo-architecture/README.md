# Kiến trúc bản Roo modified đang cài trong VS Code

**Bộ kiến trúc v1.0 — tài liệu và hình độc lập về Roo.**

**Đưa cho Gemini bằng một file:** dùng [ROO-READ-FIRST-GEMINI.txt](ROO-READ-FIRST-GEMINI.txt). File đã gộp toàn bộ nội dung core, hai custom mode và evidence cần đọc; không yêu cầu Gemini mở folder hoặc lần theo link. [Bản PDF có sơ đồ, 11 trang](Roo-Architecture-for-Gemini.pdf) cũng tự chứa để đọc/upload. Chỉ chọn một trong hai file cho Gemini.

**Kiểm tra trực tiếp ngày 09/12/2026, giờ Việt Nam.** Nguồn là extension đã cài, source map, hai mode tùy chỉnh, cấu hình được phép đọc và code cầu nối. Không gửi request model, không giao task mới và không thay cấu hình máy trong lần kiểm tra này.

Bản được kiểm là **Roo Code 3.55.1**, có provider AIShop trong bundle và **5 mode có sẵn + 2 global custom mode đã đọc = 7 định nghĩa mode**. Cấu hình riêng của từng workspace chưa được quét trong lần này. Một mode thay đổi vai trò/chỉ dẫn và nhóm công cụ trong cùng host Roo; chưa phải bảy model hay bảy tiến trình độc lập. Extension Qwen handoff là tích hợp ngoài Roo, được tách vào [phụ lục](handoff-reference.md).

Bộ này mô tả riêng Roo; luồng PM, Gemini và Monitor không phải thành phần core của nó. [Snapshot cấu hình đã lọc và fingerprint](observed-architecture.json) · [Hai mode tham chiếu](custom-modes.example.json).

![Sơ đồ khối nội bộ Roo: UI, mode, task engine, provider/model và công cụ](architecture-overview.svg)

**Xem trực quan:** [Canvas HTML tương tác](architecture-canvas.html). Tải ZIP repo, giải nén rồi mở `roo-architecture/architecture-canvas.html`; bấm vào khối để xem chi tiết. Có bốn góc nhìn: nội bộ Roo, 7 mode, vòng công cụ và task cha/con. GitHub hiển thị source HTML; hình khối phía trên xem được trực tiếp trong tài liệu.

Thư mục `roo-architecture` tự chứa tài liệu, dữ liệu tham chiếu và hình; có thể giữ riêng sau khi giải nén repo. Đọc/mở canvas không cần Python, PowerShell hoặc API key và không khởi chạy Roo. Các hình mô tả code/cấu hình kiểm ngày 09/12, không phải màn hình giám sát realtime.

## 1. Bên trong Roo có những lớp nào?

```mermaid
flowchart TD
    U[Người dùng trong VS Code] --> V[Webview: chat và chọn mode/model]
    V --> E[Extension host Roo]
    C[Mode + instructions + context] --> E
    E --> T[Task engine và conversation]
    T --> P[Provider AIShop / OpenAI-compatible]
    P --> M[Gateway và model]
    M -->|Text, reasoning, tool call, usage| T
    T --> A[Tool router và approval]
    A --> F[File / terminal / webfetch / MCP khi được cấu hình]
    F -->|Tool result| T
    T --> S[Task state, history và kết quả]
    T -->|new_task| CH[Task con trong mode được chọn]
    CH -->|completion summary| T
```

Người dùng chọn mode; Roo xây chỉ dẫn/ngữ cảnh, gọi provider/model, kiểm quyền rồi chạy công cụ và đưa kết quả vào lượt tiếp theo. Khi giao subtask, host quản lý task cha/con; model chỉ đề nghị hành động.

| Lớp | Vai trò | Cần phân biệt |
|---|---|---|
| UI/webview | Chat, chọn mode/provider/model và hiển thị trạng thái | UI không tự thực thi shell hoặc gọi mọi nguồn |
| Mode/prompt/context | Xác định vai trò, quy tắc và tool groups | Mode khác model; không phải container/sandbox riêng |
| Task engine | Quản lý lượt hội thoại, tool loop và task cha/con | Có task không đồng nghĩa đang chạy nền liên tục |
| Provider | Chuyển cấu hình/message/tools sang giao thức API | Provider có thể tùy biến; endpoint phải tương thích thật |
| Gateway/model | Suy luận, text/tool call và usage | Không trực tiếp thao tác file trên máy |
| Tool router/approval | Kiểm mode, quyền và lựa chọn phê duyệt | Có tên tool chưa có quyền thực hiện mọi hành động |
| State/history/workspace | Lưu trạng thái, nội dung task và artifact theo host | Status/output chưa tự là bằng chứng nghiệm thu |

Gemini Skills, PM playbook và Monitor không phải module core của Roo. [Phụ lục handoff](handoff-reference.md) chỉ giải thích một extension ngoài đang tích hợp vào Roo.

## 2. Bản modified được cấu thành và đóng gói ra sao?

Roo được VS Code ghi nhận nguồn cài là **VSIX**:

| Extension | ID | Phiên bản | Entrypoint |
|---|---|---|---|
| Roo Code | `RooVeterinaryInc.roo-cline` | `3.55.1` | `dist/extension.js` |

Manifest Roo vẫn trỏ repo upstream `RooCodeInc/Roo-Code`. Bản cài có bundle, webview và source maps; chưa có full source tree/build commit hoặc diff upstream được xác minh. Vì vậy **không gọi cả năm mode built-in là phần tự viết**, cũng chưa kết luận toàn bộ module AIShop là một patch riêng so với tag upstream. Người dùng xác nhận đây là bản modified; lần rà này mô tả các thành phần thực sự có trong bản đó.

```mermaid
flowchart LR
    S[TypeScript / provider / tool / mode source] --> E[Build bundle extension]
    V[Webview và UI provider] --> F[Build webview]
    E --> K[Đóng gói VSIX]
    F --> K
    K --> I[Cài vào VS Code]
    C[Custom mode config riêng của người dùng] --> I
```

Manifest có script liên quan `esbuild.mjs`, `pnpm bundle --production`, `vsce package --no-dependencies`. Đây là dấu vết quy trình build được khai báo, **chưa phải bộ lệnh rebuild đã kiểm** trong thư mục extension đã cài. Source maps giúp truy module; không thay thế repo gốc, lockfile và toolchain đầy đủ.

Dấu vết module quan trọng:

- Webview source map có `packages/types/src/mode.ts`: năm mode built-in.
- Source map có `shared/tools.ts`: nhóm công cụ và công cụ dùng chung.
- Source map có `packages/types/src/providers/aishop.ts` và UI `Aishop.tsx`.
- Bundle có handler AIShop, router `case "aishop"` và OpenAI-compatible base class.
- Hai mode riêng được cấu hình bằng dữ liệu mode; việc thêm chúng không tự tạo model mới hoặc đòi một extension Roo riêng cho từng vai. Bridge bên ngoài được mô tả ở phụ lục.

## 3. Bảy mode: phần có sẵn và phần đã tùy chỉnh

| Mode / slug | Nguồn | Nhóm công cụ trong định nghĩa | Mục đích |
|---|---|---|---|
| Architect / `architect` | Built-in | `read`, sửa `.md`, `mcp` | Phân tích và thiết kế giải pháp |
| Code / `code` | Built-in | `read`, `edit`, `command`, `mcp` | Triển khai và sửa code |
| Ask / `ask` | Built-in | `read`, `mcp` | Giải thích và trả lời từ ngữ cảnh |
| Debug / `debug` | Built-in | `read`, `edit`, `command`, `mcp` | Đặt giả thuyết, chẩn đoán và kiểm chứng |
| Orchestrator / `orchestrator` | Built-in | `groups: []`; vẫn có công cụ chung | Chia việc và điều phối task con |
| Team Operations / `vu-team-ops` | Custom | `read` | Tổng hợp trạng thái, phụ thuộc và handoff |
| Engineering Reviewer / `vu-reviewer` | Custom | `read` | Review lỗi kỹ thuật có vị trí/bằng chứng |

Hai custom mode nằm trong global settings `custom_modes.yaml` của extension; file hiện chứa đối tượng JSON hợp lệ dù tên có đuôi YAML. Có thêm bản mode trong state VS Code. Nội dung nghiệp vụ chính:

- **Team Operations:** đọc dữ liệu trước khi tổng hợp trạng thái/phụ thuộc/handoff; không bịa owner, tiến độ hoặc deadline; trả nguồn khi nhận subtask.
- **Engineering Reviewer:** báo lỗi có thể hành động, vị trí/tác động; phân biệt quan sát/giả định; chú ý coroutine, lifecycle và test khi liên quan.

[File mode tham chiếu](custom-modes.example.json) giữ slug, nhóm công cụ và chỉ dẫn, chỉ bỏ tên hiển thị cá nhân. Đây là ví dụ để kiểm/nhập theo phiên bản Roo, không tự thay global settings hoặc coi là đã import ở máy công ty.

### Mode được tạo và ưu tiên theo thứ tự nào?

`CustomModesManager` và resolver merge theo `slug`: **project `.roomodes` → global `custom_modes.yaml` → built-in**. Project cùng slug thắng global; custom cùng slug có thể thay built-in. Có file watcher và cache mode 10 giây. Không thấy project config trong phạm vi đã đọc không có nghĩa mọi workspace đều không có override.

Schema mode có `slug`, `name`, `roleDefinition`, `whenToUse`, `description`, `customInstructions`, `groups`, `source`:

- Name/description/whenToUse giúp UI và điều phối chọn mode.
- Role/custom instructions thay chỉ dẫn của mode.
- Groups/fileRegex thay bộ công cụ và giới hạn tương ứng.
- Built-in có thể được thay role/instructions qua `customModePrompts`; custom dùng definition của chính nó.

Thêm một mode tùy chỉnh là tạo cấu hình cho host resolve; không cần tạo mô hình AI mới. Schema mode không trực tiếp chứa model/provider.

### Mode chọn quyền làm việc, không tự chọn model riêng

Cấu hình lưu được quan sát: mode `vu-team-ops`, provider `aishop`, profile `default`, model field `x-ai/grok-4.5`, reasoning `medium`. Metadata profile có model ID ngắn `grok-4.5`; không âm thầm coi mọi lớp metadata là cùng một chuỗi request. Đây là **cấu hình được lưu**, chưa phải capture request đang chạy hôm nay.

Các mode dùng chung **host Roo**. Mode schema không chứa trường model/provider; tuy nhiên code `ClineProvider.handleModeSwitch()` có lớp mapping **mode → API profile** riêng:

- Nếu `lockApiConfigAcrossModes=true`, giữ profile đang dùng.
- Nếu có `getModeConfigId(mode)`, kích hoạt profile đã map.
- Nếu chưa có mapping, có thể gắn profile hiện tại với mode.

Vì vậy đổi mode **không luôn đổi model**, và cũng không thể nói mọi mode luôn chung model. Lần rà này chưa đọc mapping/profile secrets theo từng mode; chỉ xác nhận cơ chế trong code và các trường state công khai nêu trên.

### Nhóm công cụ và công cụ chung

| Nhóm | Công cụ thấy trong source |
|---|---|
| `read` | `read_file`, `regex_search_files`, `list_files`, `codebase_search`, `webfetch` |
| `edit` | `apply_diff`, `write_to_file`, `generate_image` |
| `command` | `execute_command`, `read_command_output` |
| `mcp` | `use_mcp_tool`, `access_mcp_resource` |
| Dùng chung | Hỏi, hoàn tất, `switch_mode`, `new_task`, todo, slash command, `skill` |

Do có `switch_mode`/`new_task`, một mode `read` **không phải sandbox chỉ đọc cho toàn quy trình**. Khi đổi/giao việc, mode và approval của công cụ kế tiếp vẫn áp dụng; không được suy chuyển mode tự bỏ qua mọi quyền ghi. Tool `skill` tuân theo cơ chế/schema của host Roo; không chỉ dựa tên file để kết luận đã nạp được một kỹ năng.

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

Các lớp này **không khớp hoàn toàn**. Chưa chạy request trong lần rà nên chưa kết luận metadata nào được resolve cuối cùng cho một phiên. Adapter tính `totalCost` từ metadata đơn giá qua hàm xử lý usage; đây không phải số tiền invoice đã được gateway xác nhận. Giá `0` không chứng minh dùng miễn phí; context override không chứng minh giới hạn thực của gateway. Quota, giá và invoice phải kiểm bằng dịch vụ/tài khoản đúng môi trường.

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

Có cơ chế parent/subtask trong code, nhưng chưa kiểm một phiên delegation mới hôm nay. Không nhận child tự có toàn bộ chat của parent hoặc các sibling; ngữ cảnh phải được truyền. Roo Orchestrator dùng công cụ tạo task con của host để điều phối từng phần việc.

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

## 7. UI, prompt, task engine và nơi lưu dữ liệu

### Activation và đường UI → host

Manifest có `onLanguage` và `onStartupFinished`, entrypoint `dist/extension.js`, sidebar `roo-cline.SidebarProvider`. `activate()` tạo output channel, lấy `ContextProxy`, tạo `ClineProvider`, đăng ký webview và các command/URI integration.

Frontend React được xác định qua `ChatView.tsx`, `ExtensionStateContext.tsx` và `utils/vscode.ts` trong `webview-ui/src/`; `webviewMessageHandler.ts` là handler phía extension host.

Webview React dùng `acquireVsCodeApi()`/`postMessage`. `ExtensionStateContext.tsx` nhận message state và gửi `webviewDidLaunch`; `ChatView.tsx` gửi các message như `newTask`, `askResponse`, `cancelTask`, `mode`. Host nhận qua `onDidReceiveMessage → webviewMessageHandler`, trả lại bằng `postMessageToWebview`. UI không trực tiếp gọi model hay thực thi shell.

### Prompt và bộ lọc công cụ

`Task.getSystemPrompt()` lấy mode/customModes/customModePrompts, global instructions, language, rule/ignore options, MCP và model info. Builder ghép role, hướng dẫn công cụ, capabilities/rules, system info, modes, objective/engineering sections, Skills và custom instructions.

Mode rules có thư mục `rules-<slug>` và fallback `.roorules-<slug>`/`.clinerules-<slug>` theo logic/options. Đây là cơ chế đọc rule của host; lần rà không quét mọi file rule trong mọi workspace.

Công cụ được kiểm **hai lớp**: trước request, lọc theo mode/common tools/model customization/disabled tools/feature availability; khi thực thi, kiểm lại mode/disabled tool/fileRegex và approval của handler. Prompt không phải lớp quyền duy nhất.

### Vòng đời task trong host

`initiateTaskLoop → recursivelyMakeClineRequests` xử lý mentions/environment, lưu conversation/UI state, rồi `attemptApiRequest()` chuẩn bị system prompt, quản lý context/token và tool schema. Stream text/reasoning/native tool calls đi qua `presentAssistantMessage`; tool result được đưa vào lượt request tiếp. Code có các đường abort/retry/condense/completion, không có nghĩa mọi đường đã được thử hôm nay.

`new_task` tạo task con qua host; `attempt_completion` và `reopenParentFromDelegation` đưa summary về task cha. Parent/subtask của Roo khác lifecycle file status của extension receiver ngoài; [phụ lục](handoff-reference.md) giải thích riêng receiver đó.

### Persistence và checkpoint

| Dữ liệu | Module/cách lưu được xác định | Không đồng nhất với |
|---|---|---|
| Cấu hình/state/secret | `ContextProxy` bọc VS Code global state và secret storage | Model tự học hoặc bộ nhớ chung mọi ứng dụng |
| Conversation cho API | `api_conversation_history.json` theo task | Toàn bộ UI/chat history |
| Message UI | `ui_messages.json` theo task | Invoice hay nghiệm thu |
| Task history | `TaskHistoryStore`: `tasks/<id>/history_item.json`, index `_index.json`, cache/write lock/watcher/reconciliation | File status của bridge ngoài |
| Checkpoint | Git shadow repository theo task qua `RepoPerTaskCheckpointService` | Chat history, commit người dùng hoặc tiêu chí DONE |

Có code lưu checkpoint trước một số thao tác sửa/giao việc; chưa kiểm thành công checkpoint trong phiên mới hôm nay. Lần audit không đọc task history body hoặc secret storage.

## 8. Tái lập Roo tại môi trường khác

1. Xác nhận đúng VS Code/Roo build được phép dùng, version và nguồn package. Full source tree/build commit của bản modified chưa được xác minh nên chưa nhận có thể rebuild nguyên binary từ bộ này.
2. Cấu hình provider/model ID và xác thực trong nơi lưu secret của môi trường đích. Có model trong ứng dụng web chưa tự cấp API/quota cho Roo.
3. Dùng năm mode built-in, rồi kiểm/nhập hai [custom modes tham chiếu](custom-modes.example.json) nếu phù hợp. Xác nhận precedence global/project trước khi đổi.
4. Thử repo giả lập: đọc fixture → tạo một artifact được phép → chạy test/readback → thử subtask và nhận summary về parent. Chưa làm phép thử thì giữ CHƯA XÁC MINH.
5. Kiểm tool groups, approval, shell allowlist, MCP server và metadata model bằng công cụ thật của build. Không chép toàn bộ quyền/profile của máy khác.
6. Muốn nối bên giao việc bên ngoài, xem [phụ lục handoff](handoff-reference.md); đây là bước riêng, không phải điều kiện để dùng Roo trực tiếp trong VS Code.

Bộ này có tài liệu, canvas/sơ đồ, ví dụ mode và evidence đã lọc; không chứa full provider source, VSIX, secret profile hay task thật. Nó mô tả kiến trúc đã kiểm, chưa phải installer tự tái tạo toàn bộ bản modified.

## 9. Nguồn, vị trí mã và cách kiểm lại

Fingerprint chính của Roo bundle: SHA256 `dea080222e73cc34752a7d1a19c68ceee0fc6bb396edfb0e9dbceac957f6df73`. Fingerprint extension ngoài nằm trong phụ lục/evidence. [Evidence đầy đủ đã lọc](observed-architecture.json).

| Khối core | Module gốc trong source map | Symbol / dòng bundle |
|---|---|---|
| VS Code activation | `src/extension.ts` | `iKs` / 5478 |
| ContextProxy | `src/core/config/ContextProxy.ts` | `H2` / 3391 |
| ClineProvider | `src/core/webview/ClineProvider.ts` | `op` / 5402 |
| Host xử lý message webview | `src/core/webview/webviewMessageHandler.ts` | `RNi` / 5402 |
| CustomModesManager / resolver | `src/core/config/CustomModesManager.ts` | `Gje` / 4290 |
| System prompt builder | `src/core/prompts/system.ts` | `RQs / UJe` / [4536, 4559] |
| Task engine | `src/core/task/Task.ts` | `J1e` / 5379 |
| Mode-aware tool filter | `src/core/prompts/tools/filter-tools-for-mode.ts` | `uVt` / 2729 |
| Assistant tool execution | `src/core/assistant-message/presentAssistantMessage.ts` | `Jw` / [5070, 5080] |
| TaskHistoryStore | `src/core/task-persistence/TaskHistoryStore.ts` | `M1e` / 5244 |
| Per-task Git checkpoints | `src/core/checkpoints/RepoPerTaskCheckpointService.ts` | `H1e` / 5308 |
| Provider AIShop | Handler/router/OpenAI-compatible base | dòng 3853/4287; `hV`, `yT` |
| Mode/tool definitions | `packages/types/src/mode.ts`, `shared/tools.ts` | dòng source 168–227 / 307–337 |

Các line/offset trên chỉ áp dụng đúng bundle có SHA đó; không dùng để kết luận bản khác giống hệt. Raw state DB, API key, task prompt/result, đường dẫn máy cá nhân và dữ liệu dự án không được phát hành.

Nguồn upstream đọc ngày 09/12/2026 để đối chiếu khái niệm: [Custom Modes](https://roocodeinc.github.io/Roo-Code/features/custom-modes/), [Boomerang Tasks](https://roocodeinc.github.io/Roo-Code/features/boomerang-tasks/), [OpenAI-compatible provider](https://roocodeinc.github.io/Roo-Code/providers/openai-compatible/). Các nguồn này không thay bằng chứng installed build và chưa chứng minh gateway/tenant công ty hoạt động.
