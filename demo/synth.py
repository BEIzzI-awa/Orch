"""纯 Python 标准库的确定性合成引擎。

不依赖 numpy，不使用全局 random。所有波表在首次使用时构建并缓存；
所有随机噪声都通过 `random.Random(种子)` 的独立实例生成。

对外主要接口：
    Bus(seconds)                         立体声浮点总线
    add_note(...)                        加性波表音符
    add_kick / add_snare / add_hat ...   鼓组与音效粒子
    play_cue(bus, cue)                   按 score.cues() 的事件渲染音效
    write_wav(path, bus, target_peak)    写 48kHz / 立体声 / 16bit WAV
"""
from __future__ import annotations

import array
import math
import random
import wave

RATE = 48000
TABLE_SIZE = 4096
_TABLE_MASK = TABLE_SIZE - 1

_TABLES: dict[str, array.array] = {}


def _build_table(amps: list[float]) -> array.array:
    """按谐波幅度表（第 1 项是基频）构建一个周期的波表，并归一化到 ±1。"""
    raw = [0.0] * TABLE_SIZE
    for k, amp in enumerate(amps, 1):
        if amp == 0.0:
            continue
        w = 2.0 * math.pi * k / TABLE_SIZE
        for i in range(TABLE_SIZE):
            raw[i] += amp * math.sin(w * i)
    peak = max(max(raw), -min(raw))
    if peak <= 0.0:
        peak = 1.0
    return array.array("f", [v / peak for v in raw])


