# Agile Dashboard Kit

Bộ kiến thức tiếng Việt và dashboard demo để học vận hành Agile, hiểu metrics và thiết kế dashboard mới. **Toàn bộ dữ liệu ví dụ là giả lập.**

## Tải và mở — không mật khẩu

1. Trên trang repo GitHub, chọn **Code → Download ZIP**, rồi giải nén toàn bộ.
2. Mở **dashboard/index.html** bằng Chrome để dùng demo, hoặc **knowledge/index.html** để đọc cẩm nang. Không mở file ngay trong cửa sổ preview ZIP.

Phần dashboard và kiến thức HTML chạy sau khi tải, không cần Internet, tài khoản, server, AI hoặc cài thư viện. Công cụ Python/PowerShell bên dưới có điều kiện riêng. Các liên kết nguồn chính thức chỉ truy cập mạng khi bạn chủ động mở.

## Đội trợ lý Gemini — bắt đầu ở đây

Bộ mới dành cho **Gemini Pro trên web**: [Gemini Team — 9 vai trò](company-agent-kit/gemini-team/START-HERE-GEMINI-TEAM.md).

- **Công việc:** Điều phối, PM, BA, Kỹ thuật, Reviewer.
- **Học tập:** mentor Anh, Nhật, PMP và Claude.
- **Luyện cách làm:** instructions riêng, quy tắc chung, mẫu output, bài thử, hồ sơ tiến độ/câu sai và handoff.
- **Lấy một file cho Gemini đọc trước:** [GEMINI-TEAM-READ-FIRST.txt](company-agent-kit/gemini-team/GEMINI-TEAM-READ-FIRST.txt).

Tải toàn repo, giải nén rồi chọn hướng dẫn **Gems** hoặc **Skills** theo menu tài khoản. Có 9 role instructions và 9 SKILL.md tương ứng; không import nguyên ZIP repo thành một Skill. Chưa tạo/cài trên tài khoản công ty và chưa xác minh 9 vai tự gọi nhau. Monitor/PowerShell là công cụ local riêng.

## Company Desk và bộ điều phối v1.4

Bắt đầu tại [Company Agent Kit](company-agent-kit/README.md). Đã gom **dashboard PowerShell, Monitor, Skill điều phối, ba vai trò agent, bối cảnh chung, task mẫu và handoff Gemini**. Tải toàn repo bằng **Code → Download ZIP** để lấy đủ bộ; không cần tải từng file.

Trong PowerShell, chuyển vào thư mục `company-agent-kit` đã giải nén rồi chạy:

```powershell
.\Start-CompanyDesk.ps1 -Demo -Once
.\Start-CompanyDesk.ps1 -Action Doctor
.\Start-CompanyDesk.ps1
```

Cần Python3.9+ được phép sử dụng. Desk có màu/thanh số lượng task và mở launcher sẵn có; không tự gọi mọi model. Backend/Monitor đã kiểm trên macOS; PowerShell/Windows thật còn cần smoke test. Xem [cửa vào offline](company-agent-kit/index.html), [hướng dẫn Desk](company-agent-kit/setup/COMPANY-DESK.txt) và [kết quả kiểm tra](company-agent-kit/VALIDATION.txt).

## Bắt đầu ở đâu?

- **Học với Gemini:** đọc [START-HERE-GEMINI.md](START-HERE-GEMINI.md), rồi đính kèm [Knowledge tổng hợp](knowledge/Agile-Dashboard-Knowledge-for-Gemini.md) và [Skill](knowledge/skills/agile-dashboard-design/SKILL.md). Prompt đầy đủ nằm trong hướng dẫn; Gemini không có lịch sử chat của bạn.
- **Dùng demo:** [dashboard/index.html](dashboard/index.html), [hướng dẫn offline](dashboard/HUONG-DAN.txt). Giữ thiết kế demo Minos đã bàn giao, 60 job giả lập, 5 màn hình, tìm/lọc, chi tiết, CSV, JSON và reset.
- **Đọc và luyện:** [cẩm nang offline](knowledge/index.html), [tám mẫu thực hành](knowledge/skills/agile-dashboard-design/references/06-templates.md), [bài tập có đáp án](knowledge/skills/agile-dashboard-design/references/05-synthetic-example.md).

