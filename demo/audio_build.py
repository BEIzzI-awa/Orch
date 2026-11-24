"""一键构建示范短片配乐：合成 4 条分轨 → 侧链避让 → 两遍 loudnorm → AAC / 合流。

用法：
    python demo/audio_build.py [--no-voice-blips] [--no-mux]

只依赖 Python 标准库和 promo/node_modules/ffmpeg-static（或 demo/node_modules 下的同名文件）。
"""
from __future__ import annotations

import argparse
import array
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "demo"
OUT = DEMO / "out"
AUD = OUT / "audio"
sys.path.insert(0, str(DEMO))

import score  # noqa: E402
import synth  # noqa: E402

DURATION = score.DURATION


def find_ffmpeg() -> Path:
    for base in (DEMO, ROOT / "promo"):
        for name in ("ffmpeg.exe", "ffmpeg"):
            p = base / "node_modules" / "ffmpeg-static" / name
            if p.is_file():
                return p
    raise SystemExit("找不到 ffmpeg-static：demo/node_modules 或 promo/node_modules")


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        sys.stderr.write("命令失败：\n" + " ".join(cmd) + "\n")
        sys.stderr.write(r.stderr.decode("utf-8", "replace")[-4000:] + "\n")
        raise SystemExit(r.returncode)
    return r


def read_wav(path: Path) -> tuple[tuple[int, int, int, int], array.array]:
    with wave.open(str(path), "rb") as w:
        params = (w.getframerate(), w.getnchannels(), w.getsampwidth(),
                  w.getnframes())
        data = array.array("h", w.readframes(w.getnframes()))
    return params, data


def rms_db(data: array.array, rate: int, ch: int, t0: float, t1: float) -> float:
    a, b = int(t0 * rate) * ch, int(t1 * rate) * ch
    seg = data[a:b]
    if not seg:
        return -120.0
    s = sum(x * x for x in seg) / len(seg)
    return 10.0 * math.log10(s / (32768.0 ** 2)) if s > 0 else -120.0


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_loudnorm(stderr: str) -> dict:
    txt = stderr
    j = json.loads(txt[txt.rindex("{"):txt.rindex("}") + 1])
    return j


