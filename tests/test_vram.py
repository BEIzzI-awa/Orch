"""省显存的三处改动：星图按真实缩放比例建画布、看板外层不重复模糊、看不见时释放画布。"""
from __future__ import annotations

import re
import sys
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import desktop  # noqa: E402

HTML = (ROOT / "dashboard.html").read_text(encoding="utf-8")


class StarfieldBackingTest(unittest.TestCase):
    def test_ratio_is_not_rounded_up_to_whole_numbers(self):
        self.assertNotIn("Math.ceil(clamp(devicePixelRatio,1,2))", HTML)
        # 取到 1/8：图集格子 56×24 乘上去仍是整数
        self.assertIn("Math.ceil(clamp(devicePixelRatio,1,2) * 8) / 8", HTML)
        for percent in (100, 110, 125, 150, 175, 200, 250):
            ratio = -(-min(max(percent / 100, 1), 2) * 8 // 1) / 8
            self.assertGreaterEqual(ratio, min(percent / 100, 2))
            self.assertEqual((56 * ratio) % 1, 0)
            self.assertEqual((24 * ratio) % 1, 0)

    def test_canvas_is_released_when_not_visible(self):
        release = re.search(r"function release\(\) \{(.*?)\n  \}", HTML, re.S)
        self.assertIsNotNone(release)
        self.assertIn("canvas.width = canvas.height = 0", release.group(1))
        self.assertIn("atlas.width = atlas.height = 0", release.group(1))
        visibility = re.search(r"function visibility\(\) \{(.*?)\n  \}", HTML, re.S).group(1)
        self.assertIn("release()", visibility)
        self.assertRegex(HTML, r"if \(canvas\.hidden \|\| !visible\(\)\) \{[^}]*release\(\)")   # 关闭模式也释放
        self.assertRegex(HTML, r"function paint\(now, dt\) \{\s*if \(released\) return;")

    def test_stars_are_kept_across_a_release(self):
        # 只有尺寸真的变了（或还没有星星）才重新撒星；只是释放过的话原样重画
        self.assertRegex(HTML, r"if \(resized \|\| !stars\.length\) \{\s*geometryDirty = true;\s*seedStars\(\);")

    def test_shell_hook_and_self_recovery(self):
        self.assertRegex(HTML, r"window\.orchDesk = \{[^}]*windowHidden: flag => starfield\.hostHidden\(flag\)")
        self.assertIn("!hostHidden", HTML)
        self.assertRegex(HTML, r"if \(hostHidden && event\) \{ hostHidden = false; visibility\(\); \}")


class GlassBudgetTest(unittest.TestCase):
    def test_board_container_has_no_blur_of_its_own(self):
        for rule in re.findall(r"([^{}]+)\{[^{}]*backdrop-filter:[^{}]*\}", HTML):
            selectors = [s.strip() for s in rule.split(",")]
            self.assertNotIn(".lanes", selectors, rule.strip()[:80])

    def test_lanes_keep_their_own_blur(self):
        self.assertRegex(HTML, r"\.lane\.glass,\.threads,\.events-panel\{[^}]*backdrop-filter:var\(--work-blur\)")


class FakeWindow:
    def __init__(self, fail=False):
        self.calls, self.fail, self.done = [], fail, threading.Event()

    def evaluate_js(self, script):
        self.calls.append(script)
        self.done.set()
        if self.fail:
            raise RuntimeError("页面还没加载好")


class NotifyWindowHiddenTest(unittest.TestCase):
    def notify(self, window, hidden):
        desktop.Shell._notify_window_hidden(SimpleNamespace(window=window), hidden)

    def test_tells_the_page_and_does_not_block(self):
        for hidden, word in ((True, "true"), (False, "false")):
            window = FakeWindow()
            self.notify(window, hidden)
            self.assertTrue(window.done.wait(2))
            self.assertEqual(len(window.calls), 1)
            self.assertIn(f"window.orchDesk.windowHidden({word})", window.calls[0])
            self.assertTrue(window.calls[0].startswith("window.orchDesk && window.orchDesk.windowHidden && "))

    def test_missing_window_or_failing_page_is_harmless(self):
        self.notify(None, True)
        window = FakeWindow(fail=True)
        self.notify(window, True)
        self.assertTrue(window.done.wait(2))

    def test_hide_show_and_minimize_are_wired(self):
        source = (ROOT / "desktop.py").read_text(encoding="utf-8")
        hide = source[source.index("    def _hide_window(self):"):]
        self.assertIn("self._notify_window_hidden(True)", hide[:400])
        show = source[source.index("    def show_window(self):"):]
        self.assertIn("self._notify_window_hidden(False)", show[:250])
        self.assertIn('getattr(self.window.events, "minimized", None)', source)


if __name__ == "__main__":
    unittest.main()
