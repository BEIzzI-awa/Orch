# 打开即用 + Claude 指挥席 · 定稿规范（已裁定：按 Claude 建议）

依据：[options](2026-12-03-claude-console-options.md)。**以 Gemini 方案 B 为准**（[20261203-1008-gemini.md](20261203-1008-gemini.md)），文案凡 B 写好的原样采用；**唯一改动**：终端的输入输出只走桌面窗口内部通道（pywebview `js_api`），**不开任何能往终端写数据的 HTTP 接口**。网页副屏只能看 Claude 状态。
用到的 skill：`design-ui`、`design-motion`、`design-film`（§7~8）、`design-copywriting`；验收对照 `D:/Agents/skills/design/review-checklist.md`。

依赖（Claude 已备好）：`pywinpty 3.1.2`（本机已装）；`assets/vendor/xterm/`：`xterm.js`、`xterm.css`（5.5.0）、`addon-fit.js`（0.10.0）及两份 MIT 许可证。

---

## 1. `console.py`（新文件，console-core 单）
桌面版专用；**`import console` 不能有副作用**，pywinpty 在函数里才导入（没装就返回「不可用」，不报错）。

```python
STATES = ("starting", "ready", "listening", "responding", "awaiting_approval", "exited")

def strip_ansi(text: str) -> str
def detect_state(tail: str, *, alive: bool, last_input_at: float | None,
                 last_output_at: float | None, now: float) -> str
    # 规则（按顺序）：
    # 不 alive → "exited"
    # 从没有过输出 → "starting"
    # 尾部（strip_ansi 后最后 ~1500 字符）命中权限确认特征，且输出已静默 ≥ 0.8 秒 → "awaiting_approval"
    #   特征集中放在 APPROVAL_PATTERNS 列表里（例如 "Do you want to"、"❯ 1. Yes"、"Allow"、"(y/n)"、"允许"），方便以后改
    # 最近 1.2 秒内有键盘输入 → "listening"
    # 最近 0.8 秒内有输出 → "responding"
    # 其余 → "ready"

def build_claude_cmd(claude_path: str, resume: bool) -> list[str]
    # [claude_path] 或 [claude_path, "--continue"]；永远不加任何权限相关参数
def build_external_cmd(root: str, claude_path: str, wt_path: str | None) -> list[str]
    # 有 wt：[wt_path, "-d", root, claude_path]
    # 没有：["cmd", "/c", "start", "", "/D", root, "powershell", "-NoExit", "-Command", claude_path]

class RingBuffer:
    def __init__(self, cap: int = 256 * 1024)
    def append(self, text: str) -> int          # 返回追加后的 seq（累计字符数）
    def since(self, seq: int) -> tuple[str, int]  # 返回 (seq 之后的内容, 当前 seq)；seq 太旧时从缓冲最早处开始

class ConsoleSession:
    def __init__(self, project_id: str, root: str, cmd: list[str], cols: int = 100, rows: int = 30,
                 spawn=None)                    # spawn 默认用 winpty.PtyProcess.spawn；测试注入假对象
    project_id, root, buffer: RingBuffer, started_at, last_input_at, last_output_at
    def start(self) -> None                     # 起进程 + 读线程（读到的内容进 buffer）
    def write(self, data: str) -> None          # 记 last_input_at
    def resize(self, cols: int, rows: int) -> None
    def alive(self) -> bool
    def state(self, now: float | None = None) -> str     # 调 detect_state
    def stop(self, timeout: float = 3.0) -> None
        # 优雅退出：写 "\x15/exit\r"（先清行），等 timeout 秒；还活着就结束进程树

class ConsolePool:
    def __init__(self, max_live: int = 3, idle_minutes: int = 30, spawn=None, claude_path=None)
    def available(self) -> tuple[bool, str]     # (pywinpty 能用且找到 claude, 原因)
    def get(self, project_id: str) -> ConsoleSession | None
    def start(self, project_id: str, root: str, resume: bool = True) -> ConsoleSession
        # 已有活会话就直接返回它；超过 max_live 时先回收：只回收空闲 ≥ idle_minutes 且不是
        # awaiting_approval / responding 的最旧会话；回收不了就仍然启动（不强杀）
    def stop(self, project_id: str) -> None
    def summary(self) -> dict[str, dict]        # {project_id: {"state","root","alive","started_at"}}
    def shutdown_all(self, timeout: float = 3.0) -> int   # 返回结束了几个
```

## 2. `orch.py`（console-core 单）
- `AppState` 新增设置（读不到用默认值，兼容旧 state.json）：
  `restore_last_project: true`、`launch_claude: "embedded"`（`embedded` / `external` / `manual`）、`console_resume: true`、`autostart_tray: false`、`console_width: 420`。
- `GET /api/settings` → 上面 5 项 + `close_behavior`；`POST /api/settings`（要 `X-Orch: 1`）只接受这 6 个键、类型和取值都校验，非法 → 400；保存后若 `state.hooks["settings_changed"]` 存在就调用它（桌面版用来写开机自启注册表）。
- `GET /api/console/state` 与 `/api/runs` 新增字段 `console`：桌面模式下为 `state.hooks["console_summary"]()` 的结果 + `available`；web 模式为 `null`。
- `GET /assets/vendor/xterm/<名字>`：只允许 `xterm.js`、`xterm.css`、`addon-fit.js`。
- **不新增**任何 `/api/console/*` 的 POST 接口（测试会查）。

