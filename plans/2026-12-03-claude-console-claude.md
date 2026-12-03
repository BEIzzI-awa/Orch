# 打开即用 + Claude 副窗 · 方案 A（Claude）

需求见 [brief](2026-12-03-claude-console-brief.md)。用到的 skill：`design-ui`、`design-motion`、`design-film`（§8 角色联动）、`design-copywriting`。

---

## 1. 「打开 orch 就自动启动」包含什么

| 项 | 默认 | 说明 |
|---|---|---|
| 看板服务 | 开（现在就是） | 打开桌面版即起服务；端口被网页版占着就接管 |
| 自动打开上次的项目 | 开（现在就是） | 记在 `state.json` |
| **自动在副窗里启动 Claude** | **开** | 打开 orch 时，在当前项目目录里起一个交互式 `claude`。项目里已有 CLAUDE.md 工作流，所以你在副窗里说需求，Claude 会自己调 `orch plan / dispatch`，看板实时动起来 |
| 开机自启（静默到托盘） | 关，托盘菜单里可开 | 之前定在第二批，这次一起做；写用户级注册表 `HKCU\...\Run`，不要管理员 |

## 2. 副窗的形态：三个方向

| | A. 嵌入真终端（推荐） | B. 聊天式输入框 | C. 外部终端按钮 |
|---|---|---|---|
| 做法 | 窗口里嵌 xterm.js，后端用 pywinpty（ConPTY）跑**交互式** `claude` | 输入框 + 消息列表；后台每句话跑一次 `claude -p --continue --output-format stream-json`，解析流式输出显示 | 一个按钮：`wt -d <项目> claude`，在 Windows Terminal 里打开 |
| 权限确认 | **保留 Claude 自己的确认**（在终端里按 y/n），orch 不碰权限设置 | 无界面模式下没人能点确认 → 要么只读、要么得把权限调松（orch 不能替你做）→ **改文件、跑命令基本做不了** | 保留 |
| 对话连续性 | 同一个进程一直开着，和你平时用一样 | 靠 `--continue` 接上，每句话冷启动 2~5 秒 | 和平时一样 |
| 斜杠命令、Esc 打断、多行粘贴 | 全都能用 | 大部分不能用 | 能用 |
| 和看板联动 | 强：同一个窗口；能读到终端输出，知道 Claude 在思考 / 等你确认 / 空闲 | 强 | 弱：是另一个窗口，orch 只知道它开没开 |
| 复杂度 | 中：要打包 pywinpty 和 xterm.js（约 +3 MB），处理窗口缩放、中文输入法、颜色 | 中：解析 stream-json、渲染 Markdown | 低 |

**推荐 A，同时保留 C 作后备**（副窗右上角「在 Windows Terminal 中打开」，嵌入终端出问题时也能用）。B 不推荐：它最像「聊天」，但在不调松权限的前提下几乎干不了活。

## 3. 副窗的样子
- **位置**：看板右侧的可停靠面板，宽 420px（可拖宽 320~720），`Ctrl+\`` 展开 / 收起；也可以「弹出成独立小窗」（pywebview 第二个窗口），放到另一块屏幕上。
- **顶部**：Claude 的小头像（用她的立绘裁出来的圆形头像）+ 「Claude · {项目名}」+ 状态词 + 三个按钮：`新会话`、`在外部终端打开`、`收起`。
- **主体**：终端本体，玻璃面板里放深色实底（阅读层，不透明、不反光），字体 `Cascadia Code` 13px。
- **底部快捷条**：常用指令一键填入（不自动回车）：`出方案`（填入「请按工作流先出方案：」）、`看进度`（`orch status`）、`验收`（「请验收最近交付的单」）。可以在设置里改。
- **和角色联动**（读终端输出判断状态，只做轻量反应）：
  - 你在打字 → Claude 立绘的名牌出现「正在听你说…」；
  - Claude 在输出 → 她切到「工作中」差分（和派活时一样）；
  - Claude 在等你确认（输出里出现权限提示）→ 名牌变琥珀色「等你确认」，托盘也提示，窗口不在前台时发通知；
  - 空闲 → 回到「待命」。
- 文案：
  - 首次打开副窗：「Claude 已在 {项目名} 里就位。直接说你的需求，她会按工作流派活给其他 AI。」
  - 没装 Claude Code：「没找到 Claude Code。安装：`npm install -g @anthropic-ai/claude-code`，装好后点「重新检测」。」
  - Claude 退出：「Claude 会话已结束。」+ 按钮 `重新启动`。

## 4. 多项目和生命周期
- 副窗**跟当前项目走**：每个项目最多一个 Claude 会话，切换项目时切到那个项目的会话（不存在就新起一个）；后台项目的会话不关，继续跑。
- 关窗口（收进托盘）：会话保留。退出 orch：如果有 Claude 会话还开着，确认「还有 N 个 Claude 会话在运行。退出会结束它们（对话记录 Claude 自己会保存，下次可用 `claude --continue` 接上）。」
- 下次打开 orch 自动起会话时，用 `claude --continue`，接上这个项目上次的对话（设置里可改成每次新会话）。

## 5. 接口（草案）
- 后端（`orch.py`，仍然只用标准库）：会话管理放到 `desktop.py` 一侧（pywinpty 是第三方库，只在桌面版里用）；`orch.py` 只加设置项 `console.autostart`、`console.resume` 和 `GET /api/console/state`（网页副屏也能看到 Claude 状态，但不能操作终端）。
- 桌面外壳：`ConsoleManager`（每项目一个 `PtyProcess`），通过 pywebview 的 `js_api` 收发数据（`console_write`、`console_resize`、页面用 `evaluate_js` 推输出），不经过 HTTP，避免网页端也能远程敲命令。
- 打包：spec 加 `winpty` 二进制和本地 `xterm.js`（放 `assets/vendor/xterm/`，带许可证文件）。

## 6. 分工
| 派活单 | 类型 | 内容 |
|---|---|---|
| `console-pty` | 复杂 | `desktop.py`：ConsoleManager、pywinpty、js_api、自动启动、开机自启、外部终端后备 |
| `console-ui` | 复杂 | `dashboard.html`：停靠面板、xterm.js 接入、快捷条、角色联动、弹出小窗 |
| `console-build` | 简单 | spec 打包 winpty 和 xterm.js、许可证、冒烟测试 |

## 7. 验收
- 自动化：ConsoleManager 用一个假命令（`cmd /c echo`）测启动 / 写入 / 读出 / 退出；状态判断函数（打字 / 输出 / 等确认 / 空闲）的单测；网页端拿不到写终端的接口；打包后 `orch-desk --smoke` 通过。
- 人工：打开 orch → 副窗自动起 Claude → 说「出个方案」→ 看板上 Gemini 开始工作；中文输入法打字、粘贴多行、Esc 打断、窗口缩放都正常。
