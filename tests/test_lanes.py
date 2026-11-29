"""分道和额度交接的测试（python -m unittest tests.test_lanes -v）。

用假 agent（python 小脚本）代替 Codex / DeepSeek，不花真实额度。
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import orch  # noqa: E402

PY = sys.executable.replace("\\", "/")

# 假 Codex：打一行额度报错然后失败退出
QUOTA_FAIL = "print(\"ERROR: You've hit your usage limit. Try again later.\"); raise SystemExit(1)"
# 假 Codex：普通失败（不是额度问题）
PLAIN_FAIL = "print('Traceback: KeyError'); raise SystemExit(1)"
# 假 DeepSeek：从 stdin 读任务，找到回执路径，写回执
WRITE_RECEIPT = (
    "import sys,re,json,pathlib; t=sys.stdin.read(); "
    "p=re.search(r'回执写到 `([^`]+)`', t).group(1); "
    "pathlib.Path(p).parent.mkdir(parents=True, exist_ok=True); "
    "pathlib.Path(p).write_text(json.dumps({'status':'done','handoff':'接手说明' in t}), encoding='utf-8')"
)

TOML = """\
[settings]
default_dispatch_to = "deepseek"

[settings.lanes]
backend = ["codex", "deepseek"]
frontend = ["deepseek"]

[agents.codex]
cmd = ["{py}", "-c", {codex}]

