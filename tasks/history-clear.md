# 派活单：角色状态 + 清空历史 + 立绘静态文件（后端）

类型：后端

## 背景
看板两侧要站四位 AI 角色，按 workflow 实时状态切换立绘；还要能清空历史记录（可撤销）。前端另一张单（glass-ui）正在同时做，你按接口约定写后端。

## 要做什么
只改 `orch.py` 和 `build/orch.spec`，按 `plans/2026-11-30-avatars-final.md` **§3** 实现：
1. `CHARACTERS`、`character_states()`，并把结果作为 `characters` 字段加进 `/api/runs`
2. `history_counts`、`clear_history`、`restore_history`、`prune_archive`；`start_server` 启动时调一次 `prune_archive`
3. 接口 `GET /api/history/count`、`POST /api/history/clear`、`POST /api/history/restore`
4. CLI：`orch clear`（确认提示、`--yes`、`--restore <batch>`）
5. 立绘静态文件路由 `/assets/characters/<角色>/<状态>.(webp|png)`（白名单正则见规范）
6. `build/orch.spec` 的 `datas` 加上 `assets/characters/<4 个角色>/*.webp`（目录还不存在时 spec 也不能报错：用 glob，找不到就跳过）

## 接口（必须严格遵守）
规范 §3.1 / §3.2 / §3.3 的函数签名、返回字段、状态码、batch id 格式，一个都不能改。

## 设计规范
- 不涉及界面。中文提示语照现有 `die()` 的语气；命令提示用 `cli_name()`。

## 不要做
- 不要改 `dashboard.html`、`desktop.py`、`tests/`、`assets/`
- `orch.py` 只能用标准库
- 不要动分道、额度、交接逻辑
- 清空历史**绝不能**动 queued / running 的记录，也不能动 `plans/ tasks/ receipts/ reviews/`

## 验收标准
- [ ] `python -m unittest tests.test_history -v` 全部通过
- [ ] `python -m unittest discover tests` 里除了 `tests.test_glass_ui`（前端的单）以外全部通过
- [ ] 沙箱里跑不了的测试写进回执，由主控在本机跑

## 相关文件
- `orch.py`：`make_handler`、`start_server`、`main`、`compute_workflow`（参考它怎么分类 run）
- `tests/test_history.py`（验收测试，只读）
- `plans/2026-11-30-avatars-final.md` §3
