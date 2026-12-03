# 派活单：Claude 指挥席后端（会话池、设置、开机自启、桌面内部通道）

类型：复杂

## 背景
打开 orch 要能自动在一个嵌入的真终端里起交互式 `claude`，用户在 orch 窗口里直接对 Claude 下命令。界面另一张单（console-ui）同时在做。

## 要做什么
按 `plans/2026-12-03-claude-console-final.md` **§1、§2、§3** 实现：
1. 新建 `console.py`：`strip_ansi`、`detect_state`、`build_claude_cmd`、`build_external_cmd`、`RingBuffer`、`ConsoleSession`、`ConsolePool`（签名和规则见 §1）
2. `orch.py`：设置项和 `GET/POST /api/settings`、`GET /api/console/state`、`/api/runs` 的 `console` 字段、`/assets/vendor/xterm/` 白名单路由（§2）
3. `desktop.py`：`--tray`、`ConsolePool` 接入、按 `launch_claude` 自动起 Claude（示例项目除外）、`Api` 的 9 个 `console_*` / 窗口方法、独立小窗、开机自启（`autostart_command` 纯函数 + 注册表读写）、托盘「等你确认」、退出时优雅结束（§3）
4. `desktop.py` 新增 `--console-selftest`：用 ConPTY 跑 `cmd /c echo orch-pty-ok` 并读回，成功退出码 0（打包冒烟测试会用）

## 接口（必须严格遵守）
规范 §1~§3 的函数名、参数、返回字段、设置项名和取值、`js_api` 方法名，一个都不能改（界面正在按它写）。

## 设计规范
- 不涉及界面样式；托盘和通知文案用 `plans/20261203-1008-gemini.md` 要点 5 的成品。

## 不要做
- **绝不给 claude 加任何权限相关参数**（`--dangerously-skip-permissions`、`--permission-mode` 等），也不碰用户的 Claude 设置文件
- **不新增任何往终端写数据的 HTTP 接口**（测试会查 `/api/console/*`、`/api/commander/*` 的 POST 必须 404）
- 不要改 `dashboard.html`、`tests/`、`build/`、`build.ps1`、`assets/`
- `orch.py` 仍然只用标准库；pywinpty 只在 `console.py` 的函数里导入
- 保留 `desktop.py` 里的 `self._shell`、`make_action`、`_take_over_web_dashboard`、`tray_state()` 原有行为（不传 console 时不变）

## 验收标准
- [ ] `python -m unittest tests.test_console tests.test_console_api -v` 全部通过
- [ ] `python -m unittest discover tests` 里除了 `tests.test_console_ui`（界面的单）以外全部通过
- [ ] 沙箱里跑不了的写进回执，由主控在本机跑

## 相关文件
- `plans/2026-12-03-claude-console-final.md` §1~§3
- `orch.py`（`AppState`、`make_handler`、`DashboardState`）、`desktop.py`（`Shell`、`Api`、`Tray`、`main`）
- `tests/test_console.py`、`tests/test_console_api.py`（验收测试，只读）
