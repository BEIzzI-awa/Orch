"""乐谱、时间轴与音效事件表（方向 B：爵士 × 芯片音乐，F 大调 / 150 BPM）。

时间轴唯一事实来源是 demo/index.html 里的 `const SCENE_META` 与 `window.DURATION`；
本模块只读解析，不修改页面。所有构建函数都写入 synth.Bus，不直接碰文件。

编曲按场景分段生成：S0 / S1–S2 / S3 悬停 / S4–S5 / S6 潜行 / S6 审讯 /
S7 冲刺 / S7 18/18 / S8 谢幕。段落电平由 `_apply_envelope()` 的 dB 阶梯统一
施加，声部密度由各段自己的开关决定；这样既不会互相污染，也能精确对齐
15.55 / 18.10 / 38.20 / 38.45 / 43.50 / 46.80 / 50.50 这些画面硬切点。
"""
from __future__ import annotations

import math
import random
import re
import zlib
from pathlib import Path

import synth

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "demo" / "index.html"

_PC = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4,
       "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9,
       "A#": 10, "Bb": 10, "B": 11}


def hz(name: str) -> float:
    m = re.fullmatch(r"([A-G][#b]?)(-?\d+)", name)
    if not m:
        raise ValueError(name)
    midi = 12 * (int(m.group(2)) + 1) + _PC[m.group(1)]
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def _read_html() -> str:
    return HTML.read_text(encoding="utf-8")


def duration() -> float:
    m = re.search(r"const DURATION\s*=\s*([\d.]+)", _read_html())
    return float(m.group(1)) if m else 57.0


DURATION = duration()

# §3 的关键事件：除段落重音外，duck_key 也要在这些时刻之前收尾，
# 保证高潮画面不被侧链压住。
KEY_TIMES = (0.0, 0.8, 1.6, 2.4, 15.55, 18.1, 23.0, 38.2, 38.45, 46.8, 51.5)

_LINE_RE = re.compile(
    r"\{\s*who:\s*'(claude|gemini|deepseek)',\s*start:\s*([\d.]+),\s*"
    r"end:\s*([\d.]+),\s*text:\s*'([^']*)'\s*\}"
)


def dialogue_lines() -> list[dict]:
    html = _read_html()
    a = html.index("const SCENE_META = [")
    b = html.index("window.SCENE_META", a)
    out = []
    for m in _LINE_RE.finditer(html[a:b]):
        out.append({"who": m.group(1), "start": float(m.group(2)),
                    "end": float(m.group(3)), "text": m.group(4)})
    return out


def _typing_end(ln: dict) -> float:
    text = ln["text"]
    step = min(0.036, (ln["end"] - ln["start"]) * 0.45 / max(1, len(text)))
    return ln["start"] + step * len(text) + 0.08


def duck_windows() -> list[tuple[float, float]]:
    """每句台词的 BGM 避让窗口：从台词 start 起，到打字结束。

    若窗口尾巴撞上画面关键重音（派活光束、18/18 爆发等），提前 0.12s 收尾，
    让重音落在没有被压过的 BGM 上。
    """
    wins = []
    for ln in dialogue_lines():
        start = ln["start"]
        end = min(_typing_end(ln), DURATION - 0.1)
        for kt in KEY_TIMES:
            if start < kt <= end + 0.12:
                end = min(end, kt - 0.12)
        end = max(end, start + 0.05)
        wins.append((round(start, 4), round(end, 4)))
    return wins


# --------------------------------------------------------------------------
# 和声、低音线与动机
# --------------------------------------------------------------------------

CHORDS = {
    "Bbmaj7": ["Bb2", "Bb3", "D4", "F4", "A4"],
    "Am7": ["A2", "A3", "C4", "E4", "G4"],
    "D7b9": ["D2", "D3", "F#4", "A4", "C5", "Eb5"],
    "Gm9": ["G2", "G3", "Bb3", "D4", "F4", "A4"],
    "C13": ["C2", "C3", "E3", "Bb3", "D4", "A4"],
    "Fmaj9": ["F2", "F3", "A3", "C4", "E4", "G4"],
    "Dm": ["D3", "D4", "F4", "A4"],
    "C#dim7": ["C#3", "C#4", "E4", "G4", "Bb4"],
    "Dm/C": ["C3", "D3", "F4", "A4"],
    "G7/B": ["B2", "B3", "D4", "F4", "G4"],
    "A7alt": ["A2", "A3", "C#4", "F4", "G4", "Bb4"],
}

# 每小节 4 拍的低音线：全部取和弦内音，不再无脑套「根–五–六–八度」。
# S6 审讯整体放在 D3–E2 这一条八度内：根音连续下行
# D3 → C#3 → C3 → B2 → A2 → G2 → F2 → E2，中途不往上跳。
BASS_LINE = {
    "Bbmaj7": ["Bb2", "F3", "G3", "Bb3"],
    "Am7": ["A2", "E3", "G3", "A3"],
    "D7b9": ["D2", "A2", "C3", "Eb3"],
    "Gm9": ["G2", "D3", "F3", "A3"],
    "C13": ["C2", "G2", "Bb2", "D3"],
    "Fmaj9": ["F2", "C3", "E3", "G3"],
    "Dm": ["D3", "A3", "D3", "F3"],
    "C#dim7": ["C#3", "G3", "E3", "Bb3"],
    "Dm/C": ["C3", "A3", "D3", "F3"],
    "G7/B": ["B2", "D3", "F3", "G3"],
    "A7alt": ["A2", "G2", "F2", "E2"],
}

