"""Claude 指挥席的会话管理（python -m unittest tests.test_console -v）。规范：plans/2026-12-03-claude-console-final.md §1。

用假的终端进程测会话池，不需要真的 claude；最后一个用例用真 ConPTY 跑 cmd echo（没装 pywinpty 就跳过）。
"""
from __future__ import annotations

import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import console  # noqa: E402


class FakePty:
    """模拟 winpty.PtyProcess：写进来的内容原样回显。"""

    def __init__(self, argv, cwd=None, dimensions=(30, 100)):
        self.argv, self.cwd, self.dimensions = argv, cwd, dimensions
        self.written: list[str] = []
        self._out: list[str] = ["fake claude ready\r\n> "]
        self._alive = True
        self._cv = threading.Condition()

    def read(self, size=1024):
        with self._cv:
            while not self._out and self._alive:
                self._cv.wait(0.05)
            if not self._out:
                raise EOFError
            return self._out.pop(0)

    def write(self, data):
        self.written.append(data)
        with self._cv:
            if "/exit" in data:
                self._alive = False
            else:
                self._out.append(data)
            self._cv.notify_all()

    def setwinsize(self, rows, cols):
        self.dimensions = (rows, cols)

    def isalive(self):
        return self._alive

    def terminate(self, force=False):
        self._alive = False

    @property
    def pid(self):
        return 0


def fake_spawn(argv, cwd=None, dimensions=(30, 100)):
    return FakePty(argv, cwd, dimensions)


class PureTest(unittest.TestCase):
    def test_strip_ansi(self):
        self.assertEqual(console.strip_ansi("\x1b[1;31mhi\x1b[0m \x1b]0;title\x07there"), "hi there")

    def test_detect_state(self):
        d = console.detect_state
        self.assertEqual(d("", alive=False, last_input_at=None, last_output_at=None, now=10), "exited")
        self.assertEqual(d("", alive=True, last_input_at=None, last_output_at=None, now=10), "starting")
        self.assertEqual(d("> ", alive=True, last_input_at=9.5, last_output_at=1, now=10), "listening")
        self.assertEqual(d("thinking", alive=True, last_input_at=1, last_output_at=9.7, now=10), "responding")
        self.assertEqual(d("> ", alive=True, last_input_at=1, last_output_at=5, now=10), "ready")
        ask = "Do you want to make this edit to orch.py?\n❯ 1. Yes\n  2. No"
        self.assertEqual(d(ask, alive=True, last_input_at=1, last_output_at=9.0, now=10), "awaiting_approval")
        # 还在刷输出（< 0.8 秒）时先算 responding
        self.assertEqual(d(ask, alive=True, last_input_at=1, last_output_at=9.6, now=10), "responding")
        for s in ("starting", "ready", "listening", "responding", "awaiting_approval", "exited"):
            self.assertIn(s, console.STATES)

    def test_build_cmds(self):
        self.assertEqual(console.build_claude_cmd("C:/x/claude.cmd", False), ["C:/x/claude.cmd"])
        self.assertEqual(console.build_claude_cmd("claude", True), ["claude", "--continue"])
        for resume in (True, False):
            joined = " ".join(console.build_claude_cmd("claude", resume))
            for bad in ("dangerously", "skip-permissions", "permission-mode", "bypass"):
                self.assertNotIn(bad, joined)
        self.assertEqual(console.build_external_cmd("D:/p", "claude", "C:/wt.exe"), ["C:/wt.exe", "-d", "D:/p", "claude"])
        ext = console.build_external_cmd("D:/p", "claude", None)
        self.assertEqual(ext[:2], ["cmd", "/c"])
        self.assertIn("D:/p", ext)

    def test_ring_buffer(self):
        b = console.RingBuffer(cap=10)
        s1 = b.append("hello")
        self.assertEqual(b.since(0), ("hello", s1))
        b.append("world12345")
        data, seq = b.since(0)  # 太旧：从最早留下的开始
        self.assertEqual(len(data), 10)
        self.assertTrue(data.endswith("12345"))
        self.assertEqual(b.since(seq), ("", seq))
        self.assertEqual(b.since(s1)[0], "world12345")


