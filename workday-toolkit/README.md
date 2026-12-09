# Workday Toolkit v0.3 — bản thử dùng chung

Monitor quản lý job, logic bản tin Ngày mới và tài liệu Agile/Dashboard. Bản v0.3 dùng chung Monitor và kiến thức với các phần khác trong repo; cần giải nén toàn bộ repo, giữ `workday-toolkit/`, `company-agent-kit/` và `knowledge/` cùng cấp.

## Bắt đầu

- Đọc [START-HERE.txt](START-HERE.txt).
- Windows: xem [WINDOWS-COMPATIBILITY.txt](WINDOWS-COMPATIBILITY.txt).
- Tài liệu offline: mở [../knowledge/index.html](../knowledge/index.html) bằng trình duyệt, không cần server.

## Monitor trên Windows

Cần Python 3.9 trở lên. Từ thư mục `workday-toolkit/`:

```powershell
py -3 -X utf8 preflight.py
py -3 -X utf8 monitor\monitor.py status
py -3 -X utf8 monitor\monitor.py watch
```

Launcher `monitor/open-monitor.cmd` và `monitor/open-monitor.command` vẫn dùng được. `monitor/monitor.py` chỉ chuyển tới `../company-agent-kit/tools/monitor/monitor.py`, không đổi thư mục làm việc của lệnh gọi. Mã nguồn, demo và test Monitor được giữ duy nhất tại `company-agent-kit/tools/monitor/`. Giao diện watch phụ thuộc curses; khi thiếu, dùng status/show/history/log.

DB mặc định của cả hai entrypoint là `../company-agent-kit/tools/monitor/monitor-data/jobs.sqlite3`. Company Desk đọc DB này khi chọn workspace `company-agent-kit/`, nên job ghi qua Workday xuất hiện tại Desk. `WORKDAY_MONITOR_HOME` vẫn cho Monitor CLI dùng DB riêng; Desk chỉ đọc DB mặc định trong workspace đã chọn, không theo biến này. Không tự di chuyển hoặc hợp nhất DB cũ. Nếu đã có DB ở bản Workday cũ, giữ backup và chọn rõ nguồn trước khi dùng; v0.3 không tự đọc DB đó. Không để DB đang chạy trong thư mục cloud sync.

## Kiểm chứng và phạm vi manifest

Preflight chạy ba suite Monitor tại thư mục chuẩn (core, CLI/worker và tích hợp entrypoint) cùng `morning/reference/test_reference.py`. Test tích hợp dùng bản sao repo trong thư mục tạm có dấu/khoảng trắng; không tạo DB trong repo gốc. Kết quả đã lưu tại `validation/macos-report.json`; xem [VALIDATION.txt](VALIDATION.txt).

`SHA256.json` là map phẳng đường dẫn tương đối → SHA-256, chỉ bao phủ file bàn giao còn lại dưới `workday-toolkit/`. Loại trừ chính manifest, `validation/`, report runtime `preflight-report.json`, cache Python, file tạm/log và DB local (`monitor-data/`, `*.sqlite3`, `*.db` cùng sidecar). Không bao phủ `../knowledge/` hoặc Monitor chuẩn ngoài Workday; cần kiểm chúng qua quy trình kiểm repo chung. Manifest không xác nhận nguồn ngoài phạm vi này.

## Giới hạn

- Chưa chạy Windows thật; native Windows: **NOT RUN**. TUI cần thử thủ công riêng.
- Không có giao diện web Monitor hoặc app Windows độc lập thay terminal.
- Không kèm Mole, cầu nối Gemini–Codex hay connector mail/lịch.
- Không tự bật bot/lịch, di chuyển DB hoặc kết nối dịch vụ công ty.
