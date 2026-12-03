# Agile Dashboard Kit

Bộ kiến thức tiếng Việt và dashboard demo để học vận hành Agile, hiểu metrics và thiết kế dashboard mới. **Toàn bộ dữ liệu ví dụ là giả lập.**

## Tải và mở — không mật khẩu

1. Trên trang repo GitHub, chọn **Code → Download ZIP**, rồi giải nén toàn bộ.
2. Mở **dashboard/index.html** bằng Chrome để dùng demo, hoặc **knowledge/index.html** để đọc cẩm nang. Không mở file ngay trong cửa sổ preview ZIP.

Sau khi tải, không cần Internet, tài khoản, server, AI hoặc cài thư viện. Các liên kết nguồn chính thức chỉ truy cập mạng khi bạn chủ động mở.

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

Cập nhật đóng gói: 01/12/2026. Nguồn kiến thức giữ ngày xác minh ghi trong từng chương; không tự coi lần đóng gói là xác minh nguồn mới.

## Workday Toolkit v0.2

Bổ sung [Workday Toolkit](workday-toolkit/README.md): mã nguồn Monitor quản lý job, logic bản tin Ngày mới và hướng dẫn Windows. Đọc [START-HERE](workday-toolkit/START-HERE.txt) và [khả năng tương thích Windows](workday-toolkit/WINDOWS-COMPATIBILITY.txt). Monitor cần Python và dòng lệnh; chưa có app/web thay terminal, chưa kiểm thử trên Windows thật. Mole không kèm trong gói.