class SessionPoolTest(unittest.TestCase):
    def wait_for(self, cond, timeout=3.0):
        end = time.time() + timeout
        while time.time() < end:
            if cond():
                return True
            time.sleep(0.02)
        return False

    def test_session_roundtrip(self):
        s = console.ConsoleSession("p1", "D:/proj", ["claude"], spawn=fake_spawn)
        s.start()
        self.assertTrue(self.wait_for(lambda: "ready" in s.buffer.since(0)[0]))
        s.write("hello\r")
        self.assertTrue(self.wait_for(lambda: "hello" in s.buffer.since(0)[0]))
        self.assertIsNotNone(s.last_input_at)
        s.resize(120, 40)
        self.assertTrue(s.alive())
        s.stop(timeout=1)
        self.assertFalse(s.alive())

    def test_pool_reuse_and_summary(self):
        pool = console.ConsolePool(spawn=fake_spawn, claude_path="claude")
        a = pool.start("p1", "D:/a")
        self.assertIs(pool.start("p1", "D:/a"), a)          # 已有活会话就复用
        self.assertIn("--continue", a.cmd)                   # 默认接上次对话
        b = pool.start("p2", "D:/b", resume=False)
        self.assertNotIn("--continue", b.cmd)
        summ = pool.summary()
        self.assertEqual(set(summ), {"p1", "p2"})
        for v in summ.values():
            for k in ("state", "root", "alive", "started_at"):
                self.assertIn(k, v)
        self.assertEqual(pool.shutdown_all(timeout=1), 2)
        self.assertFalse(any(v["alive"] for v in pool.summary().values()))

    def test_pool_reaps_only_idle(self):
        pool = console.ConsolePool(max_live=2, idle_minutes=30, spawn=fake_spawn, claude_path="claude")
        old = pool.start("old", "D:/old")
        busy = pool.start("busy", "D:/busy")
        old.last_input_at = old.last_output_at = time.time() - 31 * 60   # 空闲 31 分钟
        busy.last_input_at = busy.last_output_at = time.time()
        pool.start("new", "D:/new")
        self.assertFalse(old.alive())        # 回收了空闲的
        self.assertTrue(busy.alive())        # 忙的没动
        pool.shutdown_all(timeout=1)

    def test_pool_never_kills_active(self):
        pool = console.ConsolePool(max_live=1, idle_minutes=30, spawn=fake_spawn, claude_path="claude")
        a = pool.start("a", "D:/a")
        a.last_input_at = a.last_output_at = time.time()
        pool.start("b", "D:/b")
        self.assertTrue(a.alive())           # 回收不了就照样起新的，不强杀
        pool.shutdown_all(timeout=1)

    def test_import_has_no_side_effects(self):
        code = "import sys; sys.modules['winpty']=None; sys.path.insert(0, r'%s'); import console; " \
               "p = console.ConsolePool(claude_path='claude'); print(p.available())" % ROOT
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("False", r.stdout)     # 没有 pywinpty → 不可用，但不报错


class RealPtyTest(unittest.TestCase):
    def test_conpty_echo(self):
        try:
            import winpty  # noqa: F401
        except Exception:
            self.skipTest("没装 pywinpty")
        s = console.ConsoleSession("real", str(ROOT), ["cmd", "/c", "echo orch-pty-ok"])
        s.start()
        end = time.time() + 10
        while time.time() < end and "orch-pty-ok" not in s.buffer.since(0)[0]:
            time.sleep(0.05)
        self.assertIn("orch-pty-ok", s.buffer.since(0)[0])
        s.stop(timeout=1)


if __name__ == "__main__":
    unittest.main()
