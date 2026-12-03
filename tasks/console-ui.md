# 派活单：Claude 指挥席界面（左翼停靠、拆出小窗、设置、角色联动）

类型：复杂

## 背景
在 orch 窗口左侧、紧挨 Claude 角色舱的位置加一个「指挥席」：里面是一个真终端，跑交互式 `claude`，用户直接对 Claude 下命令。后端另一张单（console-core）同时在做。

## 要做什么
只改 `dashboard.html`，按 `plans/2026-12-03-claude-console-final.md` **§4** 实现；空间设计、角色联动、全部文案见 `plans/20261203-1008-gemini.md` **要点 3、4、5、6.2**（成品文案原样用）：
1. 左翼 `#commander-pane`（在 `#rail-left` 和中间看板之间）、拖拽改宽、`` Ctrl+` `` 开关、断点降级
2. 终端：本地 xterm.js（`/assets/vendor/xterm/xterm.js`、`xterm.css`、`addon-fit.js`，id `commander-term`），配色和字体见 §4；数据只走 `window.pywebview.api.console_*`
3. 顶栏按钮、快捷条（`commander-chips`）、状态条、空状态 / 报错卡
4. `?view=commander` 独立小窗视图
5. Claude 角色联动（倾听 / 回应中 / 等你确认 / 派活进度条 / 长回复完成）
6. `⋯` → `指挥台设置…` 弹窗（`settings-dialog`），读写 `GET/POST /api/settings`
7. 自动跟随切项目时保护正在输入的指挥席
8. 网页副屏（没有 `window.pywebview`）：只显示 Claude 状态 +「在桌面版里使用指挥席」

## 接口（必须严格遵守）
- `js_api`：`console_start(project_id=None, resume=None)`、`console_write(data)`、`console_resize(cols, rows)`、`console_poll(since, wait_ms=400) -> {"data","seq","state","project_id","available","reason"}`、`console_stop()`、`console_restart(resume=False)`、`console_external()`、`open_console_window()`、`dock_console_window()`
- `state` 取值：`starting / ready / listening / responding / awaiting_approval / exited`
- `GET /api/settings` → `{restore_last_project, launch_claude ("embedded"|"external"|"manual"), console_resume, autostart_tray, console_width, close_behavior}`；`POST /api/settings` 带 `X-Orch: 1`、只发改动的键
- `/api/runs` 新增 `console`：桌面版 `{"available": bool, "sessions": {project_id: {"state","root","alive","started_at"}}}`，网页版 `null`

## 设计规范
- 遵守 `D:/Agents/skills/` 里的：design-ui、design-motion、design-film（§7~8）、design-copywriting；对照 `D:/Agents/skills/design/review-checklist.md`
- 终端区实底、不加 backdrop-filter；最粗字重 500；动画只动 transform / opacity；`prefers-reduced-motion` 降级

## 不要做
- 不要改 `orch.py`、`desktop.py`、`console.py`、`tests/`、`build/`、`assets/`
- **页面里不能调用任何往终端写数据的 HTTP 接口**，也不能出现 http(s) 外链
- 保留现有全部功能和元素 id（现有测试会查）

## 验收标准
- [ ] `python -m unittest tests.test_console_ui tests.test_glass_ui tests.test_dashboard tests.test_desktop_shell -v` 全部通过（沙箱跑不了就写进回执）
- [ ] 回执里写清：断点各档的布局、xterm 和 js_api 的数据循环怎么写的、角色联动各状态的表现

## 相关文件
- `dashboard.html`
- `plans/2026-12-03-claude-console-final.md` §4；`plans/20261203-1008-gemini.md` 要点 3~6
- `tests/test_console_ui.py`（验收测试，只读）