# 主循环 4 小节：Bb | Am7 D7b9 | Gm9 | C13。
CHORUS_PROG = [("Bbmaj7", 1.6), ("Am7", 0.8), ("D7b9", 0.8),
               ("Gm9", 1.6), ("C13", 1.6)]

# 方向 B 总主题「星轨切分跳音」（F 大调，时间单位是拍）
THEME = [(0.0, 0.5, "C5"), (0.5, 0.5, "D5"), (1.0, 1.0, "F5"),
         (2.0, 0.5, "A5"), (2.5, 0.5, "G5"), (3.0, 1.0, "E5"),
         (4.0, 0.5, "D5"), (4.5, 1.5, "C5")]

# 三位角色动机：方向 A（D 大调）整体上移小三度到 F 大调
CLAUDE_MOTIF = [(0.0, 0.75, "F5"), (0.75, 0.75, "C5"),
                (1.5, 0.75, "D5"), (2.25, 1.0, "A5")]
# 与 THEME 同段出现时降八度，避免 C5–A5 音域撞车。
CLAUDE_LOW = [(0.0, 0.75, "F4"), (0.75, 0.75, "C4"),
              (1.5, 0.75, "D4"), (2.25, 1.0, "A4")]
GEMINI_MOTIF = [(0.0, 0.5, "A5"), (0.5, 0.5, "C6"), (1.0, 0.75, "E6"),
                (1.75, 0.5, "D6"), (2.25, 0.75, "C6")]
DEEPSEEK_MOTIF = [(0.0, 0.25, "G4"), (0.25, 0.25, "Bb4"),
                  (0.5, 0.25, "D5"), (0.75, 0.25, "F5"), (1.0, 0.5, "A5")]
# S7 的 D 小调像素冲刺（16 分音符，两拍半 + 收尾）
SPRINT_DM = [(0.0, 0.25, "D5"), (0.25, 0.25, "F5"),
             (0.5, 0.25, "A5"), (0.75, 0.25, "D6"),
             (1.0, 0.25, "C6"), (1.25, 0.25, "A5"), (1.5, 0.5, "F5"),
             (2.0, 0.25, "G5"), (2.25, 0.25, "A5"),
             (2.5, 0.5, "D6"), (3.0, 1.0, "A5")]

# 16 分琶音按当前和弦换音，全部落在和弦内；统一放在 C5 以上。
ARP_LINE = {
    "Bbmaj7": ["D5", "F5", "A5", "Bb5"],
    "Am7": ["C5", "E5", "G5", "A5"],
    "D7b9": ["F#5", "A5", "C6", "Eb6"],
    "Gm9": ["Bb4", "D5", "F5", "A5"],
    "C13": ["E5", "Bb5", "D6", "A5"],
    "Fmaj9": ["A4", "C5", "E5", "G5"],
    "Dm": ["D5", "F5", "A5", "D6"],
}

BEAT = 0.4
BAR = 1.6

COMP_BEATS = ((1, -0.12), (3, 0.12))

# 段落电平阶梯（dB，以 S4–S5 为 0 dB 基准）。
ENVELOPE = (
    (0.00, -2.0), (2.99, -2.0), (3.02, -4.5),       # S0 → S1/S2
    (15.51, -4.5), (15.55, -60.0), (15.60, -60.0),   # 15.55 前 40ms 收干净
    (15.63, -11.5), (18.08, -11.5), (18.11, 0.0),    # S3 悬停 → 18.10 锁定
    (34.99, 0.0), (35.02, -7.0),                     # S6 潜行 −7 dB 起
    (38.19, -2.0), (38.20, -60.0),                    # 急停
    (38.45, -60.0), (38.47, 3.0),                    # 审讯 +3 dB
    (46.79, 3.0), (46.81, 3.5),                       # 18/18 +3.5 dB
    (50.49, 3.5), (50.55, -5.0),                      # S8 −5 dB 起
    (56.25, -12.0), (57.00, -12.0),                   # S8 落到 −12 dB
)


def _db(x: float) -> float:
    return 10.0 ** (x / 20.0)


def _swing(t: float, origin: float, grid: float = 0.2,
           amount: float = 0.024) -> float:
    """56:44 摇摆：把落在反拍网格上的音往后推固定毫秒数。"""
    if grid <= 0.0:
        return t
    k = int(round((t - origin) / grid))
    if abs((t - origin) - k * grid) < 1e-6 and k % 2 == 1:
        return t + amount
    return t


def _events(t0: float, t1: float) -> list[tuple[float, float, str]]:
    """按主循环和声铺 [t0, t1)；最后一段按 t1 截断，绝不溢出。"""
    out: list[tuple[float, float, str]] = []
    t = t0
    i = 0
    while t < t1 - 1e-6:
        name, length = CHORUS_PROG[i % len(CHORUS_PROG)]
        length = min(length, t1 - t)
        out.append((t, length, name))
        t += length
        i += 1
    return out


