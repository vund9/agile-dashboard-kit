#!/usr/bin/env python3
"""Integration tests for deterministic exports, using isolated temporary copies."""

import importlib.util
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


REPO = Path(__file__).resolve().parents[1]
GEMINI = Path("company-agent-kit/gemini-team")


class Textareas(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.roles = []
        self.current = None
        self.script_count = 0

    def handle_starttag(self, tag, attrs):
        if tag == "textarea":
            self.current = []
        if tag == "script":
            self.script_count += 1

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == "textarea" and self.current is not None:
            self.roles.append("".join(self.current))
            self.current = None


class RebuildExportsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="export-rebuild-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for relative in (
            "company-agent-kit/gemini-team", "company-agent-kit/.claude/agents",
            "company-agent-kit/.github/agents",
        ):
            shutil.copytree(REPO / relative, self.root / relative)
        # Explicit public source allowlist: never copy private setup/task state.
        for name in ("START-HERE-PM.md", "PM-CADENCE.md", "SETUP-CATALOG.json", "REPORT-TEMPLATES.md", "SOURCES.md"):
            source = REPO / "company-agent-kit/pm-operations" / name
            if source.exists():
                destination = self.root / "company-agent-kit/pm-operations" / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, destination)
        for name in ("README.md", "handoff-reference.md"):
            roo = Path("roo-architecture") / name
            (self.root / roo).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(REPO / roo, self.root / roo)
        visual_base = Path("roo-architecture")
        (self.root / visual_base).mkdir(parents=True, exist_ok=True)
        for name in ("observed-architecture.json", "custom-modes.example.json"):
            shutil.copy2(REPO / visual_base / name, self.root / visual_base / name)
        (self.root / "tools").mkdir()
        for name in ("rebuild_exports.py", "roo_visuals.py", "gemini_packets.py"):
            shutil.copy2(REPO / "tools" / name, self.root / "tools" / name)
        (self.root / "dashboard").mkdir()
        for name in ("data.json", "demo-data.js"):
            shutil.copy2(REPO / "dashboard" / name, self.root / "dashboard" / name)
        packet_meta = Path("gemini-input/PACKET-CATALOG.json")
        (self.root / packet_meta).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO / packet_meta, self.root / packet_meta)
        self.packets = json.loads((self.root / packet_meta).read_text(encoding="utf-8"))
        for relative in {entry["path"] for packet in self.packets["packets"] for entry in packet["sources"]}:
            destination = self.root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(REPO / relative, destination)
        pdf = Path(self.packets["existing_roo"]["pdf"])
        shutil.copy2(REPO / pdf, self.root / pdf)
        self.catalog = json.loads((self.root / GEMINI / "ROLE-CATALOG.json").read_text(encoding="utf-8"))
        self.expected_exports = len(self.catalog["roles"]) + 20
        self.invoke("--write", expect=0)

    def invoke(self, *args, expect=0):
        result = subprocess.run(
            [sys.executable, str(self.root / "tools/rebuild_exports.py"), *args, "--format", "json"],
            cwd=str(self.root), capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(result.returncode, expect, result.stdout + result.stderr)
        self.assertEqual(result.stderr, "")
        return json.loads(result.stdout)

    def snapshot(self):
        return {
            str(path.relative_to(self.root)): (path.read_bytes(), path.stat().st_mtime_ns)
            for path in self.root.rglob("*") if path.is_file()
        }

    def append(self, relative, text):
        path = self.root / relative
        with path.open("a", encoding="utf-8") as stream:
            stream.write(text)

    def test_no_arguments_check_detects_source_drift_without_writes(self):
        role = self.catalog["roles"][0]
        self.append(GEMINI / role["role_file"], "\nSource edit must remain visible.\n")
        before = self.snapshot()
        report = self.invoke(expect=1)
        self.assertEqual(report["mode"], "check")
        self.assertEqual(report["status"], "drift")
        self.assertEqual(report["checked"], self.expected_exports)
        self.assertEqual({row["path"] for row in report["files"]}, {
            (GEMINI / role["skill_file"]).as_posix(),
            (GEMINI / "index.html").as_posix(),
            (GEMINI / "GEMINI-TEAM-READ-FIRST.txt").as_posix(),
            "gemini-input/03-TEAM-BOOTSTRAPPING.txt",
        })
        self.assertEqual(self.snapshot(), before)

    def test_all_catalog_roles_roundtrip_to_skills_html_and_readfirst(self):
        for index, entry in enumerate(self.catalog["roles"]):
            self.append(GEMINI / entry["role_file"], '\nRole edit %d: <script> & </textarea> "quoted".\n' % index)
        report = self.invoke("--write")
        self.assertEqual(report["changed"], len(self.catalog["roles"]) + 7)
        parser = Textareas()
        parser.feed((self.root / GEMINI / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(len(parser.roles), len(self.catalog["roles"]))
        self.assertEqual(parser.script_count, 1, "Source role text must be HTML-escaped")
        combined = (self.root / GEMINI / "GEMINI-TEAM-READ-FIRST.txt").read_text(encoding="utf-8")
        for index, entry in enumerate(self.catalog["roles"]):
            source = (self.root / GEMINI / entry["role_file"]).read_text(encoding="utf-8")
            skill = (self.root / GEMINI / entry["skill_file"]).read_text(encoding="utf-8")
            self.assertEqual(parser.roles[index], source)
            self.assertIn(source, combined)
            body = skill.split("## Chỉ dẫn chuyên môn\n\n", 1)[1]
            # Check unchanged prose independently of the link rewriting implementation.
            pattern = r"(?<=\]\()[^)]*(?=\))"
            self.assertEqual(re.sub(pattern, "LINK", body).strip(), re.sub(pattern, "LINK", source).strip())
            original_links = re.findall(pattern, source)
            compiled_links = re.findall(pattern, body)
            self.assertEqual(len(original_links), len(compiled_links))
            for original, compiled in zip(original_links, compiled_links):
                parsed = urlsplit(original)
                if parsed.scheme or parsed.netloc or original.startswith(("#", "/")) or not parsed.path:
                    self.assertEqual(compiled, original)
                else:
                    target = urlsplit(compiled)
                    source_target = (self.root / GEMINI / entry["role_file"]).parent / unquote(parsed.path)
                    skill_target = (self.root / GEMINI / entry["skill_file"]).parent / unquote(target.path)
                    self.assertEqual(source_target.resolve(), skill_target.resolve())
                    self.assertTrue(skill_target.is_file(), "Generated link must resolve: " + compiled)
                    self.assertEqual((target.query, target.fragment), (parsed.query, parsed.fragment))
            self.assertIn("name: " + entry["skill_name"] + "\n", skill)
            self.assertIn(json.dumps(entry["description"], ensure_ascii=False), skill)
        before = self.snapshot()
        second = self.invoke("--write")
        self.assertEqual(second["changed"], 0)
        self.assertEqual(second["status"], "current")
        self.assertEqual(self.snapshot(), before, "No-op writes must preserve file mtimes")
        self.assertEqual(self.invoke("--check")["changed"], 0)

    def test_ops_skill_links_rebase_fragments_and_preserve_external_links(self):
        for filename in ("roles/10-mail-report.md", "roles/11-meeting-calendar.md"):
            self.append(GEMINI / filename,
                        '\n[Guide](../../pm-operations/START-HERE-PM.md?mode=read#section)\n'
                        '[Cadence](<../../pm-operations/PM-CADENCE.md#daily> "Cadence title")\n'
                        '[Source][reference]\n'
                        '[reference]: ../../pm-operations/SOURCES.md#official\n'
                        '[Site](https://example.test/a?b=1#c) [Anchor](#local) [Root](/root/page)\n')
        self.assertEqual(self.invoke("--write")["changed"], 5)
        for filename in ("roles/10-mail-report.md", "roles/11-meeting-calendar.md"):
            entry = next(role for role in self.catalog["roles"] if role["role_file"] == filename)
            source = (self.root / GEMINI / filename).read_text(encoding="utf-8")
            skill_path = self.root / GEMINI / entry["skill_file"]
            body = skill_path.read_text(encoding="utf-8").split("## Chỉ dẫn chuyên môn\n\n", 1)[1]
            self.assertIn('[Guide](../../../pm-operations/START-HERE-PM.md?mode=read#section)', body)
            self.assertIn('[Cadence](<../../../pm-operations/PM-CADENCE.md#daily> "Cadence title")', body)
            self.assertIn('[reference]: ../../../pm-operations/SOURCES.md#official', body)
            self.assertIn('[Site](https://example.test/a?b=1#c) [Anchor](#local) [Root](/root/page)', body)
            self.assertIn('[Guide](../../pm-operations/START-HERE-PM.md?mode=read#section)', source)
            # Resolve independently from each physical document location.
            self.assertEqual((skill_path.parent / '../../../pm-operations/START-HERE-PM.md').resolve(),
                             (self.root / 'company-agent-kit/pm-operations/START-HERE-PM.md').resolve())
            self.assertTrue((skill_path.parent / '../../../pm-operations/SOURCES.md').is_file())
        self.assertEqual(self.invoke("--write")["changed"], 0)

    def test_post_zip_guidance_is_derived_from_only_the_canonical_section(self):
        guide_path = self.root / GEMINI / "START-HERE-GEMINI-TEAM.md"
        guide = guide_path.read_text(encoding="utf-8")
        title = "## Sau khi tải ZIP: cài một lần, chọn vai khi dùng"
        marker = "Source-driven selection <script>fixture</script> **update**."
        guide = guide.replace(title + "\n", title + "\n\n" + marker + "\n", 1)
        guide += "\n## Outside export scope\nUNRELATED-GUIDE-SECTION-DO-NOT-EMBED\n"
        guide_path.write_text(guide, encoding="utf-8")
        before = self.snapshot()
        report = self.invoke("--check", expect=1)
        self.assertEqual(report["changed"], 3)
        self.assertEqual({item["path"] for item in report["files"]}, {
            (GEMINI / "index.html").as_posix(), (GEMINI / "GEMINI-TEAM-READ-FIRST.txt").as_posix(), "gemini-input/03-TEAM-BOOTSTRAPPING.txt",
        })
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.invoke("--write")["changed"], 3)
        page = (self.root / GEMINI / "index.html").read_text(encoding="utf-8")
        combined = (self.root / GEMINI / "GEMINI-TEAM-READ-FIRST.txt").read_text(encoding="utf-8")
        source_section = guide.split(title + "\n", 1)[1].split("\n## ", 1)[0].strip()
        self.assertIn(title + "\n\n" + source_section, combined)
        self.assertIn("Source-driven selection &lt;script&gt;fixture&lt;/script&gt; <strong>update</strong>.", page)
        self.assertIn('<section class="quick-start" id="after-zip">', page)
        self.assertIn('<h3>Lần đầu trên máy công ty</h3>', page)
        self.assertIn('<th>Bro cần làm gì?</th>', page)
        self.assertIn('href="HANDOFF-PACKET.txt"', page)
        for content in (page, combined):
            self.assertNotIn("UNRELATED-GUIDE-SECTION-DO-NOT-EMBED", content)
            self.assertIn("PowerShell Desk", content)
            self.assertIn("Với Gems:", content)
            self.assertIn("Với Skills:", content)
        parser = Textareas()
        parser.feed(page)
        self.assertEqual(parser.script_count, 1)
        self.assertEqual(self.invoke("--write")["changed"], 0)

    def test_catalog_metadata_drives_version_and_description(self):
        self.catalog["team_version"] = "2.7"
        self.catalog["date"] = "2028-02-29"
        self.catalog["roles"][0]["description"] = "Updated source metadata"
        path = self.root / GEMINI / "ROLE-CATALOG.json"
        path.write_text(json.dumps(self.catalog, ensure_ascii=False), encoding="utf-8")
        report = self.invoke("--write")
        self.assertEqual(report["changed"], 4)
        for name in ("index.html", "GEMINI-TEAM-READ-FIRST.txt"):
            content = (self.root / GEMINI / name).read_text(encoding="utf-8")
            self.assertIn("2.7", content)
            self.assertIn("29/02/2028", content)
        skill = (self.root / GEMINI / self.catalog["roles"][0]["skill_file"]).read_text(encoding="utf-8")
        self.assertIn("Updated source metadata", skill)

    def test_common_knowledge_and_handoff_flow_into_readfirst(self):
        for name in ("TEAM-KNOWLEDGE.txt", "HANDOFF-PACKET.txt"):
            self.append(GEMINI / name, "\nUpdated canonical " + name + "\n")
        report = self.invoke("--write")
        self.assertEqual(report["changed"], 8)
        combined = (self.root / GEMINI / "GEMINI-TEAM-READ-FIRST.txt").read_text(encoding="utf-8")
        self.assertIn("Updated canonical TEAM-KNOWLEDGE.txt", combined)
        self.assertIn("Updated canonical HANDOFF-PACKET.txt", combined)

    def test_catalog_groups_and_total_drive_html_and_readfirst(self):
        extra = {
            "label": "Extra operations role", "group": "work",
            "role_file": "roles/12-extra-operations.md",
            "skill_file": "skills/extra-operations/SKILL.md", "skill_name": "extra-operations",
            "description": "An additional operation chosen through the catalog",
        }
        self.catalog["roles"].append(extra)
        (self.root / GEMINI / extra["role_file"]).write_text("# Extra operations\nCanonical extra body.\n", encoding="utf-8")
        (self.root / GEMINI / "ROLE-CATALOG.json").write_text(json.dumps(self.catalog, ensure_ascii=False), encoding="utf-8")
        self.packets["packets"][2]["sources"].append({"path": (GEMINI / extra["role_file"]).as_posix()})
        (self.root / "gemini-input/PACKET-CATALOG.json").write_text(json.dumps(self.packets, ensure_ascii=False), encoding="utf-8")
        report = self.invoke("--write")
        self.assertEqual(report["checked"], self.expected_exports + 1)
        self.assertEqual(report["changed"], 5)
        total = len(self.catalog["roles"])
        work = sum(role["group"] == "work" for role in self.catalog["roles"])
        learning = sum(role["group"] == "learning" for role in self.catalog["roles"])
        page = (self.root / GEMINI / "index.html").read_text(encoding="utf-8")
        self.assertIn("%d vai trò" % total, page)
        self.assertIn("%d vai cho công việc PM/SM" % work, page)
        self.assertIn("%d mentor học tập" % learning, page)
        combined = (self.root / GEMINI / "GEMINI-TEAM-READ-FIRST.txt").read_text(encoding="utf-8")
        self.assertIn("%d vai công việc" % work, combined)
        self.assertIn("%d mentor học tập" % learning, combined)
        self.assertIn(extra["label"], combined)
        self.assertEqual(self.invoke("--check")["changed"], 0)

    def test_roo_architecture_is_derived_from_the_canonical_reference(self):
        path = self.root / "roo-architecture/README.md"
        source = path.read_text(encoding="utf-8")
        combined = (self.root / GEMINI / "GEMINI-TEAM-READ-FIRST.txt").read_text(encoding="utf-8")
        page = (self.root / GEMINI / "index.html").read_text(encoding="utf-8")
        self.assertIn(source, combined)
        self.assertIn('href="../../roo-architecture/README.md"', page)
        self.append("roo-architecture/README.md", "\nCanonical Roo architecture update fixture.\n")
        before = self.snapshot()
        report = self.invoke("--check", expect=1)
        self.assertEqual(report["changed"], 2)
        self.assertEqual({item["path"] for item in report["files"]}, {
            (GEMINI / "GEMINI-TEAM-READ-FIRST.txt").as_posix(),
            "roo-architecture/ROO-READ-FIRST-GEMINI.txt",
        })
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.invoke("--write")["changed"], 2)
        refreshed = (self.root / GEMINI / "GEMINI-TEAM-READ-FIRST.txt").read_text(encoding="utf-8")
        self.assertIn(path.read_text(encoding="utf-8"), refreshed)
        self.assertEqual(self.invoke("--check")["changed"], 0)

    def test_roo_single_file_is_self_contained_and_roo_only(self):
        base = self.root / "roo-architecture"
        text = (base / "ROO-READ-FIRST-GEMINI.txt").read_text(encoding="utf-8")
        custom = json.loads((base / "custom-modes.example.json").read_text(encoding="utf-8"))
        observed = json.loads((base / "observed-architecture.json").read_text(encoding="utf-8"))
        self.assertIn("Không cần đọc repo, folder", text)
        self.assertIn("Task engine", text)
        self.assertIn("project `.roomodes`", text)
        for mode in custom["customModes"]:
            self.assertIn(mode["customInstructions"], text)
        for item in observed["core_module_map"]:
            self.assertIn(item["module"], text)
        self.assertNotIn('"bridge_static_audit"', text)
        self.assertNotIn('"recorded_queue_metadata"', text)
        self.assertNotRegex(text, r'\]\((?!https?://)[^\n)]+\)')
        self.assertNotIn("Tải ZIP repo, giải nén", text)

    def test_roo_visuals_use_exact_source_facts_and_local_links(self):
        base = self.root / "roo-architecture"
        page = (base / "architecture-canvas.html").read_text(encoding="utf-8")
        data = json.loads(re.search(r'<script id="architecture-data" type="application/json">(.*?)</script>', page, re.S).group(1))
        observed = json.loads((base / "observed-architecture.json").read_text(encoding="utf-8"))
        custom = json.loads((base / "custom-modes.example.json").read_text(encoding="utf-8"))
        self.assertEqual(data["observed"], observed)
        self.assertEqual(data["custom"], custom)
        self.assertEqual(data["counts"], {"builtin": len(observed["builtin_modes"]),
                                          "custom": len(custom["customModes"])})
        for node in data["nodes"]:
            for fact in node["facts"]:
                value = observed
                for part in fact["path"].split("."):
                    value = value[int(part)] if isinstance(value, list) else value[part]
                self.assertEqual(fact["value"], value)
        nodes = {node["id"]: node for node in data["nodes"]}
        self.assertEqual(set(nodes), {"extension", "webview", "modes", "context", "roo", "provider", "tools", "workspace", "state"})
        self.assertTrue(all(node["state"] == "observed" for node in nodes.values()))
        self.assertEqual(sum(m["kind"] == "builtin" for m in data["modes"]), 5)
        self.assertEqual(sum(m["kind"] == "custom" for m in data["modes"]), 2)
        self.assertEqual(data["mode_switch_evidence"]["value"], observed["mode_profile_mapping"])
        self.assertEqual(data["mode_resolution_evidence"]["value"], observed["mode_resolution"])
        self.assertNotIn("BRIDGE NHẬN", page)
        self.assertNotIn("BRIDGE KHÔNG NHẬN", page)
        self.assertEqual(set(re.findall(r'data-view="([^"]+)"', page)), {"overview", "modes", "loop", "lifecycle"})
        self.assertNotRegex(page, r'<(?:script|link)[^>]+(?:src|href)=["\']https?://')
        self.assertNotIn("fetch(", page)
        for href in re.findall(r'<a href="([^"]+)"', page):
            self.assertFalse(urlsplit(href).scheme)
            self.assertTrue((base / unquote(urlsplit(href).path)).is_file(), href)
        svg = ET.fromstring((base / "architecture-overview.svg").read_text(encoding="utf-8"))
        svg_nodes = {g.attrib["data-node"]: g for g in svg.iter() if "data-node" in g.attrib}
        self.assertEqual(set(svg_nodes), set(nodes))
        self.assertTrue(all(float(t.attrib["font-size"]) >= 15 for t in svg.iter() if "font-size" in t.attrib))

    def test_roo_lifecycle_returns_child_result_to_parent(self):
        page = (self.root / "roo-architecture/architecture-canvas.html").read_text(encoding="utf-8")
        data = json.loads(re.search(r'<script id="architecture-data" type="application/json">(.*?)</script>', page, re.S).group(1))
        ids = {node["id"] for node in data["lifecycle_nodes"]}
        self.assertEqual(ids, {"parent", "delegate", "paused", "child", "completion", "reopen"})
        pairs = {tuple(edge[:2]) for edge in data["lifecycle_edges"]}
        for edge in (("parent", "delegate"), ("delegate", "paused"), ("paused", "child"),
                     ("child", "completion"), ("completion", "reopen"), ("reopen", "parent")):
            self.assertIn(edge, pairs)
        self.assertFalse(ids.intersection({"receiver", "queue", "dispatch", "running", "attention"}))
        self.assertTrue(any(node["label"] == "new_task" for node in data["lifecycle_nodes"]))
        self.assertIn('selected:\'reopen\'', page)
        self.assertEqual((self.root / "roo-architecture/README.md").is_file(), True)

    def test_roo_source_drift_is_read_only_and_rebuilds_all_derived_formats(self):
        base = self.root / "roo-architecture"
        path = base / "observed-architecture.json"
        source = json.loads(path.read_text(encoding="utf-8"))
        source["settings"]["apiModelId"] = "fixture/source-model"
        path.write_text(json.dumps(source, ensure_ascii=False), encoding="utf-8")
        before = self.snapshot()
        report = self.invoke("--check", expect=1)
        self.assertEqual({Path(item["path"]).name for item in report["files"]}, {
            "architecture-canvas.html", "architecture-overview.svg", "ROO-READ-FIRST-GEMINI.txt"})
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.invoke("--write")["changed"], 3)
        for name in ("architecture-canvas.html", "architecture-overview.svg", "ROO-READ-FIRST-GEMINI.txt"):
            self.assertIn("fixture/source-model", (base / name).read_text(encoding="utf-8"))
        self.assertEqual(self.invoke("--write")["changed"], 0)
        custom_path = base / "custom-modes.example.json"
        custom = json.loads(custom_path.read_text(encoding="utf-8"))
        custom["customModes"][0]["name"] = "Fixture custom mode title"
        custom_path.write_text(json.dumps(custom, ensure_ascii=False), encoding="utf-8")
        self.assertEqual(self.invoke("--check", expect=1)["changed"], 2)
        self.assertEqual(self.invoke("--write")["changed"], 2)
        self.assertIn("Fixture custom mode title", (base / "architecture-canvas.html").read_text(encoding="utf-8"))

    def test_roo_visual_build_requires_evidence_before_any_write(self):
        path = self.root / "roo-architecture/observed-architecture.json"
        source = json.loads(path.read_text(encoding="utf-8"))
        del source["core_module_map"]
        path.write_text(json.dumps(source, ensure_ascii=False), encoding="utf-8")
        before = self.snapshot()
        report = self.invoke("--write", expect=1)
        self.assertIn("required evidence", report["error"])
        self.assertIn("core_module_map", report["error"])
        self.assertEqual(self.snapshot(), before)

    def test_pm_operations_canonical_documents_are_included_when_present(self):
        folder = self.root / "company-agent-kit/pm-operations"
        folder.mkdir(parents=True, exist_ok=True)
        names = ("START-HERE-PM.md", "PM-CADENCE.md")
        for name in names:
            path = folder / name
            with path.open("a", encoding="utf-8") as stream:
                stream.write("\nUnique canonical operations content: " + name + "\n")
        before = self.snapshot()
        self.assertEqual(self.invoke("--check", expect=1)["mode"], "check")
        self.assertEqual(self.snapshot(), before)
        report = self.invoke("--write")
        self.assertEqual(report["changed"], 3)
        combined = (self.root / GEMINI / "GEMINI-TEAM-READ-FIRST.txt").read_text(encoding="utf-8")
        page = (self.root / GEMINI / "index.html").read_text(encoding="utf-8")
        for name in names:
            self.assertIn((folder / name).read_text(encoding="utf-8"), combined)
            self.assertIn('href="../pm-operations/' + name + '"', page)
        self.assertIn("PM/SM", combined)
        self.assertIn("Microsoft 365", page)
        self.assertEqual(self.invoke("--write")["changed"], 0)

    def test_static_setup_catalog_included_and_private_state_never_read_or_exported(self):
        # These secrets are synthetic fixtures in this test's temporary workspace.
        folder = self.root / "company-agent-kit/pm-operations"
        for name in ("setup-state.local.json", "tasks.local.csv"):
            (folder / name).write_text("PRIVATE-FIXTURE-NEVER-EXPORT-" + name, encoding="utf-8")
        spec = importlib.util.spec_from_file_location("rebuild_export_fixture", self.root / "tools/rebuild_exports.py")
        module = importlib.util.module_from_spec(spec)
        with patch.object(sys, "path", [str(self.root / "tools")] + sys.path):
            spec.loader.exec_module(module)
        original_read_text, original_read_bytes = Path.read_text, Path.read_bytes
        forbidden = {"setup-state.local.json", "tasks.local.csv"}

        def guarded_text(path, *args, **kwargs):
            self.assertNotIn(path.name, forbidden, "Generator must never read private source files")
            return original_read_text(path, *args, **kwargs)

        def guarded_bytes(path, *args, **kwargs):
            self.assertNotIn(path.name, forbidden, "Generator must never read private source files")
            return original_read_bytes(path, *args, **kwargs)

        with patch.object(Path, "read_text", guarded_text), patch.object(Path, "read_bytes", guarded_bytes):
            exports = module.build_exports(self.root)
        combined = exports[(GEMINI / "GEMINI-TEAM-READ-FIRST.txt").as_posix()].decode("utf-8")
        catalog_path = folder / "SETUP-CATALOG.json"
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        required = sum(item["required"] for item in catalog["items"])
        self.assertIn("%d mục khai báo; %d mục thiết yếu" % (len(catalog["items"]), required), combined)
        self.assertIn("File này chưa xác minh mục nào đã cài", combined)
        self.assertLess(combined.index("=== DANH MỤC CÀI ĐẶT TĨNH ==="), combined.index("=== VAI TRÒ:"))
        for item in catalog["items"]:
            expected = " | ".join(json.dumps(item[key], ensure_ascii=False)
                                  for key in ("id", "name", "required", "acceptance"))
            self.assertIn(expected, combined)
        self.assertTrue(all(b"PRIVATE-FIXTURE-NEVER-EXPORT" not in content for content in exports.values()))
        extra = dict(catalog["items"][0], id="extra-static-setup", name="Additional static setup", required=False)
        catalog["items"].append(extra)
        catalog_path.write_text(json.dumps(catalog, ensure_ascii=False), encoding="utf-8")
        report = self.invoke("--check", expect=1)
        self.assertEqual(report["changed"], 3)
        self.assertIn((GEMINI / "GEMINI-TEAM-READ-FIRST.txt").as_posix(), {row["path"] for row in report["files"]})
        self.assertEqual(self.invoke("--write")["changed"], 3)
        refreshed = (self.root / GEMINI / "GEMINI-TEAM-READ-FIRST.txt").read_text(encoding="utf-8")
        self.assertIn("%d mục khai báo; %d mục thiết yếu" % (len(catalog["items"]), required), refreshed)
        self.assertNotIn("PRIVATE-FIXTURE-NEVER-EXPORT", refreshed)
        self.assertEqual(self.invoke("--check")["changed"], 0)

    def test_packets_require_their_declared_operations_documents(self):
        path = self.root / "company-agent-kit/pm-operations/START-HERE-PM.md"
        path.unlink()
        before = self.snapshot()
        report = self.invoke("--write", expect=1)
        self.assertIn("START-HERE-PM.md", report["error"])
        self.assertEqual(self.snapshot(), before)

    def test_catalog_rejects_unknown_role_groups(self):
        self.catalog["roles"][0]["group"] = "unsupported"
        (self.root / GEMINI / "ROLE-CATALOG.json").write_text(json.dumps(self.catalog), encoding="utf-8")
        before = self.snapshot()
        self.assertIn("group", self.invoke("--write", expect=1)["error"])
        self.assertEqual(self.snapshot(), before)

    def test_native_copilot_adapters_preserve_body_and_remove_model(self):
        for name in ("implementer", "planner", "reviewer"):
            relative = Path("company-agent-kit/.claude/agents") / (name + ".md")
            self.append(relative, "\nNew canonical role body " + name + ".\n")
        report = self.invoke("--write")
        self.assertEqual(report["changed"], 4)
        for name in ("implementer", "planner", "reviewer"):
            source = (self.root / "company-agent-kit/.claude/agents" / (name + ".md")).read_text(encoding="utf-8")
            target = (self.root / "company-agent-kit/.github/agents" / (name + ".agent.md")).read_text(encoding="utf-8")
            source_header, source_body = source.split("\n---\n", 1)
            target_header, target_body = target.split("\n---\n", 1)
            self.assertEqual(source_body, target_body)
            self.assertNotIn("model:", target_header)
            self.assertEqual({line.split(":", 1)[0] for line in target_header.splitlines()[1:]}, {"name", "description"})

    def test_all_topic_packets_include_declared_sources_hashes_and_resolved_links(self):
        self.assertEqual(len(self.packets["packets"]), 10)
        for packet in self.packets["packets"]:
            text = (self.root / "gemini-input" / packet["file"]).read_text(encoding="utf-8")
            self.assertTrue(text.startswith("GEMINI — ĐỌC VÀ BẮT ĐẦU TỪ ĐÂY\n"))
            opening = text.split("\n\n", 1)[0]
            self.assertIn(packet["mission"], opening)
            self.assertIn(packet["first_action"], opening)
            self.assertIn("Phản hồi đầu tối đa 120 từ", opening)
            if packet["mode"] == "mentor":
                self.assertNotIn("20–80", opening)
            self.assertIn(packet["scope"], text)
            self.assertIn(packet["source_cutoff"], text)
            self.assertIn("không phải ngày xác minh lại nguồn", text)
            self.assertNotRegex(text, r"\]\((?!https?://|mailto:)[^)]+\)")
            self.assertNotRegex(text, r"/Users/|/home/|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
            for number, entry in enumerate(packet["sources"], 1):
                marker = "S" + str(number).zfill(2)
                raw = (self.root / entry["path"]).read_bytes()
                self.assertIn("<<< FILE " + marker + ": " + entry["path"] + " >>>", text)
                self.assertIn("<<< END FILE " + marker + " >>>", text)
                self.assertIn(entry["path"] + " | sha256=" + hashlib.sha256(raw).hexdigest(), text)
        index = (self.root / "GEMINI-ONE-FILE-CATALOG.md").read_text(encoding="utf-8")
        for href in re.findall(r"\]\(([^)]+)\)", index):
            self.assertFalse(urlsplit(href).scheme)
            self.assertTrue((self.root / href).is_file(), href)
        self.assertIn(self.packets["existing_roo"]["text"], index)
        self.assertFalse(any("roo" in p.name.lower() for p in (self.root / "gemini-input").glob("*.txt")))

    def test_packets_keep_role_selection_and_mentor_case_boundaries(self):
        team = (self.root / "gemini-input/03-TEAM-BOOTSTRAPPING.txt").read_text(encoding="utf-8")
        self.assertIn("THƯ VIỆN đủ 11 vai", team)
        self.assertIn("REFERENCE ONLY", team)
        self.assertIn("Bản TXT đang đọc đã nhúng cấu trúc đội", team)
        self.assertNotRegex(team, r"dùng \*\*GEMINI-TEAM-READ-FIRST\.txt\*\* trong thư mục này")
        infra = (self.root / "gemini-input/04-WINDOWS-VSCODE-ORCHESTRATION.txt").read_text(encoding="utf-8")
        self.assertNotIn("Gemini web đọc gemini-team/START-HERE-GEMINI-TEAM.md", infra)
        self.assertNotIn("Gemini web dùng gemini-team/START-HERE-GEMINI-TEAM.md", infra)
        self.assertIn("tùy chọn ngoài phạm vi đọc packet Windows này", infra)
        for entry in self.catalog["roles"]:
            self.assertIn("<<< FILE ", team)
            self.assertIn((GEMINI / entry["role_file"]).as_posix() + " >>>", team)
        for packet in self.packets["packets"]:
            if packet["mode"] != "mentor":
                continue
            text = (self.root / "gemini-input" / packet["file"]).read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"(?m)^([0-9]{2}) MENTOR [^\n]+$", text), [packet["id"]])
            self.assertNotIn("01 ĐIỀU PHỐI", text)
            self.assertIn("HỒ SƠ HỌC", text)
            self.assertIn("NHẬT KÝ LỖI / CÂU SAI — MẪU TRỐNG", text)
            self.assertIn("không phải giáo trình trọn bộ", text)
        japanese = (self.root / "gemini-input/07-JAPANESE-MENTOR.txt").read_text(encoding="utf-8")
        self.assertNotIn("Yesterday I discuss", japanese)
        pricing = (self.root / "gemini-input/10-AI-TM-PRICING.txt").read_text(encoding="utf-8")
        self.assertIn("TXT tĩnh, không có calculator tương tác/JavaScript", pricing)
        self.assertNotIn("calculator đầy đủ", pricing.split("DANH MỤC NGUỒN ĐÃ NHÚNG", 1)[0])
        for name in ("Mau-goi-viec.csv", "Mau-timesheet.csv", "Mau-blocker.csv", "Mau-chi-phi-thang.csv"):
            self.assertIn(name, pricing)

    def test_workday_packet_uses_embedded_input_and_states_runtime_boundary(self):
        text = (self.root / "gemini-input/05-MONITOR-WORKDAY.txt").read_text(encoding="utf-8")
        fixture = (self.root / "workday-toolkit/morning/fixtures/day-input.json").read_text(encoding="utf-8").strip()
        self.assertIn(fixture, text)
        self.assertIn("source_id", text)
        self.assertIn("evidence_id", text)
        self.assertNotIn("xin đúng morning/spec/PRODUCT.txt", text)
        self.assertNotIn("PROGRESS.json", text)
        self.assertNotIn("Cần toàn bộ repo.", text)
        self.assertIn("code, DB và process không nằm trong packet", text)
        self.assertIn("Không có active job/nhắc nền được bật", text)

    def test_topic_source_drift_updates_only_its_packet_and_is_read_only(self):
        path = self.root / "knowledge/examples/work-items.csv"
        self.append(path.relative_to(self.root), "\n# source-drift-fixture\n")
        before = self.snapshot()
        result = self.invoke("--check", expect=1)
        self.assertEqual([item["path"] for item in result["files"]], ["gemini-input/01-AGILE-DASHBOARD.txt"])
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.invoke("--write")["changed"], 1)
        text = (self.root / "gemini-input/01-AGILE-DASHBOARD.txt").read_text(encoding="utf-8")
        self.assertIn("source-drift-fixture", text)
        self.assertEqual(self.invoke("--write")["changed"], 0)

    def test_packet_allowlist_rejects_private_and_escaping_paths_before_read(self):
        private = self.root / "company-agent-kit/pm-operations/setup-state.local.json"
        private.write_text("PRIVATE-PACKET-FIXTURE-NEVER-READ", encoding="utf-8")
        meta = self.root / "gemini-input/PACKET-CATALOG.json"
        catalog = json.loads(meta.read_text(encoding="utf-8"))
        catalog["packets"][0]["sources"].append({"path": private.relative_to(self.root).as_posix()})
        meta.write_text(json.dumps(catalog), encoding="utf-8")
        before = self.snapshot()
        result = self.invoke("--write", expect=1)
        self.assertIn("not an allowed public", result["error"])
        self.assertEqual(self.snapshot(), before)
        catalog["packets"][0]["sources"][-1]["path"] = "../outside.json"
        meta.write_text(json.dumps(catalog), encoding="utf-8")
        before = self.snapshot()
        self.assertIn("Unsafe packet path", self.invoke("--write", expect=1)["error"])
        self.assertEqual(self.snapshot(), before)

    def test_dashboard_payload_is_the_same_json_value(self):
        path = self.root / "dashboard/data.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["test_case"] = {"nested": [False, None, 1.25, "Việt Nam"], "network": "none"}
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        self.assertEqual(self.invoke("--write")["changed"], 1)
        js = (self.root / "dashboard/demo-data.js").read_text(encoding="utf-8")
        self.assertEqual(json.loads(js.split("window.DEMO_DATA = ", 1)[1].removesuffix(";\n")), data)
        self.assertNotIn("fetch(", js)

    def test_unknown_or_conflicting_arguments_are_usage_errors(self):
        for args in (("--unknown-option",), ("--check", "--write"), ("--format", "yaml"), ("unexpected",)):
            with self.subTest(args=args):
                before = self.snapshot()
                result = self.invoke(*args, expect=2)
                self.assertIn("error", result)
                self.assertIn("--check", result["help"])
                self.assertEqual(self.snapshot(), before)

    def test_failure_planning_write_never_touches_existing_exports(self):
        self.append(GEMINI / self.catalog["roles"][0]["role_file"], "\nWould change the exports.\n")
        (self.root / "dashboard/data.json").write_text("invalid json", encoding="utf-8")
        before = self.snapshot()
        report = self.invoke("--write", expect=1)
        self.assertIn("data.json", report["error"])
        self.assertEqual(self.snapshot(), before)

    def test_catalog_cannot_escape_owned_source_directories(self):
        self.catalog["roles"][0]["role_file"] = "../../outside.md"
        (self.root / GEMINI / "ROLE-CATALOG.json").write_text(json.dumps(self.catalog), encoding="utf-8")
        before = self.snapshot()
        self.assertIn("error", self.invoke("--write", expect=1))
        self.assertEqual(self.snapshot(), before)

    def test_version_fast_path_needs_no_repository_sources(self):
        with tempfile.TemporaryDirectory(prefix="export-version-test-") as folder:
            script = Path(folder) / "rebuild_exports.py"
            shutil.copy2(self.root / "tools/rebuild_exports.py", script)
            for flag in ("--version", "-v", "-V"):
                result = subprocess.run([sys.executable, str(script), flag], capture_output=True, text=True, check=False)
                self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "1.1.1\n", ""))

    def test_toon_and_json_report_the_same_counts(self):
        result = subprocess.run([sys.executable, str(self.root / "tools/rebuild_exports.py")],
                                capture_output=True, text=True, check=False, cwd=str(self.root))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertIn("checked: %d\nchanged: 0\n" % self.expected_exports, result.stdout)
        self.assertIn('status: "current"', result.stdout)


if __name__ == "__main__":
    unittest.main()
