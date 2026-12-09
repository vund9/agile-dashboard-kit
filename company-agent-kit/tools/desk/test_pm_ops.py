"""PM Ops contract tests: temporary sources only; no accounts or persistent writes."""

import csv
import hashlib
import io
import json
import os
import tempfile
import types
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("pm_ops.py")
ops = types.ModuleType("pm_ops_tests_subject")
exec(compile(SCRIPT.read_text(encoding="utf-8"), str(SCRIPT), "exec"), ops.__dict__)


class PMOpsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="pm-ops-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def put(self, relative, content):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8-sig")
        return path

    def catalog(self):
        return self.put("pm-operations/SETUP-CATALOG.json", json.dumps({"schema_version": 1, "version": "1.0", "target": {"sprint_weeks": 2}, "items": [dict(id="mail", name="Outlook", kind="integration", required=True, guide="guide.md", acceptance=["Manual check"]), dict(id="mentor", name="Mentor", kind="role", required=False, guide="mentor.md", acceptance="Check role")]}))

    def state(self, items):
        return self.put("pm-operations/setup-state.local.json", json.dumps({"schema_version": 1, "items": items}))

    def rows(self, count):
        rows = []
        for number in range(count):
            kind = number % 10
            statuses = ("PLANNED", "DOING", "BLOCKED", "REVIEW", "DONE", "CANCELED", "PLANNED", "DOING", "BLOCKED", "PLANNED")
            due = ("2026-12-15", "2026-12-07", "2026-12-07", "2026-12-08", "2026-12-07", "2026-12-07", "", "2026-12-09", "2026-12-08", "2026-12-16")[kind]
            row = dict.fromkeys(ops.FIELDS, "")
            row.update(id="T-%03d" % number, title="Việc giả lập %d" % number, status=statuses[kind], priority="P2", owner="" if kind == 6 else "Owner A", due_date=due, estimate_h="" if kind == 6 else "2", actual_h="" if kind == 6 else "1", blocked_reason="Chờ tiêu chí" if kind == 2 else "", waiting_on="Quyết định" if kind in (2, 9) else "", source_ref="synthetic", updated_at="2026-12-08T09:00:00+07:00")
            rows.append(row)
        return rows

    def csv(self, rows, relative="pm-operations/tasks.local.csv"):
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=ops.FIELDS)
        writer.writeheader()
        writer.writerows(rows)
        return self.put(relative, stream.getvalue())

    def report(self, **kwargs):
        return ops.operations(self.root, as_of="2026-12-08", **kwargs)

    def snapshot(self):
        return {str(path.relative_to(self.root)): (path.stat().st_mtime_ns, hashlib.sha256(path.read_bytes()).hexdigest()) for path in self.root.rglob("*") if path.is_file()}

    def test_20_40_80_items_have_full_counts_under_short_preview(self):
        self.catalog()
        for size in (20, 40, 80):
            with self.subTest(size=size):
                self.csv(self.rows(size))
                result = self.report(limit=1)
                pm = result["pm_items"]
                factor = size // 10
                self.assertEqual(pm["counts"], {"total": size, "open": 8*factor, "planned": 3*factor, "doing": 2*factor, "blocked": 2*factor, "review": factor, "done": factor, "canceled": factor, "wip": 5*factor, "open_due_today": 2*factor, "overdue": 2*factor, "next_7_calendar_days": 2*factor, "missing_owner": factor, "missing_due": factor, "waiting": 2*factor})
                self.assertEqual(pm["exceptions_total"], 6*factor)
                self.assertEqual(len(pm["exceptions"]), 1)
                self.assertEqual(pm["blocker_queue_total"], 2*factor)
                self.assertEqual(len(pm["blocker_queue"]), 1)
                self.assertEqual(pm["effort"]["estimate_h"], {"sum": 18*factor, "reported": 9*factor, "missing": factor, "total": size})
                self.assertEqual(pm["effort"]["actual_h"]["sum"], 9*factor)

    def test_missing_catalog_and_live_data_explicit_without_demo_fallback(self):
        self.csv(self.rows(20), "pm-operations/demo/tasks.csv")
        report = self.report()
        self.assertFalse(report["setup"]["available"])
        self.assertEqual(report["setup"]["counts"]["verified"], 0)
        self.assertEqual(report["pm_items"]["source"]["kind"], "no-data")
        self.assertFalse(report["pm_items"]["available"])
        self.assertEqual(report["pm_items"]["counts"]["total"], 0)
        demo = self.report(demo=True)
        self.assertEqual(demo["pm_items"]["counts"]["total"], 20)
        self.assertTrue(demo["pm_items"]["demo"])
        self.assertEqual(demo["setup"]["counts"]["verified"], 0)

    def test_prepared_catalog_is_all_planned_not_installed(self):
        self.catalog()
        report = self.report()["setup"]
        self.assertEqual(report["counts"], {"total": 2, "planned": 2, "configured": 0, "verified": 0, "blocked": 0, "required_total": 1, "required_verified": 0})
        self.assertIn("chưa tự probe", report["attestation"])

    def test_verified_requires_actual_record_fields_and_valid_date(self):
        self.catalog()
        for missing in ("evidence", "verified_at", "verified_by"):
            with self.subTest(missing=missing):
                item = dict(id="mail", status="VERIFIED", evidence="Manually opened test calendar", verified_at="2026-12-08", verified_by="Operator")
                item.pop(missing)
                self.state([item])
                with self.assertRaisesRegex(ops.OpsError, "VERIFIED cần"):
                    self.report()
        self.state([dict(id="mail", status="VERIFIED", evidence="Recorded manual acceptance", verified_at="2026-12-08", verified_by="Operator")])
        report = self.report()["setup"]
        self.assertEqual((report["counts"]["verified"], report["counts"]["required_verified"]), (1, 1))
        self.assertIn("theo biên bản", report["attestation"])
        self.state([dict(id="mail", status="VERIFIED", evidence="Recorded", verified_at="2026-02-30", verified_by="Operator")])
        with self.assertRaises(ops.OpsError):
            self.report()

    def test_unknown_duplicate_and_bad_setup_states_fail(self):
        self.catalog()
        for items in ([dict(id="unknown", status="PLANNED")], [dict(id="mail", status="PLANNED"), dict(id="mail", status="BLOCKED")], [dict(id="mail", status="INSTALLED")]):
            with self.subTest(items=items):
                self.state(items)
                with self.assertRaises(ops.OpsError):
                    self.report()

    def test_bad_catalog_duplicate_and_schema_fail_not_empty(self):
        path = self.catalog()
        good = json.loads(path.read_text(encoding="utf-8-sig"))
        for change in ("duplicate", "schema", "acceptance"):
            value = json.loads(json.dumps(good))
            if change == "duplicate": value["items"].append(value["items"][0])
            elif change == "schema": value["schema_version"] = True
            else: value["items"][0]["acceptance"] = []
            path.write_text(json.dumps(value), encoding="utf-8")
            with self.subTest(change=change), self.assertRaises(ops.OpsError):
                self.report()

    def test_duplicate_json_keys_are_rejected(self):
        self.put("pm-operations/SETUP-CATALOG.json", '{"schema_version":1,"schema_version":1}')
        with self.assertRaisesRegex(ops.OpsError, "khóa trùng"):
            self.report()

    def test_bad_task_rows_fail(self):
        for field, value in (("status", "INVALID"), ("planned_start", "2026-13-01"), ("started_at", "yesterday"), ("due_date", "2026-02-30"), ("done_at", "2026-01-30T25:00:00Z"), ("updated_at", ""), ("updated_at", "2026-12-09"), ("estimate_h", "-1"), ("actual_h", "NaN"), ("estimate_h", "inf")):
            with self.subTest(field=field, value=value):
                rows = self.rows(1)
                rows[0][field] = value
                self.csv(rows)
                with self.assertRaises(ops.OpsError):
                    self.report()
        rows = self.rows(2)
        rows[1]["id"] = rows[0]["id"]
        self.csv(rows)
        with self.assertRaisesRegex(ops.OpsError, "trùng"):
            self.report()

    def test_malformed_csv_and_encoding_fail(self):
        for text in ("id,title\n1,wrong\n", ",".join(ops.FIELDS)+"\n"+",".join(["a"]*17)+"\n", ",".join(ops.FIELDS)+'\n"unfinished'):
            self.put("pm-operations/tasks.local.csv", text)
            with self.subTest(text=text[:30]), self.assertRaises(ops.OpsError):
                self.report()
        path = self.put("pm-operations/tasks.local.csv", "")
        path.write_bytes(b"\xff\xfe")
        with self.assertRaises(ops.OpsError):
            self.report()

    def test_actual_events_after_as_of_or_updated_day_are_rejected(self):
        for actual in ({"started_at": "2026-12-09"}, {"status": "DONE", "started_at": "2026-12-07", "done_at": "2027-01-01"}, {"started_at": "2026-12-08T23:00:00-12:00"}, {"started_at": "2026-12-08", "updated_at": "2026-12-07"}, {"done_at": "2026-12-08", "updated_at": "2026-12-07"}):
            with self.subTest(actual=actual):
                rows = self.rows(1)
                rows[0].update(actual)
                self.csv(rows)
                with self.assertRaisesRegex(ops.OpsError, "thực tế sau"):
                    self.report()

    def test_finish_before_start_rejected_without_inventing_time_precision(self):
        for start, finish in (("2026-12-07", "2026-12-06"), ("2026-12-08T12:00:00+07:00", "2026-12-08T04:59:00Z")):
            rows = self.rows(1)
            rows[0].update(started_at=start, done_at=finish)
            self.csv(rows)
            with self.subTest(start=start, finish=finish), self.assertRaisesRegex(ops.OpsError, "done_at trước started_at"):
                self.report()
        for start, finish in (("2026-12-08T12:00:00+07:00", "2026-12-08"), ("2026-12-08", "2026-12-08T04:59:00Z")):
            rows = self.rows(1)
            rows[0].update(started_at=start, done_at=finish)
            self.csv(rows)
            with self.subTest(start=start, finish=finish):
                self.assertEqual(self.report()["pm_items"]["counts"]["total"], 1)

    def test_future_plan_and_due_allowed_missing_actual_dates_remain_unknown(self):
        rows = self.rows(1)
        rows[0].update(status="DONE", planned_start="2027-01-01", due_date="2027-02-01", started_at="", done_at="")
        self.csv(rows)
        report = self.report()["pm_items"]
        self.assertEqual(report["counts"]["done"], 1)
        self.assertEqual(report["counts"]["total"], 1)

    def test_cutoff_is_max_reported_timestamp_with_offsets(self):
        rows = self.rows(2)
        rows[0]["updated_at"] = "2026-12-08T05:00:00Z"
        rows[1]["updated_at"] = "2026-12-08T11:59:00+07:00"
        self.csv(rows)
        source = self.report()["pm_items"]["source"]
        self.assertEqual(source["cutoff"], "2026-12-08T05:00:00Z")
        self.assertIn("không xác nhận", source["cutoff_meaning"])

    def test_read_is_side_effect_free_and_demo_keeps_setup_unverified(self):
        self.catalog()
        self.csv(self.rows(80))
        self.csv(self.rows(20), "pm-operations/demo/tasks.csv")
        before = self.snapshot()
        self.report()
        report = self.report(demo=True)
        self.assertEqual(report["setup"]["counts"]["verified"], 0)
        self.assertEqual(before, self.snapshot())

    def test_empty_csv_is_valid_but_missing_demo_is_error(self):
        self.csv([])
        self.assertEqual(self.report()["pm_items"]["counts"]["total"], 0)
        with self.assertRaisesRegex(ops.OpsError, "Không có CSV demo"):
            self.report(demo=True)

    @unittest.skipUnless(hasattr(os, "symlink"), "symlinks unavailable")
    def test_catalog_state_and_task_symlink_escape_rejected(self):
        with tempfile.TemporaryDirectory() as foreign:
            target = Path(foreign)/"data"
            target.write_text("Do not read", encoding="utf-8")
            for relative in ("pm-operations/SETUP-CATALOG.json", "pm-operations/setup-state.local.json", "pm-operations/tasks.local.csv", "pm-operations/demo/tasks.csv"):
                self.catalog()
                path = self.root/relative
                path.parent.mkdir(parents=True, exist_ok=True)
                if path.exists(): path.unlink()
                path.symlink_to(target)
                try:
                    with self.subTest(path=relative), self.assertRaisesRegex(ops.OpsError, "vượt khỏi"):
                        self.report(demo="demo/" in relative)
                finally:
                    path.unlink()


if __name__ == "__main__":
    unittest.main()
