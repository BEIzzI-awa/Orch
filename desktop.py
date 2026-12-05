"""orch 桌面外壳：pywebview 原生窗口 + pystray 托盘。

只做外壳：看板页面在 dashboard.html，本地服务与接口在 orch.py。
`import desktop` 没有副作用；窗口、托盘、服务都在 main() 里才启动。
"""
from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import json
import os
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

DEFAULT_PORT = 8765
MIN_W, MIN_H = 960, 640
DEFAULT_W, DEFAULT_H = 1440, 880
MUTEX_NAME = r"Local\OrchDesktopV1"
BG = "#0D0F14"
IDLE_COLOR = "#3FC8B4"
DECISION_COLOR = "#F2C46D"
APPROVED_COLOR = "#7BD88F"
ERROR_COLOR = "#F06A6A"
TERMINAL_RUN_STATUSES = {"done", "failed", "lost", "stopped"}

_MUTEX_HANDLE = None
_INSTANCE_OWNER = False


def _log(msg: str) -> None:
    try:
        print(f"[desktop] {msg}", file=sys.stderr)
    except Exception:
        pass


# ───────────────────────── 纯函数（测试直接调用） ─────────────────────────

def clamp_geometry(geom: dict, work_areas: list[tuple[int, int, int, int]]) -> dict:
    """把窗口尺寸/位置夹到可用工作区；左上角不在任何屏上时回主屏居中。"""
    geom = geom or {}
    try:
        w = int(geom.get("w", DEFAULT_W))
    except (TypeError, ValueError):
        w = DEFAULT_W
    try:
        h = int(geom.get("h", DEFAULT_H))
    except (TypeError, ValueError):
        h = DEFAULT_H
    try:
        x = int(geom.get("x", 0))
    except (TypeError, ValueError):
        x = 0
    try:
        y = int(geom.get("y", 0))
    except (TypeError, ValueError):
        y = 0
    w, h = max(MIN_W, w), max(MIN_H, h)
    areas = [a for a in (work_areas or []) if len(a) == 4]
    if areas:
        left, top, right, bottom = areas[0]
        inside = any(l <= x < r and t <= y < b for l, t, r, b in areas)
        if not inside:
            x = (left + right - w) // 2
            y = (top + bottom - h) // 2
    return {"x": x, "y": y, "w": w, "h": h}


def tray_state(workflow: dict) -> str:
    """托盘图标四态：执行中 > 异常 > 等拍板 > 待命。"""
    wf = workflow or {}
    try:
        active = int(wf.get("active_count") or 0)
    except (TypeError, ValueError):
        active = 0
    if active > 0:
        return "busy"
    stage = wf.get("stage")
    if stage == "error":
        return "error"
    if stage in ("waiting_decision", "approved", "changes_requested"):
        return "decision"
    return "idle"


def tray_detail(workflow: dict) -> str:
    """按托盘四态返回悬停提示，可通过 workflow['project'] 附上项目名。"""
    wf = workflow or {}
    state = tray_state(wf)
    if state == "busy":
        count = int(wf["active_count"])
        project = wf.get("project") or "未选择项目"
        return f"orch · {count} 项执行中（{project}）"
    if state == "decision":
        return {
            "approved": "orch · 审查通过，可以合并",
            "changes_requested": "orch · 审查提出修改意见，等你查看",
        }.get(wf.get("stage"), "orch · 两份方案已就位，等你拍板")
    if state == "error":
        return "orch · 有任务执行受挫，点此查看日志"
    return "orch · 待命中"


def _took(rec: dict) -> str:
    """「，用时 6 分 24 秒」；算不出来就返回空串。"""
    try:
        start = dt.datetime.fromisoformat(str(rec.get("started") or rec.get("created")))
        end = dt.datetime.fromisoformat(str(rec.get("ended")))
        secs = int((end - start).total_seconds())
    except (TypeError, ValueError):
        return ""
    if secs < 0:
        return ""
    if secs < 60:
        return f"，用时 {secs} 秒"
    if secs < 3600:
        return f"，用时 {secs // 60} 分 {secs % 60} 秒"
    return f"，用时 {secs // 3600} 小时 {secs % 3600 // 60} 分"


def _is_acceptance(rec: dict) -> bool:
    """和 orch.classify_run 里「验收」的判断保持一致。"""
    if rec.get("kind") != "run":
        return False
    title = str(rec.get("title") or "")
    return str(rec.get("out") or "").startswith("reviews/") or "验收" in title or "accept" in title.lower()


