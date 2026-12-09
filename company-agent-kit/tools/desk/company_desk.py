#!/usr/bin/env python3
"""Read-only Company Desk status CLI (Python 3.9+, standard library only)."""

import sys

VERSION = "1.4.0"

# Keep the common version probe ahead of the command graph and file access.
if __name__ == "__main__" and len(sys.argv) == 2 and sys.argv[1] in ("--version", "-v", "-V"):
    print(VERSION)
    raise SystemExit(0)

import argparse
import csv
import datetime
import json
import re
import shutil
import sqlite3
import unicodedata
from pathlib import Path

# Importing a delivered helper must not create __pycache__ in a read-only kit.
sys.dont_write_bytecode = True
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
import pm_ops


STATES = ("running", "review", "blocked", "done", "planned", "failed", "other")
STATE_MAP = {
    "doing": "running", "running": "running", "starting": "running",
    "review": "review", "blocked": "blocked", "done": "done",
    "completed": "done", "planned": "planned", "failed": "failed",
}
CAPABILITIES = {
    "launcher": "unverified", "subagents": "unverified", "browser": "unverified",
    "desktop": "unverified", "quota": "unknown",
}
ANSI = re.compile(r"\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b\[[0-?]*[ -/]*[@-~]|\x1b[@-_]")
HELP = (
    "company_desk.py [status|doctor|ops] --root <workspace> --format toon|json; "
    "status/ops: --demo, --limit 1..1000 (status mặc định 100, ops 10); ops: --as-of YYYY-MM-DD; "
    "--help; --version/-v/-V."
)


class DeskError(Exception):
    def __init__(self, message, help_text=HELP, code=1):
        super().__init__(message)
        self.help_text = help_text
        self.code = code


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise DeskError("Tham số không hợp lệ: " + message, HELP, 2)


def clean(value):
    """Remove terminal escapes and control/format characters at the output boundary."""
    text = ANSI.sub("", str(value if value is not None else ""))
    text = "".join(" " if unicodedata.category(ch) in ("Cc", "Cf", "Cs") else ch for ch in text)
    return " ".join(text.split())


def state(value):
    return STATE_MAP.get(clean(value).strip("*` ").casefold(), "other")


def safe_path(root, relative):
    """Only the fixed paths belonging to the selected workspace may be read."""
    path = root / relative
    try:
        resolved = path.resolve()
        resolved.relative_to(root)
    except (OSError, RuntimeError, ValueError):
        raise DeskError(
            "Đường dẫn vượt khỏi workspace hoặc không thể kiểm tra: " + clean(relative),
            "Giữ nguồn bên trong workspace; bỏ liên kết tượng trưng trỏ ra ngoài rồi chạy lại.",
        )
    return resolved


def checked_root(value):
    try:
        root = Path(value).expanduser().resolve(strict=True)
        if not root.is_dir():
            raise OSError("not a directory")
        return root
    except (OSError, RuntimeError):
        raise DeskError("Không mở được thư mục workspace.", "Dùng --root <thư mục workspace đã giải nén>.")


def task_record(task_id, title, raw_state, detail="", owner=""):
    return {
        "id": clean(task_id), "title": clean(title), "state": state(raw_state),
        "detail": clean(detail), "owner": clean(owner),
    }


def read_demo(root):
    # Deliberately do not inspect the real DB or task directory in this branch.
    path = safe_path(root, "fixtures/demo-status.csv")
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, strict=True)
            expected = ["id", "title", "state", "blocker", "decision_owner"]
            if reader.fieldnames != expected:
                raise DeskError("Fixture demo không đúng header.", "Dùng fixtures/demo-status.csv có cột id,title,state,blocker,decision_owner.")
            tasks = []
            for row in reader:
                if None in row or any(value is None for value in row.values()):
                    raise DeskError("Fixture demo có dòng thiếu hoặc thừa cột.", "Sửa CSV mẫu theo đúng năm cột; không lấy dữ liệu thật thay demo.")
                tasks.append(task_record(row["id"], row["title"], row["state"], row["blocker"], row["decision_owner"]))
    except DeskError:
        raise
    except (OSError, UnicodeError, csv.Error):
        raise DeskError("Không đọc được fixture demo.", "Kiểm tra fixtures/demo-status.csv trong workspace; chạy lại với --demo.")
    return tasks, {"kind": "demo", "label": "Dữ liệu giả lập: fixtures/demo-status.csv", "cutoff": "Không có cutoff trong fixture"}, [
        "DEMO chỉ dùng dữ liệu giả lập; không biểu thị công việc thật hoặc khả năng runtime."
    ]


