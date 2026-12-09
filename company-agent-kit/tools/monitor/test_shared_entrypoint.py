#!/usr/bin/env python3
"""Integration tests in a temporary repository copy; never initialize the real DB."""
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[3]


class SharedEntrypointTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="shared monitor test ")
        self.addCleanup(self.temp.cleanup)
        # Exercise relocation, Unicode and spaces in both the tree and command cwd.
        self.root = Path(self.temp.name) / "Portable workspace tiếng Việt"
        shutil.copytree(
            REPO, self.root,
            ignore=shutil.ignore_patterns(
                ".git", "__pycache__", "*.pyc", "monitor-data", "preflight-report.json",
            ),
        )
        self.caller = self.root / "caller working dir"
        self.caller.mkdir()
        self.wrapper = self.root / "workday-toolkit/monitor/monitor.py"
        self.canonical = self.root / "company-agent-kit/tools/monitor/monitor.py"
        self.company = self.root / "company-agent-kit"
        self.db = self.canonical.parent / "monitor-data/jobs.sqlite3"
        self.env = dict(os.environ)
        for key in ("WORKDAY_MONITOR_HOME", "WORKDAY_MONITOR_NOTE", "WORKDAY_MONITOR_SERVICE_PATTERNS"):
            self.env.pop(key, None)
        self.env.update({"WORKDAY_MONITOR_NO_NOTE": "1", "PYTHONDONTWRITEBYTECODE": "1",
                         "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"})

    def cli(self, script, *args, code=0, env=None):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), *args], cwd=self.caller,
            env=self.env if env is None else env, capture_output=True, text=True,
            encoding="utf-8", errors="strict", timeout=20,
        )
        self.assertEqual(result.returncode, code, (args, result.stdout, result.stderr))
        return result.stdout

    def desk(self, env=None):
        return json.loads(self.cli(
            self.company / "tools/desk/company_desk.py", "status", "--root", str(self.company),
            "--format", "json", env=env,
        ))

    def assert_no_workday_db(self):
        self.assertFalse((self.wrapper.parent / "monitor-data").exists())
        self.assertEqual(list((self.root / "workday-toolkit").rglob("*.sqlite3")), [])

    def test_manual_record_is_shared_with_canonical_and_desk(self):
        self.cli(self.wrapper, "record", "--id", "SHARED-001", "--name", "Kiểm tra dùng chung",
                 "--reason", "Ghi từ entrypoint Workday")
        shown = self.cli(self.canonical, "show", "SHARED-001")
        self.assertIn('name: "Kiểm tra dùng chung"', shown)
        self.assertIn('state: "running"', shown)
        before = self.db.read_bytes()
        data = self.desk()
        self.assertEqual(data["source"]["kind"], "monitor")
        self.assertEqual(data["tasks"][0]["id"], "SHARED-001")
        self.assertEqual(data["tasks"][0]["state"], "running")
        self.assertEqual(before, self.db.read_bytes())
        self.assert_no_workday_db()

    def test_managed_workers_keep_cwd_unicode_and_exit_codes(self):
        script = self.caller / "task with spaces.py"
        script.write_text(
            "import pathlib, sys\n"
            "print('Kết quả tiếng Việt — chạy worker', flush=True)\n"
            "pathlib.Path(sys.argv[1]).write_text('Đúng thư mục gọi', encoding='utf-8')\n"
            "raise SystemExit(int(sys.argv[2]))\n", encoding="utf-8",
        )
        job_ids = []
        for exit_code in (0, 7):
            marker = "cwd marker %d.txt" % exit_code
            output = self.cli(self.wrapper, "start", "--name", "Worker tiếng Việt %d" % exit_code,
                              "--", sys.executable, script.name, marker, str(exit_code))
            job_id = json.loads(next(line[4:] for line in output.splitlines() if line.startswith("id: ")))
            job_ids.append(job_id)
            deadline = time.monotonic() + 15
            row = None
            while time.monotonic() < deadline:
                with sqlite3.connect(self.db) as connection:
                    row = connection.execute("SELECT state,exit_code,log_path FROM jobs WHERE id=?", (job_id,)).fetchone()
                if row and row[0] in ("completed", "failed"):
                    break
                time.sleep(0.05)
            self.assertEqual(row[:2], ("completed" if exit_code == 0 else "failed", exit_code))
            self.assertEqual((self.caller / marker).read_text(encoding="utf-8"), "Đúng thư mục gọi")
            self.assertIn("Kết quả tiếng Việt — chạy worker", self.cli(self.canonical, "log", job_id))
            self.assertIn("exit_code: %d" % exit_code, self.cli(self.wrapper, "show", job_id))
        states = {task["id"]: task["state"] for task in self.desk()["tasks"]}
        self.assertEqual([states[job_id] for job_id in job_ids], ["PROCESS_OK", "failed"])
        self.assert_no_workday_db()

    def test_home_override_is_shared_by_cli_but_desk_reads_default(self):
        self.cli(self.wrapper, "record", "--id", "DEFAULT", "--name", "Default DB", "--reason", "Mặc định")
        override = Path(self.temp.name) / "custom monitor home"
        env = {**self.env, "WORKDAY_MONITOR_HOME": str(override)}
        self.cli(self.wrapper, "record", "--id", "OVERRIDE", "--name", "Custom DB", "--reason", "DB riêng", env=env)
        self.assertIn('id: "OVERRIDE"', self.cli(self.canonical, "show", "OVERRIDE", env=env))
        self.cli(self.canonical, "show", "OVERRIDE", code=1)
        self.assertTrue((override / "jobs.sqlite3").is_file())
        self.assertEqual([task["id"] for task in self.desk(env=env)["tasks"]], ["DEFAULT"])
        with sqlite3.connect(self.db) as connection:
            self.assertEqual(connection.execute("SELECT id FROM jobs").fetchall(), [("DEFAULT",)])
        self.assert_no_workday_db()


if __name__ == "__main__":
    unittest.main()
