# 派活单：orch 看板改版「指挥台」（后端 workflow + 整个前端）

## 背景
用户已经裁定看板改版方案。视觉、布局、文案、接口全部写在 `plans/2026-11-24-final.md`，这是唯一的设计依据。
验收测试已经写好：`tests/test_dashboard.py`，现在大部分是失败状态。你的任务是让它全部通过，并且做出规范里描述的界面。

## 要做什么
- **先完整读 `plans/2026-11-24-final.md`**，再读 `orch.py` 里现有的 `make_handler`、`DASHBOARD_HTML`、`Ctx`。
- 后端（`orch.py`），对应规范 §1：
  - 新增 `RECENT_SECONDS`、`FALLBACK_COLORS`、`compute_workflow()`。
  - `/api/runs` 加上 `agents[].color` 和 `workflow`。
  - `/api/file` 放行 `.orch/runs/<id>.prompt.md`。
  - `DEFAULT_AGENTS_TOML` 加 `color` 和 `commander`。
- 配置：`agents.toml` 按规范 §1.4 给每个 agent 加 `color`，`[settings]` 加 `commander = "claude"`。只加这些行，其他行不动。
- 前端：重写 `DASHBOARD_HTML`，完全按规范 §2–§4 实现（token、字体、布局、流转图、动效、交互、文案）。

## 接口（必须严格遵守）
```
compute_workflow(agents: dict, runs: list[dict], settings: dict, now: datetime) -> dict
  返回字段、边 id、stage 规则：见规范 §1.1（测试逐条覆盖）
GET /api/runs   -> {project, agents:[{key,label,role,color}], runs, now, workflow}
GET /api/file   -> 额外放行 ^\.orch/runs/[\w-]+\.prompt\.md$，其他规则不变
POST /api/stop  -> 不变（仍然必须带 X-Orch: 1 请求头）
DASHBOARD_HTML 中必须有的元素 id：flow, broadcast, lanes, events, drawer, d-stop, d-copy
```

## 不要做
- 不要改 `tests/`、`plans/`、`CLAUDE.md`，也不要改 `orch.py` 里和看板无关的命令逻辑（run / dispatch / review / wait 等）。
- 不要引入任何第三方依赖；前端不能出现 `http://` 或 `https://` 字样（包括注释里）。
- 不要擅自改文案、配色、字号阶梯。觉得规范有问题的，写进回执的 notes，不要自己改。
- 不要做浅色主题和主题切换。
- 不要 git commit。

## 验收标准
- [ ] `python -m unittest discover -s tests -v` 全部通过（18 个用例）。
- [ ] `python orch.py doctor` 和 `python orch.py status` 照常工作。
- [ ] 启动 `python orch.py dashboard --no-open` 后，浏览器控制台没有报错。
- [ ] 轮询时流转图上的光点平滑连续，不会每 1.5 秒跳回起点。
- [ ] 主控随后会用 1440×900 和 1920×1080 截图做视觉验收，Gemini 会验收文案和交互。

## 相关文件
- `plans/2026-11-24-final.md`（设计依据）
- `tests/test_dashboard.py`（验收测试）
- `orch.py`、`agents.toml`