def read_monitor(root, path):
    connection = None
    try:
        # No monitor import, schema initialization, reconciliation, or publish call.
        connection = sqlite3.connect(path.as_uri() + "?mode=ro", uri=True, timeout=2)
        connection.execute("PRAGMA query_only = ON")
        connection.execute("BEGIN")
        columns = {row[1] for row in connection.execute("PRAGMA table_info(jobs)")}
        if not {"id", "name", "state", "updated", "detail", "command"}.issubset(columns):
            raise DeskError("Nguồn monitor không có schema jobs được hỗ trợ.", "Kiểm tra đúng jobs.sqlite3 của monitor; không khởi tạo DB để che lỗi nguồn.")
        rows = connection.execute(
            "SELECT id,name,state,detail,command FROM jobs ORDER BY updated DESC,id ASC"
        ).fetchall()
        cutoff = connection.execute("SELECT MAX(updated) FROM jobs").fetchone()[0]
        tasks = []
        for task_id, name, raw_state, detail, command in rows:
            record = task_record(task_id, name, raw_state, detail)
            if clean(raw_state).casefold() == "completed" and command is not None:
                record["state"] = "PROCESS_OK"
            tasks.append(record)
    except DeskError:
        raise
    except (sqlite3.Error, OSError, ValueError):
        raise DeskError(
            "Không đọc được jobs.sqlite3; nguồn monitor có thể lỗi hoặc đang bị khóa.",
            "Kiểm tra bản gốc/backup bằng công cụ được phép. Company Desk không sửa DB và không chuyển sang nguồn khác khi DB lỗi.",
        )
    finally:
        if connection is not None:
            connection.close()
    return tasks, {"kind": "monitor", "label": "Monitor local: tools/monitor/monitor-data/jobs.sqlite3", "cutoff": clean(cutoff) or "Chưa có mốc updated"}, [
        "Đây là ledger đã ghi; RUNNING không phải heartbeat và không chứng minh tiến trình hay agent còn chạy.",
        "DB local và file task không tự đồng bộ với nhau; cutoff là MAX(updated) đã lưu, không xác nhận độ mới trên cloud.",
        "PROCESS_OK nghĩa là lệnh do monitor quản lý thoát mã 0, chưa xác nhận nghiệm thu DONE. interrupted được xếp other để kiểm tra lại.",
    ]


