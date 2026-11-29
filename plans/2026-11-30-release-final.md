# orch 0.4 · 图标 + 分发 · 定稿规范（已裁定：按 Claude 建议）

依据：[options](2026-11-30-release-options.md)。**以 Gemini 方案 B 为准**（[20261130-0235-gemini.md](20261130-0235-gemini.md)），安装向导侧图用 Claude 方案 A 的四人 Q 版合影。文案凡是 B 里写好的，原样采用。
用到的 skill：`design-ui`、`design-copywriting`、`design-film`；验收对照 `D:/Agents/skills/design/review-checklist.md`。

---

## 1. 素材（Claude 自己做）
- 主图标原图 `assets/brand/icon-master.png`（1024×1024 透明，方向 A：珐琅徽章 + 指挥棒 + 「O」弧光 + 四色徽记）。
- 安装向导侧图原图 `assets/brand/wizard.png`（1024×1536，四人 Q 版合影，深夜蓝渐变底）。
- 简体中文语言文件 `build/langs/ChineseSimplified.isl`（来自 Inno Setup 官方仓库 is-6_7_3 标签，已下载）。

## 2. release-core（`orch.py` + 新文件）

### 2.1 版本号
- 根目录新增 `VERSION`（一行 `0.4.0`）。`APP_VERSION` 从 `resource_path("VERSION")` 读，读不到回退 `"0.4.0"`。

### 2.2 默认配置（`orch init` 写给新项目的）
`DEFAULT_AGENTS_TOML`：
- `[settings.lanes]`：`complex/backend/frontend/default = ["codex", "@commander"]`、`simple = ["codex", "deepseek"]`、`research = ["codex", "gemini+deepseek"]`。
- 颜色：claude `#E07A55`、gemini `#9B7BFF`、codex `#C9C3F0`、deepseek `#3E6FDB`、claude-review `#C9694A`。
- codex：`["codex", "exec", "-s", "workspace-write", "--color", "never", "-"]`（**不写** `-m`、`model_provider`；注释里写怎么指定）+ `quota_probe = "codex"`。
- deepseek：`["dsh", "--profile", "headless", "--patch", "{builtin_dsh_patch}", "Read the file {prompt_file} and carry out the task described in it."]`。
- claude-review：去掉 `--model claude-opus-5`，其余只读参数保留。
- `skills_index = "{builtin_skills}"`。
- 首行注释里的命令按 `cli_name()`（打包版写 `orch`）。

占位符（运行时展开）：
| 占位符 | 展开成 | 在哪展开 |
|---|---|---|
| `{builtin_dsh_patch}` | `resource_path("dsh-headless.patch.yml")` 的绝对路径 | `execute()` 组装命令时 |
| `{builtin_skills}` | `resource_path("skills/README.md")` 的绝对路径 | `skills_note()`；文件不存在就当没配置 |

`CLAUDE_SECTION` 和 `TASK_TEMPLATE`：照仓库里现在的 `CLAUDE.md` 工作流说明和 `tasks/_TEMPLATE.md` 同步（四角色分工、`类型：复杂 / 简单 / 调研`、额度不够时的分工）；**去掉**只属于本机的内容（`D:/Agents/skills` 路径、`link-skills.ps1`、「省 DeepSeek token」里提到的本机 patch 文件），改成 `{builtin_skills}` 的说法。打包版里 `python orch.py` 换成 `orch`。

### 2.3 分道认「装没装」
```python
def cli_block(ctx, agent: str) -> str | None   # 命令找不到 → "未安装命令 <cmd0>"，否则 None
```
`pick_agent` 在 `quota_block` 之前先查 `cli_block`，没装的当不可用（跳过原因写进 skipped，`dispatch` 打印 `↷ 跳过 deepseek：未安装命令 dsh`）。`@commander` 不查。运行中交接（`execute` 里的 `pick_agent`）同样适用。

### 2.4 内置「试音」agent
- 新增隐藏子命令 `_echo`：分 4 行输出「试音开始 / 正在派活 / 正在写回执 / 试音完成 ✓」，每行间隔 0.5 秒，退出码 0。
- 内置 agent 表 `INTERNAL_AGENTS = {"selftest": {"label": "试音", "role": "内置连通测试（不花额度）", "color": "#F5E6C8", "cmd": <self_argv("_echo")>}}`；`ctx.agent(name)` 在 agents.toml 里找不到时回退到这里。
- `POST /api/selftest` `{"project"?}`（要 `X-Orch: 1`）→ 建一条 `kind="run"`、`agent="selftest"`、标题「连通试音」的记录并后台启动，返回 `{"ok": true, "id": <run id>}`。
- 看板角色：试音在跑时 Claude 是「工作中 · 统筹中」（她总指挥，任何任务在跑都是工作中），结束后「交付了」——不新增角色。

### 2.5 示例项目
- 仓库新增 `templates/demo-project/`：`agents.toml`（同 2.2 默认配置）、`tasks/hello-orch.md`（一张「类型：简单」的示例派活单，写清楚是示例）、`README.md`（三句话说明这是示例项目、怎么跑试音、怎么开始真正干活）。
- `POST /api/projects/demo` → 若 `app_dir()/demo-project` 不存在就从 `resource_path("templates/demo-project")` 复制过去；然后切换到它，返回 `switch` 的结果。