def notify_events(runs: list[dict], seen: set, project: str, done: bool = True) -> list[tuple[str, str]]:
    """通知四类事：方案就位 / 审查结论 / 失败或失联 / 任务完成（派活交回、验收做完）。同一个 run 只返回一次。

    done=False 时不通知「任务完成」这一类（agents.toml 的 notify_done = false）。
    """
    out: list[tuple[str, str]] = []
    name = str(project or "")
    prefix = f"{name} · " if name else ""
    for rec in runs or []:
        rid = str(rec.get("id") or "")
        if not rid or rid in seen:
            continue
        status = rec.get("status")
        kind = rec.get("kind")
        title = str(rec.get("title") or "")
        if kind == "plan" and status == "done":
            out.append(("两份方案已就位，等你拍板",
                        f"{prefix}副指挥已完成并列方案，请回指挥台拍板。"))
        elif kind == "review" and status == "done" and rec.get("verdict") in ("APPROVE", "REQUEST_CHANGES"):
            branch = str(rec.get("branch") or "")
            br = f"{branch} " if branch else ""
            try:
                rnd = int(rec.get("round") or 1)
            except (TypeError, ValueError):
                rnd = 1
            if rec.get("verdict") == "APPROVE":
                out.append(("审查通过，可以合并 (๑•̀ㅂ•́)و✧",
                            f"{prefix}{br}第 {rnd} 轮审查通过。"))
            else:
                out.append(("审查提出修改意见",
                            f"{prefix}{br}需要返工，请回指挥台查看审查意见。"))
        elif status in ("failed", "lost") and not rec.get("handed_to"):
            who = str(rec.get("agent") or "agent")
            if status == "lost":
                body = f"{prefix}「{title}」进程失联，请回指挥台查看日志。"
            else:
                body = f"{prefix}「{title}」退出异常，请回指挥台查看日志。"
            out.append((f"{who} 执行受挫", body))
        elif done and kind == "dispatch" and status == "done":
            who = str(rec.get("agent") or "agent")
            receipt = rec.get("receipt_status")
            if receipt == "partial":
                out.append((f"{who} 只完成了一部分", f"{prefix}「{title}」有没做完的部分，回执里写了原因。"))
            elif receipt == "blocked":
                out.append((f"{who} 卡住了", f"{prefix}「{title}」没法继续，回执里写了原因。"))
            elif rec.get("warning"):
                # orch 在收尾时写的提醒：没写回执，或回执不是合法的 JSON
                out.append((f"{who} 结束了，但回执有问题", f"{prefix}「{title}」：{rec['warning']}。可能没做完，请回指挥台看日志。"))
            else:
                out.append((f"{who} 交付了", f"{prefix}「{title}」已完成{_took(rec)}，等你验收。"))
        elif done and status == "done" and _is_acceptance(rec):
            who = str(rec.get("agent") or "agent")
            out.append((f"{who} 验收完了", f"{prefix}「{title}」已做完{_took(rec)}，结论在报告里。"))
        else:
            continue
        seen.add(rid)
    return out


def _brand_path(name: str) -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / "assets" / "brand" / name


def _legacy_tray_image(state: str, color: str):
    """品牌底图不可用时，保留原来的几何标和状态点。"""
    from PIL import Image, ImageDraw

    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    base = "#E8E6E1"
    draw.rounded_rectangle((6, 4, 54, 52), radius=13, outline=base, width=4)
    draw.ellipse((19, 13, 41, 35), outline=base, width=4)
    draw.line((30, 35, 30, 45), fill=base, width=4)
    draw.line((22, 45, 38, 45), fill=base, width=4)
    if state != "idle":
        dot = color or IDLE_COLOR
        if state == "error":
            dot = ERROR_COLOR
        draw.ellipse((40, 40, 62, 62), fill=dot, outline=BG, width=3)
    return img


def _tint_tray_lights(img, arc_color: str, dot_color: str | None = None):
    from PIL import ImageColor

    arc = ImageColor.getrgb(arc_color)
    dots = ImageColor.getrgb(dot_color) if dot_color else None
    # build/gen_icon.py 的四枚星点色；宽容少量缩放混色。
    dot_palette = ((224, 122, 85), (201, 195, 240), (155, 123, 255), (62, 111, 219))
    pixels = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = pixels[x, y]
            if not a:
                continue
            accent = None
            if dots and any(abs(r - dr) + abs(g - dg) + abs(b - db) <= 36 for dr, dg, db in dot_palette):
                accent = dots
            elif abs(r - 239) + abs(g - 197) + abs(b - 141) <= 40:
                accent = arc
            if accent:
                peak = max(r, g, b)
                pixels[x, y] = (*(round(channel * peak / 255) for channel in accent), a)


