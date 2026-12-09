# Roo trong VS Code: kiến trúc và đường triển khai

Cập nhật **09/12/2026**. Tài liệu bổ sung kiến trúc còn thiếu trong gói trước. Đây là hướng dẫn thiết kế/cài đặt; **chưa đóng gói extension cầu nối, chưa cài Roo hay kiểm hệ thống tại công ty**.

## Cần hiểu ba phần

| Phần | Làm gì? | Có tự chạy phần còn lại không? |
|---|---|---|
| Gemini Skills | Giúp PM phân tích, chuẩn bị yêu cầu, báo cáo và học tập trong chat | Chưa có kết nối tự gọi Roo trong bộ này |
| Roo Code trong VS Code | Host nhận task, gọi model và thực hiện công cụ được cấp trong workspace | Cần extension, model/provider, quyền và công cụ hoạt động thật |
| Desk/Monitor của repo | Đọc snapshot/biên bản, ghi ledger theo lệnh được quản lý | Chưa tự nhận task/event của Roo hoặc chat Gemini |

**Model là bộ máy suy luận; Roo là host cấp và chạy công cụ.** Có model mạnh trong Gemini web chưa chứng minh có API/quota để Roo gọi model đó. Với tên “Carbon” đang được nhắc, cần xác nhận product, model ID và khả năng thực tế trước khi thiết kế kết nối.

## Kiến trúc tổng thể đề xuất

```mermaid
flowchart TD
    U[Người dùng] --> G[Gemini: chọn Skills theo việc]
    G --> H[Packet: mục tiêu, nguồn, scope, acceptance]
    H -->|Chuyển thủ công trong bản hiện tại| R[Roo trong VS Code]
    R --> P[Provider hoặc gateway được công ty duyệt]
    P --> M[Model và phản hồi/tool call]
    M --> R
    R --> T[File, terminal, browser hoặc MCP được cấp]
    T --> W[Workspace: code, test, log, artifact]
    W --> V[Reviewer kiểm đầu ra và bằng chứng]
    V --> U
    W -. Cập nhật ledger thủ công hoặc adapter cần xây .-> D[Desk và Monitor]
```

Nếu không render Mermaid: **yêu cầu → Skills chuẩn bị packet → chuyển sang Roo → Roo gọi model → Roo chạy công cụ → lưu artifact → review → ghi trạng thái có bằng chứng**. Các mũi tên tới Monitor chưa phải tích hợp đã có.

