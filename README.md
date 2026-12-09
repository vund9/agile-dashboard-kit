# Agile Dashboard Kit

Bộ công cụ và kiến thức portable cho công việc, học tập và thiết kế dashboard. Toàn bộ dữ liệu đi kèm là giả lập.

## Đưa kiến thức cho Gemini bằng một file

Chọn đúng chủ đề, tải **một TXT** rồi đưa vào chat/Knowledge. Không gửi folder, ZIP hoặc chỉ gửi mục lục để mong Gemini tự đọc các file bên trong. [Bảng chọn đủ các file](GEMINI-ONE-FILE-CATALOG.md) dành cho người chọn tài liệu.

Mỗi TXT đã có chỉ dẫn ngay đầu: mục tiêu, việc đầu tiên và đầu ra cần trả. Đính kèm file rồi nhắn: **“Làm theo chỉ dẫn đầu file, bắt đầu việc đầu tiên.”** Gemini được yêu cầu trả lời đầu tối đa 120 từ và hướng dẫn từng bước.

| Nhu cầu | File tự chứa |
|---|---|
| Agile, Scrum/Kanban, metric và Dashboard | [01 · Agile/Dashboard](gemini-input/01-AGILE-DASHBOARD.txt) |
| Lịch và công việc PM/SM hằng ngày | [02 · PM/SM Operations](gemini-input/02-PM-SM-OPERATIONS.txt) |
| Khởi tạo ngữ cảnh đội 11 vai | [03 · Đội trợ lý](gemini-input/03-TEAM-BOOTSTRAPPING.txt) |
| Windows, VS Code và điều phối | [04 · Cài đặt/điều phối](gemini-input/04-WINDOWS-VSCODE-ORCHESTRATION.txt) |
| Monitor và bản tin Ngày mới | [05 · Monitor/Workday](gemini-input/05-MONITOR-WORKDAY.txt) |
| Mentor theo môn | [Anh](gemini-input/06-ENGLISH-MENTOR.txt) · [Nhật](gemini-input/07-JAPANESE-MENTOR.txt) · [PMP](gemini-input/08-PMP-MENTOR.txt) · [Claude](gemini-input/09-CLAUDE-MENTOR.txt) |
| T&M và hiệu quả delivery có AI | [10 · AI/T&M](gemini-input/10-AI-TM-PRICING.txt) |
| Kiến trúc Roo riêng | [TXT Roo](roo-architecture/ROO-READ-FIRST-GEMINI.txt) · [PDF Roo](roo-architecture/Roo-Architecture-for-Gemini.pdf) |

File mentor chứa vai trò/phương pháp học và mẫu trống, chưa phải giáo trình đầy đủ hoặc hồ sơ tiến độ cá nhân. File kiến thức không tự cài Skill/agent, kết nối tài khoản hay mang theo executable. Ngày đóng gói không thay ngày kiểm chứng nguồn ghi trong từng file.

## Chọn đúng phần cần dùng

| Nhu cầu | Bắt đầu tại |
|---|---|
| Vận hành PM/SM: 20–80 item, Outlook/Calendar/Teams, Sprint 2 tuần | [Bắt đầu PM Operations](company-agent-kit/pm-operations/START-HERE-PM.md) |
| Setup đội Gemini: 7 vai công việc và 4 mentor | [Gemini Team — 11 vai trò](company-agent-kit/gemini-team/START-HERE-GEMINI-TEAM.md) |
| Đưa một file cho Gemini đọc cấu trúc đội | [Đội trợ lý tự chứa](gemini-input/03-TEAM-BOOTSTRAPPING.txt) |
| PowerShell Desk, Monitor và adapter Claude/Copilot | [Company Agent Kit](company-agent-kit/README.md) |
| Roo modified đang cài: 7 mode, AIShop, bridge, request/event lifecycle | [Kiến trúc chi tiết từ code/cấu hình thực tế](roo-architecture/README.md) |
| Học Agile và thiết kế dashboard | [Học với Gemini](START-HERE-GEMINI.md), [Knowledge](knowledge/README.md) |
| Dùng dashboard web giả lập | [Hướng dẫn demo](dashboard/HUONG-DAN.txt) |
| Bản tin Ngày mới và kiểm môi trường | [Workday Toolkit](workday-toolkit/README.md) |

