"""角色状态、清空历史、立绘静态文件的验收测试（python -m unittest tests.test_history -v）。

规范：plans/2026-11-30-avatars-final.md §3。只用标准库。
"""
from __future__ import annotations

import datetime as dt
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

NOW = dt.datetime(2026, 11, 30, 12, 0, 0).astimezone()


def iso(minutes_ago: float) -> str:
    return (NOW - dt.timedelta(minutes=minutes_ago)).isoformat(timespec="seconds")


def run(rid, agent, status, *, ended=5, kind="dispatch", **kw):
    rec = {"id": rid, "agent": agent, "kind": kind, "title": f"{agent}-{rid}", "status": status,
           "created": iso(ended + 10), "started": iso(ended + 9),
           "ended": None if status in ("queued", "running") else iso(ended),
           "log": f"logs/{rid}-{agent}.log"}
    rec.update(kw)
    return rec


class CharacterStatesTest(unittest.TestCase):
    def states(self, runs):
        return orch.character_states(runs, NOW)

    def test_shape_and_idle(self):
        s = self.states([])
        self.assertEqual(set(s), {"claude", "chatgpt", "gemini", "deepseek"})
        for v in s.values():
            self.assertEqual(v["state"], "idle")
            for k in ("state", "agent", "run_id", "title", "since", "detail"):
                self.assertIn(k, v)

    def test_working_and_commander(self):
        s = self.states([run("a", "codex", "running")])
        self.assertEqual(s["chatgpt"]["state"], "working")
        self.assertEqual(s["chatgpt"]["run_id"], "a")
        self.assertEqual(s["claude"]["state"], "working")
        self.assertIn("1 项进行中", s["claude"]["detail"])
        self.assertEqual(s["gemini"]["state"], "idle")

    def test_done_failed_and_handoff(self):
        s = self.states([
            run("g", "gemini", "done", ended=3),
            run("d", "deepseek", "lost", ended=2),
            run("c", "codex", "failed", ended=4, handed_to="x", handed_to_agent="deepseek"),
        ])
        self.assertEqual(s["gemini"]["state"], "done")
        self.assertEqual(s["deepseek"]["state"], "failed")
        self.assertEqual(s["chatgpt"]["state"], "failed")
        self.assertIn("额度用完", s["chatgpt"]["detail"])
        self.assertIn("deepseek", s["chatgpt"]["detail"])

    def test_latest_wins_and_hold(self):
        s = self.states([run("old", "gemini", "failed", ended=30), run("new", "gemini", "done", ended=10)])
        self.assertEqual(s["gemini"]["state"], "done")
        self.assertEqual(s["gemini"]["run_id"], "new")
        s = self.states([run("x", "gemini", "done", ended=61)])
        self.assertEqual(s["gemini"]["state"], "idle")
        s = self.states([run("y", "gemini", "stopped", ended=1)])
        self.assertEqual(s["gemini"]["state"], "idle")

    def test_claude_overall(self):
        self.assertEqual(self.states([run("a", "gemini", "done", ended=1)])["claude"]["state"], "done")
        self.assertEqual(self.states([run("a", "codex", "failed", ended=1)])["claude"]["state"], "failed")
        rv = run("r", "claude-review", "done", ended=1, kind="review", verdict="REQUEST_CHANGES")
        self.assertEqual(self.states([rv])["claude"]["state"], "failed")
        own = run("o", "claude-review", "running", kind="review")
        s = self.states([own])
        self.assertEqual(s["claude"]["state"], "working")
        self.assertEqual(s["claude"]["agent"], "claude-review")


class ProjectBase(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp())
        self.env = mock.patch.dict(os.environ, {"ORCH_APP_DIR": str(self.base / "app"),
                                                "ORCH_NO_DASHBOARD": "1"})
        self.env.start()
        self.root = self.base / "proj"
        self.root.mkdir()
        (self.root / "agents.toml").write_text('[agents.gemini]\ncmd = ["x"]\n', encoding="utf-8")
        self.ctx = orch.Ctx(self.root)
        runs = self.root / ".orch" / "runs"
        runs.mkdir(parents=True)
        (self.root / "logs").mkdir()
        recs = [run("d1", "gemini", "done"), run("d2", "gemini", "done"), run("f1", "gemini", "failed"),
                run("r1", "gemini", "running"), run("q1", "gemini", "queued")]
        for r in recs:
            (runs / f"{r['id']}.json").write_text(json.dumps(r), encoding="utf-8")
            (runs / f"{r['id']}.prompt.md").write_text("p", encoding="utf-8")
            (self.root / r["log"]).write_text("log " + r["id"], encoding="utf-8")
        (self.root / "plans").mkdir()
        (self.root / "plans" / "demo.md").write_text("plan", encoding="utf-8")
        (self.root / "receipts").mkdir()
        (self.root / "receipts" / "demo.json").write_text("{}", encoding="utf-8")
        # 运行中的记录要看起来「活着」，免得 reconcile 把它们标成 lost
        self.alive = mock.patch.object(orch, "pid_alive", return_value=True)
        self.alive.start()

    def tearDown(self):
        self.alive.stop()
        self.env.stop()

    def ids(self):
        return sorted(p.stem for p in (self.root / ".orch" / "runs").glob("*.json"))


