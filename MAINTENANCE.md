# Bảo trì nguồn và bản xuất

Repo có các phần khác mục đích. Dọn bản chép giữa các phần; giữ định dạng cần cho import, đọc offline và dùng lệnh cũ. Ngày đóng gói không tự làm mới dữ kiện hoặc nguồn chuyên môn.

## Chỉ sửa ở một nguồn

| Nội dung | Nguồn biên tập | Bản dùng được giữ |
|---|---|---|
| Đầu vào Gemini theo chủ đề | Nguồn gốc được allowlist trong `gemini-input/PACKET-CATALOG.json`; compiler `tools/gemini_packets.py` | 10 TXT và `GEMINI-ONE-FILE-CATALOG.md`; không sửa tay bản sinh |
| AI/T&M | `knowledge/ai-delivery-economics/KNOWLEDGE.md` | TXT chủ đề10; source v1.1 kiểm02/12, không tự cập nhật dữ liệu thị trường |
| Kiến thức Agile | `knowledge/skills/agile-dashboard-design/references/` | HTML offline và Markdown tổng hợp cho AI |
| Monitor | `company-agent-kit/tools/monitor/` | Workday có wrapper chuyển tiếp, không có implementation thứ hai |
| Quy tắc workspace | `company-agent-kit/AGENTS.md` | CLAUDE/Copilot đọc nguồn này rồi thêm phần host riêng |
| Ba vai CLI | `company-agent-kit/.claude/agents/` | Adapter Copilot sinh tự động |
| Vai Gemini | `company-agent-kit/gemini-team/roles/` và `ROLE-CATALOG.json` | Skill native, HTML có nút copy và TXT một file |
| Demo dashboard | `dashboard/data.json` | `demo-data.js` để mở bằng file://, không dùng fetch |
| PM/SM Operations | `company-agent-kit/pm-operations/` | Playbook, cadence, mẫu report, catalog và fixture giả lập |
| Visual kiến trúc Roo | Evidence/mode JSON tại `roo-architecture/`; bố cục tại `tools/roo_visuals.py` | Canvas HTML offline, SVG và TXT một file cho Gemini được generator sinh; PDF được xuất/kiểm riêng; audit nguồn trong `roo-architecture/README.md` |

Không sửa tay các adapter/export rồi để role nguồn khác nội dung. Từ root repo:

```powershell
py -3 tools/rebuild_exports.py --check
py -3 tools/rebuild_exports.py --write
```

Trên macOS/Linux thay `py -3` bằng `python3`. Mặc định của tool là kiểm chỉ đọc. `--write` tái tạo các export đã khai báo; không cài Gem/Skill lên tài khoản, không nối API và không sinh lại bộ Knowledge HTML. Khi đổi chương Knowledge, cần xuất/kiểm riêng HTML và bản tổng hợp cùng nguồn; không coi lần chạy tool này đã kiểm nội dung đó.

## Kiểm sau thay đổi

```powershell
py -3 -m unittest discover -s tools -p test_rebuild_exports.py -v
py -3 company-agent-kit/tools/desk/test_company_desk.py
py -3 company-agent-kit/tools/desk/test_pm_ops.py
py -3 workday-toolkit/preflight.py
```

Preflight dùng DB/bản sao tạm; không dùng lệnh Monitor `status` như một phép kiểm không ghi vì Monitor có thể khởi tạo DB/reconcile. Native Windows/PowerShell/TUI, account Gemini và Microsoft365 phải kiểm riêng tại môi trường thật.

## Dữ liệu thật và biên bản setup

- `pm-operations/SETUP-CATALOG.json`: danh mục cần cấu hình; không phải số đã cài.
- Copy mẫu state thành `pm-operations/setup-state.local.json` trong workspace nội bộ. Ghi CONFIGURED/VERIFIED dựa trên kết quả thật, người kiểm, ngày và evidence.
- Task snapshot dùng `pm-operations/tasks.local.csv`, có ID/cutoff/nguồn và cấp đếm được chốt. Mẫu và demo nằm riêng; LIVE không tự lấy demo bù dữ liệu.
- Các file local, DB và runtime report không đưa vào public repo. Không ghi profile/secret/account hoặc tiến độ học cá nhân vào template.
- Workday wrapper và Monitor chuẩn dùng cùng DB mặc định. `WORKDAY_MONITOR_HOME` là override CLI; Desk đọc DB trong workspace theo giới hạn được mô tả. Dữ liệu cũ ở máy khác cần backup và quyết định migration riêng.

## Manifest và bằng chứng

`company-agent-kit/SOURCE-MANIFEST.json` kiểm source của Company Kit, công bố exclusions trong metadata. `workday-toolkit/SHA256.json` kiểm source thuộc Workday, loại runtime/validation theo phạm vi ghi trong README. Chúng có scope khác nhau; hash ZIP của lần bàn giao cũ không là hash của GitHub Download ZIP hiện tại.

`VALIDATION.txt`/`VERIFICATION.json` ghi môi trường và giới hạn phép kiểm. Không sửa nhãn NOT RUN thành PASS chỉ vì đã đặt file hướng dẫn vào repo. Sau thay đổi nguồn, tái tạo manifest đúng scope rồi kiểm readback; không thêm chính manifest vào hash của nó.
