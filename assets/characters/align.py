"""把每位角色的 4 张差分对齐到她的「空闲」图，压成 webp。

用法：python assets/characters/align.py            # raw/*.png → <角色>/<状态>.webp
     python assets/characters/align.py --sheet    # 另外输出 raw/aligned-sheet.png（叠图检查用）

对齐方法：只取头肩区域（画面上方 45%）的透明通道，下采样后做相位相关，
求出相对「空闲」的平移量，再把整张图平移回去。生成时取景已经要求一致，
所以这里只修平移，不改缩放（缩放差异靠重画解决）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
CHARS = ["claude", "gemini", "chatgpt", "deepseek"]
STATES = ["idle", "working", "done", "failed"]
SIZE = (1024, 1536)
HEAD = 0.45      # 只用上方 45% 做对齐
DOWN = 4         # 下采样倍数
MAX_SHIFT = 120  # 超过这个像素数就认为生成跑偏了，只报警不硬对齐


def alpha_head(im: Image.Image) -> np.ndarray:
    a = np.asarray(im.getchannel("A"), dtype=np.float32) / 255.0
    a = a[: int(a.shape[0] * HEAD)]
    h, w = a.shape[0] // DOWN, a.shape[1] // DOWN
    a = a[: h * DOWN, : w * DOWN].reshape(h, DOWN, w, DOWN).mean(axis=(1, 3))
    return a - a.mean()


def phase_shift(ref: np.ndarray, img: np.ndarray) -> tuple[int, int]:
    """返回把 img 移到 ref 上需要的 (dx, dy)，单位是原图像素。"""
    win = np.outer(np.hanning(ref.shape[0]), np.hanning(ref.shape[1]))
    f1, f2 = np.fft.fft2(ref * win), np.fft.fft2(img * win)
    r = f1 * np.conj(f2)
    r /= np.abs(r) + 1e-9
    corr = np.fft.ifft2(r).real
    dy, dx = np.unravel_index(np.argmax(corr), corr.shape)
    if dy > ref.shape[0] // 2:
        dy -= ref.shape[0]
    if dx > ref.shape[1] // 2:
        dx -= ref.shape[1]
    return int(dx * DOWN), int(dy * DOWN)


def shift(im: Image.Image, dx: int, dy: int) -> Image.Image:
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (dx, dy), im)
    return out


def load(char: str, state: str) -> Image.Image | None:
    p = RAW / f"{char}-{state}.png"
    if not p.exists():
        return None
    im = Image.open(p).convert("RGBA")
    if im.size != SIZE:
        im = im.resize(SIZE, Image.LANCZOS)
    return im


def main() -> int:
    try:  # Windows 控制台默认 GBK，打不出 ✓ ⚠
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", action="store_true")
    a = ap.parse_args()
    ok = True
    aligned: dict[tuple[str, str], Image.Image] = {}
    for char in CHARS:
        ref = load(char, "idle")
        if ref is None:
            print(f"✗ 缺少 raw/{char}-idle.png")
            ok = False
            continue
        ref_head = alpha_head(ref)
        for state in STATES:
            im = load(char, state)
            if im is None:
                print(f"✗ 缺少 raw/{char}-{state}.png")
                ok = False
                continue
            dx, dy = (0, 0) if state == "idle" else phase_shift(ref_head, alpha_head(im))
            if max(abs(dx), abs(dy)) > MAX_SHIFT:
                print(f"⚠ {char}/{state} 偏移 ({dx}, {dy}) 太大，没有对齐，建议重画")
                dx = dy = 0
                ok = False
            out = shift(im, dx, dy)
            aligned[(char, state)] = out
            dst = HERE / char / f"{state}.webp"
            dst.parent.mkdir(exist_ok=True)
            out.save(dst, "WEBP", quality=88, method=6)
            kb = dst.stat().st_size // 1024
            print(f"✓ {char}/{state}.webp  平移 ({dx:+d}, {dy:+d})  {kb} KB")
            if kb > 400:
                print(f"  ⚠ 超过 400 KB")
    if a.sheet and aligned:
        w, h = 256, 384
        sheet = Image.new("RGB", (w * 4, h * 4), (13, 15, 20))
        d = ImageDraw.Draw(sheet)
        for r, char in enumerate(CHARS):
            for c, state in enumerate(STATES):
                im = aligned.get((char, state))
                if im is not None:
                    t = im.resize((w, h), Image.LANCZOS)
                    sheet.paste(t, (c * w, r * h), t)
        for r in range(4):  # 每行画一条该角色「空闲」的眼睛参考线（28%）
            y = r * h + int(h * 0.28)
            d.line([(0, y), (w * 4, y)], fill=(255, 80, 80), width=1)
        sheet.save(RAW / "aligned-sheet.png")
        print(f"叠图：{RAW / 'aligned-sheet.png'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