def read_task_files(root):
    directory = safe_path(root, "tasks")
    tasks, mtimes = [], []
    if directory.exists() and not directory.is_dir():
        raise DeskError("tasks không phải thư mục.", "Giữ tasks là thư mục Markdown bên trong workspace.")
    try:
        paths = sorted(directory.glob("*.md")) if directory.is_dir() else []
        for entry in paths:
            if entry.name.upper() in ("TEMPLATE.MD", "DEMO-001.MD"):
                continue
            path = safe_path(root, "tasks/" + entry.name)
            if not path.is_file():
                raise DeskError("Không đọc được task Markdown: " + clean(entry.name), "Giữ mỗi tasks/*.md là file đọc được trong workspace.")
            content = path.read_text(encoding="utf-8-sig")
            title, raw_state, owner, detail = entry.stem, "", "", ""
            got_heading = False
            for line in content.splitlines():
                if not got_heading and re.match(r"^\s*#\s+", line):
                    title = re.sub(r"^\s*#\s+|\s+#+\s*$", "", line)
                    got_heading = True
                plain = re.sub(r"^\s*[-*]\s+", "", line.replace("**", "")).strip()
                field = re.match(r"^(Trạng thái|Owner|Phụ thuộc còn thiếu|Blocker)\s*:\s*(.*)$", plain, re.IGNORECASE)
                if field:
                    key, value = field.groups()
                    if key.casefold() == "trạng thái":
                        raw_state = value
                    elif key.casefold() == "owner":
                        owner = value
                    elif value:
                        detail = value
            tasks.append(task_record(entry.stem, title, raw_state, detail, owner))
            mtimes.append(path.stat().st_mtime)
    except DeskError:
        raise
    except (OSError, UnicodeError):
        raise DeskError("Không đọc được file task trong workspace.", "Kiểm tra tasks/*.md, quyền đọc và mã hóa UTF-8; không tự sửa hay thay bằng demo.")
    if not tasks:
        return [], {"kind": "empty", "label": "Không có DB monitor hoặc task thật trong workspace", "cutoff": "Chưa có dữ liệu"}, [
            "0 task thật: chỉ xét tasks/*.md; bỏ TEMPLATE.md và DEMO-001.md. Dùng --demo để xem dữ liệu mẫu riêng.",
            "Chưa có ledger; không thể suy ra tiến trình, agent hay công việc đang chạy từ trạng thái rỗng.",
            "DB local và file task không tự đồng bộ; không có xác nhận độ mới trên cloud.",
        ]
    cutoff = datetime.datetime.fromtimestamp(max(mtimes), datetime.timezone.utc).isoformat(timespec="seconds")
    return tasks, {"kind": "task-files", "label": "Task Markdown local: tasks/*.md", "cutoff": cutoff}, [
        "Đây là ledger trong file task; RUNNING không phải heartbeat và không chứng minh agent đang làm việc.",
        "DB local và file task không tự đồng bộ; cutoff là mtime file mới nhất theo máy local, không xác nhận độ mới trên cloud.",
    ]


def status(root, demo=False, limit=100):
    if demo:
        tasks, source, warnings = read_demo(root)
    else:
        db = safe_path(root, "tools/monitor/monitor-data/jobs.sqlite3")
        if db.exists():
            if not db.is_file():
                raise DeskError("Nguồn jobs.sqlite3 không phải file.")
            tasks, source, warnings = read_monitor(root, db)
        else:
            tasks, source, warnings = read_task_files(root)
    counts = {"total": len(tasks)}
    counts.update({key: 0 for key in STATES})
    for task in tasks:
        counts[task["state"] if task["state"] in STATES else "other"] += 1
    if len(tasks) > limit:
        warnings.append("Chỉ hiển thị %d/%d task; counts vẫn tính toàn bộ. Dùng --limit %d để xem thêm (tối đa 1000)." % (limit, len(tasks), min(1000, len(tasks))))
        if len(tasks) > 1000:
            warnings.append("CLI chỉ hiển thị tối đa 1000 task; đọc nguồn local bằng công cụ được phép để kiểm tra phần còn lại.")
    result = {"version": VERSION, "source": source, "counts": counts, "tasks": tasks[:limit], "warnings": warnings, "capabilities": dict(CAPABILITIES)}
    # Legacy workspaces need no new catalog. A present but broken source fails loud.
    if safe_path(root, "pm-operations/SETUP-CATALOG.json").exists():
        result["operations"] = pm_ops.operations(root, demo, limit=limit)
    return result