## Tải và mở

Chọn **Code → Download ZIP**, giải nén **toàn bộ repo**. GitHub hiển thị source HTML; mở `dashboard/index.html`, `knowledge/index.html` hoặc `company-agent-kit/gemini-team/index.html` trong trình duyệt local để xem giao diện.

HTML chạy offline, không cần server hay thư viện. Monitor/Desk cần Python3.9+; PowerShell dùng cách chạy được tổ chức cho phép. Với Gemini Skills, giải nén rồi import từng `SKILL.md`, không import nguyên ZIP toàn repo như một Skill.

Xem Roo bằng hình: [sơ đồ khối](roo-architecture/architecture-overview.svg) và [canvas HTML offline](roo-architecture/architecture-canvas.html).

Muốn bắt đầu đội trợ lý ngay: xem [sau khi tải ZIP và cách chọn vai](company-agent-kit/gemini-team/START-HERE-GEMINI-TEAM.md#sau-khi-tải-zip-cài-một-lần-chọn-vai-khi-dùng). Cài/lưu các vai một lần trong Gemini; mỗi lượt chọn vai theo việc, không chạy tuần tự cả đội. Desk là công cụ theo dõi local riêng.

## Vận hành theo dữ liệu

PM Operations có mẫu nguồn task theo ID, sổ setup và nhịp ngày/tuần/tháng. Monitor phân biệt số item **đã chuẩn bị**, **đã cấu hình**, **đã kiểm hoạt động**; chưa có biên bản thì chưa nhận là đã cài. Mail/lịch/họp Microsoft365 vẫn cần kết nối được phép và phép thử thật.

Công cụ local nhận snapshot CSV để thống kê deadline/blocker/WIP; không tự coi snapshot là kết nối realtime hoặc báo cáo đã gửi. Xem playbook để chốt nguồn task có thẩm quyền và lịch team.

## Nguồn đã thu gọn

- **Knowledge:** một nguồn tại `knowledge/`; Workday dẫn sang đây.
- **Monitor:** một implementation tại `company-agent-kit/tools/monitor/`. Lệnh Workday cũ chuyển tiếp tới nguồn này và dùng chung DB mặc định. Không tự di chuyển/merge DB đã tạo ở máy khác.
- **Gemini:** sửa role trong `gemini-team/roles/` và metadata trong `ROLE-CATALOG.json`. Skill, HTML và TXT tổng hợp là các bản xuất phục vụ import/đọc, được sinh lại từ nguồn.
- **Claude/Copilot:** quy tắc chung ở `AGENTS.md`; các host đọc cùng nguồn. Ba role Claude là nguồn để xuất adapter Copilot.

Xem [bảo trì và kiểm tra bản xuất](MAINTENANCE.md), [danh mục phiên bản](VERSIONS.md). Các thư mục có mục đích khác nhau được giữ riêng; không phát hành thêm bản copy phiên bản cũ.

## Phạm vi đã kiểm

Python/Monitor và các bản xuất đã kiểm local; **chưa kiểm native Windows/PowerShell hoặc setup tài khoản Gemini công ty**. Không có dữ liệu dự án thật, tài khoản, khóa API hoặc tiến độ học cá nhân. Cấu hình role không tự cấp công cụ, chia sẻ chat hay gọi chéo agent.

Chưa chỉ định giấy phép open-source. Tài liệu bên thứ ba được diễn giải và dẫn nguồn; việc public repo không thay quyền của nguồn gốc. Ngày kiểm chứng nguồn nằm trong từng bộ, không tự đổi theo ngày đóng gói.
