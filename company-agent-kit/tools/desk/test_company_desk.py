#!/usr/bin/env python3
"""Behavior tests; all fixtures and mutable files live in TemporaryDirectory."""

import contextlib
import hashlib
import io
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock


SCRIPT = Path(__file__).with_name("company_desk.py")
desk = types.ModuleType("company_desk")
desk.__file__ = str(SCRIPT)
# compile/exec avoids an import-cache write alongside the delivered source.
exec(compile(SCRIPT.read_text(encoding="utf-8"), str(SCRIPT), "exec"), desk.__dict__)


class CompanyDeskTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="company-desk-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def put(self, relative, content):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def call(self, *arguments):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = desk.main(["--root", str(self.root), "--format", "json", *arguments])
        return code, json.loads(output.getvalue())

    def snapshot(self):
        return {
            str(path.relative_to(self.root)): (path.stat().st_mtime_ns, hashlib.sha256(path.read_bytes()).hexdigest())
            for path in self.root.rglob("*") if path.is_file()
        }

    def db(self, rows):
        path = self.root / "tools/monitor/monitor-data/jobs.sqlite3"
        path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(path)
        connection.execute("CREATE TABLE jobs(id TEXT PRIMARY KEY,name TEXT,state TEXT,created TEXT,updated TEXT,pid INTEGER,exit_code INTEGER,command TEXT,log_path TEXT,detail TEXT)")
        connection.executemany("INSERT INTO jobs(id,name,state,created,updated,detail) VALUES(?,?,?,?,?,?)", rows)
        connection.commit()
        connection.close()
        return path

    def test_demo_reads_only_fixture_even_if_real_db_is_corrupt(self):
        self.put("fixtures/demo-status.csv", "id,title,state,blocker,decision_owner\nD1,Alpha,REVIEW,Acceptance,Lead\nD2,Beta,BLOCKED,Rule,PO\nD3,Gamma,DONE,,\n")
        self.put("tools/monitor/monitor-data/jobs.sqlite3", "corrupt")
        self.put("tasks/REAL.md", "# Real\nTrạng thái: RUNNING\n")
        before = self.snapshot()
        code, data = self.call("status", "--demo")
        self.assertEqual(code, 0)
        self.assertEqual(data["source"]["kind"], "demo")
        self.assertEqual(data["counts"]["total"], 3)
        self.assertEqual(data["counts"]["review"], 1)
        self.assertEqual(data["tasks"][1]["owner"], "PO")
        self.assertEqual(before, self.snapshot())

    def test_empty_default_is_explicit_and_creates_nothing(self):
        self.put("tasks/TEMPLATE.md", "# Template\nTrạng thái: RUNNING\n")
        self.put("tasks/DEMO-001.md", "# Demo\nTrạng thái: RUNNING\n")
        before = self.snapshot()
        code, data = self.call()
        self.assertEqual((code, data["source"]["kind"], data["counts"]["total"]), (0, "empty", 0))
        self.assertEqual(data["tasks"], [])
        self.assertTrue(any("0 task thật" in warning for warning in data["warnings"]))
        self.assertEqual(before, self.snapshot())

    def test_task_heading_state_owner_controls_and_cutoff(self):
        self.put("tasks/T-1.md", "# \x1b[31mT-1 — Báo cáo\x1b[0m\n- **Trạng thái:** `DOING`\nOwner: Team\x07 A\nPhụ thuộc còn thiếu: duyệt\n")
        code, data = self.call()
        self.assertEqual(code, 0)
        self.assertEqual(data["source"]["kind"], "task-files")
        self.assertEqual(data["tasks"][0], {"id": "T-1", "title": "T-1 — Báo cáo", "state": "running", "detail": "duyệt", "owner": "Team A"})
        self.assertTrue(data["source"]["cutoff"].endswith("+00:00"))
        self.assertTrue(any("mtime" in warning for warning in data["warnings"]))

    def test_read_only_database_preserves_contents_mtime_and_schema(self):
        self.db([
            ("J1", "Work", "starting", "2026-12-01", "2026-12-02", "Running record"),
            ("J2", "Finish", "completed", "2026-12-01", "2026-12-03", "Done record"),
        ])
        self.put("tasks/IGNORED.md", "# Ignored\nTrạng thái: FAILED\n")
        before = self.snapshot()
        code, data = self.call()
        self.assertEqual(code, 0)
        self.assertEqual(data["source"]["kind"], "monitor")
        self.assertEqual(data["source"]["cutoff"], "2026-12-03")
        self.assertEqual(data["counts"]["total"], 2)
        self.assertEqual(data["counts"]["running"], 1)
        self.assertEqual(data["counts"]["done"], 1)
        self.assertEqual(before, self.snapshot())
        path = self.root / "tools/monitor/monitor-data/jobs.sqlite3"
        with sqlite3.connect(path) as connection:
            self.assertEqual(connection.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall(), [("jobs",)])

    def test_corrupt_database_fails_instead_of_falling_back(self):
        self.put("tools/monitor/monitor-data/jobs.sqlite3", "not sqlite")
        self.put("tasks/GOOD.md", "# Do not fall back\nTrạng thái: DONE\n")
        code, data = self.call()
        self.assertEqual(code, 1)
        self.assertEqual(set(data), {"error", "help"})
        self.assertIn("không chuyển", data["help"])

    def test_missing_jobs_schema_fails_instead_of_initializing(self):
        path = self.root / "tools/monitor/monitor-data/jobs.sqlite3"
        path.parent.mkdir(parents=True)
        with sqlite3.connect(path) as connection:
            connection.execute("CREATE TABLE unrelated(id TEXT)")
        before = self.snapshot()
        code, data = self.call()
        self.assertEqual(code, 1)
        self.assertIn("schema", data["error"])
        self.assertEqual(before, self.snapshot())

    def test_limit_does_not_truncate_aggregate_counts(self):
        values = ["running", "review", "blocked", "done", "planned", "failed", "superseded", "unexpected", "doing", "starting", "completed"]
        for index, value in enumerate(values):
            self.put("tasks/T%02d.md" % index, "# Task %s\nTrạng thái: %s\n" % (index, value))
        code, data = self.call("--limit", "2")
        self.assertEqual(code, 0)
        self.assertEqual(len(data["tasks"]), 2)
        self.assertEqual(data["counts"], {"total": 11, "running": 3, "review": 1, "blocked": 1, "done": 2, "planned": 1, "failed": 1, "other": 2})
        self.assertTrue(any("2/11" in warning and "--limit 11" in warning for warning in data["warnings"]))

    def test_invalid_arguments_fail_before_root_or_source_access(self):
        cases = [ ["--unknown"], ["--lim", "1"], ["--limit", "0"], ["--limit", "1001"], ["--limit", "x"], ["--format", "yaml"], ["bogus"], ["doctor", "--demo"], ["doctor", "--limit", "1"] ]
        for arguments in cases:
            with self.subTest(arguments=arguments), mock.patch.object(desk, "checked_root", side_effect=AssertionError("must not access root")):
                code, data = self.call(*arguments)
                self.assertEqual(code, 2)
                self.assertEqual(set(data), {"error", "help"})
                self.assertTrue(data["help"])

    @unittest.skipUnless(hasattr(os, "symlink"), "symlinks unavailable")
    def test_database_and_task_symlink_escape_are_rejected(self):
        outside = self.root / "outside"
        outside.mkdir()
        realroot = self.root / "workspace"
        realroot.mkdir()
        foreign = outside / "foreign.md"
        foreign.write_text("# Forbidden\nTrạng thái: RUNNING\n", encoding="utf-8")
        db_link = realroot / "tools/monitor/monitor-data/jobs.sqlite3"
        db_link.parent.mkdir(parents=True)
        db_link.symlink_to(foreign)
        self.root = realroot
        code, data = self.call()
        self.assertEqual(code, 1)
        self.assertIn("vượt khỏi", data["error"])
        db_link.unlink()
        (realroot / "tasks").mkdir()
        (realroot / "tasks/EVIL.md").symlink_to(foreign)
        code, data = self.call()
        self.assertEqual(code, 1)
        self.assertIn("vượt khỏi", data["error"])

    def test_doctor_checks_files_without_running_launcher(self):
        files = ["AGENTS.md", "context/BRIEF.md", "tools/desk/company_desk.py", ".claude/skills/company-orchestrator/SKILL.md"]
        files += [".claude/agents/%s.md" % role for role in ("planner", "implementer", "reviewer")]
        files += [".github/agents/%s.agent.md" % role for role in ("planner", "implementer", "reviewer")]
        for relative in files:
            self.put(relative, "placeholder")
        before = self.snapshot()
        with mock.patch.object(desk.shutil, "which", return_value=None):
            code, data = self.call("doctor")
        self.assertEqual(code, 0)
        self.assertEqual(data["checks"][-1]["state"], "absent-may-be-PS-function")
        self.assertEqual(data["needs_attention"], 1)
        self.assertEqual(data["capabilities"], desk.CAPABILITIES)
        self.assertEqual(before, self.snapshot())
        with mock.patch.object(desk.shutil, "which", return_value="/fake/claude-launcher"):
            code, data = self.call("doctor")
        self.assertEqual(data["checks"][-1]["state"], "found-but-unverified")
        self.assertEqual(data["capabilities"]["launcher"], "unverified")

    def test_toon_quotes_row_strings_and_has_definitive_empty_array(self):
        data = desk.status(self.root)
        text = desk.to_toon(data)
        self.assertIn("tasks[0]{id,title,state,owner}:", text)
        self.assertIn("total: 0", text)
        data["tasks"] = [{"id": "A,1", "title": 'A "quoted" title', "state": "review", "owner": "A\\B", "detail": "long"}]
        text = desk.to_toon(data)
        self.assertIn('"A,1","A \\"quoted\\" title","review","A\\\\B"', text)

    def test_version_flags_are_bare_and_need_no_workspace(self):
        for flag in ("--version", "-v", "-V"):
            result = subprocess.run([sys.executable, "-B", str(SCRIPT), flag], cwd=str(self.root), capture_output=True, text=True, check=False)
            self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "1.4.0\n", ""))

    def test_process_success_is_not_acceptance_done(self):
        path = self.db([
            ("J1", "Managed", "completed", "2026-12-01", "2026-12-02", "exit 0"),
            ("J2", "Manual", "completed", "2026-12-01", "2026-12-03", "Accepted"),
            ("J3", "Interrupted", "interrupted", "2026-12-01", "2026-12-03", "Check"),
        ])
        with sqlite3.connect(path) as connection:
            connection.execute("UPDATE jobs SET command='example' WHERE id='J1'")
        code, data = self.call()
        self.assertEqual(code, 0)
        self.assertEqual({task["id"]: task["state"] for task in data["tasks"]}, {"J1": "PROCESS_OK", "J2": "done", "J3": "other"})
        self.assertEqual(data["counts"]["done"], 1)
        self.assertEqual(data["counts"]["other"], 2)

    def test_subprocess_pipe_forces_utf8_even_with_legacy_encoding(self):
        self.put("tasks/VI.md", "# Việc tiếng Việt\nTrạng thái: REVIEW\n")
        env = dict(os.environ, PYTHONIOENCODING="cp1252", PYTHONDONTWRITEBYTECODE="1")
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), "--root", str(self.root), "--format", "json"], capture_output=True, env=env, check=False)
        self.assertEqual(result.returncode, 0)
        data = json.loads(result.stdout.decode("utf-8"))
        self.assertEqual(data["tasks"][0]["title"], "Việc tiếng Việt")

    def test_ops_defaults_to_ten_while_status_keeps_one_hundred(self):
        with mock.patch.object(desk.pm_ops, "operations", return_value={}) as operation:
            code, data = self.call("ops")
            self.assertEqual(code, 0)
            operation.assert_called_once_with(self.root, False, None, 10)
        with mock.patch.object(desk, "status", return_value={}) as status:
            code, data = self.call("status")
            self.assertEqual(code, 0)
            status.assert_called_once_with(self.root, False, 100)

    def test_ops_no_data_is_explicit_and_does_not_need_catalog(self):
        before = self.snapshot()
        code, data = self.call("ops", "--as-of", "2026-12-08")
        self.assertEqual(code, 0)
        self.assertFalse(data["setup"]["available"])
        self.assertEqual(data["setup"]["counts"]["verified"], 0)
        self.assertEqual(data["pm_items"]["source"]["kind"], "no-data")
        self.assertEqual(before, self.snapshot())
        text = desk.to_toon(data)
        self.assertIn("exceptions[0]{id,title,owner,due_date,reason}:", text)
        self.assertIn("verified: 0", text)

    def test_ops_invalid_flags_and_dates_fail_before_root_access(self):
        for arguments in (["ops", "--as-of", "2026-02-30"], ["ops", "--asof", "2026-12-08"], ["status", "--as-of", "2026-12-08"], ["doctor", "--as-of", "2026-12-08"], ["ops", "--limit", "0"], ["ops", "--unexpected"]):
            with self.subTest(arguments=arguments), mock.patch.object(desk, "checked_root", side_effect=AssertionError("must not access root")):
                code, data = self.call(*arguments)
                self.assertEqual(code, 2)
                self.assertEqual(set(data), {"error", "help"})

    def test_status_adds_setup_and_pm_summary_without_merging_job_counts(self):
        self.put("pm-operations/SETUP-CATALOG.json", json.dumps({"schema_version": 1, "version": "1.0", "target": {}, "items": [{"id": "role", "name": "Prepared role", "kind": "role", "required": True, "guide": "guide.md", "acceptance": "Manual runtime check"}]}))
        self.put("tasks/JOB.md", "# Separate job\nTrạng thái: RUNNING\n")
        code, data = self.call()
        self.assertEqual(code, 0)
        self.assertEqual(data["counts"]["total"], 1)
        self.assertEqual(data["operations"]["pm_items"]["counts"]["total"], 0)
        self.assertEqual(data["operations"]["setup"]["counts"]["verified"], 0)
        self.put("pm-operations/setup-state.local.json", '{"schema_version":1,"items":[{"id":"role","status":"VERIFIED"}]}')
        code, data = self.call()
        self.assertEqual(code, 1)
        self.assertIn("VERIFIED", data["error"])

    def test_ops_subprocess_stdout_utf8_no_import_cache_or_source_mutation(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        before = self.snapshot()
        result = subprocess.run([sys.executable, str(SCRIPT), "ops", "--root", str(self.root), "--format", "json", "--as-of", "2026-12-08"], capture_output=True, env=env, check=False)
        self.assertEqual(result.returncode, 0)
        data = json.loads(result.stdout.decode("utf-8"))
        self.assertIn("Chưa có", data["setup"]["label"])
        self.assertEqual(before, self.snapshot())


if __name__ == "__main__":
    unittest.main()