def table(name: str) -> array.array:
    if name in _TABLES:
        return _TABLES[name]
    if name == "sine":
        amps = [1.0]
    elif name == "rhodes":
        amps = [1.0, 0.32, 0.10, 0.05, 0.02]
    elif name == "bell":
        amps = [1.0, 0.55, 0.22, 0.10, 0.05, 0.02]
    elif name == "mallet":
        amps = [1.0, 0.25, 0.08, 0.03]
    elif name == "tri":
        # 三角波：只有奇次谐波，幅度按 (-1)^((k-1)/2) / k² 衰减。
        amps = [(((-1.0) ** ((k - 1) // 2)) / (k * k) if k % 2 else 0.0)
                for k in range(1, 41)]
    elif name == "square25":
        amps = [math.sin(math.pi * k * 0.25) / k for k in range(1, 41)]
    elif name == "saw":
        amps = [1.0 / k for k in range(1, 25)]
    elif name == "pad":
        amps = [1.0 / k for k in range(1, 13)]
    elif name == "glass":
        amps = [1.0, 0.30, 0.45, 0.12, 0.08, 0.04]
    else:
        raise KeyError(name)
    t = _build_table(amps)
    _TABLES[name] = t
    return t


class Bus:
    """48kHz 立体声浮点总线。"""

    def __init__(self, seconds: float):
        self.n = int(round(seconds * RATE))
        self.left = array.array("f", [0.0]) * self.n
        self.right = array.array("f", [0.0]) * self.n

    def peak(self) -> float:
        p = 0.0
        for v in self.left:
            if v > p:
                p = v
            elif -v > p:
                p = -v
        for v in self.right:
            if v > p:
                p = v
            elif -v > p:
                p = -v
        return p

    def clear(self, t0: float, t1: float) -> None:
        """把某段时间静音（用于急停）。"""
        a = max(0, int(t0 * RATE))
        b = min(self.n, int(t1 * RATE))
        for i in range(a, b):
            self.left[i] = 0.0
            self.right[i] = 0.0


def _pan_gains(pan: float) -> tuple[float, float]:
    pan = max(-1.0, min(1.0, pan))
    return math.sqrt(0.5 * (1.0 - pan)), math.sqrt(0.5 * (1.0 + pan))


def add_note(bus: Bus, start: float, dur: float, freq: float, amp: float,
             table_name: str = "rhodes", pan: float = 0.0,
             attack: float = 0.005, decay: float = 0.6, sustain: float = 0.0,
             release: float = 0.05, vib: float = 0.0, vib_rate: float = 5.2,
             slide: float = 0.0, detune: float = 0.0) -> None:
    """把一个音符渲染进总线。

    decay 是振幅掉到 1/e 的时间；sustain 是衰减后的保持比例（0 表示完全衰减）。
    slide 是起音瞬间相对音高的偏移（0.03 = 高 3%），会随包络回到原音高。
    detune 是第二个失谐声部的音分差。
    """
    if freq <= 0.0 or amp <= 0.0 or dur <= 0.0:
        return
    tab = table(table_name)
    i0 = int(round(start * RATE))
    total = dur + release
    n = int(round(total * RATE))
    if i0 >= bus.n:
        return
    if i0 + n > bus.n:
        n = bus.n - i0
    if n <= 0:
        return

    gl, gr = _pan_gains(pan)
    inc1 = freq * TABLE_SIZE / RATE
    inc2 = freq * (2.0 ** (detune / 1200.0)) * TABLE_SIZE / RATE
    dm = math.exp(-1.0 / (decay * RATE)) if decay > 0.0 else 0.0
    atk = max(1, int(attack * RATE))
    rel = max(1, int(release * RATE))
    vib_step = 2.0 * math.pi * vib_rate / RATE
    vib_phase = 0.0

    left = bus.left
    right = bus.right
    p1 = 0.0
    p2 = 0.0
    e = 1.0
    for i in range(n):
        if i < atk:
            a = i / atk
        elif i > n - rel:
            a = (n - i) / rel
        else:
            a = 1.0
        env = a * (sustain + (1.0 - sustain) * e)
        e *= dm
        f_mult = 1.0 + slide * e
        if vib > 0.0:
            f_mult *= 1.0 + vib * math.sin(vib_phase)
            vib_phase += vib_step
        i1 = int(p1)
        f1 = p1 - i1
        s1 = tab[i1] + (tab[(i1 + 1) & _TABLE_MASK] - tab[i1]) * f1
        if detune:
            i2 = int(p2)
            f2 = p2 - i2
            s2 = tab[i2] + (tab[(i2 + 1) & _TABLE_MASK] - tab[i2]) * f2
            s1 = 0.5 * (s1 + s2)
            p2 += inc2 * f_mult
            if p2 >= TABLE_SIZE:
                p2 -= TABLE_SIZE
        p1 += inc1 * f_mult
        if p1 >= TABLE_SIZE:
            p1 -= TABLE_SIZE
        v = s1 * env * amp
        left[i0 + i] += v * gl
        right[i0 + i] += v * gr


def add_kick(bus: Bus, t: float, amp: float = 0.5, pan: float = 0.0) -> None:
    n = int(0.30 * RATE)
    i0 = int(round(t * RATE))
    gl, gr = _pan_gains(pan)
    phase = 0.0
    left = bus.left
    right = bus.right
    for i in range(n):
        j = i0 + i
        if j >= bus.n:
            break
        f = 42.0 + 78.0 * math.exp(-i / (0.030 * RATE))
        phase += 2.0 * math.pi * f / RATE
        env = math.exp(-i / (0.085 * RATE))
        v = math.sin(phase) * env * amp
        if i < 240:
            v += (1.0 - i / 240.0) * 0.10 * amp * math.sin(i * 0.9)
        left[j] += v * gl
        right[j] += v * gr


def add_snare(bus: Bus, t: float, amp: float = 0.25, pan: float = 0.0,
              seed: int = 7) -> None:
    n = int(0.20 * RATE)
    i0 = int(round(t * RATE))
    gl, gr = _pan_gains(pan)
    rnd = random.Random(seed)
    phase = 0.0
    left = bus.left
    right = bus.right
    for i in range(n):
        j = i0 + i
        if j >= bus.n:
            break
        env = math.exp(-i / (0.055 * RATE))
        noise = rnd.random() * 2.0 - 1.0
        phase += 2.0 * math.pi * 185.0 / RATE
        v = (noise * 0.75 + math.sin(phase) * 0.25) * env * amp
        left[j] += v * gl
        right[j] += v * gr


def add_hat(bus: Bus, t: float, amp: float = 0.08, pan: float = 0.15,
            open_hat: bool = False, seed: int = 11) -> None:
    n = int((0.16 if open_hat else 0.055) * RATE)
    i0 = int(round(t * RATE))
    gl, gr = _pan_gains(pan)
    rnd = random.Random(seed)
    prev = 0.0
    tau = 0.055 if open_hat else 0.014
    left = bus.left
    right = bus.right
    for i in range(n):
        j = i0 + i
        if j >= bus.n:
            break
        env = math.exp(-i / (tau * RATE))
        noise = rnd.random() * 2.0 - 1.0
        v = (noise - prev) * 0.5 * env * amp
        prev = noise
        left[j] += v * gl
        right[j] += v * gr


def add_noise_sweep(bus: Bus, start: float, dur: float, amp: float,
                    pan0: float = 0.0, pan1: float = 0.0,
                    f0: float = 400.0, f1: float = 6000.0,
                    highpass: bool = False, seed: int = 1) -> None:
    """带通/高通噪声扫频，用于 whoosh、拉幕与能量光束。"""
    n = int(dur * RATE)
    i0 = int(round(start * RATE))
    rnd = random.Random(seed)
    low = 0.0
    prev = 0.0
    left = bus.left
    right = bus.right
    for i in range(n):
        j = i0 + i
        if j >= bus.n:
            break
        p = i / max(1, n - 1)
        # 升余弦包络，避免起落爆音
        env = math.sin(math.pi * p) ** 2
        f = f0 * ((f1 / f0) ** p)
        a = 1.0 - math.exp(-2.0 * math.pi * f / RATE)
        noise = rnd.random() * 2.0 - 1.0
        low += a * (noise - low)
        v = (noise - low) if highpass else low
        v *= env * amp
        pan = pan0 + (pan1 - pan0) * p
        gl, gr = _pan_gains(pan)
        left[j] += v * gl
        right[j] += v * gr


def add_sine_sweep(bus: Bus, start: float, dur: float, amp: float,
                   f0: float, f1: float, pan0: float = 0.0,
                   pan1: float = 0.0, seed: int = 0) -> None:
    n = int(dur * RATE)
    i0 = int(round(start * RATE))
    phase = 0.0
    left = bus.left
    right = bus.right
    for i in range(n):
        j = i0 + i
        if j >= bus.n:
            break
        p = i / max(1, n - 1)
        env = math.sin(math.pi * p) ** 2
        f = f0 * ((f1 / f0) ** p)
        phase += 2.0 * math.pi * f / RATE
        v = math.sin(phase) * env * amp
        pan = pan0 + (pan1 - pan0) * p
        gl, gr = _pan_gains(pan)
        left[j] += v * gl
        right[j] += v * gr


def add_thud(bus: Bus, t: float, amp: float = 0.6, f0: float = 95.0,
             f1: float = 35.0, seed: int = 3) -> None:
    """低频闷锤（砸章 / 冲击）。"""
    n = int(0.35 * RATE)
    i0 = int(round(t * RATE))
    phase = 0.0
    rnd = random.Random(seed)
    left = bus.left
    right = bus.right
    for i in range(n):
        j = i0 + i
        if j >= bus.n:
            break
        p = i / n
        f = f0 * ((f1 / f0) ** p)
        phase += 2.0 * math.pi * f / RATE
        env = math.exp(-i / (0.075 * RATE))
        v = math.sin(phase) * env * amp
        if i < 180:
            v += (rnd.random() * 2.0 - 1.0) * (1.0 - i / 180.0) * 0.08 * amp
        left[j] += v
        right[j] += v


def add_zap(bus: Bus, t: float, amp: float = 0.18, pan: float = 0.0,
            dur: float = 0.06, seed: int = 5) -> None:
    """瞬时高频刺音：起音就在 t，指数衰减，用作光束/闪光的「啪」。"""
    n = int(dur * RATE)
    i0 = int(round(t * RATE))
    gl, gr = _pan_gains(pan)
    rnd = random.Random(seed)
    prev = 0.0
    left = bus.left
    right = bus.right
    for i in range(n):
        j = i0 + i
        if j >= bus.n:
            break
        env = math.exp(-i / (0.012 * RATE))
        noise = rnd.random() * 2.0 - 1.0
        v = (noise - prev) * 0.5 * env * amp
        prev = noise
        left[j] += v * gl
        right[j] += v * gr


def add_stab(bus: Bus, t: float, freqs: list[float], amp: float = 0.18,
             table_name: str = "rhodes", pan: float = 0.0,
             dur: float = 0.45, strum: float = 0.008, seed: int = 0) -> None:
    for k, f in enumerate(freqs):
        add_note(bus, t + k * strum, dur, f, amp / max(1.0, len(freqs) ** 0.5),
                 table_name=table_name, pan=pan, attack=0.003,
                 decay=dur * 0.55, release=0.08, detune=4.0)


def add_chime(bus: Bus, t: float, freqs: list[float], amp: float = 0.10,
              table_name: str = "bell", pan: float = 0.0,
              step: float = 0.035, dur: float = 0.7) -> None:
    for k, f in enumerate(freqs):
        add_note(bus, t + k * step, dur, f, amp, table_name=table_name,
                 pan=pan, attack=0.002, decay=0.28, release=0.12, detune=3.0)


# --------------------------------------------------------------------------
# 音效事件渲染：score.cues() 里的 kind 字段路由到这里
# --------------------------------------------------------------------------

def play_cue(bus: Bus, cue: dict) -> None:
    kind = cue["kind"]
    t = cue["t"]
    amp = cue.get("amp", 1.0)
    pan = cue.get("pan", 0.0)
    seed = cue.get("seed", 0)
    if kind == "whoosh":
        add_noise_sweep(bus, t, cue.get("dur", 0.32), 0.16 * amp,
                        pan0=max(-1.0, pan - 0.15),
                        pan1=min(1.0, pan + 0.15),
                        f0=350.0, f1=5200.0, highpass=True, seed=seed)
    elif kind == "wipe":
        add_noise_sweep(bus, t, 0.30, 0.13 * amp, pan0=0.6, pan1=-0.6,
                        f0=900.0, f1=7000.0, highpass=True, seed=seed)
    elif kind == "stab":
        add_stab(bus, t, cue["freqs"], amp=0.20 * amp,
                 table_name=cue.get("table", "rhodes"), pan=pan,
                 dur=cue.get("dur", 0.45))
    elif kind == "impact":
        add_thud(bus, t, 0.55 * amp, 110.0, 38.0, seed=seed)
        add_chime(bus, t + 0.01, cue["freqs"], amp=0.09 * amp,
                  table_name="bell", pan=pan)
    elif kind == "riser":
        add_noise_sweep(bus, t, cue.get("dur", 1.0), 0.09 * amp, pan0=0.0,
                        pan1=0.0, f0=500.0, f1=9000.0, highpass=True, seed=seed)
        add_sine_sweep(bus, t, cue.get("dur", 1.0), 0.045 * amp, 220.0, 1320.0)
    elif kind == "menu":
        add_chime(bus, t, cue["freqs"], amp=0.10 * amp, table_name="mallet",
                  pan=pan, step=0.05, dur=0.4)
    elif kind == "cursor":
        add_note(bus, t, 0.10, cue["freq"], 0.12 * amp, table_name="mallet",
                 pan=pan, attack=0.001, decay=0.035, release=0.02)
    elif kind == "lock":
        add_chime(bus, t, cue["freqs"], amp=0.11 * amp, table_name="bell",
                  pan=pan, step=0.030, dur=0.8)
        add_thud(bus, t, 0.30 * amp, 120.0, 55.0, seed=seed)
    elif kind == "beam":
        add_zap(bus, t, 0.22 * amp, pan=-0.2, dur=0.08, seed=seed)
        add_noise_sweep(bus, t, 0.75, 0.12 * amp, pan0=-0.75, pan1=0.75,
                        f0=700.0, f1=6000.0, highpass=True, seed=seed)
        add_sine_sweep(bus, t, 0.75, 0.10 * amp, 220.0, 1760.0, -0.7, 0.7)
    elif kind == "flash":
        # 38.20–38.30 只留 100ms 锐利高频金属划屏，随后交给 150ms 真空。
        add_noise_sweep(bus, t, 0.10, 0.24 * amp, pan0=0.35, pan1=-0.35,
                        f0=9000.0, f1=2600.0, highpass=True, seed=seed)
        add_sine_sweep(bus, t, 0.09, 0.10 * amp, 4200.0, 1500.0,
                       pan0=0.30, pan1=-0.30)
    elif kind == "arc":
        # S5 发光弧线：左→右平移的高通电弧 + 高频正弦延展。
        dur = cue.get("dur", 0.7)
        add_noise_sweep(bus, t, dur, 0.10 * amp, pan0=-0.55, pan1=0.55,
                        f0=2400.0, f1=12000.0, highpass=True, seed=seed)
        add_sine_sweep(bus, t, dur, 0.055 * amp, 1200.0, 5200.0, -0.45, 0.45)
        add_sine_sweep(bus, t + 0.04, dur * 0.8, 0.032 * amp, 2600.0,
                       7600.0, -0.25, 0.25)
    elif kind == "bug_pop":
        # S2 彩蛋：520→1180Hz 俏皮上滑「啵叮！」。
        add_sine_sweep(bus, t, 0.16, 0.15 * amp, 520.0, 1180.0,
                       pan0=pan - 0.2, pan1=pan + 0.2)
        add_chime(bus, t + 0.14, cue["freqs"], amp=0.09 * amp,
                  table_name=cue.get("table", "glass"), pan=pan,
                  step=0.025, dur=0.45)
    elif kind == "pass_stamp":
        # S7 绿章：短促盖印瞬态 + 闪光。
        add_thud(bus, t, 0.30 * amp, 150.0, 80.0, seed=seed)
        add_noise_sweep(bus, t, 0.05, 0.12 * amp, pan0=pan, pan1=pan,
                        f0=1800.0, f1=5200.0, highpass=True, seed=seed + 1)
        add_chime(bus, t + 0.004, cue["freqs"], amp=0.09 * amp,
                  table_name="bell", pan=pan, step=0.025, dur=0.55)
    elif kind == "drop":
        # S5 汗滴：小水滴下滑。
        add_sine_sweep(bus, t, 0.18, 0.10 * amp, 1400.0, 480.0,
                       pan0=pan, pan1=pan)
        add_note(bus, t + 0.10, 0.12, cue.get("freq", 1046.5), 0.035 * amp,
                 table_name="glass", pan=pan, attack=0.001, decay=0.04,
                 release=0.06)
    elif kind == "stamp":
        add_thud(bus, t, 0.62 * amp, 95.0, 35.0, seed=seed)
        add_stab(bus, t, cue["freqs"], amp=0.13 * amp, table_name="saw",
                 dur=0.30, strum=0.0)
    elif kind == "alarm":
        for k, f in enumerate(cue["freqs"]):
            add_note(bus, t + k * 0.22, 0.18, f, 0.13 * amp,
                     table_name="saw", pan=pan, attack=0.002,
                     decay=0.10, release=0.04)
        add_thud(bus, t, 0.25 * amp, 80.0, 42.0, seed=seed)
    elif kind == "click":
        add_noise_sweep(bus, t, 0.018, 0.10 * amp, pan0=pan, pan1=pan,
                        f0=2200.0, f1=4200.0, highpass=True, seed=seed)
    elif kind == "tick":
        add_note(bus, t, 0.05, cue["freq"], 0.08 * amp, table_name="sine",
                 pan=pan, attack=0.001, decay=0.02, release=0.01)
    elif kind == "ping":
        add_note(bus, t, 0.5, cue["freq"], 0.07 * amp, table_name="bell",
                 pan=pan, attack=0.002, decay=0.2, release=0.2)
    elif kind == "chime":
        add_chime(bus, t, cue["freqs"], amp=0.10 * amp,
                  table_name=cue.get("table", "bell"), pan=pan,
                  step=cue.get("step", 0.05), dur=0.6)
    elif kind == "fanfare":
        for k, f in enumerate(cue["freqs"]):
            add_note(bus, t + k * 0.035, 1.1, f, 0.09 * amp,
                     table_name="bell", pan=(k / 6.0 - 0.5) * 0.8,
                     attack=0.003, decay=0.45, release=0.3, detune=5.0)
        add_thud(bus, t, 0.35 * amp, 120.0, 45.0, seed=seed)
        add_noise_sweep(bus, t, 0.6, 0.07 * amp, pan0=-0.4, pan1=0.4,
                        f0=3000.0, f1=9000.0, highpass=True, seed=seed + 3)
    elif kind == "shutter":
        add_noise_sweep(bus, t, 0.05, 0.16 * amp, pan0=pan, pan1=pan,
                        f0=2500.0, f1=6000.0, highpass=True, seed=seed)
        add_thud(bus, t + 0.02, 0.16 * amp, 180.0, 90.0, seed=seed + 1)
    elif kind == "blip_high":
        add_note(bus, t, 0.25, cue["freq"], 0.06 * amp, table_name="glass",
                 pan=pan, attack=0.001, decay=0.09, release=0.08)
    elif kind == "noise_hit":
        add_noise_sweep(bus, t, cue.get("dur", 0.12), 0.13 * amp, pan0=pan,
                        pan1=pan, f0=1200.0, f1=3000.0, highpass=False,
                        seed=seed)
    elif kind == "swell":
        add_thud(bus, t, 0.16 * amp, 130.0, 48.0, seed=seed)
        add_noise_sweep(bus, t, cue.get("dur", 0.7), 0.07 * amp, pan0=0.0,
                        pan1=0.0, f0=1200.0, f1=250.0, seed=seed)
        add_sine_sweep(bus, t, cue.get("dur", 0.7), 0.03 * amp, 220.0, 110.0)
    elif kind == "key_run":
        n = cue.get("n", 20)
        step = cue.get("step", 0.055)
        rnd = random.Random(seed)
        for i in range(n):
            jitter = 0.85 + 0.3 * rnd.random()
            add_noise_sweep(bus, t + i * step, 0.018, 0.075 * amp,
                            pan0=pan, pan1=pan, f0=2200.0 * jitter,
                            f1=4200.0 * jitter, highpass=True, seed=seed + i + 1)
    elif kind == "test_run":
        n = cue.get("n", 18)
        step = cue.get("step", 0.035)
        for i in range(n):
            f = 440.0 * (2.0 ** (i / max(1, n - 1)))
            add_note(bus, t + i * step, 0.05, f, 0.055 * amp,
                     table_name="sine", pan=pan, attack=0.001,
                     decay=0.02, release=0.012)
    elif kind == "stars":
        n = cue.get("n", 42)
        rnd = random.Random(seed)
        scale = [2093.0, 2349.3, 2637.0, 2793.8, 3136.0, 3520.0]
        for i in range(n):
            tt = t + i * cue.get("step", 0.06)
            f = scale[rnd.randrange(len(scale))]
            add_note(bus, tt, 0.30, f, 0.018 * amp, table_name="sine",
                     pan=(rnd.random() * 2.0 - 1.0) * 0.8,
                     attack=0.002, decay=0.10, release=0.15)
    else:
        raise KeyError(kind)


def write_wav(path, bus: Bus, target_peak: float | None = None) -> dict:
    """把总线写成 48kHz / 立体声 / 16bit WAV，返回峰值信息。"""
    peak = bus.peak()
    gain = 1.0
    if target_peak is not None and peak > 0.0:
        gain = target_peak / peak
    frames = array.array("h", [0]) * (bus.n * 2)
    clipped = 0
    run = 0
    worst = 0
    for i in range(bus.n):
        for ch, src in ((0, bus.left[i]), (1, bus.right[i])):
            v = src * gain
            if v > 0.999:
                v = 0.999
            elif v < -0.999:
                v = -0.999
            s = int(round(v * 32767.0))
            frames[i * 2 + ch] = s
            if s >= 32767 or s <= -32768:
                clipped += 1
                run += 1
                if run > worst:
                    worst = run
            else:
                run = 0
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(frames.tobytes())
    return {"peak": peak, "gain": gain, "clipped_samples": clipped,
            "worst_clip_run": worst}
