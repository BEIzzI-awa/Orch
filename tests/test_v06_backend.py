"""orch 0.6 后端验收：安装中心、PATH 刷新、自动选模型（规范：plans/2026-12-06-v06-spec.md §2.1 §3）。"""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import orch  # noqa: E402

AGENTS_TOML = """\
[settings]
commander = "claude"

[agents.claude]
label = "Claude"
cmd = ["claude", "-p"]

[agents.codex]
label = "ChatGPT (Codex)"
cmd = ["codex", "exec", "-m", "gpt-6.2-sol", "-c", "model_reasoning_effort=\\"high\\"", "-s", "workspace-write", "-"]

[agents.gemini]
label = "Gemini"
cmd = ["agy", "-p", "Read the file {prompt_file} and carry out the task described in it."]

[agents.deepseek]
label = "DeepSeek"
cmd = ["dsh", "--profile", "headless", "Read the file {prompt_file}"]

[agents.custom]
label = "Custom"
cmd = ["codex", "exec", "-"]

[agents.custom.tiers]
light = ["-m", "tiny"]
heavy = ["-m", "huge"]
"""


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "agents.toml").write_text(AGENTS_TOML, encoding="utf-8")
        self.ctx = orch.Ctx(self.tmp)
        self.addCleanup(shutil.rmtree, self.tmp, True)
        env = mock.patch.dict(os.environ, {"ORCH_APP_DIR": str(self.tmp / "app")})
        env.start()
        self.addCleanup(env.stop)


# ───────────── 设置 ─────────────

class TestSettings(unittest.TestCase):
    def test_defaults(self):
        self.assertIs(orch._SETTING_DEFAULTS["auto_model"], False)
        self.assertEqual(orch._SETTING_DEFAULTS["theme"], "twilight")
        self.assertEqual(orch._SETTING_DEFAULTS["starfield"], "dynamic")

    def test_validation(self):
        self.assertTrue(orch._valid_setting("auto_model", True))
        self.assertFalse(orch._valid_setting("auto_model", "yes"))
        self.assertTrue(orch._valid_setting("theme", "lumen"))
        self.assertFalse(orch._valid_setting("theme", "neon"))
        for v in ("dynamic", "static", "off"):
            self.assertTrue(orch._valid_setting("starfield", v))
        self.assertFalse(orch._valid_setting("starfield", "fast"))


# ───────────── 档位解析与命令改写 ─────────────