def make_tray_image(state: str, color: str):
    """合成 64×64 RGBA 品牌徽章与托盘状态角标。"""
    from PIL import Image, ImageDraw, ImageEnhance

    try:
        with Image.open(_brand_path("tray-base.png")) as base:
            img = base.convert("RGBA").resize((64, 64), Image.Resampling.LANCZOS)
    except (OSError, ValueError):
        return _legacy_tray_image(state, color)

    if state == "idle":
        _tint_tray_lights(img, "#A0DCD5")
        return img
    draw = ImageDraw.Draw(img)
    ink = "#F5E6C8"
    if state == "busy":
        accent = color or IDLE_COLOR
        _tint_tray_lights(img, accent, accent)
        draw.ellipse((34, 34, 63, 63), fill=accent, outline=BG, width=4)
        draw.polygon(((43, 40), (57, 48), (43, 57)), fill=ink, outline=BG, width=2)
    elif state == "decision":
        accent = (color or DECISION_COLOR).upper()
        if accent == APPROVED_COLOR:
            mark = ((36, 49), (44, 57), (59, 40))
            draw.line(mark, fill=BG, width=12, joint="curve")
            draw.line(mark, fill=accent, width=6, joint="curve")
        elif accent == ERROR_COLOR:
            draw.rounded_rectangle((42, 33, 56, 54), radius=4, fill=BG)
            draw.rounded_rectangle((46, 36, 52, 51), radius=2, fill=accent)
            draw.ellipse((43, 52, 55, 63), fill=BG)
            draw.ellipse((46, 55, 52, 61), fill=accent)
        else:
            draw.polygon(((48, 32), (63, 48), (48, 63), (33, 48)), fill=DECISION_COLOR, outline=BG, width=4)
    elif state == "error":
        img = ImageEnhance.Brightness(img).enhance(.65)
        draw = ImageDraw.Draw(img)
        draw.ellipse((34, 34, 63, 63), fill=ERROR_COLOR, outline=BG, width=4)
        cross = (((43, 43), (54, 54)), ((54, 43), (43, 54)))
        for fill, width in ((BG, 8), (ink, 4)):
            for mark in cross:
                draw.line(mark, fill=fill, width=width)
    return img


# ───────────────────────── Windows 小工具 ─────────────────────────

def _work_areas() -> list[tuple[int, int, int, int]]:
    """所有显示器的工作区，主屏排第一。"""
    if os.name != "nt":
        return [(0, 0, 1920, 1040)]
    user32 = ctypes.windll.user32

    class RECT(ctypes.Structure):
        _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long),
                    ("right", ctypes.c_long), ("bottom", ctypes.c_long)]

    class MONITORINFO(ctypes.Structure):
        _fields_ = [("cbSize", ctypes.c_ulong), ("rcMonitor", RECT),
                    ("rcWork", RECT), ("dwFlags", ctypes.c_ulong)]

    areas: list[tuple[int, int, int, int, bool]] = []
    proc = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p,
                              ctypes.POINTER(RECT), ctypes.c_void_p)

    def callback(hmon, hdc, lprc, data):
        info = MONITORINFO()
        info.cbSize = ctypes.sizeof(MONITORINFO)
        if user32.GetMonitorInfoW(hmon, ctypes.byref(info)):
            r = info.rcWork
            areas.append((r.left, r.top, r.right, r.bottom, bool(info.dwFlags & 1)))
        return 1

    try:
        user32.EnumDisplayMonitors(None, None, proc(callback), None)
    except Exception:
        areas = []
    if not areas:
        return [(0, 0, user32.GetSystemMetrics(0), user32.GetSystemMetrics(1))]
    areas.sort(key=lambda a: (not a[4], a[0], a[1]))
    return [(a[0], a[1], a[2], a[3]) for a in areas]


def _hwnd_matches_pid(hwnd: int) -> bool:
    user32 = ctypes.windll.user32
    pid = ctypes.c_ulong()
    user32.GetWindowThreadProcessId(ctypes.c_void_p(hwnd), ctypes.byref(pid))
    return pid.value == os.getpid()


def _find_hwnd(window) -> int | None:
    """先从 pywebview 的 native 句柄拿，拿不到再按进程 + 标题找。"""
    native = getattr(window, "native", None)
    for attr in ("Handle", "handle"):
        try:
            h = getattr(native, attr, None)
            if h is not None:
                return int(h.ToInt64()) if hasattr(h, "ToInt64") else int(h)
        except Exception:
            continue
    if os.name != "nt":
        return None
    user32 = ctypes.windll.user32
    try:
        user32.FindWindowW.restype = ctypes.c_void_p
        user32.FindWindowW.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p]
        title = str(getattr(window, "title", "") or "")
        if title:
            h = user32.FindWindowW(None, title)
            if h:
                return int(h)
    except Exception:
        pass
    found: list[int] = []
    proc = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)

    def callback(hwnd, data):
        if user32.IsWindowVisible(hwnd) and _hwnd_matches_pid(int(hwnd)):
            found.append(int(hwnd))
        return 1

    try:
        user32.EnumWindows(proc(callback), None)
    except Exception:
        return None
    return found[0] if found else None


def _apply_dark_titlebar(hwnd: int | None, color: str = BG) -> None:
    if os.name != "nt" or not hwnd:
        return
    try:
        dwm = ctypes.windll.dwmapi
        on = ctypes.c_int(1)
        dwm.DwmSetWindowAttribute(ctypes.c_void_p(hwnd), 20, ctypes.byref(on), ctypes.sizeof(on))
        rgb = color.lstrip("#")
        if len(rgb) == 6:
            r, g, b = int(rgb[0:2], 16), int(rgb[2:4], 16), int(rgb[4:6], 16)
            value = ctypes.c_int(b << 16 | g << 8 | r)
            dwm.DwmSetWindowAttribute(ctypes.c_void_p(hwnd), 35,
                                      ctypes.byref(value), ctypes.sizeof(value))
    except Exception:
        pass