[agents.deepseek]
cmd = ["{py}", "-c", {ds}]
"""


def toml_str(s: str) -> str:
    return "'''" + s + "'''"


class LaneParseTest(unittest.TestCase):
    def test_lane_words(self):
        self.assertEqual(orch.task_lane("# 派活单：x\n\n类型：后端\n"), "backend")
        self.assertEqual(orch.task_lane("- 类型: 前端"), "frontend")
        self.assertEqual(orch.task_lane("**类型**：backend"), None)  # 只认行首「类型」
        self.assertEqual(orch.task_lane("类型：Backend"), "backend")
        self.assertIsNone(orch.task_lane("# 派活单：没写类型"))


class QuotaTest(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.write(QUOTA_FAIL, WRITE_RECEIPT)

    def write(self, codex: str, ds: str, extra_codex: str = ""):
        txt = TOML.format(py=PY, codex=toml_str(codex), ds=toml_str(ds))
        if extra_codex:
            txt = txt.replace("[agents.deepseek]", extra_codex + "\n\n[agents.deepseek]")
        (self.d / "agents.toml").write_text(txt, encoding="utf-8")
        self.ctx = orch.Ctx(self.d)

    def test_pick_skips_marked_agent(self):
        orch.mark_quota(self.ctx, "codex", dt.datetime.now().astimezone() + dt.timedelta(hours=1), "测试")
        ag, rest, skipped = orch.pick_agent(self.ctx, ["codex", "deepseek"])
        self.assertEqual(ag, "deepseek")
        self.assertEqual(rest, [])
        self.assertTrue(skipped and skipped[0].startswith("codex"))

    def test_expired_mark_is_ignored(self):
        orch.mark_quota(self.ctx, "codex", dt.datetime.now().astimezone() - dt.timedelta(minutes=1), "测试")
        self.assertEqual(orch.pick_agent(self.ctx, ["codex", "deepseek"])[0], "codex")

    def test_codex_snapshot_probe(self):
        home = self.d / "codexhome"
        day = home / "sessions" / "2026" / "11" / "29"
        day.mkdir(parents=True)
        reset = int(dt.datetime.now().timestamp()) + 3600
        line = {"type": "event_msg", "payload": {"rate_limits": {
            "limit_id": "codex", "primary": {"used_percent": 100.0, "window_minutes": 300, "resets_at": reset},
            "secondary": {"used_percent": 30.0, "window_minutes": 10080, "resets_at": reset + 99999}}}}
        (day / "rollout-x.jsonl").write_text(json.dumps(line, separators=(",", ":")) + "\n", encoding="utf-8")
        snap = orch.codex_rate_snapshot(home)
        self.assertEqual(snap["primary"]["used_percent"], 100.0)
        self.assertEqual(snap["secondary"]["used_percent"], 30.0)
        self.write(QUOTA_FAIL, WRITE_RECEIPT, extra_codex='quota_probe = "codex"')
        with mock.patch.dict(os.environ, {"CODEX_HOME": str(home)}):
            why = orch.quota_block(self.ctx, "codex")
        self.assertIn("5 小时额度", why or "")

    def dispatch_and_run(self) -> dict:
        task = self.d / "tasks" / "api.md"
        task.parent.mkdir()
        task.write_text("# 派活单：接口\n\n类型：后端\n\n## 要做什么\n- x\n", encoding="utf-8")
        args = mock.Mock(task=str(task), to=None, lane=None, fg=True)
        launched = {}

        def fake_launch(ctx, rec, bg):
            launched["rec"] = rec
            return orch.execute(ctx, rec["id"], echo=False)

        with mock.patch.object(orch, "launch", fake_launch), self.assertRaises(SystemExit):
            orch.cmd_dispatch(self.ctx, args)
        return launched["rec"]

    def test_quota_failure_hands_off_to_deepseek(self):
        first = self.dispatch_and_run()
        self.assertEqual(first["agent"], "codex")
        self.assertEqual(first["chain"], ["deepseek"])
        old = self.ctx.load_run(first["id"])
        self.assertTrue(old.get("quota_exhausted"))
        self.assertEqual(old.get("handed_to_agent"), "deepseek")
        new = self.ctx.load_run(old["handed_to"])
        self.assertEqual(new["agent"], "deepseek")
        self.assertEqual(new["status"], "done")
        self.assertEqual(new["receipt"], old["receipt"])
        receipt = json.loads((self.d / new["receipt"]).read_text(encoding="utf-8"))
        self.assertTrue(receipt["handoff"])  # 接手的 agent 收到了「接手说明」
        self.assertIsNotNone(orch.quota_block(self.ctx, "codex"))  # 记下了额度用完

    def test_untyped_card_uses_default_lane(self):
        txt = (self.d / "agents.toml").read_text(encoding="utf-8")
        txt = txt.replace('frontend = ["deepseek"]', 'frontend = ["deepseek"]\ndefault = ["codex", "deepseek"]')
        (self.d / "agents.toml").write_text(txt, encoding="utf-8")
        self.ctx = orch.Ctx(self.d)
        task = self.d / "tasks" / "misc.md"
        task.parent.mkdir()
        task.write_text("# 派活单：杂活\n\n## 要做什么\n- x\n", encoding="utf-8")
        args = mock.Mock(task=str(task), to=None, lane=None, fg=True)
        launched = {}
        with mock.patch.object(orch, "launch", lambda ctx, rec, bg: launched.setdefault("rec", rec) and 0), \
                self.assertRaises(SystemExit):
            orch.cmd_dispatch(self.ctx, args)
        self.assertEqual(launched["rec"]["agent"], "codex")
        self.assertEqual(launched["rec"]["chain"], ["deepseek"])

    def test_plain_failure_does_not_hand_off(self):
        self.write(PLAIN_FAIL, WRITE_RECEIPT)
        first = self.dispatch_and_run()
        old = self.ctx.load_run(first["id"])
        self.assertEqual(old["status"], "failed")
        self.assertNotIn("handed_to", old)
        self.assertIsNone(orch.quota_block(self.ctx, "codex"))


if __name__ == "__main__":
    unittest.main()


# ───────── 2026-11-30：Codex 额度不够时按任务性质分工 ─────────

ROLE_TOML = """\
[settings.lanes]
complex = ["codex", "@commander"]
simple = ["codex", "deepseek"]
research = ["codex", "gemini+deepseek"]

[agents.codex]
cmd = ["{py}", "-c", {codex}]

[agents.deepseek]
cmd = ["{py}", "-c", {ds}]

