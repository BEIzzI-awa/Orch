"""二次元示范短片的静态验收（零依赖）：python -m unittest tests.test_demo -v

规范见 plans/2026-11-25-final.md。浏览器渲染相关的检查由 `node demo/render.mjs --check` 负责。
"""
from __future__ import annotations

import re
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "demo"


def jpeg_size(p: Path) -> tuple[int, int]:
    data = p.read_bytes()
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    raise ValueError("no SOF")


class TestDemoStatic(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (DEMO / "index.html").read_text(encoding="utf-8")
        cls.code = re.sub(r"/\*.*?\*/|<!--.*?-->", "", cls.html, flags=re.S)
        cls.code = re.sub(r"(?m)^\s*//.*$", "", cls.code)

    def test_files_exist(self):
        for p in ("index.html", "render.mjs", ".gitignore"):
            self.assertTrue((DEMO / p).is_file(), p)

    def test_assets_untouched(self):
        for n in ("claude", "gemini", "deepseek"):
            self.assertEqual(jpeg_size(DEMO / "assets" / f"{n}.jpg"), (1298, 1817), n)
            self.assertIn(f"assets/{n}.jpg", self.html)
        self.assertIn("assets/dashboard.png", self.html)

    def test_no_personal_info(self):
        import getpass, socket
        for s in {getpass.getuser(), socket.gethostname()}:
            self.assertNotIn(s.lower(), self.html.lower(), f"画面里不能出现真实用户名或机器名：{s}")

    def test_offline(self):
        self.assertIsNone(re.search(r"https?://|//cdn|@import", self.html), "不能引用任何外链")

    def test_pure_render(self):
        for bad in ("requestAnimationFrame", "setInterval", "setTimeout", "@keyframes", "Math.random"):
            self.assertNotIn(bad, self.code, bad)
        self.assertIsNone(re.search(r"transition\s*:", self.code), "不能用 CSS transition")
        self.assertIsNone(re.search(r"\banimation\s*:", self.code), "不能用 CSS animation")

    def test_interface(self):
        self.assertRegex(self.html, r"window\.DURATION\s*=\s*57\b")
        self.assertIn("window.renderAt", self.html)
        self.assertIn("window.SCENE_META", self.html)
        m = re.search(r"window\.STILLS\s*=\s*\[([^\]]*)\]", self.html)
        self.assertTrue(m, "缺少 window.STILLS")
        stills = [float(x) for x in m.group(1).split(",") if x.strip()]
        self.assertEqual(stills, [2.6, 6.5, 13.4, 20.4, 26.5, 33.4, 40.5, 48.8, 55.6])

    def test_colors(self):
        for c in ("#F08A4B", "#8A7BFF", "#3E6FDB"):
            self.assertIn(c.lower(), self.html.lower(), c)
        self.assertNotIn("#2fb7d6", self.html.lower(), "DeepSeek 应改用深海蓝 #3E6FDB")

    def test_no_emoji(self):
        emoji = re.findall(r"[\U0001F300-\U0001FAFF☀-⛿✀-➿]", self.html)
        allowed = {"✦", "✧", "♪", "✓", "★", "❯", "▼", "▶", "✔"}
        self.assertEqual(sorted(set(emoji) - allowed), [], "漫符请用 SVG，不要用 emoji")

    def test_fonts(self):
        for f in ("Noto Serif SC", "Noto Sans SC", "Bahnschrift", "Cascadia Code"):
            self.assertIn(f, self.html, f)
        self.assertNotIn("Noto Serif SC Black", self.html)

    def test_story_anchors(self):
        anchors = ["orch 使用示范", "Claude · 总指挥", "Gemini · 副指挥", "DeepSeek · 执行",
                   "plans/2026-11-24-claude.md", "plans/20261124-2257-gemini.md",
                   "plans/2026-11-24-options.md", "混合推荐", "tests/test_dashboard.py",
                   "python orch.py dispatch tasks/dashboard-redesign.md", "python orch.py dashboard",
                   "VERDICT: FIX", "fix1", "fix2", "18 / 18", "b8b1251",
                   "Claude 总指挥 · Gemini 编剧 · DeepSeek 制作"]
        for a in anchors:
            self.assertIn(a, self.html, a)


if __name__ == "__main__":
    unittest.main()
