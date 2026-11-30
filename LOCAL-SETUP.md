# 在自己的机器上用 Orch（Windows）

这份说明针对这套组合：Claude 当总指挥，Codex（ChatGPT 订阅）、Gemini（Antigravity）、DeepSeek 当成员。
先在浏览器里把看板跑起来，桌面窗口和安装包放到后面。

## 1. 准备

需要 Python 3.11 以上、Node.js、Git。在 PowerShell 里检查：

```powershell
python --version
node --version
git --version
```

缺哪个装哪个：

```powershell
winget install --id Python.Python.3.12 -e
winget install --id OpenJS.NodeJS.LTS -e
winget install --id Git.Git -e
```

装完重开一个 PowerShell 窗口。

## 2. 先看到看板（不需要任何 AI 工具）

在这个仓库的文件夹里运行：

```powershell
python orch.py --root templates\demo-project dashboard
```

浏览器会打开 `http://127.0.0.1:8765`。点「跑一次连通试音」，能看到一条任务从工作中变成交付。
这一步只在本机运行，不花额度。看完按 Ctrl+C 关掉。

## 3. 让成员就位

| 成员 | 怎么装 | 怎么登录 |
| --- | --- | --- |
| Claude | `npm install -g @anthropic-ai/claude-code` | 运行 `claude`，按提示登录 |
| Codex | `npm install -g @openai/codex` | 运行 `codex login`，用 ChatGPT 账号 |
| Gemini | 双击仓库里的 `install-agy.bat`（装 Antigravity 命令行 `agy`） | 装完按提示登录 Google 账号 |
| DeepSeek | 装 DeepSeek Harness（`dsh`），见 DeepSeek 官方文档 | 在 `dsh` 自己的配置里填 API key |

DeepSeek 不想装 `dsh` 的话，可以先不管它：分道派活会自动跳过没装的成员。

注意：不要运行 DeepSeek 那个「让 Codex 走 DeepSeek」的一键配置脚本。它会改 `~/.codex/config.toml`，
之后 Codex 可能不再走你的 ChatGPT 订阅。原仓库的 `run-setup.bat` 会调用它，所以这个分支里已经删掉了。

## 4. 在自己的项目里启用

```powershell
cd 你的项目文件夹
python 这个仓库的路径\orch.py init      # 生成 agents.toml、tasks\_TEMPLATE.md，并在 CLAUDE.md 里写入工作流
python 这个仓库的路径\orch.py doctor    # 逐个检查成员的命令找不找得到
python 这个仓库的路径\orch.py dashboard # 打开看板，这个窗口保持开着
```

`doctor` 里打 ✗ 的成员，按第 3 步补装；不打算用的可以不管。

想真的发一句话验证登录（会消耗一点额度），回到这个仓库的文件夹双击 `test-agents.bat`。

## 5. 开始用

另开一个终端，在你的项目里运行 `claude`，直接说需求。`CLAUDE.md` 里已经写好流程，
它会自己调用 `orch plan`、`orch dispatch`，你在看板上看进度。

## 这个分支相对原仓库改了什么

- 根目录的 `agents.toml` 和 `CLAUDE.md` 换成了 `orch init` 生成的干净默认值。
  原来的写死了作者机器上的路径（`D:/Agents/skills`）和模型名。
- 删掉了 `run-setup.bat` 和 `setup-windows.ps1`：它们是旧流程，会装已经用不上的 Gemini CLI，
  还会改 Codex 的配置。
- `test-agents.ps1` 里补上了 Codex 的连通测试。
- 新增了这份说明。

`orch.py`、`dashboard.html`、`desktop.py` 没有改动。