[agents.gemini]
cmd = ["{py}", "-c", {gm}]
"""


class RoleRoutingTest(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        txt = ROLE_TOML.format(py=PY, codex=toml_str(QUOTA_FAIL), ds=toml_str(WRITE_RECEIPT),
                               gm=toml_str(WRITE_RECEIPT))
        (self.d / "agents.toml").write_text(txt, encoding="utf-8")
        self.ctx = orch.Ctx(self.d)
        (self.d / "tasks").mkdir()
        self.env = mock.patch.dict(os.environ, {"ORCH_NO_DASHBOARD": "1"})
        self.env.start()

    def tearDown(self):
        self.env.stop()

    def card(self, kind: str) -> Path:
        p = self.d / "tasks" / f"{kind}.md"
        p.write_text(f"# 派活单：{kind}\n\n类型：{kind}\n\n## 要做什么\n- x\n", encoding="utf-8")
        return p

    def block_codex(self):
        orch.mark_quota(self.ctx, "codex", dt.datetime.now().astimezone() + dt.timedelta(hours=1), "测试")

    def dispatch(self, task: Path, run_inline=True):
        recs = []

        def fake_launch(ctx, rec, bg):
            recs.append(rec)
            return orch.execute(ctx, rec["id"], echo=False) if run_inline else 0

        args = mock.Mock(task=str(task), to=None, lane=None, fg=True)
        with mock.patch.object(orch, "launch", fake_launch), self.assertRaises(SystemExit) as cm:
            orch.cmd_dispatch(self.ctx, args)
        return recs, cm.exception.code

    def test_lane_words(self):
        self.assertEqual(orch.task_lane("类型：复杂"), "complex")
        self.assertEqual(orch.task_lane("类型：简单"), "simple")
        self.assertEqual(orch.task_lane("类型：调研"), "research")

    def test_complex_returns_to_commander_when_blocked(self):
        self.block_codex()
        recs, code = self.dispatch(self.card("复杂"))
        self.assertEqual(recs, [])
        self.assertEqual(code, 4)

    def test_simple_goes_to_deepseek_when_blocked(self):
        self.block_codex()
        recs, _ = self.dispatch(self.card("简单"))
        self.assertEqual([r["agent"] for r in recs], ["deepseek"])

    def test_research_runs_both_in_parallel(self):
        self.block_codex()
        recs, code = self.dispatch(self.card("调研"), run_inline=False)
        self.assertEqual(code, 0)
        self.assertEqual(sorted(r["agent"] for r in recs), ["deepseek", "gemini"])
        self.assertEqual(sorted(r["receipt"] for r in recs),
                         ["receipts/调研.deepseek.json", "receipts/调研.gemini.json"])
        for r in recs:
            prompt = (self.d / r["prompt_file"]).read_text(encoding="utf-8")
            self.assertIn("并行分工", prompt)
            self.assertIn(f"research/调研-{r['agent']}.md", prompt)
            self.assertIn(r["receipt"], prompt)

    def test_mid_run_quota_complex_returns_to_commander(self):
        recs, _ = self.dispatch(self.card("复杂"))
        self.assertEqual(recs[0]["agent"], "codex")
        old = self.ctx.load_run(recs[0]["id"])
        self.assertTrue(old.get("returned_to_commander"))
        self.assertEqual(old.get("handed_to_agent"), "主控 Claude")
        self.assertNotIn("handed_to", old)

    def test_mid_run_quota_research_hands_to_group(self):
        with mock.patch.object(orch, "spawn_bg") as sb:
            recs, _ = self.dispatch(self.card("调研"))
        old = self.ctx.load_run(recs[0]["id"])
        self.assertEqual(old.get("handed_to_agent"), "gemini+deepseek")
        self.assertEqual(len(old.get("handed_to_all", [])), 2)
        self.assertEqual(sb.call_count, 2)
        agents = sorted(self.ctx.load_run(i)["agent"] for i in old["handed_to_all"])
        self.assertEqual(agents, ["deepseek", "gemini"])