def _apply_window_icon(hwnd: int | None) -> list[int]:
    if os.name != "nt" or not hwnd:
        return []
    path = _brand_path("orch.ico")
    if not path.is_file():
        return []

    user32 = ctypes.windll.user32
    load = user32.LoadImageW
    load.argtypes = (ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_uint,
                     ctypes.c_int, ctypes.c_int, ctypes.c_uint)
    load.restype = ctypes.c_void_p
    send = user32.SendMessageW
    send.argtypes = (ctypes.c_void_p, ctypes.c_uint, ctypes.c_size_t, ctypes.c_ssize_t)
    send.restype = ctypes.c_ssize_t
    image_icon, lr_loadfromfile, wm_seticon = 1, 0x0010, 0x0080
    icons = []
    # ICON_SMALL / ICON_BIG，尺寸取 Windows 的小图标与标准图标度量。
    for kind, x_metric, y_metric in ((0, 49, 50), (1, 11, 12)):
        icon = load(None, str(path), image_icon, user32.GetSystemMetrics(x_metric),
                    user32.GetSystemMetrics(y_metric), lr_loadfromfile)
        if icon:
            send(hwnd, wm_seticon, kind, icon)
            icons.append(icon)
    return icons


def _foreground_is(hwnd: int | None) -> bool:
    if os.name != "nt" or not hwnd:
        return False
    try:
        return int(ctypes.windll.user32.GetForegroundWindow()) == int(hwnd)
    except Exception:
        return False


def _post_json(url: str, payload: dict, timeout: float = 2.0) -> dict | None:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST",
                                 headers={"X-Orch": "1", "X-Orch-Client": "desktop",
                                          "Content-Type": "application/json"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=timeout) as res:
        return json.loads(res.read().decode("utf-8") or "null")


def _same_path(a, b) -> bool:
    try:
        return os.path.normcase(os.path.normpath(str(a))) == os.path.normcase(os.path.normpath(str(b)))
    except Exception:
        return False


# ───────────────────────── 桌面外壳 ─────────────────────────

class Api:
    """暴露给页面的 window.pywebview.api.*。"""

    def __init__(self, shell: "Shell"):
        self._shell = shell

    def pick_folder(self):
        try:
            import webview

            win = self._shell.window or (webview.windows[0] if webview.windows else None)
            if win is None:
                return None
            start = ""
            ctx = self._shell.current_ctx()
            if ctx is not None:
                start = str(ctx.root)
            picked = win.create_file_dialog(webview.FOLDER_DIALOG, directory=start)
            if not picked:
                return None
            return str(picked[0])
        except Exception as exc:
            _log(f"pick_folder 失败：{exc}")
            return None

    def open_in_browser(self):
        self._shell.open_in_browser()
        return True

    def copy_url(self):
        return self._shell.url

    def reveal(self, path):
        try:
            p = Path(str(path))
            if p.is_dir():
                os.startfile(str(p))
            else:
                subprocess.Popen(["explorer", "/select,", str(p)])
            return True
        except Exception as exc:
            _log(f"reveal 失败：{exc}")
            return False

    def open_file(self, path):
        try:
            os.startfile(str(path))
            return True
        except Exception as exc:
            _log(f"open_file 失败：{exc}")
            return False

    def close_choice(self, choice, remember=False):
        self._shell.close_choice(str(choice), bool(remember))
        return True

    def quit(self):
        self._shell.quit()
        return True

    def toggle_pin(self):
        return self._shell.toggle_pin()