def _seq(bus: synth.Bus, t0: float, seq, table_name: str, amp: float,
         pan: float = 0.0, decay: float = 0.32, gain: float = 1.0,
         grid: float = 0.2, *, origin: float) -> None:
    """按拍铺动机。

    `origin` 是摇摆网格的原点（段落小节起点），必须由调用方显式传入，
    不能用本次调用传入的 `t0`：否则相对小节偏半拍起音的动机（3.2 / 18.7 /
    50.7）会把落在正拍上的音推后 24ms。
    """
    for off, dur, name in seq:
        t = t0 + off * BEAT
        amount = 0.024 if grid >= 0.2 else 0.012
        synth.add_note(bus, _swing(t, origin, grid, amount), dur * BEAT,
                       hz(name), amp * gain, table_name=table_name, pan=pan,
                       attack=0.004, decay=decay, release=0.06)


def _arp_span(bus: synth.Bus, t0: float, t1: float, names,
              step: float = 0.1, amp: float = 0.03, pan: float = 0.0,
              gain: float = 1.0, *, origin: float) -> None:
    t = t0
    k = 0
    while t < t1 - 1e-6:
        synth.add_note(bus, _swing(t, origin, step, 0.012), step * 1.1,
                       hz(names[k % len(names)]), amp * gain,
                       table_name="mallet", pan=pan, attack=0.002,
                       decay=0.10, release=0.04)
        k += 1
        t += step


def _bass_bar(bus: synth.Bus, bt: float, name: str, length: float = BAR,
              amp: float = 0.10, gain: float = 1.0) -> None:
    """按拍铺低音；每个音都被 `length` 截断，半小节和弦不会溢进下一小节。"""
    for beat, n in enumerate(BASS_LINE[name]):
        off = beat * BEAT
        if off >= length - 1e-6:
            break
        dur = min(0.34, length - off)
        synth.add_note(bus, bt + off, dur, hz(n), amp * gain,
                       table_name="tri", attack=0.006, decay=0.22,
                       sustain=0.25, release=0.04)


def _comp_bar(bus: synth.Bus, bt: float, name: str, length: float = BAR,
              amp: float = 0.042, gain: float = 1.0,
              beats=COMP_BEATS) -> None:
    """Rhodes 切分和弦：只落在 1/3 拍，且不越过 `length`。"""
    notes = CHORDS[name][2:]
    for beat, pan in beats:
        off = beat * BEAT
        if off >= length - 1e-6:
            continue
        dur = min(0.22, length - off)
        for i, n in enumerate(notes):
            synth.add_note(bus, bt + off + i * 0.012, dur, hz(n),
                           amp * gain, table_name="rhodes", pan=pan,
                           attack=0.004, decay=0.16, release=0.05)


def _drums_bar(bus: synth.Bus, bt: float, bar: int, kick: float = 0.20,
               snare: float = 0.10, hats: int = 8, hat_amp: float = 0.032,
               end: float | None = None, gain: float = 1.0) -> None:
    seed = 500 + bar * 17

    def ok(t: float) -> bool:
        return end is None or t < end - 1e-9

    if kick > 0.0:
        if ok(bt):
            synth.add_kick(bus, bt, kick * gain)
        if ok(bt + 0.8):
            synth.add_kick(bus, bt + 0.8, kick * 0.8 * gain)
    if snare > 0.0:
        if ok(bt + 0.4):
            synth.add_snare(bus, bt + 0.4, snare * gain, seed=seed)
        if ok(bt + 1.2):
            synth.add_snare(bus, bt + 1.2, snare * 0.9 * gain, seed=seed + 1)
    step = BAR / hats
    for k in range(hats):
        tt = bt + k * step
        if not ok(tt):
            continue
        if step >= 0.2:
            tt = _swing(tt, bt, 0.2, 0.024)
            open_hat = k % 4 == 3
        else:
            tt = _swing(tt, bt, 0.1, 0.012)
            open_hat = k % 8 == 7
        synth.add_hat(bus, tt, hat_amp * gain, open_hat=open_hat,
                      seed=seed + 2 + k)


# --------------------------------------------------------------------------
# 分段编曲
# --------------------------------------------------------------------------

def _s0(bus: synth.Bus) -> None:
    """S0：只留低频地基和三卡和弦刺；冲击/风声交给 sfx_ui。"""
    synth.add_note(bus, 0.0, 2.9, hz("F2"), 0.040, table_name="tri",
                   attack=0.02, decay=3.0, release=0.12)
    synth.add_note(bus, 0.8, 2.1, hz("F3"), 0.020, table_name="sine",
                   attack=0.02, decay=3.0, release=0.12)
    for t in (0.0, 0.8, 1.6):
        synth.add_kick(bus, t, 0.10)
    synth.add_stab(bus, 0.0, [hz("F4"), hz("C5")], amp=0.14, pan=-0.25)
    synth.add_stab(bus, 0.8, [hz("A5"), hz("E6")], amp=0.11,
                   table_name="bell", pan=0.25)
    synth.add_stab(bus, 1.6, [hz("C5"), hz("G5")], amp=0.12,
                   table_name="mallet", pan=0.0)