class TestTier(unittest.TestCase):
    def test_parse(self):
        cases = {"档位：轻": "light", "档位: 中": "standard", "档位：标准": "standard", "档位：重": "heavy",
                 "规模：轻": "light", "档位：small": "light", "档位：medium": "standard", "档位：large": "heavy",
                 "档位：heavy": "heavy", "档位 ： light": "light"}
        for line, want in cases.items():
            with self.subTest(line=line):
                self.assertEqual(orch.task_tier(f"# 单子\n\n类型：简单\n{line}   <!-- 注释 -->\n\n## 背景\n"), want)
        self.assertIsNone(orch.task_tier("# 单子\n类型：简单\n"))
        self.assertIsNone(orch.task_tier("档位：超大"))

    def test_apply_codex_replaces_effort(self):
        cmd = ["codex", "exec", "-m", "gpt-6.2-sol", "-c", 'model_reasoning_effort="high"', "-s", "workspace-write", "-"]
        args = orch.tier_args({"cmd": cmd}, "light")
        self.assertEqual(args, ["-c", 'model_reasoning_effort="low"'])
        out = orch.apply_tier(cmd, args)
        self.assertEqual(out[:2], ["codex", "exec"])
        self.assertIn('model_reasoning_effort="low"', out)
        self.assertNotIn('model_reasoning_effort="high"', out)
        self.assertEqual(out[-1], "-")
        self.assertIn("gpt-6.2-sol", out)              # 档位只换推理强度，不动模型
        self.assertEqual(cmd[5], 'model_reasoning_effort="high"')  # 不改原列表

    def test_apply_claude_model_and_effort(self):
        cmd = ["claude", "-p", "--model", "claude-opus-5", "--effort", "medium", "--tools", "Read"]
        out = orch.apply_tier(cmd, orch.tier_args({"cmd": cmd}, "light"))
        self.assertEqual(out[0], "claude")
        self.assertEqual(out.count("--model"), 1)
        self.assertEqual(out[out.index("--model") + 1], "haiku")
        self.assertEqual(out.count("--effort"), 1)
        self.assertEqual(out[out.index("--effort") + 1], "low")
        self.assertNotIn("claude-opus-5", out)
        self.assertIn("--tools", out)

    def test_m_and_model_are_same_flag(self):
        out = orch.apply_tier(["codex", "exec", "-m", "old", "-"], ["--model", "new"])
        self.assertNotIn("old", out)
        self.assertNotIn("-m", out)
        self.assertEqual(out[:2], ["codex", "exec"])

    def test_agy_and_dsh(self):
        agy = ["agy", "-p", "Read the file x"]
        self.assertEqual(orch.tier_args({"cmd": agy}, "heavy"), ["--effort", "high"])
        out = orch.apply_tier(agy, ["--effort", "high"])
        self.assertEqual(out[0], "agy")
        self.assertEqual(out[-1], "Read the file x")
        self.assertEqual(orch.tier_args({"cmd": ["dsh", "--profile", "headless"]}, "light"), [])

    def test_agents_toml_overrides(self):
        ag = {"cmd": ["codex", "exec", "-"], "tiers": {"light": ["-m", "tiny"], "heavy": ["-m", "huge"]}}
        self.assertEqual(orch.tier_args(ag, "light"), ["-m", "tiny"])
        self.assertEqual(orch.tier_args(ag, "standard"), [])   # 覆盖表里没有这一档：不换

    def test_empty_args_is_identity(self):
        cmd = ["codex", "exec", "-"]
        out = orch.apply_tier(cmd, [])
        self.assertEqual(out, cmd)
        self.assertIsNot(out, cmd)