class Shell:
    def __init__(self, orch, root: str | None):
        self.orch = orch
        self.root = root
        self.app = orch.AppState()
        self.state = None
        self.server = None
        self.port = DEFAULT_PORT
        self.url = ""
        self.window = None
        self.tray = None
        self.api = Api(self)
        self.quitting = False
        self.owns_instance = False
        self.seen: set = set()
        self.hwnd: int | None = None
        self._window_icons: list[int] = []
        self._geometry_saved = 0.0
        self._title = ""

    # ── 项目 ──
    def current_ctx(self):
        try:
            return self.state.ctx if self.state is not None else None
        except Exception:
            return None

    def project_name(self) -> str:
        ctx = self.current_ctx()
        if ctx is None:
            return ""
        try:
            return ctx.root.name
        except Exception:
            return ""

    def _initial_ctx(self):
        orch = self.orch
        root = self.root
        if root:
            p = Path(root).expanduser()
            if p.is_dir():
                return orch.Ctx(p)
        try:
            cwd = Path.cwd()
            if (cwd / "agents.toml").is_file():
                return orch.Ctx(cwd)
        except Exception:
            pass
        try:
            saved = self.app.data.get("active_project")
            if saved:
                p = Path(str(saved))
                if p.is_dir():
                    return orch.Ctx(p)
        except Exception:
            pass
        return None

    def preferred_port(self) -> int:
        try:
            port = int(self.app.data.get("preferred_port") or DEFAULT_PORT)
        except (TypeError, ValueError):
            port = DEFAULT_PORT
        return port if 1 <= port <= 65535 else DEFAULT_PORT

    # ── 启动 ──
    def start(self) -> int:
        import webview

        ctx = self._initial_ctx()
        self.state = self.orch.DashboardState(ctx, mode="desktop", app=self.app)
        self.state.hooks["focus"] = self._focus_hook
        self.state.hooks["mode"] = self._mode_hook
        try:
            self._take_over_web_dashboard(self.preferred_port())
            self.server, self.port = self.orch.start_server(self.state, self.preferred_port())
        except Exception as exc:
            _log(f"本地服务启动失败：{exc}")
            return 1
        self.state.port = self.port
        self.url = f"http://127.0.0.1:{self.port}/"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self._write_instance()

        geom = clamp_geometry(self.app.data.get("window") or {}, _work_areas())
        win_state = self.app.data.get("window") or {}
        title = self._window_title()
        self.window = webview.create_window(
            title, self.url, js_api=self.api,
            width=geom["w"], height=geom["h"], x=geom["x"], y=geom["y"],
            min_size=(MIN_W, MIN_H), background_color=BG,
            maximized=bool(win_state.get("maximized")),
            on_top=bool(win_state.get("pinned")),
        )
        self.window.events.loaded += self._on_loaded
        self.window.events.closing += self._on_closing
        self.window.events.moved += self._on_geometry_event
        self.window.events.resized += self._on_geometry_event
        self.window.events.maximized += self._on_geometry_event
        self.window.events.restored += self._on_geometry_event

        self._start_tray()
        try:
            webview.start(gui="edgechromium", func=self._after_start)
        except Exception as exc:
            _log(f"WebView2 启动失败：{exc}")
            self._fallback_browser(exc)
        return 0

    def _take_over_web_dashboard(self, port: int):
        """端口上是网页版 orch 看板（比如 CLI 自动拉起的）→ 请它退出，把端口让给桌面版。"""
        info = self.orch.probe_orch(port)
        if not info or info.get("mode") != "web":
            return
        try:
            _post_json(f"http://127.0.0.1:{port}/api/shutdown", {})
        except Exception as exc:
            _log(f"接管网页版看板失败：{exc}")
            return
        for _ in range(30):  # 最多等 3 秒端口空出来
            if self.orch.probe_orch(port, timeout=0.2) is None:
                time.sleep(0.2)  # 再等一下，让监听 socket 真正关掉
                return
            time.sleep(0.1)

    def _after_start(self):
        threading.Thread(target=self._apply_titlebar_loop, daemon=True).start()

    def _apply_titlebar_loop(self):
        for _ in range(50):
            if self.window is None:
                return
            hwnd = _find_hwnd(self.window)
            if hwnd:
                self.hwnd = hwnd
                _apply_dark_titlebar(hwnd)
                try:
                    self._window_icons = _apply_window_icon(hwnd)
                except Exception as exc:
                    _log(f"设置窗口图标失败：{exc}")
                return
            time.sleep(0.2)

    def _on_loaded(self, *args):
        if self.hwnd is None:
            self.hwnd = _find_hwnd(self.window)
        _apply_dark_titlebar(self.hwnd)

    # ── 单实例 / 实例文件 ──
    def _instance_file(self) -> Path:
        return self.orch.app_dir() / "instance.json"

    def _write_instance(self):
        try:
            path = self._instance_file()
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps({"pid": os.getpid(), "port": self.port}), encoding="utf-8")
            tmp.replace(path)
            self.owns_instance = True
            global _INSTANCE_OWNER
            _INSTANCE_OWNER = True
        except Exception as exc:
            _log(f"写 instance.json 失败：{exc}")

    def _remove_instance(self):
        if not self.owns_instance:
            return
        try:
            self._instance_file().unlink()
        except FileNotFoundError:
            pass
        except Exception as exc:
            _log(f"删 instance.json 失败：{exc}")

    # ── 窗口 ──
    def _window_title(self) -> str:
        name = self.project_name()
        return f"orch · {name}" if name else "orch"

    def _sync_title(self):
        title = self._window_title()
        if title == self._title or self.window is None:
            return
        self._title = title
        try:
            self.window.set_title(title)
        except Exception:
            pass

    def show_window(self):
        if self.window is None:
            return
        try:
            self.window.show()
        except Exception:
            pass
        hwnd = self.hwnd or _find_hwnd(self.window)
        if hwnd and os.name == "nt":
            try:
                user32 = ctypes.windll.user32
                user32.ShowWindow(ctypes.c_void_p(hwnd), 9)
                user32.SetForegroundWindow(ctypes.c_void_p(hwnd))
            except Exception:
                pass
        self._sync_title()

    def _hide_window(self):
        if self.window is not None:
            try:
                self.window.hide()
            except Exception as exc:
                _log(f"隐藏窗口失败：{exc}")

    def open_in_browser(self):
        try:
            webbrowser.open(self.url)
        except Exception as exc:
            _log(f"打开浏览器失败：{exc}")

    def toggle_pin(self) -> bool:
        if self.window is None:
            return False
        try:
            pinned = not bool(self.window.on_top)
            self.window.on_top = pinned
        except Exception:
            pinned = False
        try:
            win = self.app.data.setdefault("window", {})
            win["pinned"] = pinned
            self.app.save()
        except Exception:
            pass
        return pinned

    def _focus_hook(self, path=None, run_id=None):
        if path:
            try:
                self.state.switch(path)
            except Exception:
                pass
        self.show_window()
        if run_id and self.window is not None:
            try:
                self.window.evaluate_js(
                    "window.orchOpenRun && window.orchOpenRun(%s)" % json.dumps(str(run_id)))
            except Exception:
                pass
        return {"ok": True}

    def _mode_hook(self, payload):
        payload = payload or {}
        result = {"pinned": bool(self.window.on_top) if self.window is not None else False}
        if "pinned" in payload and self.window is not None:
            self.window.on_top = bool(payload["pinned"])
            result["pinned"] = bool(self.window.on_top)
            try:
                win = self.app.data.setdefault("window", {})
                win["pinned"] = result["pinned"]
                self.app.save()
            except Exception:
                pass
        return result

    # ── 关闭与退出 ──
    def _active_count(self) -> int:
        ctx = self.current_ctx()
        if ctx is None:
            return 0
        try:
            return sum(1 for run in ctx.list_runs()
                       if str(run.get("status") or "") in ("queued", "running"))
        except Exception:
            return 0

    def request_quit(self):
        """有任务在跑时先让页面确认；页面不可用就直接退出。"""
        count = self._active_count()
        if count > 0 and self.window is not None:
            self.show_window()
            try:
                self.window.evaluate_js(
                    "window.orchDesk && window.orchDesk.askQuit(%d)" % count)
                return
            except Exception as exc:
                _log(f"页面退出确认失败：{exc}")
        self.quit()

    def _on_closing(self, *args):
        if self.quitting:
            self._save_geometry()
            return True
        behavior = str(self.app.data.get("close_behavior") or "ask")
        self._save_geometry()
        if behavior == "tray":
            self._hide_window()
            return False
        if behavior == "quit":
            if self._active_count() > 0:
                self.request_quit()
                return False
            self.quitting = True
            return True
        if self.window is not None:
            try:
                self.window.evaluate_js("window.orchDesk && window.orchDesk.askClose()")
            except Exception:
                pass
        return False

    def close_choice(self, choice: str, remember: bool):
        if choice not in ("tray", "quit"):
            return
        if remember:
            try:
                self.app.data["close_behavior"] = choice
                self.app.save()
            except Exception:
                pass
        if choice == "tray":
            self._hide_window()
        else:
            self.request_quit()

    def quit(self):
        if self.quitting:
            return
        self.quitting = True
        self._save_geometry()
        if self.tray is not None:
            self.tray.stop()
        if self.window is not None:
            try:
                self.window.destroy()
            except Exception:
                pass
        threading.Thread(target=self._stop_server, daemon=True).start()

    def _stop_server(self):
        try:
            if self.server is not None:
                self.server.shutdown()
                self.server.server_close()
        except Exception:
            pass

    # ── 窗口状态 ──
    def _save_geometry(self):
        if self.window is None:
            return
        try:
            x, y = int(self.window.x), int(self.window.y)
            w, h = int(self.window.width), int(self.window.height)
        except Exception:
            return
        if x < -10000 or y < -10000 or w < 200 or h < 200:
            return
        try:
            win = self.app.data.setdefault("window", {})
            win.update({"x": x, "y": y, "w": w, "h": h,
                        "maximized": bool(self.window.maximized)})
            self.app.save()
            self._geometry_saved = time.time()
        except Exception:
            pass

    def _on_geometry_event(self, *args):
        if time.time() - self._geometry_saved < 3:
            return
        self._save_geometry()

    # ── 托盘 ──
    def _start_tray(self):
        try:
            import pystray
        except Exception as exc:
            _log(f"pystray 不可用，跳过托盘：{exc}")
            return
        try:
            self.tray = Tray(self, pystray)
            self.tray.start()
        except Exception as exc:
            _log(f"托盘启动失败：{exc}")
            self.tray = None

    def _fallback_browser(self, exc: Exception):
        notice = "需要 Microsoft Edge WebView2 才能显示窗口。已在浏览器里打开看板。"
        _log(notice)
        self.open_in_browser()
        if self.tray is not None:
            try:
                self.tray.set_notice(notice)
            except Exception:
                pass
        else:
            _log("托盘也不可用，按 Ctrl+C 退出")
        try:
            while not self.quitting:
                time.sleep(0.5)
        except KeyboardInterrupt:
            self.quit()

    # ── 清理 ──
    def cleanup(self):
        self._save_geometry()
        for icon in self._window_icons:
            ctypes.windll.user32.DestroyIcon(ctypes.c_void_p(icon))
        self._window_icons.clear()
        if self.tray is not None:
            self.tray.stop()
        self._stop_server()
        self._remove_instance()


