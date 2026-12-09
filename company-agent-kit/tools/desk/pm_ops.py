"""Read-only setup ledger and PM register. Standard library, no account/API probes."""

import csv
import datetime as dt
import json
import math
import re
import unicodedata

SCHEMA_VERSION = 1
SETUP_STATES = ("PLANNED", "CONFIGURED", "VERIFIED", "BLOCKED")
TASK_STATES = ("PLANNED", "DOING", "BLOCKED", "REVIEW", "DONE", "CANCELED")
FIELDS = ("id", "title", "status", "priority", "owner", "planned_start", "started_at", "due_date", "done_at", "estimate_h", "actual_h", "blocked_reason", "waiting_on", "dependency_ids", "source_ref", "updated_at")
TZ = dt.timezone(dt.timedelta(hours=7))
ATTESTATION = "Đã xác minh theo biên bản, chưa tự probe Gems/M365."
ANSI = re.compile(r"\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b\[[0-?]*[ -/]*[@-~]|\x1b[@-_]")


class OpsError(Exception):
    def __init__(self, message, help_text="Kiểm tra schema và nguồn pm-operations trong workspace; lệnh chỉ đọc, không sửa nguồn."):
        super().__init__(message)
        self.help_text = help_text


def clean(value):
    text = ANSI.sub("", str(value if value is not None else ""))
    return " ".join("".join(" " if unicodedata.category(ch) in ("Cc", "Cf", "Cs") else ch for ch in text).split())


def path_in(root, relative):
    try:
        path = (root / relative).resolve()
        path.relative_to(root)
        return path
    except (ValueError, OSError, RuntimeError):
        raise OpsError("Đường dẫn vượt khỏi workspace: " + clean(relative), "Giữ nguồn bên trong --root; không dùng symlink trỏ ra ngoài.")


def read_json(root, relative):
    path = path_in(root, relative)
    try:
        with path.open(encoding="utf-8-sig") as stream:
            def pairs(values):
                result = {}
                for key, value in values:
                    if key in result:
                        raise OpsError("JSON có khóa trùng: " + clean(key))
                    result[key] = value
                return result
            value = json.load(stream, object_pairs_hook=pairs, parse_constant=lambda value: (_ for _ in ()).throw(ValueError(value)))
        if not isinstance(value, dict) or type(value.get("schema_version")) is not int or value["schema_version"] != SCHEMA_VERSION:
            raise OpsError("Schema không hỗ trợ: " + relative)
        return value
    except OpsError:
        raise
    except (OSError, UnicodeError, ValueError, TypeError):
        raise OpsError("Không đọc được JSON UTF-8 hợp lệ: " + relative)


def iso_day(value, field):
    try:
        if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            raise ValueError()
        return dt.date.fromisoformat(value)
    except ValueError:
        raise OpsError(field + " phải là ngày ISO YYYY-MM-DD hợp lệ.")


def iso_instant(value, field):
    if not isinstance(value, str) or not value:
        raise OpsError(field + " cần ngày hoặc timestamp ISO hợp lệ.")
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return dt.datetime.combine(iso_day(value, field), dt.time(), TZ)
    try:
        if not re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", value):
            raise ValueError()
        stamp = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
        return stamp.replace(tzinfo=TZ) if stamp.tzinfo is None else stamp
    except ValueError:
        raise OpsError(field + " cần ngày hoặc timestamp ISO hợp lệ.")


def text_field(record, key, required=False):
    value = record.get(key, "")
    if not isinstance(value, str) or (required and not value.strip()):
        raise OpsError("Trường " + key + " phải là chuỗi" + (" không rỗng." if required else "."))
    return value.strip()