def _verse(bus: synth.Bus) -> None:
    """S1–S2：3.00–15.55。S1 只有轻底鼓 + 8 分闭镲，S2 加入轻军鼓与芯片领奏。

    `_events(3.0, 15.55)` 的小节网格是 3.0 / 4.6 / 6.2 / 7.8 / 9.4 …，S2 的鼓、
    贝斯与领奏必须从 7.80 接上，不能另起 8.0 的网格（那会整段错开半拍）。
    """
    for t, length, name in _events(3.0, 15.55):
        _bass_bar(bus, t, name, length=length, amp=0.075)
        beats = ((3, 0.12),) if t < 7.8 - 1e-9 else COMP_BEATS
        _comp_bar(bus, t, name, length=length, amp=0.032, beats=beats)

    for bt in (3.0, 4.6, 6.2):
        _drums_bar(bus, bt, int(round(bt / BAR)), kick=0.11, snare=0.0,
                   hats=8, hat_amp=0.020, end=7.8)
    bt = 7.8
    while bt < 15.55 - 1e-6:
        _drums_bar(bus, bt, int(round(bt / BAR)), kick=0.11, snare=0.06,
                   hats=8, hat_amp=0.022, end=15.55)
        bt += BAR

    # S1：Claude 主题用 rhodes；S2：THEME 由 square25 领奏，水晶音盒叠高。
    _seq(bus, 3.2, THEME, "rhodes", 0.060, pan=-0.20, decay=0.30, origin=3.0)
    _seq(bus, 6.2, CLAUDE_MOTIF, "rhodes", 0.050, pan=0.10, decay=0.35,
         origin=3.0)
    _seq(bus, 7.8, THEME, "square25", 0.042, pan=-0.15, decay=0.16,
         origin=3.0)
    _seq(bus, 7.8, THEME, "glass", 0.016, pan=0.28, decay=0.45, origin=3.0)
    _seq(bus, 11.0, GEMINI_MOTIF, "glass", 0.060, pan=0.28, decay=0.35,
         origin=3.0)
    _seq(bus, 12.6, GEMINI_MOTIF, "glass", 0.050, pan=-0.24, decay=0.35,
         origin=3.0)


def _hold(bus: synth.Bus) -> None:
    """S3：15.55–18.10 只留 Gm9 → C13sus4 的空气感 Pad。"""
    for i, n in enumerate(("G3", "Bb3", "D4", "F4")):
        synth.add_note(bus, 15.62, 1.05, hz(n), 0.050, table_name="pad",
                       pan=(i - 1.5) * 0.16, attack=0.24, decay=3.0,
                       release=0.18)
    for i, n in enumerate(("C4", "F4", "G4", "Bb4")):
        synth.add_note(bus, 16.80, 1.15, hz(n), 0.050, table_name="pad",
                       pan=(i - 1.5) * 0.16, attack=0.24, decay=3.0,
                       release=0.18)
    synth.add_note(bus, 17.70, 0.35, hz("G5"), 0.018, table_name="glass",
                   pan=0.2, attack=0.02, decay=0.35, release=0.15)


def _chorus(bus: synth.Bus) -> None:
    """S4–S5：18.10–35.00，完整节奏组 + 随和弦换音的 16 分琶音。"""
    events = _events(18.1, 35.0)
    for t, length, name in events:
        _bass_bar(bus, t, name, length=length, amp=0.10)
        _comp_bar(bus, t, name, length=length, amp=0.042)
        for i, n in enumerate(CHORDS[name][1:]):
            synth.add_note(bus, t, length * 0.96, hz(n), 0.015,
                           table_name="pad", pan=(i - 2) * 0.10,
                           attack=0.06, decay=2.0, release=0.15)

    bt = 18.1
    while bt < 35.0 - 1e-6:
        _drums_bar(bus, bt, int(round(bt / BAR)), kick=0.20, snare=0.10,
                   hats=8, hat_amp=0.032, end=35.0)
        bt += BAR

    _seq(bus, 18.7, THEME, "rhodes", 0.060, pan=0.0, decay=0.30, origin=18.1)
    _seq(bus, 20.0, CLAUDE_LOW, "rhodes", 0.045, pan=-0.10, decay=0.35,
         origin=18.1)
    # 24.10 / 30.50 都是所在小节的第 4 拍（24.5、30.9 换和弦前的弱起），
    # 原来的 24.00 / 30.40 相对 18.10 的小节网格偏了 16 分，8 分音全落不到
    # 摇摆网格上；对齐后和踩镲、贝斯共用同一条 0.2s 网格。
    _seq(bus, 24.1, THEME, "square25", 0.042, pan=-0.15, decay=0.16,
         origin=18.1)
    # 27.70 是 Gm9 小节第一拍：G4-Bb4-D5-F5-A5 全是和弦内音，
    # 不再在 26.80 的 D7b9（F#）上吹 F5。
    _seq(bus, 27.7, DEEPSEEK_MOTIF, "mallet", 0.050, pan=0.30, decay=0.18,
         origin=18.1)
    _seq(bus, 30.5, GEMINI_MOTIF, "glass", 0.045, pan=0.30, decay=0.35,
         origin=18.1)

    for t, length, name in events:
        a = max(t, 23.0)
        b = min(t + length, 34.8)
        if b <= a:
            continue
        pan = 0.25 if t < 28.0 else -0.22
        _arp_span(bus, a, b, ARP_LINE[name], step=0.1, amp=0.030, pan=pan,
                  origin=18.1)