class Tray:
    """pystray 托盘跑在子线程；主线程留给 pywebview。"""

    def __init__(self, shell: Shell, pystray):
        self.shell = shell
        self.pystray = pystray
        self.icon = None
        self.notice = ""
        self.seen: set = set()
        self._seen_root = ""
        self._stop = threading.Event()
        self._image_state = ""
        self._color = ""

    def start(self):
        pystray = self.pystray
        self._prime_seen(self.shell.current_ctx())
        self.icon = pystray.Icon("orch", make_tray_image("idle", IDLE_COLOR),
                                 tray_detail({}), menu=self._menu())
        threading.Thread(target=self.icon.run, daemon=True, name="orch-tray").start()
        threading.Thread(target=self._loop, daemon=True, name="orch-tray-loop").start()

    def _prime_seen(self, ctx):
        """把当前项目已有的终态 run 记为已通知，避免启动/切换时补发历史通知。"""
        if ctx is None:
            return
        try:
            root = str(ctx.root)
            runs = ctx.list_runs()
        except (Exception, SystemExit) as exc:
            _log(f"托盘通知基线读取失败：{exc}")
            return
        for rec in runs or []:
            rid = str(rec.get("id") or "")
            if rid and rec.get("status") in TERMINAL_RUN_STATUSES:
                self.seen.add(rid)
        self._seen_root = root

    def stop(self):
        self._stop.set()
        if self.icon is not None:
            try:
                self.icon.stop()
            except Exception:
                pass

    def set_notice(self, text: str):
        self.notice = text
        if self.icon is not None:
            try:
                self.icon.title = text
                self.icon.notify(text, "orch")
            except Exception:
                pass

    def _menu(self):
        pystray = self.pystray
        shell = self.shell
        port = shell.port
        items = [
            pystray.MenuItem("打开指挥台", lambda: shell.show_window(), default=True),
            pystray.MenuItem(f"在浏览器打开 (:{port})", lambda: shell.open_in_browser()),
            pystray.MenuItem("切换项目", pystray.Menu(*self._project_items())),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("退出 orch", lambda: shell.request_quit()),
        ]
        return pystray.Menu(*items)

    def _project_items(self):
        pystray = self.pystray
        shell = self.shell
        try:
            recent = shell.app.recent()
        except Exception:
            recent = []
        ctx = shell.current_ctx()
        current = str(ctx.root) if ctx is not None else ""
        items = []
        for item in recent[:5]:
            path = str(item.get("path") or "")
            name = str(item.get("name") or Path(path).name or path)
            item_checked = _same_path(path, current)

            # pystray 要求回调最多 2 个参数（icon, item），用工厂函数把 path 关进闭包
            def make_action(p):
                return lambda icon, entry: self._switch(p)

            action = make_action(path)
            items.append(pystray.MenuItem(
                name, action, checked=(lambda item, c=item_checked: c),
                enabled=bool(item.get("valid", True)),
            ))
        if not items:
            items.append(pystray.MenuItem("（还没有项目）", None, enabled=False))
        return items

    def _switch(self, path: str):
        shell = self.shell
        try:
            _post_json(f"http://127.0.0.1:{shell.port}/api/projects/switch", {"path": path})
        except Exception as exc:
            _log(f"托盘切换项目失败：{exc}")
        shell.show_window()

    def _workflow(self, ctx):
        try:
            runs = ctx.list_runs()
            return self.shell.orch.compute_workflow(
                ctx.agents(), runs, ctx.cfg.get("settings", {}),
                dt.datetime.now().astimezone())
        except (Exception, SystemExit):
            return {}

    def _loop(self):
        while not self._stop.wait(2.0):
            try:
                self._tick()
            except (Exception, SystemExit) as exc:
                _log(f"托盘刷新失败：{exc}")

    def _tick(self):
        shell = self.shell
        if shell.quitting:
            return
        ctx = shell.current_ctx()
        root = str(ctx.root) if ctx is not None else ""
        if root != self._seen_root:
            if ctx is None:
                self._seen_root = ""
            else:
                self._prime_seen(ctx)
        wf = self._workflow(ctx) if ctx is not None else {}
        state = tray_state(wf)
        color = IDLE_COLOR
        if state == "busy":
            try:
                active = [r for r in ctx.list_runs() if r.get("status") in ("queued", "running")]
                if active:
                    agent = active[0].get("agent") or ""
                    configured = ctx.agents().get(agent) or getattr(self.shell.orch, "INTERNAL_AGENTS", {}).get(agent)
                    color = shell.orch.agent_color(agent, configured)
            except (Exception, SystemExit):
                pass
        elif state == "decision":
            color = {"approved": APPROVED_COLOR, "changes_requested": ERROR_COLOR}.get(
                wf.get("stage"), DECISION_COLOR)
        elif state == "error":
            color = ERROR_COLOR
        if (state, color) != (self._image_state, self._color):
            self._image_state, self._color = state, color
            image = make_tray_image(state, color)
            try:
                self.icon.icon = image
            except Exception:
                pass
        name = shell.project_name()
        tip = tray_detail({**wf, "project": name})
        self.notice = tip
        try:
            self.icon.title = tip
        except Exception:
            pass
        shell._sync_title()
        try:
            self.icon.menu = self._menu()
            self.icon.update_menu()
        except Exception:
            pass
        if ctx is not None:
            runs = ctx.list_runs()
            try:
                want_done = bool(ctx.setting("notify_done", True))
            except (Exception, SystemExit):
                want_done = True
            events = notify_events(runs, self.seen, name, done=want_done)
            if events:
                focused = _foreground_is(shell.hwnd) and getattr(shell.window, "visible", True)
                if not focused:
                    for title, body in events:
                        try:
                            self.icon.notify(body, title)
                        except Exception:
                            pass