def setup_report(root, limit=100):
    catalog_relative = "pm-operations/SETUP-CATALOG.json"
    if not path_in(root, catalog_relative).exists():
        return {"available": False, "source": catalog_relative, "state_source": "pm-operations/setup-state.local.json", "label": "Chưa có catalog setup trong workspace này.", "attestation": ATTESTATION, "counts": dict(total=0, planned=0, configured=0, verified=0, blocked=0, required_total=0, required_verified=0), "items": []}
    catalog = read_json(root, catalog_relative)
    if not isinstance(catalog.get("version"), str) or not catalog["version"].strip() or not isinstance(catalog.get("items"), list) or not isinstance(catalog.get("target"), dict):
        raise OpsError("Catalog setup cần version, target và mảng items.")
    by_id = {}
    for item in catalog["items"]:
        if not isinstance(item, dict):
            raise OpsError("Catalog setup có item không phải object.")
        item_id = clean(text_field(item, "id", True))
        if not item_id:
            raise OpsError("Catalog setup có ID không hiển thị được.")
        if item_id in by_id:
            raise OpsError("Catalog setup có ID trùng: " + clean(item_id))
        if item.get("kind") not in ("role", "integration", "routine") or type(item.get("required")) is not bool:
            raise OpsError("Catalog setup có kind/required không hợp lệ: " + clean(item_id))
        name = text_field(item, "name", True)
        guide = text_field(item, "guide", True)
        acceptance = item.get("acceptance")
        if not (isinstance(acceptance, str) and acceptance.strip()) and not (isinstance(acceptance, list) and acceptance and all(isinstance(part, str) and part.strip() for part in acceptance)):
            raise OpsError("Catalog setup thiếu acceptance: " + clean(item_id))
        by_id[item_id] = {"id": clean(item_id), "name": clean(name), "kind": item["kind"], "required": item["required"], "guide": clean(guide), "acceptance": [clean(part) for part in acceptance] if isinstance(acceptance, list) else clean(acceptance), "status": "PLANNED", "evidence": "", "verified_at": "", "verified_by": "", "next_action": "Đọc guide và thực hiện tiêu chí nghiệm thu trong môi trường được phép."}
    state_relative = "pm-operations/setup-state.local.json"
    state_path = path_in(root, state_relative)
    if state_path.exists():
        state = read_json(root, state_relative)
        if not isinstance(state.get("items"), list):
            raise OpsError("Setup state cần mảng items.")
        seen = set()
        for item in state["items"]:
            if not isinstance(item, dict):
                raise OpsError("Setup state có item không phải object.")
            item_id = clean(text_field(item, "id", True))
            if item_id not in by_id or item_id in seen:
                raise OpsError("Setup state có ID lạ hoặc trùng: " + clean(item_id))
            seen.add(item_id)
            status = item.get("status")
            if status not in SETUP_STATES:
                raise OpsError("Setup state không hợp lệ: " + clean(item_id))
            fields = {key: text_field(item, key) for key in ("evidence", "verified_at", "verified_by", "next_action")}
            if fields["verified_at"]:
                iso_instant(fields["verified_at"], "verified_at")
            if status == "VERIFIED" and not all(clean(fields[key]) for key in ("evidence", "verified_at", "verified_by")):
                raise OpsError("VERIFIED cần evidence, verified_at và verified_by: " + clean(item_id), "Ghi bằng chứng nghiệm thu thực tế, người xác minh và ngày ISO; file vai trò có sẵn không đồng nghĩa đã cài/nạp.")
            by_id[item_id].update(status=status, **{key: clean(value) for key, value in fields.items()})
    items = list(by_id.values())
    counts = {"total": len(items), **{status.lower(): sum(item["status"] == status for item in items) for status in SETUP_STATES}, "required_total": sum(item["required"] for item in items), "required_verified": sum(item["required"] and item["status"] == "VERIFIED" for item in items)}
    return {"available": True, "source": catalog_relative, "state_source": state_relative if state_path.exists() else "Chưa có state local; mọi mục PLANNED.", "catalog_version": clean(catalog["version"]), "label": "Setup theo biên bản local; file đã chuẩn bị không phải đã cài đặt.", "attestation": ATTESTATION, "counts": counts, "items": items[:limit], "shown": min(limit, len(items))}