def _stealth(bus: synth.Bus) -> None:
    """S6 潜行：35.00–38.20，只留 D2 脉冲和极轻的渐强军鼓滚奏。"""
    t = 35.0
    while t < 38.2 - 1e-6:
        synth.add_note(bus, t, 0.18, hz("D2"), 0.10, table_name="tri",
                       attack=0.005, decay=0.12, sustain=0.10, release=0.03)
        t += BEAT

    roll = 37.2
    k = 0
    while roll < 38.18:
        p = (roll - 37.2) / 0.98
        synth.add_snare(bus, roll, 0.020 + 0.100 * (p ** 1.5),
                        pan=0.05, seed=1000 + k)
        roll += 0.10
        k += 1


def _interrogate(bus: synth.Bus) -> None:
    """S6 审讯：38.45–43.50，D 小调下行半音贝斯 + 锯齿 Lead + 强鼓点。"""
    # 和弦全部落在 150 BPM 的 0.4s 网格上：1.6 / 0.8 / 0.8 / 0.8 / 0.8。
    chords = [("Dm", 38.45, 1.6), ("C#dim7", 40.05, 0.8),
              ("Dm/C", 40.85, 0.8), ("G7/B", 41.65, 0.8)]
    for name, t, length in chords:
        _bass_bar(bus, t, name, length=length, amp=0.105)
        _comp_bar(bus, t, name, length=length, amp=0.045)
        synth.add_stab(bus, t, [hz(n) for n in CHORDS[name][2:]],
                       amp=0.060, table_name="saw", dur=min(0.45, length))

    # A7alt：A–G–F–E，把下行半音线补完。
    for i, n in enumerate(("A2", "G2", "F2", "E2")):
        synth.add_note(bus, _swing(42.45 + i * 0.2, 38.45, 0.2, 0.024), 0.17,
                       hz(n), 0.105, table_name="tri", attack=0.006,
                       decay=0.14, sustain=0.20, release=0.03)
    _comp_bar(bus, 42.45, "A7alt", length=0.8, amp=0.045)
    synth.add_stab(bus, 42.45, [hz(n) for n in CHORDS["A7alt"][2:]],
                   amp=0.060, table_name="saw", dur=0.45)

    # 锯齿 Lead 跟着每个和弦走内部音；摇摆和同段踩镲共用 38.45 这个小节原点。
    leads = [
        (38.45, 1.6, ("D5", "F5", "A5", "D6")),
        (40.05, 0.8, ("C#5", "E5", "G5", "Bb5")),
        (40.85, 0.8, ("C5", "F5", "A5", "D6")),
        (41.65, 0.8, ("B4", "D5", "F5", "G5")),
        (42.45, 0.8, ("A4", "C#5", "F5", "G5")),
    ]
    for t, length, notes in leads:
        k = 0
        tt = t
        while tt < t + length - 1e-6:
            synth.add_note(bus, _swing(tt, 38.45, 0.2, 0.024), 0.17,
                           hz(notes[k % len(notes)]), 0.055,
                           table_name="saw", pan=0.18 if k % 2 else -0.18,
                           attack=0.003, decay=0.13, release=0.04)
            k += 1
            tt += 0.2

    # 强鼓点：每 0.8s 一记底鼓，反拍军鼓，8 分闭镲。
    for i in range(6):
        synth.add_kick(bus, 38.45 + i * 0.8, 0.20 if i % 2 == 0 else 0.16)
        synth.add_snare(bus, 38.85 + i * 0.8, 0.085, seed=1200 + i)
    tt = 38.45
    k = 0
    while tt < 43.25 - 1e-6:
        synth.add_hat(bus, _swing(tt, 38.45, 0.2, 0.024), 0.030,
                      open_hat=(k % 4 == 3), seed=1300 + k)
        tt += 0.2
        k += 1
    for i in range(4):
        synth.add_snare(bus, 43.25 + i * 0.05, 0.05 + i * 0.015,
                        seed=1400 + i)


def _sprint(bus: synth.Bus) -> None:
    """S7 冲刺：43.50–46.80，D 小调 square25 像素冲刺 + 密集 16 分鼓。"""
    # 46.40 的 C13 属准备之前收住：只跑 7 个八分音符（最后一个 45.90 起，
    # 45.90 + 0.30 + 0.04 release = 46.24），不再有 46.30 的 A2 溢进来。
    for i, n in enumerate(("D2", "A2", "D3", "A2") * 2):
        if i >= 7:
            break
        synth.add_note(bus, 43.5 + i * BEAT, 0.30, hz(n), 0.105,
                       table_name="tri", attack=0.006, decay=0.18,
                       sustain=0.20, release=0.04)
    for t in (43.5, 44.3, 45.1, 45.9):
        # 45.90 这记 Dm 电钢缩到 0.40s（+0.08 release = 46.38），
        # 让 46.40 的 C13 干净切入，A2/C2 低频不再打架。
        dur = 0.40 if t > 45.85 else 0.55
        synth.add_stab(bus, t, [hz(n) for n in CHORDS["Dm"][2:]],
                       amp=0.050, table_name="rhodes", dur=dur)

    _drums_bar(bus, 43.5, 27, kick=0.22, snare=0.11, hats=16,
               hat_amp=0.030, end=46.7)
    _drums_bar(bus, 45.1, 28, kick=0.22, snare=0.11, hats=16,
               hat_amp=0.030, end=46.7)
    for i in range(4):
        synth.add_snare(bus, 46.50 + i * 0.075, 0.05 + i * 0.02,
                        seed=1500 + i)

    _seq(bus, 43.5, SPRINT_DM, "square25", 0.045, pan=-0.10,
         decay=0.14, grid=0.1, origin=43.5)
    _seq(bus, 45.1, SPRINT_DM, "square25", 0.045, pan=0.12,
         decay=0.14, grid=0.1, origin=43.5)


