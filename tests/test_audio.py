"""示范短片配乐 + 音效的验收测试（零依赖）。

先运行  python demo/audio_build.py  生成产物，再运行  python -m unittest tests.test_audio -v
规范见 plans/2026-11-25-audio-final.md。
"""
from __future__ import annotations

import array
import importlib
import json
import math
import re
import subprocess
import sys
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "demo"
OUT = DEMO / "out"
AUD = OUT / "audio"
sys.path.insert(0, str(DEMO))

KEY_CUES = {"op_claude": 0.0, "op_gemini": 0.8, "op_deepseek": 1.6, "op_title": 2.4,
            "menu_dim": 15.55, "lock": 18.1, "dispatch_beam": 23.0, "eye_cut": 38.2,
            "fix_stamp": 38.45, "tests_pass": 46.8, "commit": 51.5}


def ffmpeg() -> str:
    for d in (DEMO, ROOT / "promo"):
        p = d / "node_modules" / "ffmpeg-static" / "ffmpeg.exe"
        if p.exists():
            return str(p)
        p = d / "node_modules" / "ffmpeg-static" / "ffmpeg"
        if p.exists():
            return str(p)
    raise unittest.SkipTest("找不到 ffmpeg-static")


def read_wav(p: Path):
    with wave.open(str(p), "rb") as w:
        params = (w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes())
        data = array.array("h", w.readframes(w.getnframes()))
    return params, data


def rms_db(data, rate, ch, t0, t1):
    a, b = int(t0 * rate) * ch, int(t1 * rate) * ch
    seg = data[a:b]
    if not seg:
        return -120.0
    s = sum(x * x for x in seg) / len(seg)
    return 10 * math.log10(s / (32768.0 ** 2)) if s > 0 else -120.0


def probe(path: Path) -> str:
    r = subprocess.run([ffmpeg(), "-hide_banner", "-i", str(path)], capture_output=True)
    return r.stderr.decode("utf-8", "replace")


class TestStatic(unittest.TestCase):
    def test_files(self):
        for p in ("synth.py", "score.py", "audio_build.py"):
            self.assertTrue((DEMO / p).is_file(), p)
        gi = (DEMO / ".gitignore").read_text(encoding="utf-8")
        for pat in ("out/audio/", "out/*.m4a", "out/*.wav"):
            self.assertIn(pat, gi)

    def test_stdlib_only_and_seeded(self):
        for p in ("synth.py", "score.py", "audio_build.py"):
            src = (DEMO / p).read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"^\s*(import|from)\s+(numpy|scipy|pydub|requests|urllib)\b", src, re.M), p)
            self.assertIsNone(re.search(r"https?://", src), p)
            self.assertIsNone(re.search(r"\brandom\.(random|uniform|randint|choice|gauss|seed)\(", src),
                              f"{p}：不能调用全局 random，请用 random.Random(种子)")