class TestEscalation(Base):
    def setUp(self):
        super().setUp()
        tiers = {tier: ["-X", f"orch_tier={tier}"] for tier in orch.TIERS}
        self.ctx.agents()["codex"]["tiers"] = tiers
        self.ctx.cfg["settings"]["lanes"] = {"simple": ["codex", "deepseek"]}
        orch.AppState().update_settings({"auto_model": True})

    def dispatch(self, script, tier="轻", *, to="codex"):
        self.ctx.agents()["codex"]["cmd"] = [sys.executable, "-c", script]
        task = self.tmp / "job.md"
        task.write_text(f"# 升档验收\n类型：简单\n档位：{tier}\n", encoding="utf-8")
        args = SimpleNamespace(task=str(task), to=to, lane=None, fg=True)
        ids = []

        def launch(ctx, rec, bg):
            ids.append(rec["id"])
            return orch.execute(ctx, rec["id"], echo=False)

        with mock.patch.object(orch, "launch", launch), self.assertRaises(SystemExit) as result:
            orch.cmd_dispatch(self.ctx, args)
        return result.exception.code, self.ctx.load_run(ids[0])

    def assert_escalated(self, old):
        new = self.ctx.load_run(old["escalated_to"])
        self.assertEqual(old["tier"], "light")
        self.assertEqual(new["tier"], "standard")
        self.assertEqual(new["tier_from"], "light")
        self.assertEqual(new["agent"], old["agent"])
        self.assertEqual(new["task"], old["task"])
        self.assertNotIn("escalated_to", new)
        self.assertEqual(len(self.ctx.list_runs()), 2)
        return new

    def test_failure_escalates_and_wait_follows(self):
        code, old = self.dispatch("import sys; sys.exit(sys._xoptions['orch_tier'] == 'light')")
        self.assertEqual(code, 0)
        self.assertEqual(old["status"], "failed")
        new = self.assert_escalated(old)
        self.assertEqual(new["status"], "done")
        with mock.patch.object(orch, "print_result") as result, self.assertRaises(SystemExit) as waited:
            orch.cmd_wait(self.ctx, SimpleNamespace(ids=[old["id"]], timeout=5))
        self.assertEqual(waited.exception.code, 0)
        self.assertEqual(result.call_args.args[1]["id"], new["id"])

    def test_blocked_receipt_escalates_and_preserves_both_receipts(self):
        script = (
            "import json,pathlib,sys; "
            "p=pathlib.Path('receipts/job.json'); p.parent.mkdir(exist_ok=True); "
            "p.write_text(json.dumps({'status': 'blocked' if sys._xoptions['orch_tier'] == 'light' else 'done'}))"
        )
        code, old = self.dispatch(script)
        self.assertEqual(code, 0)
        self.assertEqual(old["receipt_status"], "blocked")
        new = self.assert_escalated(old)
        self.assertEqual(new["receipt_status"], "done")
        self.assertEqual(json.loads((self.tmp / old["receipt"]).read_text())["status"], "blocked")

    def test_second_failure_does_not_escalate_again(self):
        _, old = self.dispatch("raise SystemExit(1)")
        self.assertEqual(self.assert_escalated(old)["status"], "failed")

    def test_heavy_does_not_escalate(self):
        code, run = self.dispatch("raise SystemExit(1)", "重")
        self.assertEqual(code, 1)
        self.assertEqual(run["tier"], "heavy")
        self.assertNotIn("escalated_to", run)

    def test_switch_off_uses_original_command_and_does_not_escalate(self):
        orch.AppState().update_settings({"auto_model": False})
        code, run = self.dispatch("import sys; assert 'orch_tier' not in sys._xoptions; raise SystemExit(2)")
        self.assertEqual(code, 2)
        self.assertNotIn("tier", run)
        self.assertNotIn("tier_args", run)
        self.assertNotIn("escalated_to", run)

    def test_quota_handoff_takes_precedence(self):
        self.ctx.agents()["deepseek"]["cmd"] = [sys.executable, "-c", "pass"]
        code, old = self.dispatch("print(\"You've hit your usage limit\"); raise SystemExit(1)", to=None)
        self.assertEqual(code, 0)
        self.assertEqual(old["handed_to_agent"], "deepseek")
        self.assertNotIn("escalated_to", old)
        self.assertEqual(self.ctx.load_run(old["handed_to"])["agent"], "deepseek")
        self.assertEqual(len(self.ctx.list_runs()), 2)


# ───────────── PATH 刷新与安装表 ─────────────

