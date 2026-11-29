"""桌面外壳和看板页面的验收测试（python -m unittest tests.test_desktop_shell -v）。

规范：plans/2026-11-29-desktop-final.md §4、§5。需要 pywebview / pystray / Pillow。
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
HTML = (ROOT / "dashboard.html").read_text(encoding="utf-8")


class DashboardHtmlTest(unittest.TestCase):
    def test_new_structure(self):
        for i in ("proj", "palette", "welcome", "init-card", "screen-pill", "close-dialog",
                  "doctor-bar", "pin-btn"):
            self.assertRegex(HTML, rf'id="{i}"', i)

    def test_runtime_and_client_header(self):
        for s in ("/api/runtime", "/api/projects", "/api/projects/switch", "/api/projects/init",
                  "/api/doctor", "/api/window/focus", "X-Orch-Client", "window.orchDesk",
                  "askClose", "askQuit", "pywebview"):
            self.assertIn(s, HTML, s)

    def test_ctrl_k(self):
        self.assertRegex(HTML, r"ctrlKey|metaKey")
        self.assertRegex(HTML, r"""["']k["']""")
        self.assertIn("Escape", HTML)

    def test_copy(self):
        for s in ("选一个项目目录，开始指挥", "选择项目目录", "初始化并进入", "换个目录",
                  "关闭窗口后要保留指挥台吗？", "收进托盘", "直接退出", "记住这次选择",
                  "桌面主机在线 · 唤回窗口", "已随桌面切换至", "锁定原项目",
                  "已与 orch 指挥台断开连接", "在浏览器打开", "复制地址", "agents.toml 解析失败",
                  "退出 orch 不会停止它们"):
            self.assertIn(s, HTML, s)
        self.assertNotIn("终端里的 dashboard", HTML)

    def test_no_external_links_and_reduced_motion(self):
        self.assertIsNone(re.search(r"https?://", HTML))
        self.assertIn("prefers-reduced-motion", HTML)


class DesktopPureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import desktop  # noqa: F401  导入本身不能开窗口、不能起服务
        cls.d = desktop

    def test_clamp_geometry(self):
        work = [(0, 0, 1920, 1040)]
        self.assertEqual(self.d.clamp_geometry({"x": 100, "y": 80, "w": 1280, "h": 820}, work),
                         {"x": 100, "y": 80, "w": 1280, "h": 820})
        g = self.d.clamp_geometry({"x": 99999, "y": 50, "w": 1280, "h": 820}, work)
        self.assertEqual((g["x"], g["y"]), ((1920 - 1280) // 2, (1040 - 820) // 2))
        g = self.d.clamp_geometry({"x": 0, "y": 0, "w": 400, "h": 300}, work)
        self.assertEqual((g["w"], g["h"]), (960, 640))  # 不小于最小尺寸

    def test_tray_state(self):
        self.assertEqual(self.d.tray_state({"stage": "idle", "active_count": 0}), "idle")
        self.assertEqual(self.d.tray_state({"stage": "dispatching", "active_count": 1}), "busy")
        self.assertEqual(self.d.tray_state({"stage": "waiting_decision", "active_count": 0}), "decision")
        self.assertEqual(self.d.tray_state({"stage": "approved", "active_count": 0}), "decision")
        self.assertEqual(self.d.tray_state({"stage": "error", "active_count": 0}), "error")

    def test_notify_events_only_three_kinds_once(self):
        runs = [
            {"id": "p1", "kind": "plan", "status": "done", "title": "方案"},
            {"id": "d1", "kind": "dispatch", "status": "done", "title": "接口"},  # 不通知
            {"id": "r1", "kind": "review", "status": "done", "verdict": "APPROVE", "title": "审查",
             "branch": "feat", "round": 1},
            {"id": "f1", "kind": "dispatch", "status": "failed", "agent": "codex", "title": "坏了"},
            {"id": "q1", "kind": "dispatch", "status": "running", "title": "还在跑"},
        ]
        seen: set = set()
        ev = self.d.notify_events(runs, seen, project="demo")
        titles = [t for t, _ in ev]
        self.assertEqual(len(ev), 3, titles)
        self.assertTrue(any("两份方案已就位" in t for t in titles))
        self.assertTrue(any("审查通过" in t for t in titles))
        self.assertTrue(any("codex" in t for t in titles))
        self.assertEqual(self.d.notify_events(runs, seen, project="demo"), [])  # 同一个 run 只通知一次

    def test_handed_off_failure_is_quiet(self):
        runs = [{"id": "h1", "kind": "dispatch", "status": "failed", "agent": "codex",
                 "handed_to": "h2", "title": "交接了"}]
        self.assertEqual(self.d.notify_events(runs, set(), project="demo"), [])

    def test_tray_image(self):
        for st in ("idle", "busy", "decision", "error"):
            img = self.d.make_tray_image(st, "#3FC8B4")
            self.assertEqual(img.size, (64, 64))


class SmokeTest(unittest.TestCase):
    def test_smoke(self):
        base = Path(tempfile.mkdtemp())
        proj = base / "p"
        proj.mkdir()
        (proj / "agents.toml").write_text('[agents.x]\ncmd = ["x"]\n', encoding="utf-8")
        env = dict(os.environ, ORCH_APP_DIR=str(base / "app"))
        r = subprocess.run([sys.executable, str(ROOT / "desktop.py"), "--smoke", "--root", str(proj)],
                           capture_output=True, text=True, timeout=90, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