# ───────────────────────── 入口 ─────────────────────────

def _parse(argv: list[str]):
    parser = argparse.ArgumentParser(prog="orch-desk", add_help=True,
                                     description="orch 桌面指挥台")
    parser.add_argument("--root", default=None, help="项目目录")
    parser.add_argument("--smoke", action="store_true", help="起服务并确认 /api/runtime 后退出")
    return parser.parse_args(argv)


def _smoke(orch, root: str | None) -> int:
    for name in ("DashboardState", "start_server", "Ctx", "AppState", "probe_orch"):
        if not hasattr(orch, name):
            print(f"[desktop] orch.{name} 还没实现，冒烟测试无法进行（等 desktop-core）",
                  file=sys.stderr)
            return 2
    ctx = None
    try:
        if root:
            ctx = orch.Ctx(Path(root))
        elif (Path.cwd() / "agents.toml").is_file():
            ctx = orch.Ctx(Path.cwd())
        else:
            saved = orch.AppState().data.get("active_project")
            if saved and Path(str(saved)).is_dir():
                ctx = orch.Ctx(Path(str(saved)))
    except Exception as exc:
        print(f"[desktop] 项目解析失败：{exc}", file=sys.stderr)
        return 1
    server = None
    try:
        state = orch.DashboardState(ctx, mode="desktop", app=orch.AppState())
        server, port = orch.start_server(state, DEFAULT_PORT)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{port}/"
        deadline = time.time() + 30
        while time.time() < deadline:
            if orch.probe_orch(port, timeout=1.0) is not None:
                print(f"orch desktop smoke ok: {url}")
                return 0
            time.sleep(0.2)
        print("[desktop] 服务已启动，但 /api/runtime 在 30 秒内没有就绪", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"[desktop] 冒烟测试失败：{exc}", file=sys.stderr)
        return 1
    finally:
        if server is not None:
            try:
                server.shutdown()
                server.server_close()
            except Exception:
                pass