def _climax(bus: synth.Bus) -> None:
    """S7 18/18：46.80–50.50，C13 属准备后强切 Fmaj9。"""
    # 46.40–46.80：C13 属准备（只铺上半部，避免和 Am7/D7b9 的尾巴打架）。
    synth.add_stab(bus, 46.4, [hz(n) for n in CHORDS["C13"][2:]],
                   amp=0.070, table_name="rhodes", dur=0.38)
    synth.add_note(bus, 46.4, 0.38, hz("C2"), 0.070, table_name="tri",
                   attack=0.004, decay=0.20, sustain=0.20, release=0.04)

    for t in (46.8, 48.4):
        _bass_bar(bus, t, "Fmaj9", length=1.6, amp=0.105)
        _comp_bar(bus, t, "Fmaj9", length=1.6, amp=0.045)
    _drums_bar(bus, 46.8, 29, kick=0.22, snare=0.11, hats=16,
               hat_amp=0.030, end=50.1)
    _drums_bar(bus, 48.4, 30, kick=0.22, snare=0.11, hats=16,
               hat_amp=0.030, end=50.1)

    synth.add_stab(bus, 46.8, [hz(n) for n in CHORDS["Fmaj9"][1:]],
                   amp=0.090, table_name="rhodes", dur=1.8)
    _seq(bus, 46.8, [(0, 0.5, "F5"), (0.5, 0.5, "A5"), (1, 0.5, "C6"),
                     (1.5, 0.5, "F6"), (2, 1.0, "E6"), (3, 1.0, "C6")],
         "bell", 0.060, pan=0.10, decay=0.45, origin=46.8)
    _seq(bus, 46.8, [(0, 0.5, "F5"), (0.5, 0.5, "A5"), (1, 0.5, "C6"),
                     (1.5, 0.5, "F6")],
         "square25", 0.018, pan=-0.25, decay=0.20, origin=46.8)

    # 50.00–50.50：Fmaj9 尾音 + 半小节轻鼓，把 S7 尾巴一直铺到 S8 的 50.50，
    # 不能在 50.08–50.50 掉成 0.42s 的静音（S8 在 50.5 才接上）。
    for i, n in enumerate(("F3", "A3", "C4", "E4")):
        synth.add_note(bus, 49.96, 0.60, hz(n), 0.030, table_name="pad",
                       pan=(i - 1.5) * 0.14, attack=0.03, decay=1.2,
                       release=0.12)
    synth.add_note(bus, 50.0, 0.44, hz("F2"), 0.080, table_name="tri",
                   attack=0.004, decay=0.22, sustain=0.20, release=0.04)
    synth.add_stab(bus, 50.0, [hz(n) for n in CHORDS["Fmaj9"][2:]],
                   amp=0.030, table_name="rhodes", dur=0.40)
    _drums_bar(bus, 50.0, 31, kick=0.14, snare=0.05, hats=8,
               hat_amp=0.020, end=50.5)


def _outro(bus: synth.Bus) -> None:
    """S8：50.50–56.25，撤掉鼓与贝斯，只留 Rhodes / 玻璃 / 八音盒。"""
    # 54.5 之后不再补电钢和弦，只留 Claude 动机的 rhodes 尾音与八音盒。
    for t, name in ((50.5, "Fmaj9"), (52.1, "C13")):
        synth.add_stab(bus, t, [hz(n) for n in CHORDS[name][2:]],
                       amp=0.030, table_name="rhodes", dur=1.4)
    _seq(bus, 50.7, THEME, "glass", 0.055, pan=0.15, decay=0.50, origin=50.5)
    _seq(bus, 52.9, GEMINI_MOTIF, "glass", 0.040, pan=-0.25, decay=0.50,
         origin=50.5)
    # 53.70 轻垫 Fmaj9：接住 54.16–54.30 的缝，再交给 54.30 的 Claude 动机。
    for i, n in enumerate(("F3", "A3", "C4", "E4")):
        synth.add_note(bus, 53.70, 0.75, hz(n), 0.022, table_name="pad",
                       pan=(i - 1.5) * 0.12, attack=0.03, decay=0.8,
                       release=0.15)
    _seq(bus, 54.3, CLAUDE_MOTIF, "rhodes", 0.040, pan=0.10, decay=0.60,
         origin=50.5)
    synth.add_chime(bus, 55.2, [hz("F4"), hz("A4"), hz("C5"), hz("F5"),
                                hz("A5")], amp=0.035, table_name="bell",
                    step=0.04, dur=1.0)


def _apply_envelope(bus: synth.Bus) -> None:
    """按段落 dB 阶梯给整条 BGM 施加增益包络（线性 dB 斜坡）。"""
    left, right = bus.left, bus.right
    n = bus.n
    for i in range(len(ENVELOPE) - 1):
        t0, g0 = ENVELOPE[i]
        t1, g1 = ENVELOPE[i + 1]
        if t1 <= t0:
            continue
        a = max(0, int(round(t0 * synth.RATE)))
        b = min(n, int(round(t1 * synth.RATE)))
        if b <= a:
            continue
        if abs(g1 - g0) < 1e-9:
            g = _db(g0)
            for j in range(a, b):
                left[j] *= g
                right[j] *= g
        else:
            span = b - a
            for j in range(a, b):
                g = _db(g0 + (g1 - g0) * (j - a) / span)
                left[j] *= g
                right[j] *= g