class TestInstallers(Base):
    def test_table(self):
        self.assertEqual(set(orch.INSTALLERS), {"node", "git", "claude", "codex", "agy", "dsh"})
        self.assertEqual(orch.INSTALLERS["claude"]["deps"], ["node"])
        self.assertEqual(orch.INSTALLERS["codex"]["deps"], ["node"])
        self.assertEqual(orch.INSTALLERS["dsh"]["mode"], "page")
        self.assertTrue(orch.INSTALLERS["dsh"]["url"].startswith("https://"))
        for kind, spec in orch.INSTALLERS.items():
            self.assertIn(spec["group"], ("base", "agent"), kind)
            if spec["mode"] == "script":
                self.assertTrue(spec["script"].strip(), kind)
        self.assertIn("@anthropic-ai/claude-code", orch.INSTALLERS["claude"]["script"])
        self.assertIn("@openai/codex", orch.INSTALLERS["codex"]["script"])

    def test_refresh_path_noop_off_windows(self):
        with mock.patch.object(orch.os, "name", "posix"), mock.patch.dict(orch.os.environ, {"PATH": "/a"}):
            orch.refresh_path()
            self.assertEqual(orch.os.environ["PATH"], "/a")

    def test_tools_report(self):
        installed = {"git", "codex", "node"}
        which = lambda name, *a, **k: f"/fake/{name}" if name in installed else None  # noqa: E731
        with mock.patch.object(orch.shutil, "which", which), \
             mock.patch.object(orch, "refresh_path", lambda: None), \
             mock.patch.object(orch, "_probe", lambda args, timeout=5.0: (0, "v1.2.3\n")):
            tools = {t["id"]: t for t in orch.tools_report(self.ctx)}
        self.assertEqual(set(tools), set(orch.INSTALLERS))
        self.assertTrue(tools["codex"]["ok"])
        self.assertEqual(tools["codex"]["version"], "v1.2.3")
        self.assertFalse(tools["claude"]["ok"])
        self.assertTrue(tools["claude"]["can_install"])
        self.assertEqual(tools["claude"]["depends_on"], ["node"])
        self.assertEqual(sorted(tools["codex"]["agents"]), ["codex", "custom"])
        self.assertEqual(tools["agy"]["agents"], ["gemini"])
        self.assertEqual(tools["dsh"]["mode"], "page")

    def test_doctor_install_kind(self):
        with mock.patch.object(orch.shutil, "which", lambda name, *a, **k: None):
            rep = orch.doctor_report(self.ctx)
        kinds = {a["name"]: a["install_kind"] for a in rep["agents"]}
        self.assertEqual(kinds["claude"], "claude")
        self.assertEqual(kinds["gemini"], "agy")
        self.assertEqual(kinds["deepseek"], "dsh")


