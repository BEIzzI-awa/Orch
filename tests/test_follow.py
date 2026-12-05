"""别的项目开始任务时看板自动切过去 + 角色状态跨项目汇总（python -m unittest tests.test_follow -v）。"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import orch  # noqa: E402

TOML = '[agents.gemini]\ncmd = ["x"]\n[agents.codex]\ncmd = ["x"]\n'


def make(base: Path, name: str) -> Path:
    d = base / name
    (d / ".orch" / "runs").mkdir(parents=True)
    (d / "agents.toml").write_text(TOML, encoding="utf-8")
    return d


def add_run(root: Path, rid: str, agent: str, status: str):
    rec = {"id": rid, "agent": agent, "kind": "dispatch", "title": f"{agent}-{rid}", "status": status,
           "created": orch.now_iso(), "started": orch.now_iso(),
           "ended": None if status in orch.ACTIVE else orch.now_iso(), "log": f"logs/{rid}.log",
           "worker_pid": os.getpid()}
    (root / ".orch" / "runs" / f"{rid}.json").write_text(json.dumps(rec), encoding="utf-8")


class FollowTest(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp())
        self.env = mock.patch.dict(os.environ, {"ORCH_APP_DIR": str(self.base / "app")})
        self.env.start()
        self.a, self.b = make(self.base, "projA"), make(self.base, "projB")
        self.state = orch.DashboardState(orch.Ctx(self.a), mode="desktop")
        self.state.app.touch_project(self.a)
        self.srv, self.port = orch.start_server(self.state, 0, strict=True)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.port}"

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.env.stop()

    def runs(self):
        with urllib.request.urlopen(self.url + "/api/runs", timeout=5) as r:
            return json.loads(r.read())

    def test_notify_switches_and_records_from(self):
        self.assertTrue(orch.notify_activity(self.port, self.b))
        j = self.runs()
        self.assertEqual(j["project"], "projB")
        ls = j["last_switch"]
        self.assertEqual(ls["to"]["name"], "projB")
        self.assertEqual(ls["from"]["name"], "projA")
        # 比较解析后的路径：Windows 的临时目录可能是 8.3 短名（RUNNER~1），而 orch 记录的是完整路径
        self.assertEqual(Path(ls["from"]["path"]).resolve(), Path(self.a).resolve())

    def test_same_project_no_switch(self):
        res = self.state.follow_activity(self.a)
        self.assertEqual(res, {"ok": True, "switched": False})
        self.assertIsNone(self.state.last_switch)

    def test_follow_disabled(self):
        self.state.app.data["follow_activity"] = False
        self.assertFalse(self.state.follow_activity(self.b)["switched"])
        self.assertEqual(self.runs()["project"], "projA")
        self.assertIn("projB", [x["name"] for x in self.state.app.recent()])

    def test_requires_header(self):
        r = urllib.request.Request(self.url + "/api/projects/activity", data=b'{"path":"x"}', method="POST",
                                   headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as cm:
            urllib.request.urlopen(r, timeout=5)
        self.assertEqual(cm.exception.code, 403)

    def test_characters_span_projects(self):
        self.state.app.touch_project(self.b)
        add_run(self.b, "g1", "gemini", "running")
        with mock.patch.object(orch, "pid_alive", return_value=True):
            j = self.runs()
        self.assertEqual(j["project"], "projA")          # 看的还是 A
        g = j["characters"]["gemini"]
        self.assertEqual(g["state"], "working")          # 但 Gemini 在 B 里干活
        self.assertEqual(g["project"], "projB")
        self.assertIn("projB", g["detail"])
        self.assertEqual(j["characters"]["claude"]["state"], "working")

    def test_ensure_dashboard_notifies(self):
        ctx = orch.Ctx(self.b)
        with mock.patch.object(orch.Ctx, "setting", lambda self_, k, d=None: self.port if k == "dashboard_port" else d), \
                mock.patch.dict(os.environ, {"ORCH_NO_DASHBOARD": ""}):
            orch.ensure_dashboard(ctx)
        self.assertEqual(self.runs()["project"], "projB")


if __name__ == "__main__":
    unittest.main()