def build_bgm(bus: synth.Bus) -> None:
    _s0(bus)
    _verse(bus)
    _hold(bus)
    _chorus(bus)
    _stealth(bus)
    _interrogate(bus)
    _sprint(bus)
    _climax(bus)
    _outro(bus)

    _apply_envelope(bus)
    bus.clear(38.20, 38.45)   # §2 的 0.25s hit-stop（38.30–38.45 真空）
    bus.clear(56.55, DURATION)  # 让 56.85–57.00 的尾巴真正安静


# --------------------------------------------------------------------------
# 音效 Cue Sheet
# --------------------------------------------------------------------------

def cues() -> list[dict]:
    out: list[dict] = []

    def add(cid: str, t: float, kind: str, **kw) -> None:
        c = {"id": cid, "t": round(float(t), 4), "kind": kind,
             "seed": zlib.crc32(cid.encode("utf-8"))}
        c.update(kw)
        out.append(c)

    # S0：三卡的出现音只做轻点，和弦刺交给 bgm；冲击/风声留在 sfx_ui。
    add("op_claude", 0.0, "blip_high", freq=hz("F5"), pan=-0.25, amp=0.8)
    add("op_claude_whoosh", 0.0, "whoosh", dur=0.35, pan=-0.4)
    add("op_gemini", 0.8, "blip_high", freq=hz("A5"), pan=0.25, amp=0.8)
    add("op_gemini_whoosh", 0.8, "whoosh", dur=0.35, pan=0.4)
    add("op_deepseek", 1.6, "blip_high", freq=hz("C5"), amp=0.8)
    add("op_deepseek_whoosh", 1.6, "whoosh", dur=0.35, pan=0.0)
    add("op_riser", 2.0, "riser", dur=0.4, amp=0.8)
    add("op_title", 2.4, "impact", freqs=[hz("F4"), hz("A4"), hz("C5"),
                                          hz("F5"), hz("A5"), hz("C6")],
        amp=0.8)
    add("s1_wipe", 2.82, "wipe")

    # S1
    add("term_keys", 3.4, "key_run", n=20, step=0.055)
    add("sun_ding", 3.8, "blip_high", freq=hz("F6"), pan=-0.2, amp=0.9)
    add("badges", 4.4, "chime", freqs=[hz("F5"), hz("A5"), hz("C6")], step=0.06)
    add("echo_1", 4.7, "ping", freq=hz("A5"))
    add("echo_2", 5.1, "ping", freq=hz("A5"))
    add("s2_wipe", 7.82, "wipe")

    # S2
    add("cmd_plan", 8.05, "click", pan=-0.1)
    add("card_a", 8.2, "whoosh", dur=0.25, pan=-0.35)
    add("card_b", 9.0, "whoosh", dur=0.25, pan=0.35)
    add("bug_pop", 13.1, "bug_pop", freqs=[hz("C6"), hz("E6"), hz("G6")],
        pan=0.0, table="glass")
    add("s3_wipe", 14.82, "wipe")

    # S3
    add("menu_dim", 15.55, "swell", dur=0.8)
    add("menu_open", 15.9, "menu", freqs=[hz("C6"), hz("G6")], pan=-0.1)
    add("cursor_0", 16.3, "cursor", freq=hz("F5"))
    add("cursor_1", 17.0, "cursor", freq=hz("G5"))
    add("cursor_2", 17.7, "cursor", freq=hz("A5"))
    add("lock", 18.1, "lock", freqs=[hz("F5"), hz("A5"), hz("C6"), hz("F6")])
    add("s4_wipe", 21.32, "wipe")

    # S4
    add("file_drop_1", 21.6, "noise_hit", dur=0.12, pan=-0.2)
    add("file_drop_2", 22.05, "noise_hit", dur=0.12, pan=0.2)
    add("test_scan", 22.0, "test_run", n=18, step=0.035)
    add("cmd_dispatch", 22.5, "click", pan=0.0)
    add("dispatch_beam", 23.0, "beam")
    add("deepseek_join", 23.4, "chime", freqs=[hz("G4"), hz("D5"), hz("G5")],
        step=0.04)
    add("s5_wipe", 27.82, "wipe")

    # S5
    add("board_open", 28.0, "whoosh", dur=0.4, pan=0.0)
    add("sweat_drop", 28.5, "drop", freq=hz("C6"), pan=0.15)
    add("broadcast", 29.0, "ping", freq=hz("C6"))
    add("arc_draw", 29.4, "arc", dur=0.7, pan=0.0)
    add("receipt", 30.1, "chime", freqs=[hz("C6"), hz("F6")], step=0.05)
    add("radar_0", 30.3, "ping", freq=hz("F6"), amp=0.35)
    add("radar_1", 32.3, "ping", freq=hz("F6"), amp=0.35)
    add("radar_2", 34.3, "ping", freq=hz("F6"), amp=0.35)
    add("s6_wipe", 34.82, "wipe")

    # S6：38.20–38.30 只有 100ms 划屏，38.30–38.45 留真空。
    add("shutter", 35.15, "shutter", pan=-0.1)
    add("eye_cut", 38.2, "flash", amp=0.9)
    add("fix_stamp", 38.45, "stamp", freqs=[hz("D5"), hz("Ab5")])
    add("bug_0", 38.8, "alarm", freqs=[hz("D4")], pan=-0.2)
    add("bug_1", 39.02, "alarm", freqs=[hz("Eb4")], pan=0.0)
    add("bug_2", 39.24, "alarm", freqs=[hz("E4")], pan=0.2)
    add("s7_wipe", 43.32, "wipe")

    # S7
    add("rework", 43.6, "whoosh", dur=0.5, pan=-0.3)
    for i, n in enumerate(["F5", "G5", "A5", "Bb5", "C6", "D6"]):
        add(f"test_ok_{i}", 44.4 + i * 0.42, "chime", freqs=[hz(n)],
            step=0.0, table="glass", amp=0.8)
    add("tests_pass", 46.8, "fanfare", freqs=[hz("F3"), hz("A3"), hz("C4"),
                                              hz("F4"), hz("A4"), hz("C5"),
                                              hz("F5"), hz("G5"), hz("F6")])
    add("pass_stamp", 48.9, "pass_stamp", freqs=[hz("A5"), hz("C6"),
                                                 hz("F6")],
        pan=0.1)
    add("s8_wipe", 50.32, "wipe")

    # S8
    add("commit_keys", 50.85, "key_run", n=36, step=0.055, amp=0.75)
    add("stars", 51.0, "stars", n=42, step=0.06)
    add("commit", 51.5, "chime", freqs=[hz("F6")], step=0.0, table="bell",
        amp=1.1)
    add("outro_ping", 52.2, "chime", freqs=[hz("C5"), hz("F5")], step=0.08,
        table="bell")

    return sorted(out, key=lambda c: c["t"])