## 3. `desktop.py`（console-core 单）
- 启动参数 `--tray`：起服务和托盘，主窗口创建为隐藏（`hidden=True`），托盘「打开指挥台」时再显示；`--tray` 下不自动起 Claude。
- `Shell` 持有 `ConsolePool`；`state.hooks["console_summary"]`、`state.hooks["settings_changed"]` 由它提供。
- 打开项目后（启动时、切换项目时）按 `launch_claude`：`embedded` → `pool.start(...)`（**示例项目 `demo-project` 例外，不自动起**）；`external` → 用 `build_external_cmd` 开外部终端（每个项目每次打开 orch 只开一次）；`manual` → 不动。
- `Api` 新增（页面里是 `window.pywebview.api.*`）：
  `console_start(project_id=None, resume=None)`、`console_write(data)`、`console_resize(cols, rows)`、
  `console_poll(since, wait_ms=400) -> {"data", "seq", "state", "project_id", "available", "reason"}`（最多阻塞 wait_ms，有新输出立即返回）、
  `console_stop()`、`console_restart(resume=False)`、`console_external()`、`open_console_window()`、`dock_console_window()`。
  `project_id=None` 都表示「当前项目」。
- 独立小窗：`open_console_window()` 开第二个 pywebview 窗口，地址 `/?view=commander`，`js_api` 同一个 `Api`；关掉小窗 = 收回主窗，会话不断。
- 开机自启：`settings_changed` 里根据 `autostart_tray` 写 / 删 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` 的 `Orch` 值，内容 `"<orch-desk.exe 路径>" --tray`（只在打包版写；源码运行时跳过并记日志）。纯函数 `autostart_command(exe_path) -> str` 便于测试。
- 托盘：`tray_state` 在任何会话 `awaiting_approval` 时返回 `"decision"`；`tray_detail` 返回 `orch · Claude 等你确认操作（{项目名}）`；窗口不在前台时发通知（标题 `Claude 等你确认操作`，正文 `{项目名} · 指挥席里有待批准的步骤，点此返回确认。`），同一次等待只通知一次。托盘菜单加「打开独立指挥席」「在终端打开 Claude（{项目名}）」。
- 退出：有活会话时页面先确认（B §5.4 文案），确认后 `pool.shutdown_all(3.0)`。

## 4. `dashboard.html`（console-ui 单）
按 B 要点 3、4、5 实现：
- 左翼指挥席 `#commander-pane`（在 `#rail-left` 和中间看板之间，默认宽取设置 `console_width`，拖拽 360~640，收起为 0），`` Ctrl+` `` 开关；断点降级照 B 要点 3。
- `?view=commander`：独立小窗视图，只有迷你头栏 + 终端（+ 快捷条）。
- 终端：xterm.js（`/assets/vendor/xterm/`）+ fit；背景 `#0C0E14`、前景 `#E8E6E1`、光标 `#E07A55`；**不加 backdrop-filter**；`Cascadia Code` 13px。数据：`console_poll` 循环拉取、`onData` → `console_write`、尺寸变化 → `console_resize`。终端聚焦时 `Esc`、`Ctrl+C`（无选区）交给 Claude。
- 顶栏按钮 `拆出副窗` / `收回主窗` / `在终端打开` / `重启会话` / `收起`；快捷条四枚：`规划新需求`（填入不回车）、`查看进度`、`验收`（填入「请验收最近交付的单」不回车）、`压缩上下文`（发送 `/compact`）。
- 状态条和 Claude 角色联动照 B 要点 4（倾听 / 回应中 / 等你确认 / 派活进度条 / 长回复完成）；台词、空状态、报错卡、设置弹窗（`⋯` → `指挥台设置…`）、退出确认文案照 B 要点 5。
- 自动跟随切项目时：指挥席聚焦或 2 秒内有输入，就**不切**指挥席，只弹提示（B 要点 6.2）。
- **网页副屏**（没有 `window.pywebview`）：指挥席只显示 Claude 状态和「在桌面版里使用指挥席」，没有终端。

## 5. 打包（console-build 单）
spec 打包 `assets/vendor/xterm/*` 和 pywinpty（含原生二进制）；`build.ps1` 依赖检查加 pywinpty，冒烟测试加「包内有 xterm.js」和「打包后的 orch-desk 能起 ConPTY」（`orch-desk.exe --console-selftest`：用 ConPTY 跑 `cmd /c echo orch-pty-ok` 并读回，退出码 0）；`installer.iss` 卸载时删 `Run\Orch` 值；版本 0.5.0。

## 6. 验收
- 自动化：`tests/test_console.py`、`tests/test_console_api.py`、`tests/test_console_ui.py`（Claude 已写）+ 全部现有测试 + `build.ps1`。
- 人工：打开 orch → 指挥席自动起 Claude；中文输入法、多行粘贴、Esc 打断、窗口缩放；触发一次权限确认 → 琥珀色 + 托盘通知；拆出小窗不断线；退出时优雅结束、再开「继续上次对话」。
