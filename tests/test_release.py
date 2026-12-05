"""0.4 分发版的验收测试（python -m unittest tests.test_release -v）。规范：plans/2026-11-30-release-final.md §2。"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import threading
import time
import tomllib
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import orch  # noqa: E402


class VersionTest(unittest.TestCase):
    def test_version_file(self):
        v = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(v, r"^\d+\.\d+\.\d+$")
        self.assertEqual(orch.APP_VERSION, v)


class DefaultConfigTest(unittest.TestCase):
    def setUp(self):
        self.cfg = tomllib.loads(orch.DEFAULT_AGENTS_TOML)

    def test_lanes(self):
        lanes = self.cfg["settings"]["lanes"]
        self.assertEqual(lanes["complex"], ["codex", "@commander"])
        self.assertEqual(lanes["simple"], ["codex", "deepseek"])
        self.assertEqual(lanes["research"], ["codex", "gemini+deepseek"])
        self.assertEqual(lanes["default"], ["codex", "@commander"])

    def test_no_stale_or_machine_specific(self):
        # 注释里可以提到怎么指定模型，真正生效的配置行里不能写死
        live = "\n".join(l for l in orch.DEFAULT_AGENTS_TOML.splitlines() if not l.lstrip().startswith("#"))
        for bad in ("gpt-6.2-sol", "--full-auto", "claude-opus-5", "D:/Agents", "model_provider"):
            self.assertNotIn(bad, live, bad)

    def test_colors_and_placeholders(self):
        ag = self.cfg["agents"]
        self.assertEqual(ag["codex"]["color"], "#C9C3F0")
        self.assertEqual(ag["deepseek"]["color"], "#3E6FDB")
        self.assertEqual(ag["gemini"]["color"], "#9B7BFF")
        self.assertIn("{builtin_dsh_patch}", ag["deepseek"]["cmd"])
        self.assertEqual(self.cfg["settings"]["skills_index"], "{builtin_skills}")

    def test_claude_section_current(self):
        for s in ("类型：复杂", "调研", "交还主控"):
            self.assertIn(s, orch.CLAUDE_SECTION, s)
        for bad in ("D:/Agents", "link-skills.ps1"):
            self.assertNotIn(bad, orch.CLAUDE_SECTION, bad)
        self.assertIn("类型：", orch.TASK_TEMPLATE)

    def test_claude_section_memory_is_commander_only_and_optional(self):
        sec = orch.CLAUDE_SECTION
        self.assertIn("### 记忆（Nowledge Mem，只有总指挥读写）", sec)
        # 没装就跳过；成员不碰记忆；私人信息不外带
        for s in ("直接跳过", "其他成员不读写记忆", "私人信息不进派活单", "memory_search", "memory_add"):
            self.assertIn(s, sec, s)
        self.assertLess(sec.index("### 记忆"), sec.index("### 规则"))
        root = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertIn("### 记忆（Nowledge Mem，只有总指挥读写）", root)

    def test_init_update_claude_refreshes_only_the_orch_section(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            stale = "# 我的项目\n\n自己写的说明\n\n<!-- orch:start -->\n旧版流程\n<!-- orch:end -->\n\n## 结尾的笔记\n"
            (root / "CLAUDE.md").write_text(stale, encoding="utf-8")
            orch.init_project(root)                       # 默认不动已有的那一段
            self.assertEqual((root / "CLAUDE.md").read_text(encoding="utf-8"), stale)
            made = orch.init_project(root, update_claude=True)
            text = (root / "CLAUDE.md").read_text(encoding="utf-8")
            self.assertTrue(any(m.startswith("CLAUDE.md") for m in made))
            self.assertNotIn("旧版流程", text)
            self.assertIn("### 记忆（Nowledge Mem", text)
            self.assertTrue(text.startswith("# 我的项目\n\n自己写的说明\n\n<!-- orch:start -->"))
            self.assertTrue(text.endswith("<!-- orch:end -->\n\n## 结尾的笔记\n"))
            self.assertEqual(text.count("<!-- orch:start -->"), 1)
            self.assertEqual(orch.init_project(root, update_claude=True), [])   # 已是最新就不再改

    def test_builtin_placeholders_expand(self):
        d = Path(tempfile.mkdtemp())
        (d / "agents.toml").write_text(orch.DEFAULT_AGENTS_TOML, encoding="utf-8")
        ctx = orch.Ctx(d)
        note = orch.skills_note(ctx, "做一个页面")
        if orch.resource_path("skills/README.md").is_file():
            self.assertIn("README.md", note)
            self.assertNotIn("{builtin_skills}", note)
        else:
            self.assertEqual(note, "")


class CliBlockTest(unittest.TestCase):
    def test_missing_cli_is_skipped(self):
        d = Path(tempfile.mkdtemp())
        (d / "agents.toml").write_text(
            '[agents.codex]\ncmd = ["definitely-not-installed-xyz"]\n'
            '[agents.deepseek]\ncmd = ["%s"]\n' % sys.executable.replace("\\", "/"), encoding="utf-8")
        ctx = orch.Ctx(d)
        self.assertIn("definitely-not-installed-xyz", orch.cli_block(ctx, "codex") or "")
        self.assertIsNone(orch.cli_block(ctx, "deepseek"))
        ag, rest, skipped = orch.pick_agent(ctx, ["codex", "deepseek"])
        self.assertEqual(ag, "deepseek")
        self.assertTrue(any("未安装" in s for s in skipped))
        self.assertEqual(orch.pick_agent(ctx, ["codex", "@commander"])[0], "@commander")


class ServerTest(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp())
        self.env = mock.patch.dict(os.environ, {"ORCH_APP_DIR": str(self.base / "app"), "ORCH_NO_DASHBOARD": "1"})
        self.env.start()
        self.proj = self.base / "p"
        self.proj.mkdir()
        (self.proj / "agents.toml").write_text('[agents.x]\ncmd = ["x"]\n', encoding="utf-8")
        self.state = orch.DashboardState(orch.Ctx(self.proj), mode="web")
        self.srv, self.port = orch.start_server(self.state, 0, strict=True)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.port}"

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.env.stop()

    def post(self, path, body=None, header=True):
        h = {"Content-Type": "application/json"}
        if header:
            h["X-Orch"] = "1"
        r = urllib.request.Request(self.url + path, data=json.dumps(body or {}).encode(), method="POST", headers=h)
        try:
            with urllib.request.urlopen(r, timeout=10) as res:
                return res.status, json.loads(res.read())
        except urllib.error.HTTPError as e:
            return e.code, None

    def test_selftest_runs_and_finishes(self):
        self.assertEqual(self.post("/api/selftest", header=False)[0], 403)
        code, j = self.post("/api/selftest")
        self.assertEqual(code, 200)
        rid = j["id"]
        ctx = orch.Ctx(self.proj)
        for _ in range(60):
            rec = ctx.load_run(rid)
            if rec["status"] not in orch.ACTIVE:
                break
            time.sleep(0.25)
        self.assertEqual(rec["agent"], "selftest")
        self.assertEqual(rec["status"], "done")
        self.assertIn("试音完成", (self.proj / rec["log"]).read_text(encoding="utf-8"))

    def test_demo_project(self):
        code, j = self.post("/api/projects/demo")
        self.assertEqual(code, 200)
        self.assertTrue(j["ok"])
        demo = Path(os.environ["ORCH_APP_DIR"]) / "demo-project"
        self.assertTrue((demo / "agents.toml").is_file())
        self.assertTrue((demo / "tasks" / "hello-orch.md").is_file())
        with urllib.request.urlopen(self.url + "/api/runs", timeout=5) as r:
            self.assertEqual(json.loads(r.read())["project"], "demo-project")

    def test_brand_routes(self):
        for bad in ("/assets/brand/../../orch.py", "/assets/brand/icon-999.png", "/assets/brand/raw/icon.png"):
            try:
                urllib.request.urlopen(self.url + bad, timeout=5)
                self.fail(bad)
            except urllib.error.HTTPError as e:
                self.assertEqual(e.code, 404, bad)
        ico = orch.resource_path("assets/brand/orch.ico")
        if ico.is_file():
            with urllib.request.urlopen(self.url + "/favicon.ico", timeout=5) as r:
                self.assertEqual(r.status, 200)


class RepoFilesTest(unittest.TestCase):
    def test_demo_template(self):
        d = ROOT / "templates" / "demo-project"
        self.assertTrue((d / "agents.toml").is_file())
        tomllib.loads((d / "agents.toml").read_text(encoding="utf-8"))
        self.assertIn("类型：简单", (d / "tasks" / "hello-orch.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