Model có thể đề nghị một tool call; **Roo thực thi tool**, rồi đưa kết quả vào lượt gọi model tiếp theo. Endpoint/giao thức, tool calling và streaming phải tương thích; chỉ nhận HTTP 200 chưa chứng minh nội dung hoặc vòng công cụ đúng. [Provider tương thích OpenAI của Roo](https://roocodeinc.github.io/Roo-Code/providers/openai-compatible/)

## Kiến trúc đã bàn ở máy nhà

Lịch sử trao đổi ngày **22/11/2026** ghi nhận một đường riêng:

```text
Bionic/Qwen chuẩn bị việc
    → extension cầu nối giao packet
    → Roo Code trong VS Code
    → model qua gateway
    → công cụ/workspace
    → file kết quả và trạng thái
```

Bài thử lịch sử đã nhận được kết quả bàn giao. Một dấu vết trước đó vẫn giữ nhãn `running` sau khi có output, nên chưa được coi là vòng hoàn tất đáng tin cậy. Đây là **bằng chứng lịch sử**, không xác nhận hệ thống đang chạy hôm nay.

Gói public không mang extension cầu nối, endpoint/profile/khóa, benchmark hay trạng thái riêng của máy nhà. Máy công ty cần thiết lập theo môi trường được duyệt; không chép cấu hình cá nhân để thay bước đó. Nguồn lịch sử là trao đổi của người dùng, chưa được tái kiểm bằng runtime trong lần đóng gói này.

## Lần đầu thiết lập Roo ở công ty

1. Mở một **repo giả lập riêng** trong VS Code. Kiểm Roo được công ty cho phép và phiên bản/fork đang dùng; không suy mọi bản tùy biến giống tài liệu upstream.
2. Trong Roo, chọn provider/model được tổ chức duyệt. Với gateway tương thích OpenAI, kiểm Base URL, model ID, xác thực và giới hạn theo tài liệu provider; khóa nằm trong nơi lưu secret được chấp thuận, không đưa vào repo/packet. Không tự thay endpoint của `claude-launcher` để dùng lại cho Roo.
3. Thử một task chỉ đọc file fixture: trả đúng nội dung và đường dẫn. Sau đó cho phép tạo **một** file trong thư mục test, đọc lại và chạy một test nhỏ. Chỉ cấu hình nhóm công cụ cần cho ca thử.
4. Bắt đầu với mode có sẵn: Architect cho kế hoạch, Code/Debug cho triển khai/chẩn đoán, Ask cho giải thích. Khi cần điều phối nhiều phần, thử Orchestrator theo quy trình bên dưới.
5. Nếu thêm vai riêng, dùng **Custom Modes** của Roo. File dự án `.roomodes` và quy tắc `.roo/rules-<slug>/` là cơ chế của Roo; vai có thể định nghĩa chỉ dẫn và nhóm công cụ riêng. `skills/*/SKILL.md` trong đội Gemini chưa phải cấu hình Roo mode được kiểm. [Custom Modes](https://roocodeinc.github.io/Roo-Code/features/custom-modes/)
6. Ghi kết quả vào [CAPABILITIES](../context/CAPABILITIES.md): extension/version, provider/model ID không kèm secret, công cụ đã thử, artifact, kết quả kiểm và phần chưa chạy. Chưa có bằng chứng thì giữ CHƯA XÁC MINH.

Chưa có script một nút cài toàn bộ Roo trong repo. [Hướng dẫn Windows](WINDOWS.txt) và Desk vẫn áp dụng cho các công cụ local riêng; nút launcher hiện tại chỉ gọi `claude-launcher`, không khởi chạy Roo.

## Chạy lần lượt hay chọn vai?

**Việc nhỏ:** chọn đúng mode trong Roo và làm một task. **Việc nhiều bước:** chọn Orchestrator; yêu cầu chia scope rõ, giao subtask cho mode phù hợp, nhận kết quả rồi review. Không cần chạy tất cả mode mỗi lần.

Roo có Boomerang Tasks: parent tạo subtask bằng `new_task`, gửi ngữ cảnh cần thiết; khi subtask hoàn tất thì kết quả trở về parent. Đây là khả năng điều phối của host Roo, khác việc chọn nhiều Gemini Skills trong một chat. Không mặc định các subtask chạy song song hoặc tự thấy toàn bộ lịch sử của nhau. [Boomerang Tasks](https://roocodeinc.github.io/Roo-Code/features/boomerang-tasks/)

Mẫu yêu cầu thử trong Roo:

> Đọc AGENTS.md và context/BRIEF.md. Với dữ liệu giả lập, lập kế hoạch cho một task nhỏ. Nếu công cụ subtask thật khả dụng, giao một subtask tạo artifact trong thư mục test, rồi kiểm lại artifact/test và trả bằng chứng. Chỉ dùng công cụ được cấp. Nếu không có delegation, báo đúng giới hạn và hoàn tất phần có thể làm. Chưa nối mail/lịch hay nguồn ngoài.

Giới hạn nhóm `read` của một mode không tự bảo đảm toàn quy trình chỉ đọc nếu vẫn có thể chuyển mode hoặc giao sang mode có quyền ghi. Kiểm delegation, auto-approval và công cụ trong ca thử; không mặc định bật tự duyệt toàn bộ.

## Để Monitor nhận trạng thái Roo còn thiếu gì?

Hiện tại dùng packet và cập nhật ledger thủ công. Một tích hợp tương lai cần:

- ID task ổn định; parent/subtask, owner, trạng thái và phiên bản.
- Sự kiện bắt đầu/kết thúc/lỗi có timestamp, task ID và nguồn runtime.
- Kết thúc tiến trình tách khỏi **nghiệm thu**: output/test có thể tồn tại nhưng task chưa đạt acceptance.
- Adapter nhận sự kiện, chống ghi trùng, lưu artifact/log và đọc lại trạng thái.
- Phục hồi sau crash: đối chiếu runtime trước khi đổi nhãn `running` bị treo; giữ lịch sử.

Các mục này là yêu cầu thiết kế, **chưa có adapter Roo event/API** trong code hiện tại. Không dùng số task trong Desk để suy Roo đang chạy hay đã hoàn thành.

## Nguồn và mức kiểm chứng

Ba trang Roo upstream ở trên đã đọc và đối chiếu ngày **09/12/2026**. Chúng xác nhận cơ chế custom modes, subtask và provider; không xác nhận phiên bản/fork, model, gateway hoặc quyền của công ty. Luồng máy nhà là mô tả lịch sử ngày 22/11, chưa thử lại trong lần này. Không có cấu hình hay dữ liệu công ty trong ví dụ.
