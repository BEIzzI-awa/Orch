# 派活单：orch 0.6 后端——安装中心、PATH 刷新、自动选模型

类型：复杂

## 背景
orch 0.6 要让用户不碰命令行就能装好各个 AI 工具，并加一个「自动按任务大小选模型」开关来省额度。规范定稿在 `plans/2026-12-06-v06-spec.md`，**先读它的 §2.1 和 §3**（接口和精确值都在那里，以它为准）。同时有另一张单在改 `dashboard.html`，按同一份接口做前端。

## 要做什么
- `orch.py`：
  1. `_SETTING_DEFAULTS` / `_SETTING_CHOICES` 加 `auto_model`、`theme`、`starfield`（规范 §3）。
  2. `INSTALLERS`、`refresh_path()`、`tools_report(ctx)`、`_run_installer(kind) -> int`（阻塞地跑一项安装脚本，返回退出码，输出写 `app_dir()/installs/<kind>.log`），后台安装队列和状态；`GET /api/install`、`POST /api/install`（规范 §2.1）。`doctor_report` 的每个 agent 加 `install_kind`。`doctor_report` 和账号检查之前也先调 `refresh_path()`，这样装完后不用重启 orch 就能检测到。
  3. `task_tier`、`DEFAULT_TIER_ARGS`、`tier_args`、`apply_tier`；dispatch 时按开关应用档位，run 记录写 `tier / tier_args / resolved_model / resolved_effort`；失败或回执 blocked 时自动升一档重派一次（`tier_from` / `escalated_to`），`wait` 跟到升档后的 run（参照现有的额度交接跟随逻辑）。
  4. 静态路由：`GET /assets/fonts/<文件名>` 返回 `resource_path("assets/fonts/...")` 下的 `.woff2`（`font/woff2`）和 `.txt`；文件名只允许 `[\w.-]+`，防路径穿越；带 `Cache-Control: public, max-age=86400`。
  5. 内置模板（`DEFAULT_TOML` 注释、`TASK_TEMPLATE`、`CLAUDE_SECTION`）：派活模板在「类型」下加一行 `档位：标准   <!-- 轻 / 中 / 重。开了「自动按任务大小选模型」时由 Claude 填，判定规则见 skills/orch-conductor -->`；`CLAUDE_SECTION` 的第 4 步加一句「开了自动选模型时，派活单必须写档位和一句理由（规则见内置 skill `orch-conductor`）」；`DEFAULT_TOML` 加注释掉的 `[agents.codex.tiers]` 例子。
  6. `VERSION` 改为 `0.6.0`。
- 测试：`tests/test_v06_backend.py` 已写好（会失败），让它全部通过；**另外补**升档的测试（失败 → 升一档；blocked → 升一档；heavy 不再升；开关关着不升；额度交接不算失败）和字体路由的测试（正常文件 200、`..` 路径 404）。

## 接口（必须严格遵守）
见 `plans/2026-12-06-v06-spec.md` §2.1、§3 的代码块。函数名、字段名、取值一字不差，前端按它们写。

## 设计规范
- 纯后端，不涉及视觉 skill。
- 安全：安装命令只来自 `INSTALLERS` 固定表，不接受请求里的任何命令文本；POST 沿用现有 `X-Orch` 校验；不读、不写任何凭据文件。

## 不要做
- 不要改 `dashboard.html`、`assets/fonts/`、`build/`、`build.ps1`、`README.md`、`LOCAL-SETUP.md`、`tasks/_TEMPLATE.md`、`agents.toml`、`CLAUDE.md`、`skills/`（这些在别的单里）。
- 不要改现有分道和额度交接的行为；开关关着时，dispatch 拼出的命令必须和现在完全一样。

## 验收标准
- [ ] `python -m unittest tests.test_v06_backend` 全部通过
- [ ] 全部旧测试仍通过：`python -m unittest tests.test_accounts tests.test_console tests.test_console_api tests.test_console_ui tests.test_dashboard tests.test_desktop_core tests.test_desktop_shell tests.test_follow tests.test_glass_ui tests.test_history tests.test_lanes tests.test_release tests.test_skills_note tests.test_threads`
- [ ] 回执里写清：dsh 的下载页 URL 用的哪个、`agy --help` / `claude --help` 里确认过的参数

## 相关文件
- `orch.py`（`_SETTING_DEFAULTS` 约 413 行；`doctor_report` 约 1616 行；`ACCOUNT_KINDS` / `open_login_terminal` 可参考后台进程写法；拼命令在 `{prompt_file}` 替换那段，约 1305 行；`cmd_dispatch` 约 1886 行）
- `tests/test_v06_backend.py`