def doctor(root):
    checks = [{"name": "Python >= 3.9", "state": "ok" if sys.version_info >= (3, 9) else "failed", "detail": clean(sys.version.split()[0])}]
    required = [
        ("Workspace instructions", "AGENTS.md"), ("Shared brief", "context/BRIEF.md"),
        ("Company Desk CLI", "tools/desk/company_desk.py"),
        ("Orchestration skill", ".claude/skills/company-orchestrator/SKILL.md"),
    ]
    for role in ("planner", "implementer", "reviewer"):
        required.extend([
            ("Claude role: " + role, ".claude/agents/" + role + ".md"),
            ("Copilot role: " + role, ".github/agents/" + role + ".agent.md"),
        ])
    for name, relative in required:
        try:
            path = safe_path(root, relative)
            present = path.is_file()
            checks.append({"name": name, "state": "ok" if present else "missing", "detail": relative + (" có mặt; chưa xác minh runtime nạp file." if present else " chưa có.")})
        except DeskError:
            checks.append({"name": name, "state": "blocked", "detail": relative + " trỏ ngoài workspace hoặc không kiểm tra được."})
    launcher = shutil.which("claude-launcher")
    checks.append({
        "name": "claude-launcher", "state": "found-but-unverified" if launcher else "absent-may-be-PS-function",
        "detail": "Tìm thấy executable trên PATH; chưa chạy hay xác minh quyền/runtime." if launcher else "Không thấy executable trên PATH. Có thể là function/alias chỉ có trong phiên PowerShell; kiểm tra ở phiên đó.",
    })
    return {"version": VERSION, "checks": checks, "capabilities": dict(CAPABILITIES), "needs_attention": sum(check["state"] != "ok" for check in checks)}


def scalar(value):
    # This encoder emits the JSON-compatible, always-quoted string subset of TOON.
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def to_toon(data):
    """Minimal TOON presentation; full task detail remains available via --format json.

    Syntax reference: https://toonformat.dev/reference/spec.html
    """
    executable = str(Path(__file__).resolve())
    home = str(Path.home())
    if executable.startswith(home + "/"):
        executable = "~" + executable[len(home):]
    lines = ["bin: " + scalar(clean(executable)), "description: " + scalar("Đọc snapshot công việc local; không chạy hay điều phối agent."), "version: " + scalar(data["version"])]
    if "setup" in data:
        lines.extend(ops_toon(data))
    elif "checks" in data:
        checks = data["checks"]
        lines.append("checks[%d]{name,state,detail}:" % len(checks))
        lines.extend("  " + ",".join(scalar(row[field]) for field in ("name", "state", "detail")) for row in checks)
        lines.append("needs_attention: " + str(data["needs_attention"]))
    else:
        lines.append("source:")
        lines.extend("  " + key + ": " + scalar(value) for key, value in data["source"].items())
        lines.append("counts:")
        lines.extend("  " + key + ": " + str(value) for key, value in data["counts"].items())
        tasks = data["tasks"]
        lines.append("tasks[%d]{id,title,state,owner}:" % len(tasks))
        lines.extend("  " + ",".join(scalar(row[field]) for field in ("id", "title", "state", "owner")) for row in tasks)
        warnings = data["warnings"]
        lines.append("warnings[%d]:" % len(warnings))
        lines.extend("  - " + scalar(value) for value in warnings)
        if tasks:
            lines.extend(["help[1]:", "  - " + scalar("Dùng --format json với cùng --root/--demo/--limit để đọc detail của task.")])
    if "operations" in data:
        lines.append("operations:")
        lines.extend("  " + line for line in ops_toon(data["operations"]))
    if "capabilities" in data:
        lines.append("capabilities:")
        lines.extend("  " + key + ": " + scalar(value) for key, value in data["capabilities"].items())
    return "\n".join(lines)


def ops_toon(data):
    setup, pm = data["setup"], data["pm_items"]
    lines = ["setup:", "  available: " + scalar(setup["available"]), "  label: " + scalar(setup["label"]), "  attestation: " + scalar(setup["attestation"]), "  counts:"]
    lines.extend("    " + key + ": " + str(value) for key, value in setup["counts"].items())
    lines.extend(["pm_items:", "  as_of: " + scalar(pm["as_of"]), "  demo: " + scalar(pm["demo"]), "  source:"])
    lines.extend("    " + key + ": " + scalar(value) for key, value in pm["source"].items())
    lines.append("  counts:")
    lines.extend("    " + key + ": " + str(value) for key, value in pm["counts"].items())
    lines.append("  effort:")
    for key, coverage in pm["effort"].items():
        lines.append("    " + key + ":")
        lines.extend("      " + field + ": " + str(value) for field, value in coverage.items())
    for queue, fields in (("exceptions", ("id", "title", "owner", "due_date", "reason")),):
        rows = pm[queue]
        lines.append("  " + queue + "_total: " + str(pm[queue + "_total"]))
        lines.append("  %s[%d]{%s}:" % (queue, len(rows), ",".join(fields)))
        lines.extend("    " + ",".join(scalar(row[key]) for key in fields) for row in rows)
    lines.append("  warnings[%d]:" % len(pm["warnings"]))
    lines.extend("    - " + scalar(value) for value in pm["warnings"])
    lines.extend(["help[1]:", "  - " + scalar("company_desk.py ops --root <workspace> --format json --limit 1000; thêm --demo chỉ khi muốn xem nguồn giả lập. Setup VERIFIED vẫn cần biên bản thật.")])
    return lines