def build_sfx(bus: synth.Bus) -> None:
    for c in cues():
        synth.play_cue(bus, c)


# --------------------------------------------------------------------------
# 台词打字拟声
# --------------------------------------------------------------------------

_VOICE = {
    "claude": ("F4", 0.034, "rhodes", 0.090),
    "gemini": ("F5", 0.026, "glass", 0.060),
    "deepseek": ("C5", 0.028, "mallet", 0.075),
}


def build_voice(bus: synth.Bus) -> None:
    for ln in dialogue_lines():
        who = ln["who"]
        base_name, dur, table_name, amp = _VOICE[who]
        base = hz(base_name)
        text = ln["text"]
        step = min(0.036, (ln["end"] - ln["start"]) * 0.45 / max(1, len(text)))
        for i, ch in enumerate(text):
            t = ln["start"] + i * step
            if t >= ln["end"] - 0.02:
                break
            if ch.isspace():
                continue
            seed = zlib.crc32(f"{who}|{i}|{ch}".encode("utf-8"))
            rnd = random.Random(seed)
            semis = (-1, 0, 0, 1)[rnd.randrange(4)]
            f = base * (2.0 ** (semis / 12.0))
            pan = (0.18 if who == "claude" else
                   -0.18 if who == "gemini" else 0.0)
            synth.add_note(bus, t, dur, f, amp, table_name=table_name,
                           pan=pan, attack=0.002, decay=dur * 0.7,
                           release=0.02, slide=0.02)
            # 台词里的漫符：✦/✧ 星光、～ 泛音、♪ 音符。
            if ch in ("✦", "✧"):
                synth.add_note(bus, t, 0.22, f * 4.0, amp * 0.8,
                               table_name="bell", pan=pan, attack=0.001,
                               decay=0.08, release=0.12)
            elif ch == "～":
                synth.add_note(bus, t, 0.18, f * 2.0, amp * 0.55,
                               table_name="glass", pan=pan, attack=0.001,
                               decay=0.10, release=0.14)
                synth.add_note(bus, t + 0.05, 0.20, f * 3.0, amp * 0.40,
                               table_name="glass", pan=pan, attack=0.001,
                               decay=0.09, release=0.16)
            elif ch == "♪":
                synth.add_note(bus, t + 0.04, 0.18, f * 1.26, amp * 0.9,
                               table_name="glass", pan=pan, attack=0.001,
                               decay=0.07, release=0.09)


def build_duck_key(bus: synth.Bus) -> None:
    """1kHz 导引正弦：台词打字期为 -10 dBFS，60ms 余弦起落。"""
    level = 10 ** (-10.0 / 20.0)
    ramp = int(0.060 * synth.RATE)
    for start, end in duck_windows():
        i0 = int(round(start * synth.RATE))
        n = int(round((end - start) * synth.RATE))
        phase = 0.0
        inc = 2.0 * math.pi * 1000.0 / synth.RATE
        for i in range(n):
            j = i0 + i
            if j >= bus.n:
                break
            if i < ramp:
                env = 0.5 - 0.5 * math.cos(math.pi * i / ramp)
            elif i > n - ramp:
                env = 0.5 - 0.5 * math.cos(math.pi * (n - i) / ramp)
            else:
                env = 1.0
            v = math.sin(phase) * level * env
            phase += inc
            bus.left[j] += v
            bus.right[j] += v
