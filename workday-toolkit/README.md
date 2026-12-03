# Workday Toolkit v0.2 — bản thử dùng chung

Monitor quản lý job, logic bản tin Ngày mới và tài liệu Agile/Dashboard.

## Bắt đầu

- Đọc [START-HERE.txt](START-HERE.txt).
- Windows: xem [WINDOWS-COMPATIBILITY.txt](WINDOWS-COMPATIBILITY.txt).
- Tài liệu offline: mở `knowledge/index.html` bằng trình duyệt, không cần server.

## Monitor trên Windows

Cần Python 3.9 trở lên và môi trường cho phép chạy chương trình:

```powershell
py -3 -X utf8 preflight.py
py -3 -X utf8 monitor\monitor.py status
py -3 -X utf8 monitor\monitor.py watch
```

Có launcher `monitor/open-monitor.cmd`; launcher vẫn mở dòng lệnh và cần Python. Giao diện watch phụ thuộc curses. Nếu không dùng được, xem bằng status/show/history/log.

## Giới hạn

- Đây là bản thử, chưa xác minh trên Windows thật. Xem VALIDATION.txt.
- Không có giao diện web Monitor hoặc app Windows độc lập thay terminal.
- Mole và cầu nối Gemini–Codex không kèm trong gói.
- Không tự kết nối mail, lịch hoặc dịch vụ công ty.
- Monitor trong Toolkit là bản độc lập; không phải nhánh Mac 0.6.3-fix1.

Các file bàn giao gốc và SHA256.json được giữ nguyên; README và .gitignore là phần bổ sung cho repo.