GitHub hiển thị source của HTML; hãy tải ZIP và mở file local để xem giao diện. Repo không yêu cầu GitHub Pages.

## Tổ chức

- dashboard/: source HTML/CSS/JS, dữ liệu và schema giả lập; không build, không fetch hay backend.
- knowledge/: cẩm nang HTML, bản gộp để AI đọc, Skill, tám chương Markdown và mẫu CSV/JSON.
- START-HERE-GEMINI.md: hướng dẫn bàn giao tự chứa theo cấu trúc này.

Không commit các ZIP gói cũ; Download ZIP của GitHub đã đóng gói toàn repo. Các chương Markdown là nguồn chuẩn; HTML và bản gộp là hai dạng đọc có chủ đích. JSON và demo-data.js cùng biểu diễn dữ liệu demo để mở được bằng file://; xem hướng dẫn khi đổi dữ liệu mặc định.

## Phạm vi và giới hạn

- Không có dữ liệu công ty, workbook thật, bot config, tài khoản, token hoặc nguồn dự án live.
- Chưa áp dụng vào team thật, chưa xác minh môi trường máy công ty. Demo không tính SPI/CPI hoặc mặc định Doing=50%.
- Bộ được biên soạn và đóng gói để học, không phải production dashboard. Nạp JSON chỉ trong tab; reset/tải lại để phục hồi.
- [Nguồn và bài học](knowledge/skills/agile-dashboard-design/references/07-provenance-and-lessons.md), [tài liệu chính thức](knowledge/skills/agile-dashboard-design/references/08-sources.md).
- Chưa chỉ định giấy phép open-source. Việc repo public không phải tuyên bố cấp thêm quyền đối với tài liệu bên thứ ba được dẫn nguồn.

Cập nhật repo: 08/12/2026 — thêm Company Agent Kit1.4; các bộ cũ giữ phạm vi và phiên bản riêng. Nguồn kiến thức giữ ngày xác minh ghi trong từng chương; không tự coi lần đóng gói là xác minh nguồn mới.

## Workday Toolkit v0.2

Bổ sung [Workday Toolkit](workday-toolkit/README.md): mã nguồn Monitor quản lý job, logic bản tin Ngày mới và hướng dẫn Windows. Đọc [START-HERE](workday-toolkit/START-HERE.txt) và [khả năng tương thích Windows](workday-toolkit/WINDOWS-COMPATIBILITY.txt). Monitor cần Python và dòng lệnh; giao diện PowerShell mới nằm tại company-agent-kit; chưa kiểm thử trên Windows thật. Mole không kèm trong gói.

## Danh mục và lựa chọn bản dùng

| Thư mục | Mục đích | Điểm vào |
|---|---|---|
| company-agent-kit/ | Đội Gemini web, điều phối và Company Desk PowerShell | README.md, gemini-team/START-HERE-GEMINI-TEAM.md |
| dashboard/ | Demo dashboard web với dữ liệu giả lập | index.html |
| knowledge/ | Kiến thức Agile và Skill thiết kế dashboard | index.html |
| workday-toolkit/ | Bộ tham chiếu Ngày mới, preflight và Monitor đã bàn giao | START-HERE.txt |

Với công việc mới, dùng Monitor trong **company-agent-kit/tools/monitor/** và DB local của nó. Bản Workday được giữ để hướng dẫn cũ còn dùng được; hai nơi không tự dùng chung DB. Không khởi chạy cả hai rồi coi trạng thái đã đồng bộ. Không copy DB hay cấu hình cá nhân vào repo public.