class HistoryTest(ProjectBase):
    def test_counts(self):
        self.assertEqual(orch.history_counts(self.ctx), {"finished": 3, "active": 2})

    def test_clear_keeps_active_and_deliverables(self):
        res = orch.clear_history(self.ctx)
        self.assertEqual((res["ok"], res["archived"], res["kept"]), (True, 3, 2))
        self.assertRegex(res["batch"], r"^\d{8}-\d{6}-[0-9a-f]{3}$")
        self.assertEqual(self.ids(), ["q1", "r1"])
        self.assertTrue((self.root / "logs" / "r1-gemini.log").exists())
        self.assertFalse((self.root / "logs" / "d1-gemini.log").exists())
        self.assertTrue((self.root / "plans" / "demo.md").exists())
        self.assertTrue((self.root / "receipts" / "demo.json").exists())
        arch = self.root / ".orch" / "archive" / res["batch"]
        manifest = json.loads((arch / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["batch"], res["batch"])
        self.assertTrue(manifest["items"])

    def test_restore(self):
        res = orch.clear_history(self.ctx)
        back = orch.restore_history(self.ctx, res["batch"])
        self.assertEqual(back, {"ok": True, "restored": 3})
        self.assertEqual(self.ids(), ["d1", "d2", "f1", "q1", "r1"])
        self.assertEqual((self.root / "logs" / "d1-gemini.log").read_text(encoding="utf-8"), "log d1")
        self.assertEqual(orch.restore_history(self.ctx, res["batch"])["ok"], False)  # 已经恢复过
        self.assertEqual(orch.restore_history(self.ctx, "20000101-000000-abc"),
                         {"ok": False, "error": "not_found"})

    def test_prune(self):
        res = orch.clear_history(self.ctx)
        arch = self.root / ".orch" / "archive" / res["batch"]
        manifest = json.loads((arch / "manifest.json").read_text(encoding="utf-8"))
        manifest["created"] = (dt.datetime.now().astimezone() - dt.timedelta(days=8)).isoformat()
        (arch / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        self.assertEqual(orch.prune_archive(self.ctx, days=7), 1)
        self.assertFalse(arch.exists())

    def test_cli_clear_yes_and_restore(self):
        with mock.patch.object(sys, "argv", ["orch", "--root", str(self.root), "clear", "--yes"]), \
                self.assertRaises(SystemExit) as cm:
            orch.main()
            raise SystemExit(0)
        self.assertEqual(cm.exception.code in (0, None), True)
        self.assertEqual(self.ids(), ["q1", "r1"])
        batch = next((self.root / ".orch" / "archive").iterdir()).name
        with mock.patch.object(sys, "argv", ["orch", "--root", str(self.root), "clear", "--restore", batch]), \
                self.assertRaises(SystemExit):
            orch.main()
            raise SystemExit(0)
        self.assertEqual(len(self.ids()), 5)


class HistoryHttpTest(ProjectBase):
    def setUp(self):
        super().setUp()
        self.state = orch.DashboardState(self.ctx, mode="web")
        self.srv, self.port = orch.start_server(self.state, 0, strict=True)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.port}"

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        super().tearDown()

    def req(self, method, path, body=None, header=True):
        h = {"Content-Type": "application/json"}
        if header:
            h["X-Orch"] = "1"
        data = json.dumps(body or {}).encode() if method == "POST" else None
        r = urllib.request.Request(self.url + path, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(r, timeout=5) as resp:
                ctype = resp.headers.get("Content-Type", "")
                raw = resp.read()
                return resp.status, (json.loads(raw) if "json" in ctype else raw), resp.headers
        except urllib.error.HTTPError as e:
            return e.code, e.read(), e.headers

    def test_count_clear_restore(self):
        self.assertEqual(self.req("GET", "/api/history/count")[1], {"finished": 3, "active": 2})
        code, j, _ = self.req("POST", "/api/history/clear")
        self.assertEqual((code, j["archived"]), (200, 3))
        code, back, _ = self.req("POST", "/api/history/restore", {"batch": j["batch"]})
        self.assertEqual((code, back["restored"]), (200, 3))

    def test_requires_header_and_valid_batch(self):
        self.assertEqual(self.req("POST", "/api/history/clear", header=False)[0], 403)
        self.assertEqual(self.req("POST", "/api/history/restore", {"batch": "../x"})[0], 400)

    def test_runs_include_characters(self):
        code, j, _ = self.req("GET", "/api/runs")
        self.assertEqual(code, 200)
        self.assertEqual(j["characters"]["gemini"]["state"], "working")

    def test_assets_whitelist(self):
        d = ROOT / "assets" / "characters" / "gemini"
        made = not (d / "idle.webp").exists()
        if made:
            d.mkdir(parents=True, exist_ok=True)
            (d / "idle.webp").write_bytes(b"RIFF0000WEBP")
        try:
            code, body, headers = self.req("GET", "/assets/characters/gemini/idle.webp")
            self.assertEqual(code, 200)
            self.assertEqual(headers.get("Content-Type"), "image/webp")
            self.assertIn("max-age", headers.get("Cache-Control", ""))
        finally:
            if made:
                (d / "idle.webp").unlink()
        for bad in ("/assets/characters/gemini/../../../orch.py", "/assets/characters/ref/claude.webp",
                    "/assets/characters/gemini/idle.txt", "/assets/characters/evil/idle.webp"):
            self.assertEqual(self.req("GET", bad)[0], 404, bad)


if __name__ == "__main__":
    unittest.main()