def _focus_existing(orch, root: str | None) -> int:
    path = Path(orch.app_dir()) / "instance.json"
    payload = {"path": str(root) if root else None}
    for _ in range(20):
        try:
            port = int(json.loads(path.read_text(encoding="utf-8")).get("port"))
        except Exception:
            time.sleep(0.25)
            continue
        try:
            _post_json(f"http://127.0.0.1:{port}/api/window/focus", payload)
            return 0
        except Exception:
            time.sleep(0.25)
    _log("已有实例在运行，但没能唤回窗口")
    return 0


def _acquire_mutex():
    global _MUTEX_HANDLE
    if os.name != "nt":
        return True, False
    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.CreateMutexW.restype = ctypes.c_void_p
        kernel32.CreateMutexW.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_wchar_p]
        handle = kernel32.CreateMutexW(None, False, MUTEX_NAME)
        err = ctypes.get_last_error()
        if not handle:
            _log(f"CreateMutexW 失败（错误码 {err}）")
            return False, False
        _MUTEX_HANDLE = handle
        if err == 183:  # ERROR_ALREADY_EXISTS
            return True, True
        return True, False
    except Exception as exc:
        _log(f"单实例检查失败：{exc}")
        return True, False


def main(root: str | None = None, argv: list[str] | None = None) -> int:
    args = _parse(list(sys.argv[1:] if argv is None else argv))
    root = root or args.root
    import orch

    if args.smoke:
        return _smoke(orch, root)

    ok, already = _acquire_mutex()
    if not ok:
        return 1
    if already:
        return _focus_existing(orch, root)

    shell = Shell(orch, root)
    try:
        return shell.start()
    except Exception as exc:
        _log(f"启动失败：{exc}")
        return 1
    finally:
        shell.cleanup()


if __name__ == "__main__":
    sys.exit(main())