### 2.6 品牌图片路由
- `GET /favicon.ico` → `resource_path("assets/brand/orch.ico")`。
- `GET /assets/brand/<名字>`：只允许 `^/assets/brand/(icon-(16|32|64|256)|tray-base)\.png$` 和 `orch.ico`；其他 404。`Cache-Control: public, max-age=3600`。

## 3. release-shell（`dashboard.html` + `desktop.py`）
按 B 要点 2（复用 #4~#8）、要点 3（第 3、5、6 步）实现，文案用 B 写好的成品：
- 顶栏 logo（`/assets/brand/icon-64.png`，22×22，加载失败就只留字标）、`<link rel="icon" href="/favicon.ico">`、欢迎页 64×64 徽章。
- 欢迎页新增次按钮「打开示例项目（免配置试音）」→ `POST /api/projects/demo`。
- 体检条升级为「乐团点名」：提示条三种文案、指引卡五行（Claude / ChatGPT / Gemini / DeepSeek / git），每行状态标签 + 可复制命令；**不放任何外链**（Gemini 和 DeepSeek 那两行只写文字指引）。
- 首次上岗卡（当前项目 0 条记录时显示）：三步引导；「跑一次连通试音」→ `POST /api/selftest`；「复制启动命令」「打开项目目录」「打开 agents.toml」（后两个只在桌面版里显示）。
- 托盘：`make_tray_image(state, color)` 改为以 `tray-base.png`（小尺寸徽章）为底，按 B 要点 2 的四态表合成角标（▶ / ◆ / ✓ / ! / ✕，带深色描边），悬停文案照表。`tray_state()` 的返回值保持不变（现有单测），另加 `tray_detail(workflow) -> str` 返回悬停文案。
- 窗口图标：`desktop.py` 用 `LoadImageW` + `WM_SETICON` 设 `ICON_SMALL`/`ICON_BIG`（源码运行时也有图标）。

## 4. release-build（`build/`、`build.ps1`、`skills/`、`docs/`）
- **`skills/`（入库）**：从 `D:/Agents/skills` 拷 `README.md`（改写成只列打包进来的这几个）、`design/`、`design-copywriting/`、`design-dataviz/`、`design-film/`、`design-foundations/`、`design-motion/`、`design-typography/`、`design-ui/`；**清掉**本机路径（`C:\Users\…`、`D:/Agents/…`、`OneDrive` 等），指向 agent-workflow 项目文件的引用改成通用说法。不带 music、学术 PPT、自学教材。
- `build/gen_icon.py`：大尺寸（48/64/128/256）从 `icon-master.png` 缩放 + 轻微锐化；小尺寸（16/24/32）**用代码按同构图重画**（8× 超采样，加粗棒和「O」弧光，四个色点）。输出 `build/orch.ico`、`assets/brand/orch.ico`、`assets/brand/icon-{16,32,64,256}.png`、`assets/brand/tray-base.png`（64×64，小尺寸画法）、`build/wizard-side.bmp`（从 `wizard.png` 裁 164×314，另出 2× 的 328×628 给高 DPI）、`build/wizard-small.bmp`（55×58，取图标）。
- `build/orch.spec`：datas 加 `VERSION`、`assets/brand/*`、`skills/`、`templates/demo-project/`、`dsh-headless.patch.yml`、`docs/QUICKSTART.md`；exe 写入版本信息（产品名 Orch、文件版本读 VERSION）。
- `build/installer.iss`：版本 `/DAppVersion`；`[Languages]` 简体中文（`build/langs/ChineseSimplified.isl`，默认）+ 英文；`WizardStyle=modern`、侧图和小图；B 要点 4 的欢迎页、任务页（桌面快捷方式默认勾、PATH 默认勾、右键菜单默认不勾）、WebView2 提示、完成页两项、卸载时问是否删 `%LOCALAPPDATA%\orch`（默认不删）——**中英两套文案都要有**（`[CustomMessages]` 按语言写）。
- `docs/QUICKSTART.md`：B 要点 3 第 1 步的附言 + 安装 CLI 的命令 + 第一次派活怎么做 + 常用命令速查，一页。
- `build.ps1`：版本读 `VERSION`；冒烟测试加 `orch.exe --version` = VERSION、`orch.exe init` 生成的 agents.toml 里没有 `gpt-6.2-sol` / `--full-auto`；**隐私扫描**：`dist/Orch` 里所有文件（含二进制）不能出现 `C:\Users\<当前用户名>`、`D:\Agents`、`D:/Agents`、当前 git 邮箱，命中就失败并列出文件；最后用 ISCC 编出 `dist/Orch-Setup-<版本>-win64.exe`。

## 5. 验收
- 自动化：`tests/test_release.py`（Claude 已写）+ 全部现有测试 + `build.ps1` 退出码 0（含隐私扫描）。
- 人工：Claude 截图（欢迎页、点名卡、首次上岗卡、托盘四态）；在临时目录静默安装一遍、跑试音、卸载；Gemini 审向导和引导文案；你看图标。