class TestInstallHttp(Base):
    def setUp(self):
        super().setUp()
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), orch.make_handler(self.ctx))
        self.base = f"http://127.0.0.1:{self.srv.server_address[1]}"
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.addCleanup(self.srv.server_close)
        self.addCleanup(self.srv.shutdown)

    def call(self, path, body=None, headers=None):
        data = None if body is None else json.dumps(body).encode()
        h = {"Content-Type": "application/json", **({"X-Orch": "1"} if body is not None else {}), **(headers or {})}
        req = urllib.request.Request(self.base + path, data=data, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read() or b"{}")

    def test_rejects_unknown_tool(self):
        for bad in ("calc.exe", "claude; rm -rf /", 3, None):
            with self.subTest(bad=bad):
                code, body = self.call("/api/install", {"tool": bad})
                self.assertEqual(code, 400)
                self.assertFalse(body.get("ok"))

    def test_requires_x_orch(self):
        req = urllib.request.Request(self.base + "/api/install", data=b'{"tool":"git"}',
                                     headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as cm:
            urllib.request.urlopen(req, timeout=5)
        self.assertGreaterEqual(cm.exception.code, 400)

    def test_page_mode_opens_browser_only(self):
        opened = []
        with mock.patch.object(orch.webbrowser, "open", lambda url, *a, **k: opened.append(url) or True), \
             mock.patch.object(orch.subprocess, "Popen") as popen:
            code, body = self.call("/api/install", {"tool": "dsh"})
        self.assertEqual(code, 200)
        self.assertEqual(body["mode"], "page")
        self.assertEqual(opened, [orch.INSTALLERS["dsh"]["url"]])
        popen.assert_not_called()

    def test_script_queue_puts_deps_first(self):
        installed = set()
        which = lambda name, *a, **k: f"/fake/{name}" if name in installed else None  # noqa: E731
        started = threading.Event()
        release = threading.Event()
        finished = threading.Event()
        worker = orch._install_worker

        def fake_run(kind):
            if kind == "node":
                started.set()
                release.wait(5)
                installed.add(kind)
            return 0

        def run_and_signal():
            try:
                worker()
            finally:
                finished.set()

        with mock.patch.object(orch.shutil, "which", which), \
             mock.patch.object(orch, "refresh_path", lambda: None), \
             mock.patch.object(orch, "_probe", return_value=(0, "v1.2.3\n")), \
             mock.patch.object(orch, "_run_installer", side_effect=fake_run) as install, \
             mock.patch.object(orch, "_install_worker", run_and_signal), \
             mock.patch.object(orch, "_installs", {}):
            code, body = self.call("/api/install", {"tool": "claude"})
            try:
                self.assertEqual(code, 200)
                self.assertEqual(body["mode"], "script")
                self.assertEqual(body["queue"], ["node", "claude"])
                self.assertTrue(started.wait(5))
                self.assertEqual(self.call("/api/install", {"tool": "claude"}), (200, body))
                _, running = self.call("/api/install")
                self.assertEqual(running["installs"]["node"]["state"], "running")
                self.assertEqual(running["installs"]["claude"]["state"], "queued")
            finally:
                release.set()
                self.assertTrue(finished.wait(5))
            _, result = self.call("/api/install")
            self.assertEqual(install.call_args_list, [mock.call("node"), mock.call("claude")])
            self.assertEqual(result["installs"]["node"]["state"], "done")
            self.assertEqual(result["installs"]["claude"]["state"], "failed")
            self.assertEqual(result["installs"]["claude"]["exit_code"], 0)

    def test_get_install(self):
        with mock.patch.object(orch, "refresh_path", lambda: None), \
             mock.patch.object(orch, "_probe", lambda args, timeout=5.0: (None, "")):
            code, body = self.call("/api/install")
        self.assertEqual(code, 200)
        self.assertIn("tools", body)
        self.assertIn("installs", body)

    def test_serves_font_and_license_with_cache(self):
        fonts = self.tmp / "assets" / "fonts"
        fonts.mkdir(parents=True)
        for filename, content_type in (("Test-Font.woff2", "font/woff2"), ("OFL.txt", "text/plain; charset=utf-8")):
            with self.subTest(filename=filename):
                (fonts / filename).write_bytes(b"fixture")
                with mock.patch.object(orch, "resource_path", side_effect=lambda name: self.tmp / name):
                    with urllib.request.urlopen(f"{self.base}/assets/fonts/{filename}", timeout=5) as response:
                        self.assertEqual(response.status, 200)
                        self.assertEqual(response.headers["Content-Type"], content_type)
                        self.assertEqual(response.headers["Cache-Control"], "public, max-age=86400")
                        self.assertEqual(response.read(), b"fixture")

    def test_font_route_rejects_parent_path(self):
        (self.tmp / "assets" / "fonts").mkdir(parents=True)
        (self.tmp / "assets" / "private.txt").write_text("fixture", encoding="utf-8")
        with mock.patch.object(orch, "resource_path", side_effect=lambda name: self.tmp / name):
            for path in ("..", "../private.txt", "%2e%2e/private.txt"):
                with self.subTest(path=path), self.assertRaises(urllib.error.HTTPError) as error:
                    urllib.request.urlopen(f"{self.base}/assets/fonts/{path}", timeout=5)
                self.assertEqual(error.exception.code, 404)


class TestVersionCache(unittest.TestCase):
    def setUp(self):
        orch._version_cache.clear()

    def test_same_path_probed_once(self):
        path = "C:/fake/tool.exe"
        with mock.patch.object(orch, "_probe", return_value=(0, "v1.2.3\nsecond line\n")) as probe:
            self.assertEqual(orch.tool_version(path), "v1.2.3")
            self.assertEqual(orch.tool_version(path), "v1.2.3")
        self.assertEqual(probe.call_count, 1)

    def test_expired_cache_probes_again(self):
        path = "C:/fake/tool.exe"
        with mock.patch.object(orch, "_probe", return_value=(0, "v2.0.0\n")) as probe:
            self.assertEqual(orch.tool_version(path), "v2.0.0")
            orch._version_cache[path] = (time.monotonic() - 601, "v2.0.0")
            self.assertEqual(orch.tool_version(path), "v2.0.0")
        self.assertEqual(probe.call_count, 2)


if __name__ == "__main__":
    unittest.main()
