# Orch 0.5 快速上手

Orch 把多个 AI 命令行工具接到同一个指挥台，帮你派活、接力和查看日志。

## 安装并试音

1. 下载 `Orch-Setup-0.5.0-win64.exe` 直接双击安装（无需管理员权限）。
2. 首次运行若 Windows 提示「已保护你的电脑」，因为是个人打包的未签名程序：点左下角 **「更多信息」** → 点 **「仍要运行」** 即可。
3. 装完会自动打开指挥台，里面自带示例项目和环境体检，缺哪个 AI 工具都会直接给出安装命令。

点「打开示例项目（免配置试音）」→「跑一次连通试音」。你会看到任务从工作中变成交付，日志里会出现试音输出。这个过程只在本机运行，不花 AI 额度。

## 给乐团加成员

在 PowerShell 里按需安装。前两条安装命令需要先有 Node.js 和 npm。

| 成员 | 安装与登录 |
| --- | --- |
| Claude | `npm install -g @anthropic-ai/claude-code`，然后运行 `claude` 登录 |
| ChatGPT | `npm install -g @openai/codex`，然后运行 `codex login` |
| Gemini | 安装 Antigravity CLI（`agy`），并登录 Google 账号 |
| DeepSeek | 安装 DeepSeek Harness（`dsh`），并配置 API Key |
| Git（代码审查） | `winget install --id Git.Git -e` |

装好后重开终端，再到指挥台的「乐团点名」点「重新检测」。分道派活会自动跳过未安装的角色。

## 指挥席

装好 Claude Code 后，打开 Orch 指挥台，左侧的「指挥席」会自动启动 Claude。
首次使用 Claude Code 命令行时，按提示选择主题并登录。这是 Claude Code 的一次性设置。

- 按 `` Ctrl+` `` 打开或收起指挥席。
- 点「拆出副窗」，在独立窗口里使用指挥席。
- 点「⋯」→「指挥台设置」，调整指挥席选项。

## 派第一次活

1. 在指挥台切换到自己的项目目录。在该目录打开 PowerShell，运行 `orch init`。
2. 运行 `claude`，告诉它你想做什么。初始化生成的 `CLAUDE.md` 已写好分工，Claude 可以调用 `orch plan` 和 `orch dispatch`。
3. 回到指挥台看进度和日志。也可以把任务写进 `tasks/我的任务.md`，运行 `orch dispatch tasks/我的任务.md`。

| 命令 | 用途 |
| --- | --- |
| `orch init` | 初始化当前目录 |
| `orch doctor` | 检查配置与已安装的工具 |
| `orch dashboard` | 在浏览器打开看板 |
| `orch dispatch tasks/我的任务.md` | 按任务类型派活 |
| `orch status` / `orch logs <任务 ID>` | 看最近任务或某条任务的日志 |
