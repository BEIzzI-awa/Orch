# orch 0.4 · 二次元图标 + 可直接分发 · 方案 A（Claude）

需求见 [brief](2026-11-30-release-brief.md)。用到的 skill：`design-film`（角色与配色）、`design-ui`（图标、小尺寸）、`design-copywriting`（安装向导和引导文案）。

---

## 1. 图标

### 1.1 三个方向
| | 构图 | 小尺寸（16/24/32） | 取舍 |
|---|---|---|---|
| **A. 魔法指挥棒**（推荐） | 深色圆角方块上一根斜放的二次元风魔法指挥棒，棒尖是一颗发光的星；四颗小光点绕着星，分别是四位角色的颜色（橙 / 紫 / 银白 / 深蓝） | 同一构图直接缩小：斜线 + 亮星，16px 也认得出 | 和 orch（乐团）、Claude 的指挥棒都对得上；不偏向任何一位角色 |
| B. 四人 Q 版合影 | 四位角色的 Q 版头像围成四叶草，中间一根指挥棒 | **认不出**，必须另画一套小图（用 A） | 最可爱、最有「我们这个团队」的感觉，但大小两套风格割裂 |
| C. Q 版 Claude 指挥家 | Q 版橙发 Claude 半身举着指挥棒，背后四色光点 | 会变成一团橙色，也要另画小图 | 有角色感，但图标等于只代表 Claude |

**推荐 A 作主图标**，并把 B 当作「安装向导侧边图 / 欢迎页插画」用，二次元的团队感放在大画面里表现。

### 1.2 出图
- 用 Codex 生图（同角色立绘的流程），1024×1024、透明背景、主体占 80%、四周留 10% 安全边距。
- 大图（256/128/64/48）用生成图缩放；**小图（32/24/16）单独出一张「简化版」**：只留棒和星，线条加粗、去掉细小光点和高光，避免缩小后糊成一团。
- `build/gen_icon.py` 改成：读 `assets/icon/orch-1024.png` 和 `orch-small-256.png`，拼成多尺寸 `orch.ico`。

### 1.3 复用
| 位置 | 用法 |
|---|---|
| `orch.exe`、`orch-desk.exe`、安装包、卸载程序、开始菜单、桌面快捷方式、文件夹右键菜单 | `orch.ico` |
| 桌面窗口标题栏和任务栏 | 同上（pywebview 跟随 exe 图标；必要时 `WM_SETICON` 再设一次） |
| 托盘四种状态 | 小图标 + 右下角状态点（空闲无点 / 工作中角色色 / 等你拍板琥珀 / 出错红），替换现在 `make_tray_image` 画的几何图 |
| 看板顶栏 logo、欢迎页、网页 favicon | 新增 `GET /assets/icon/<名字>.png` 和 `/favicon.ico` 路由 |
| 安装向导左侧大图 | 方向 B 的四人合影（164×314，Inno 的 WizardImageFile） |

---

## 2. 「别人打开就能用」

### 2.1 要修的代码
1. **默认配置跟上现状**：`DEFAULT_AGENTS_TOML` 和 `CLAUDE_SECTION` 改成从仓库里的 `agents.toml` / `CLAUDE.md` 同步生成的模板（构建时校验两者一致，免得再过时）：
   - 分道：复杂 / 简单 / 调研 三条道，平时 Codex 优先；
   - DeepSeek 默认走 `dsh`（`init` 时一并写出 `dsh-headless.patch.yml`）；
   - Codex **不写死模型**（去掉 `-m gpt-6.2-sol`，用对方 Codex 自己的默认模型），在注释里写怎么指定。
2. **分道认「装没装」**：`pick_agent` 把「命令找不到」也当成不可用，跳到下一个；`dispatch` 时打印「跳过 codex：没装 Codex CLI」。这样只装了一两个 CLI 的人也能用。
3. **skills 库随包附带**：把 `D:/Agents/skills` 里的 design / music 两组 skill 拷进包里 `skills/`，`skills_index` 默认值改成 `@bundled`（= 程序自带的那份）。**打包前清掉里面指向你本机的路径**（如 `C:\Users\…\agent-workflow`）。
4. **环境向导**（桌面版第一次打开、或体检条点「查看指引」时）：

   | agent | 检查 | 没装时给的指引（可一键复制） |
   |---|---|---|
   | Claude Code | `claude --version` | `npm install -g @anthropic-ai/claude-code`，装完运行 `claude` 登录 |
   | ChatGPT (Codex) | `codex login status` | `npm install -g @openai/codex`，然后 `codex login` |
   | Gemini (Antigravity) | `agy --version` | 打开 Antigravity 官网下载（链接由桌面外壳打开，页面里不放外链） |
   | DeepSeek | `dsh --version` | 打开 DeepSeek Harness 下载页 |

   文案：标题「先装好要用的 AI 助手」，说明「至少装一个就能开始。没装的会自动跳过，装好后点「重新检测」。」
5. **版本号** 0.4.0；`orch --version` 和关于信息里显示。

### 2.2 安装包内容
- 带：`orch.exe`、`orch-desk.exe`、运行时、看板页面、16 张立绘、图标、`skills/`、`快速上手.md`（装完在开始菜单里）。
- **不带**：任何项目记录、日志、`.orch/`、`receipts/`、你的 `state.json`、参考原图和 raw 生图。构建脚本加一步「隐私扫描」：产物里出现 `C:\Users\<你的用户名>` 或你的邮箱就失败。

### 2.3 安装向导
- 用户级安装（不弹管理员），装到 `%LOCALAPPDATA%\Programs\Orch`。
- 页面：欢迎 → 选项（☑ 加入 PATH，让终端和 Claude Code 能用 `orch` 命令 / ☑ 桌面快捷方式 / ☐ 文件夹右键菜单「在 orch 中打开」）→ 安装 → 完成（☑ 立即打开 orch）。
- **界面语言：简体中文**。Inno 自带的语言里没有简体中文，我在 `.iss` 的 `[Messages]` 里自己写中文文案，不下载第三方翻译。
- 卸载：删程序、PATH、右键菜单；**问一句**「同时删除 orch 的设置和最近项目列表？」（默认不删）。项目里的 `.orch/` 永远不动。
- 未签名：`快速上手.md` 第一段写清楚 SmartScreen 弹窗时点「更多信息 → 仍要运行」。

## 3. 分工
| 派活单 | 类型 | 内容 |
|---|---|---|
| `icon-art` | Claude 自己做 | 生图（主图标 + 小图标 + 安装向导侧图），给你看过再接入 |
| `release-core` | 复杂 | 默认配置同步、分道认「装没装」、skills 随包、`@bundled`、版本号、图标与 favicon 路由、单测 |
| `release-shell` | 复杂 | 环境向导页、托盘新图标、顶栏 logo、欢迎页 |
| `release-build` | 简单 | `gen_icon.py`、spec、`installer.iss`（中文、选项、卸载询问）、隐私扫描、`快速上手.md` |

## 4. 验收
- 自动化：新项目 `init` 出来的配置能通过 `doctor`；没装某个 CLI 时分道会跳过它；产物隐私扫描为零；安装包编译成功；`orch-desk --smoke` 通过。
- 人工：在一个**全新的 Windows 用户账户**里装一遍（这样最接近「别人的电脑」），从安装到第一次派活走一遍；Gemini 审向导和引导文案；你看图标。