def mix_filter(loudnorm: str | None = None, voice: bool = True) -> str:
    parts = [
        "[0:a]equalizer=f=2200:t=q:w=1.4:g=-1.5[bgm_eq]",
        "[bgm_eq][1:a]sidechaincompress=threshold=0.15:ratio=3.5:attack=20:"
        "release=140:knee=4:detection=rms[bgm_duck]",
        "[2:a]volume=0.85[ui]",
    ]
    if voice:
        parts.append("[3:a]volume=0.38,highpass=f=220[vox]")
        amix = ("[bgm_duck][ui][vox]amix=inputs=3:duration=first:"
                "dropout_transition=0:normalize=0")
    else:
        amix = ("[bgm_duck][ui]amix=inputs=2:duration=first:"
                "dropout_transition=0:normalize=0")
    tail = (",afade=t=in:st=0:d=0.04,afade=t=out:st=56.25:d=0.75")
    if loudnorm:
        tail += "," + loudnorm
    parts.append(amix + tail + "[aout]")
    return ";".join(parts)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-voice-blips", action="store_true",
                    help="关闭台词打字拟声（duck_key 仍然生效）")
    ap.add_argument("--no-mux", action="store_true",
                    help="只生成 m4a，不与 orch-demo.mp4 合流")
    args = ap.parse_args()

    ff = find_ffmpeg()
    if not (OUT / "orch-demo.mp4").is_file():
        raise SystemExit("缺少 demo/out/orch-demo.mp4（无声原版）")
    AUD.mkdir(parents=True, exist_ok=True)

    t_start = time.perf_counter()
    print(f"[1/5] 合成四条分轨（{DURATION:.2f}s / {synth.RATE}Hz）…")

    bgm = synth.Bus(DURATION)
    score.build_bgm(bgm)
    ui = synth.Bus(DURATION)
    score.build_sfx(ui)
    vox = synth.Bus(DURATION)
    if not args.no_voice_blips:
        score.build_voice(vox)
    duck = synth.Bus(DURATION)
    score.build_duck_key(duck)

    stems = {
        "bgm": (bgm, 0.55),
        "sfx_ui": (ui, 0.75),
        "sfx_voice": (vox, 0.30),
        "duck_key": (duck, None),
    }
    info = {}
    for name, (bus, target) in stems.items():
        info[name] = synth.write_wav(AUD / f"{name}.wav", bus, target_peak=target)
    synth_seconds = time.perf_counter() - t_start
    print(f"    合成耗时 {synth_seconds:.2f}s；"
          + "，".join(f"{k} peak={v['peak']:.3f}" for k, v in info.items()))

    # ---- 侧链后的 BGM（给测试比对压低量） ----
    print("[2/5] 生成侧链压缩后的 bgm_ducked.wav …")
    duck_filter = ("[0:a]equalizer=f=2200:t=q:w=1.4:g=-1.5[eq];"
                   "[eq][1:a]sidechaincompress=threshold=0.15:ratio=3.5:"
                   "attack=20:release=140:knee=4:detection=rms[out]")
    run([str(ff), "-hide_banner", "-y",
         "-i", str(AUD / "bgm.wav"), "-i", str(AUD / "duck_key.wav"),
         "-filter_complex", duck_filter, "-map", "[out]",
         "-c:a", "pcm_s16le", str(AUD / "bgm_ducked.wav")])

    (rate, ch, _, _), raw = read_wav(AUD / "bgm.wav")
    _, ducked = read_wav(AUD / "bgm_ducked.wav")
    lines = score.dialogue_lines()
    diffs = []
    for ln in lines:
        t0, t1 = ln["start"] + 0.1, min(ln["start"] + 0.6, ln["end"])
        if t1 - t0 < 0.2:
            continue
        diffs.append(rms_db(ducked, rate, ch, t0, t1) -
                     rms_db(raw, rate, ch, t0, t1))
    duck_avg = sum(diffs) / len(diffs) if diffs else 0.0
    duck_min = min(diffs) if diffs else 0.0
    duck_max = max(diffs) if diffs else 0.0
    print(f"    台词期 BGM 平均压低 {duck_avg:.2f} dB"
          f"（{duck_min:.2f} ~ {duck_max:.2f} dB，{len(diffs)} 句）")

    # ---- 第一遍 loudnorm：只测量 ----
    # LRA 是动态模式的压缩目标，不是成品测量值；目标设 12，避免真峰值限制
    # 把成品 LRA 压到 6.5 左右（实测成品落在 6.6）。
    print("[3/5] loudnorm 第一遍测量 …")
    pass1 = mix_filter("loudnorm=I=-14:TP=-2.0:LRA=12:print_format=json",
                       voice=not args.no_voice_blips)
    r1 = run([str(ff), "-hide_banner", "-y",
              "-i", str(AUD / "bgm.wav"), "-i", str(AUD / "duck_key.wav"),
              "-i", str(AUD / "sfx_ui.wav"), "-i", str(AUD / "sfx_voice.wav"),
              "-filter_complex", pass1, "-map", "[aout]", "-f", "null", "-"])
    measured = parse_loudnorm(r1.stderr.decode("utf-8", "replace"))
    print(f"    measured I={measured['input_i']} LUFS, "
          f"TP={measured['input_tp']} dBTP, LRA={measured['input_lra']} LU")

    # ---- 第二遍 loudnorm：线性增益并编码 ----
    print("[4/5] loudnorm 第二遍 + AAC 192k 编码 …")
    ln2 = (f"loudnorm=I=-14:TP=-2.0:LRA=12:measured_I={measured['input_i']}:"
           f"measured_LRA={measured['input_lra']}:measured_TP={measured['input_tp']}:"
           f"measured_thresh={measured['input_thresh']}:"
           f"offset={measured['target_offset']}:linear=true:print_format=json")
    # loudnorm 动态模式限幅之后，AAC 编码会在密集低频瞬态（48.8s 的 Fmaj9
    # 电钢+贝斯）上再冲高约 1 dB；这里补一道 lookahead 限幅当安全垫，
    # 让成品真峰值稳在 -1.9 dBTP 左右（attack 0.1ms，不引入可闻延迟）。
    ln2 += ",alimiter=limit=0.71:attack=0.1:release=50:level=false"
    pass2 = mix_filter(ln2, voice=not args.no_voice_blips)
    run([str(ff), "-hide_banner", "-y",
         "-i", str(AUD / "bgm.wav"), "-i", str(AUD / "duck_key.wav"),
         "-i", str(AUD / "sfx_ui.wav"), "-i", str(AUD / "sfx_voice.wav"),
         "-filter_complex", pass2, "-map", "[aout]",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", str(OUT / "orch-demo-audio.m4a")])

    # ---- 合流：视频流直接 copy ----
    mux = OUT / "orch-demo-bgm.mp4"
    if args.no_mux:
        print("[5/5] --no-mux：跳过合流")
    else:
        print("[5/5] 与 orch-demo.mp4 合流（-c:v copy）…")
        tmp = OUT / "orch-demo-bgm.muxing.mp4"
        run([str(ff), "-hide_banner", "-y",
             "-i", str(OUT / "orch-demo.mp4"),
             "-i", str(OUT / "orch-demo-audio.m4a"),
             "-map", "0:v:0", "-map", "1:a:0", "-c", "copy",
             "-movflags", "+faststart", "-shortest", str(tmp)])
        os.replace(tmp, mux)

    total = time.perf_counter() - t_start

    # ---- 成品复测 ----
    final_info = {}
    probe_path = mux if mux.is_file() else OUT / "orch-demo-audio.m4a"
    rp = run([str(ff), "-hide_banner", "-i", str(probe_path), "-vn",
              "-af", "loudnorm=print_format=json", "-f", "null", "-"])
    final_info = parse_loudnorm(rp.stderr.decode("utf-8", "replace"))
    print(f"    成品实测：I={final_info['input_i']} LUFS, "
          f"TP={final_info['input_tp']} dBTP, LRA={final_info['input_lra']} LU")
    print(f"    总耗时 {total:.2f}s")

    report = {
        "synth_seconds": round(synth_seconds, 2),
        "total_seconds": round(total, 2),
        "ffmpeg": str(ff),
        "duck_avg_db": round(duck_avg, 3),
        "duck_min_db": round(duck_min, 3),
        "duck_max_db": round(duck_max, 3),
        "measure": {k: measured[k] for k in
                    ("input_i", "input_tp", "input_lra", "input_thresh",
                     "target_offset")},
        "final": {k: final_info[k] for k in
                  ("input_i", "input_tp", "input_lra")},
        "stems_sha256": {n: sha256(AUD / f"{n}.wav") for n in stems},
        "stems_peak": {n: round(v["peak"], 4) for n, v in info.items()},
    }
    (AUD / "build-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
