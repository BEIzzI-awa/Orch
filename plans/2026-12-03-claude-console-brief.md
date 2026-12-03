# 需求：打开 orch 就自动启动 workflow 服务 + 副窗直接对 Claude 下命令 / 自动打开 Claude

## 用户原话
「为什么我现在整个 orch 没有桌面图标，我想改成打开 orch 就能自动启动 workflow 服务的形式，然后可以用副窗直接对 claude 下命令或者自动打开 claude」

（桌面图标的原因已查明：用户从没用安装包正式安装过，一直运行的是 dist 里的 exe。正式安装即可解决，不在本方案范围。）

## 现状
- `orch-desk.exe`（pywebview 窗口 + pystray 托盘）打开时会起本地看板服务（127.0.0.1:8765），显示当前项目；四位角色立绘、玻璃界面。
- 用户平时的用法：自己在终端里开 `claude`（Claude Code 交互模式），在项目目录说需求；项目里的 CLAUDE.md 写着工作流，Claude 会自己调 `orch plan / dispatch / wait` 把活派给 Codex / Gemini / DeepSeek，看板实时显示。
- 本机条件：Claude Code 2.1（支持交互模式；`-p` 无界面模式、`--continue` / `--resume <id>`、`--output-format stream-json`）、Windows Terminal（`wt`）已装；可以用 pywinpty（ConPTY）+ xterm.js（本地打包，不能用 CDN）在窗口里嵌一个真终端。
- 安全约束：Claude Code 在交互模式下改文件、跑命令会弹权限确认。orch **不能**替用户把 Claude 的权限模式调松（比如 bypassPermissions）；要么保留 Claude 自己的确认，要么让用户自己选。

## 请你重点给出
1. 「打开 orch 就自动启动 workflow 服务」应该具体包含什么（看板服务？自动打开上次的项目？自动拉起 Claude？开机自启？），默认开哪些、哪些做成开关。
2. 「副窗对 Claude 下命令」的形态：给 2~3 个方向对比（例如：A 在 orch 窗口里嵌一个真终端跑交互式 claude；B 一个聊天式输入框，后台用 `claude -p --continue` 流式回显；C 只做一个按钮，用 Windows Terminal 在项目目录打开 claude），说清各自在权限确认、对话连续性、实现复杂度、和看板联动上的取舍，推荐一个。
3. 副窗的视觉和交互（和现在的玻璃看板、四位角色怎么放在一起：侧边抽屉？独立小窗？可停靠？），以及和角色联动的创意（例如 Claude 立绘在你打字 / 她回复时有反应）。中文文案成品。
4. 多项目时副窗跟着哪个项目；关窗 / 退出时 Claude 会话怎么处理。
5. 风险和验收标准（能自动化的写成可测条目）。