def hours(value, field, row_number):
    if not value:
        return None
    try:
        result = float(value)
        if not math.isfinite(result) or result < 0:
            raise ValueError()
        return result
    except ValueError:
        raise OpsError("Dòng %d: %s phải là số giờ hữu hạn không âm hoặc để trống." % (row_number, field))


def task_report(root, demo=False, as_of=None, limit=100):
    as_of = as_of or dt.datetime.now(TZ).date()
    if isinstance(as_of, str):
        as_of = iso_day(as_of, "--as-of")
    relative = "pm-operations/demo/tasks.csv" if demo else "pm-operations/tasks.local.csv"
    path = path_in(root, relative)
    source = {"kind": "demo" if demo else "local-csv", "label": "DEMO — dữ liệu giả lập" if demo else "Sổ PM local, không phải kết nối Outlook/Calendar/Teams", "path": relative, "cutoff": None, "cutoff_meaning": "MAX(updated_at) được khai báo trong CSV, không xác nhận cloud freshness."}
    records, stamps, ids = [], [], set()
    if not path.exists():
        if demo:
            raise OpsError("Không có CSV demo: " + relative)
        source["kind"] = "no-data"
        source["label"] = "Chưa có dữ liệu PM thật; không tự thay bằng demo."
    else:
        try:
            with path.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.DictReader(stream, strict=True)
                if reader.fieldnames != list(FIELDS):
                    raise OpsError("CSV PM cần đúng 16 cột theo thứ tự đã công bố.", "Header: " + ",".join(FIELDS))
                for line, row in enumerate(reader, 2):
                    if None in row or any(value is None for value in row.values()):
                        raise OpsError("Dòng %d: thiếu hoặc thừa cột CSV." % line)
                    row = {key: value.strip() for key, value in row.items()}
                    row["id"] = clean(row["id"])
                    if not row["id"] or row["id"] in ids or not clean(row["title"]):
                        raise OpsError("Dòng %d: ID trống/trùng hoặc thiếu title." % line)
                    ids.add(row["id"])
                    if row["status"] not in TASK_STATES:
                        raise OpsError("Dòng %d: status PM không hợp lệ." % line)
                    for key in ("planned_start", "due_date"):
                        if row[key]:
                            iso_day(row[key], "Dòng %d %s" % (line, key))
                    actual_dates = {}
                    for key in ("started_at", "done_at"):
                        if row[key]:
                            actual = iso_instant(row[key], "Dòng %d %s" % (line, key))
                            if actual.astimezone(TZ).date() > as_of:
                                raise OpsError("Dòng %d: %s thực tế sau --as-of; không dùng sự kiện tương lai cho snapshot này." % (line, key))
                            actual_dates[key] = actual
                    if "started_at" in actual_dates and "done_at" in actual_dates:
                        start, finish = actual_dates["started_at"], actual_dates["done_at"]
                        # A date-only value has calendar-day precision. Do not
                        # invent midnight ordering against a same-day timestamp.
                        both_precise = "T" in row["started_at"] and "T" in row["done_at"]
                        finish_before_start = finish < start if both_precise else finish.astimezone(TZ).date() < start.astimezone(TZ).date()
                        if finish_before_start:
                            raise OpsError("Dòng %d: done_at trước started_at." % line)
                    stamp = iso_instant(row["updated_at"], "Dòng %d updated_at" % line)
                    if stamp.astimezone(TZ).date() > as_of:
                        raise OpsError("Dòng %d: updated_at sau --as-of; không dùng bản ghi tương lai cho snapshot này." % line, "Chọn --as-of bằng/sau ngày cập nhật nguồn hoặc dùng snapshot đúng cutoff cần xem.")
                    for key, actual in actual_dates.items():
                        if actual.astimezone(TZ).date() > stamp.astimezone(TZ).date():
                            raise OpsError("Dòng %d: %s thực tế sau ngày updated_at của bản ghi." % (line, key), "Sửa mốc cập nhật nguồn hoặc sự kiện thực tế theo bằng chứng; không tự điền ngày còn thiếu.")
                    stamps.append((stamp, row["updated_at"]))
                    for key in ("estimate_h", "actual_h"):
                        row[key] = hours(row[key], key, line)
                    records.append({key: clean(value) if isinstance(value, str) else value for key, value in row.items()})
        except OpsError:
            raise
        except (OSError, UnicodeError, csv.Error):
            raise OpsError("Không đọc được CSV PM UTF-8 hợp lệ: " + relative)
    if stamps:
        source["cutoff"] = max(stamps, key=lambda value: value[0])[1]
    opened = [row for row in records if row["status"] not in ("DONE", "CANCELED")]
    today = as_of.isoformat()
    next_week = (as_of + dt.timedelta(days=7)).isoformat()
    due_today = [row for row in opened if row["due_date"] == today]
    overdue = [row for row in opened if row["due_date"] and row["due_date"] < today]
    next7 = [row for row in opened if today < row["due_date"] <= next_week]
    blockers = [row for row in opened if row["status"] == "BLOCKED"]
    waiting = [row for row in opened if row["waiting_on"]]
    counts = {"total": len(records), "open": len(opened), **{status.lower(): sum(row["status"] == status for row in records) for status in TASK_STATES}, "wip": sum(row["status"] in ("DOING", "BLOCKED", "REVIEW") for row in records), "open_due_today": len(due_today), "overdue": len(overdue), "next_7_calendar_days": len(next7), "missing_owner": sum(not row["owner"] for row in opened), "missing_due": sum(not row["due_date"] for row in opened), "waiting": len(waiting)}
    effort = {}
    for field in ("estimate_h", "actual_h"):
        values = [row[field] for row in records if row[field] is not None]
        effort[field] = {"sum": round(math.fsum(values), 6), "reported": len(values), "missing": len(records) - len(values), "total": len(records)}
    exceptions = []
    for row in opened:
        reasons = []
        if row["status"] == "BLOCKED": reasons.append("BLOCKED: " + (row["blocked_reason"] or "chưa ghi lý do"))
        if row["due_date"] and row["due_date"] < today: reasons.append("Quá hạn")
        elif row["due_date"] == today: reasons.append("Đến hạn hôm nay")
        if row["waiting_on"]: reasons.append("Chờ: " + row["waiting_on"])
        if not row["owner"]: reasons.append("Thiếu owner")
        if not row["due_date"]: reasons.append("Thiếu due date")
        if reasons:
            exceptions.append({"id": row["id"], "title": row["title"], "status": row["status"], "owner": row["owner"], "due_date": row["due_date"], "reason": "; ".join(reasons)})
    exceptions.sort(key=lambda row: (row["status"] != "BLOCKED", not (row["due_date"] and row["due_date"] < today), row["due_date"] or "9999", row["id"]))
    preview = lambda rows: [{key: row[key] for key in ("id", "title", "owner", "due_date", "blocked_reason", "waiting_on")} for row in rows[:limit]]
    return {"available": path.exists(), "as_of": today, "timezone": "Asia/Ho_Chi_Minh (UTC+07:00)", "demo": demo, "source": source, "counts": counts, "effort": effort, "exceptions_total": len(exceptions), "exceptions": exceptions[:limit], "blocker_queue_total": len(blockers), "blocker_queue": preview(blockers), "waiting_queue_total": len(waiting), "waiting_queue": preview(waiting), "shown_limit": limit, "warnings": ["Số đếm tính toàn bộ CSV; bảng chỉ hiển thị tối đa --limit dòng mỗi hàng đợi.", "DONE là nhãn đã ghi, không phải % tiến độ. Tổng giờ chỉ cộng các giá trị có báo cáo, không dự báo effort/ETA.", "missing_owner/missing_due chỉ xét việc mở; next_7_calendar_days là ngày mai đến hết 7 ngày tới, không tính hôm nay.", "Đây là snapshot local, không đọc mail, lịch, Teams, Gems hoặc tự tạo lịch nhắc."]}


def operations(root, demo=False, as_of=None, limit=100):
    return {"setup": setup_report(root, limit), "pm_items": task_report(root, demo, as_of, limit)}