class TestScore(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = importlib.import_module("score")

    def test_dialogue_matches_html(self):
        html = (DEMO / "index.html").read_text(encoding="utf-8")
        i = html.index("const SCENE_META = [")
        block = html[i:html.index("window.SCENE_META", i)]
        n_html = len(re.findall(r"\bwho\s*:\s*['\"](claude|gemini|deepseek)['\"]", block))
        lines = self.score.dialogue_lines()
        self.assertGreater(len(lines), 10)
        self.assertEqual(len(lines), n_html, "台词数应与 index.html 的 SCENE_META 一致")

    def test_duck_windows_follow_lines(self):
        lines = self.score.dialogue_lines()
        wins = self.score.duck_windows()
        for ln in lines:
            self.assertTrue(any(abs(s - ln["start"]) <= 0.02 for s, _ in wins), ln)

    def test_key_cues(self):
        cues = self.score.cues()
        for cid, t in KEY_CUES.items():
            hits = [c for c in cues if c["id"] == cid]
            self.assertTrue(hits, f"缺少关键音效 {cid}")
            self.assertAlmostEqual(hits[0]["t"], t, delta=0.01, msg=cid)
        for c in cues:
            self.assertGreaterEqual(c["t"], 0.0)
            self.assertLessEqual(c["t"], 57.0)


class TestStems(unittest.TestCase):
    STEMS = ("bgm", "sfx_ui", "sfx_voice", "duck_key", "bgm_ducked")

    @classmethod
    def setUpClass(cls):
        missing = [s for s in cls.STEMS if not (AUD / f"{s}.wav").exists()]
        if missing:
            raise AssertionError(f"缺少分轨 {missing}，请先运行 python demo/audio_build.py")
        cls.wavs = {s: read_wav(AUD / f"{s}.wav") for s in cls.STEMS}

    def test_format(self):
        for s, ((rate, ch, sw, n), _) in self.wavs.items():
            self.assertEqual((rate, ch, sw), (48000, 2, 2), s)
            self.assertAlmostEqual(n / rate, 57.0, delta=0.05, msg=s)

    def test_no_clipping(self):
        for s in ("bgm", "sfx_ui", "sfx_voice"):
            _, d = self.wavs[s]
            run = worst = 0
            for x in d:
                run = run + 1 if x >= 32767 or x <= -32768 else 0
                worst = max(worst, run)
            self.assertLess(worst, 4, f"{s} 有连续削波")

    def test_bgm_never_dead(self):
        (rate, ch, _, n), d = self.wavs["bgm"]
        for t0 in range(0, 55, 5):
            self.assertGreater(rms_db(d, rate, ch, t0, t0 + 5), -50, f"bgm 在 {t0}-{t0 + 5}s 几乎无声")

    def test_ducking_depth(self):
        (rate, ch, _, _), raw = self.wavs["bgm"]
        _, duck = self.wavs["bgm_ducked"]
        lines = importlib.import_module("score").dialogue_lines()
        diffs = []
        for ln in lines:
            t0, t1 = ln["start"] + 0.1, min(ln["start"] + 0.6, ln["end"])
            if t1 - t0 < 0.2:
                continue
            diffs.append(rms_db(duck, rate, ch, t0, t1) - rms_db(raw, rate, ch, t0, t1))
        avg = sum(diffs) / len(diffs)
        self.assertTrue(-6.0 <= avg <= -2.0, f"台词打字期 BGM 平均被压低 {avg:.2f} dB，应在 -6 ~ -2 dB")
        # 无台词的高潮窗不应被压
        for t0, t1 in ((46.8, 47.4), (23.0, 23.6)):
            self.assertGreater(rms_db(duck, rate, ch, t0, t1) - rms_db(raw, rate, ch, t0, t1), -1.5, (t0, t1))


class TestFinal(unittest.TestCase):
    def test_original_untouched_silent(self):
        info = probe(OUT / "orch-demo.mp4")
        self.assertIn("1920x1080", info)
        self.assertNotIn("Audio:", info, "原无声版 orch-demo.mp4 不应被改动")

    def test_muxed(self):
        p = OUT / "orch-demo-bgm.mp4"
        self.assertTrue(p.exists(), "缺少 demo/out/orch-demo-bgm.mp4")
        info = probe(p)
        self.assertRegex(info, r"Video: h264.*1920x1080.*30 fps")
        self.assertRegex(info, r"Audio: aac.*48000 Hz, stereo")
        m = re.search(r"Duration: 00:00:(\d+\.\d+)", info)
        self.assertAlmostEqual(float(m.group(1)), 57.0, delta=0.1)

    def test_loudness(self):
        r = subprocess.run([ffmpeg(), "-hide_banner", "-i", str(OUT / "orch-demo-bgm.mp4"), "-vn",
                            "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True)
        txt = r.stderr.decode("utf-8", "replace")
        j = json.loads(txt[txt.rindex("{"):txt.rindex("}") + 1])
        self.assertTrue(-15.5 <= float(j["input_i"]) <= -13.0, j["input_i"])
        self.assertLessEqual(float(j["input_tp"]), -1.0, j["input_tp"])
        self.assertGreaterEqual(float(j["input_lra"]), 6.0, f"响度范围 LRA={j['input_lra']}，动态太平（目标 7–9 LU）")

    def test_tail_fade(self):
        # 不用 tempfile：Python 3.13 在 Windows 上建的临时目录权限受限，ffmpeg 写不进去
        w = AUD / "_test_tail.wav"
        try:
            subprocess.run([ffmpeg(), "-hide_banner", "-y", "-i", str(OUT / "orch-demo-bgm.mp4"), "-vn",
                            "-ss", "56.85", "-t", "0.15", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(w)],
                           capture_output=True, check=True)
            (rate, ch, _, _), data = read_wav(w)
            self.assertLess(rms_db(data, rate, ch, 0, 0.15), -45)
        finally:
            w.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