def make_parser():
    parser = Parser(
        prog="company_desk.py", allow_abbrev=False, add_help=False,
        description="Đọc trạng thái local chỉ đọc; không chạy launcher, không đồng bộ hay tự sửa nguồn.",
        epilog="Ví dụ: company_desk.py status --demo; company_desk.py --root <workspace> --format json; company_desk.py doctor --root <workspace>",
    )
    parser.add_argument("command", nargs="?", choices=("status", "doctor", "ops"), default="status", help="status (mặc định), doctor hoặc ops (setup và sổ PM riêng)")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[2]), metavar="WORKSPACE", help="workspace; mặc định root của bộ đã giải nén")
    parser.add_argument("--format", choices=("toon", "json"), default="toon", help="định dạng stdout (mặc định toon)")
    parser.add_argument("--demo", action="store_true", help="status/ops: chỉ đọc fixture demo; không giả VERIFIED setup")
    parser.add_argument("--limit", type=int, help="status/ops: số dòng 1..1000 (status mặc định 100, ops 10); counts luôn đầy đủ")
    parser.add_argument("--as-of", metavar="YYYY-MM-DD", help="ops: ngày snapshot; mặc định ngày UTC+7 hiện tại")
    parser.add_argument("--help", "-h", action="store_true", help="xem trợ giúp")
    parser.add_argument("--version", "-v", "-V", action="store_true", help="in phiên bản rồi thoát")
    return parser


def main(argv=None):
    try:
        if callable(getattr(sys.stdout, "reconfigure", None)):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        parser = make_parser()
        args = parser.parse_args(argv)
        if args.limit is not None and not 1 <= args.limit <= 1000:
            raise DeskError("--limit phải là số nguyên từ 1 đến 1000.", HELP, 2)
        if args.help:
            parser.print_help()
            return 0
        if args.command == "doctor" and (args.demo or args.limit is not None):
            raise DeskError("doctor không dùng --demo hoặc --limit.", "company_desk.py doctor --root <workspace> --format toon|json", 2)
        if args.as_of is not None:
            if args.command != "ops":
                raise DeskError("--as-of chỉ dùng với ops.", HELP, 2)
            try:
                pm_ops.iso_day(args.as_of, "--as-of")
            except pm_ops.OpsError as exc:
                raise DeskError(str(exc), HELP, 2)
        if args.version:
            print(VERSION)
            return 0
        root = checked_root(args.root)
        if args.command == "ops":
            data = {"version": VERSION, **pm_ops.operations(root, args.demo, args.as_of, args.limit or 10)}
        else:
            data = doctor(root) if args.command == "doctor" else status(root, args.demo, args.limit or 100)
        print(json.dumps(data, ensure_ascii=False, separators=(",", ":")) if args.format == "json" else to_toon(data))
        return 0
    except DeskError as exc:
        print(json.dumps({"error": clean(exc), "help": clean(exc.help_text)}, ensure_ascii=False))
        return exc.code
    except pm_ops.OpsError as exc:
        print(json.dumps({"error": clean(exc), "help": clean(exc.help_text)}, ensure_ascii=False))
        return 1
    except Exception:
        print(json.dumps({"error": "Không đọc được trạng thái an toàn.", "help": "Kiểm tra workspace/quyền đọc và Python >= 3.9; Company Desk không sửa nguồn. Chạy doctor để kiểm tra bộ file."}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
