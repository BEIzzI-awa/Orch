# 派活单：0.4 分发版后端（默认配置、认装没装、试音、示例项目、品牌路由）

类型：复杂

## 背景
orch 要打包发给别人用：别人的电脑上没有我们本机的路径和配置，也可能只装了一两个 AI CLI。前端另一张单（release-shell）正在同时做界面。

## 要做什么
按 `plans/2026-11-30-release-final.md` **§2（2.1~2.6）** 实现：
1. `VERSION` 文件（`0.4.0`）+ `APP_VERSION` 从它读
2. 翻新 `DEFAULT_AGENTS_TOML`、`CLAUDE_SECTION`、`TASK_TEMPLATE`；`{builtin_dsh_patch}`、`{builtin_skills}` 两个占位符在运行时展开
3. `cli_block()`，并让 `pick_agent` 跳过没装的 agent
4. 内置「试音」agent：隐藏子命令 `_echo`、`INTERNAL_AGENTS`、`POST /api/selftest`
5. `templates/demo-project/`（三个文件）+ `POST /api/projects/demo`
6. `/favicon.ico` 和 `/assets/brand/...` 路由（图片文件由主控之后放进来，现在不存在时返回 404 即可）

## 接口（必须严格遵守）
规范 §2 里的函数名、占位符名、接口路径、返回字段、内置 agent 名 `selftest`，一个都不能改（前端正在按它写）。

## 设计规范
- 不涉及界面。`templates/demo-project/` 里的文字遵守 `design-copywriting`（短、直接、说清楚下一步）。

## 不要做
- 不要改 `dashboard.html`、`desktop.py`、`tests/`、`build/`、`build.ps1`、`assets/`
- `orch.py` 只能用标准库
- 不要改现有分道、额度、交接、清空历史的行为（只加「没装就跳过」这一条）

## 验收标准
- [ ] `python -m unittest tests.test_release -v` 全部通过
- [ ] `python -m unittest discover tests` 全部通过
- [ ] 沙箱里跑不了的写进回执，由主控在本机跑

## 相关文件
- `orch.py`：`DEFAULT_AGENTS_TOML`、`CLAUDE_SECTION`、`TASK_TEMPLATE`、`skills_note`、`execute`、`pick_agent`、`Ctx.agent`、`make_handler`、`main`
- 参考：仓库里现在的 `CLAUDE.md`、`agents.toml`、`tasks/_TEMPLATE.md`（同步它们的工作流内容，去掉本机路径）
- `tests/test_release.py`（验收测试，只读）
