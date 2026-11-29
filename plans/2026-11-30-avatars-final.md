# orch 看板大修 · 定稿规范（已裁定：按 Claude 建议）

依据：[options](2026-11-30-avatars-options.md)。A = [Claude 方案](2026-11-30-avatars-claude.md)，B = [Gemini 方案](20261130-0101-gemini.md)。
**整体以 B 为准**，下面只写定下来的选择、和 B 不同的地方、以及接口。

用到的 skill：`design-film`（§8 AVG）、`design-ui`、`design-motion`、`design-typography`、`design-copywriting`；验收对照 `D:/Agents/skills/design/review-checklist.md`。

---

## 1. 十六张差分（定稿）

| 角色 | 空闲 | 工作中 | 已完成 | 失败 |
|---|---|---|---|---|
| Claude | B（手边横握合起的指挥棒） | **A** 指挥棒指向中央 + 橙色光迹 | **A** 指挥棒收到胸前欠身、花瓣 | B 两指按太阳穴、裂开的警告符 |
| ChatGPT | B | B 银色绳结法阵 | B 绳结闭环 | B 克制版 |
| Gemini | B | **A** 星形羽毛笔写出星光字 | B wink + 剪刀手 | B |
| DeepSeek | **A** 端托盘和茶杯 | B 水幕面板疾书 | **A** 提裙行礼 + 心形水花 | B 克制版 |

- prompt 源文件在 `assets/characters/prompts/`（`_header.txt` + `<角色>.anchor` + `<角色>-<状态>.state`）。
- 原图 `assets/characters/raw/`，对齐压缩后的成品 `assets/characters/<角色>/<状态>.webp`，**1024×1536、带透明通道、每张 ≤ 400 KB**。
- 角色目录名：`claude`、`chatgpt`、`gemini`、`deepseek`；状态名：`idle`、`working`、`done`、`failed`。

## 2. 角色色（采用 A）
`agents.toml` 的 `color`：claude `#E07A55`（不变）、codex `#C9C3F0`、gemini `#9B7BFF`、deepseek `#3E6FDB`。Claude 改。

## 3. 后端（history-clear 单）

### 3.1 角色状态（纯函数，结果放进 `/api/runs`）
```python
CHARACTERS = {"claude": ["claude", "claude-review"], "chatgpt": ["codex", "chatgpt"],
              "gemini": ["gemini"], "deepseek": ["deepseek"]}

def character_states(runs: list[dict], now: dt.datetime, hold_minutes: int = 60) -> dict[str, dict]
# 返回 {"claude": {...}, "chatgpt": {...}, "gemini": {...}, "deepseek": {...}}，每项：
#   {"state": "idle"|"working"|"done"|"failed", "agent": <实际 agent key 或 None>,
#    "run_id": str|None, "title": str, "since": iso|None, "detail": str}
```
规则：
- **一般角色**（chatgpt / gemini / deepseek）：自己的 agent 有 queued/running → `working`（detail：`工作中`）。否则看自己最近一条已结束的记录：`done` → `done`；`failed`/`lost` → `failed`（有 `handed_to_agent` 时 detail 写 `额度用完，已交给 {agent}`）；`stopped` 或没有记录 → `idle`。结束超过 `hold_minutes` 分钟 → `idle`。
- **Claude**：`claude`/`claude-review` 自己在跑 → `working`（detail `审查中` / `执行中`）；否则只要任何 agent 在跑 → `working`（detail `统筹中 · {n} 项并行`）。都不在跑时，看**全站**最近一条已结束记录：失败/失联，或 review 的 verdict 为 `REQUEST_CHANGES` → `failed`；成功 → `done`；超过 `hold_minutes` → `idle`。
- `/api/runs` 的返回加一个字段 `"characters": character_states(runs, now)`。

### 3.2 清空历史
```python
def history_counts(ctx) -> dict            # {"finished": n, "active": m}
def clear_history(ctx) -> dict             # {"ok": True, "archived": n, "kept": m, "batch": "<id>"}
def restore_history(ctx, batch: str) -> dict   # {"ok": True, "restored": n} | {"ok": False, "error": "not_found"}
def prune_archive(ctx, days: int = 7) -> int   # 删掉超过 days 天的归档批次，返回删了几批
```
- 只动**已结束**的记录（done / failed / stopped / lost）：`.orch/runs/<id>.json`、`<id>.prompt.md`、`<id>.stop`，以及记录里 `log` 指向的日志，移到 `.orch/archive/<batch>/`，并写 `manifest.json`（`{"batch","created","items":[{"from","to"}]}`，路径相对项目根）。
- queued / running 的记录和日志**一个都不动**。`plans/`、`tasks/`、`receipts/`、`reviews/` 不动。
- batch id 格式 `YYYYmmdd-HHMMSS-xxx`（xxx 为 3 位随机十六进制）。
- `clear_history` 结束时调用 `prune_archive`；`start_server` 启动时也调一次。
- 恢复时目标位置已经有同名文件就跳过那一项（不覆盖），`restored` 只算真正搬回来的条目（按 run 计数）。

HTTP（POST 都要 `X-Orch: 1`，JSON 请求体，`project` 可选，规则同其他接口）：

| 方法 路径 | 请求 | 返回 |
|---|---|---|
| `GET /api/history/count` | `?project=` | `history_counts` |
| `POST /api/history/clear` | `{"project"?}` | `clear_history` |
| `POST /api/history/restore` | `{"batch", "project"?}` | `restore_history`；batch 不合法（不符合格式）→ 400 |

CLI：`orch clear`（先打印 `会清掉 {n} 条已结束的记录，正在运行的 {m} 个任务不受影响。继续？[y/N]`），`--yes` 跳过确认，`--restore <batch>` 恢复。完成后打印 `已清空 {n} 条记录（归档 {batch}）。要恢复：{cli_name()} clear --restore {batch}`。

### 3.3 立绘静态文件
- `GET /assets/characters/<角色>/<状态>.webp`（也接受 `.png`），只允许 `^/assets/characters/(claude|chatgpt|gemini|deepseek)/(idle|working|done|failed)\.(webp|png)$`，从 `resource_path("assets")` 读；不匹配 → 404。`Cache-Control: public, max-age=3600`，`Content-Type` 按扩展名。
- `build/orch.spec` 的 `datas` 加上 `assets/characters/<4 角色>/*.webp`（不要 `ref/`、`raw/`、`prompts/`）。

## 4. 前端（glass-ui 单：`dashboard.html` + `desktop.py`）
以 B 的要点 1、2、3.3、6 为准，改动如下：

1. **玻璃**：B 要点 1 的四层（L0~L3）和「1px 切面反光 + 极淡表面掠光」；**陀螺仪反光**和**掉帧自动降级**都做；`localStorage` 的 `orch.glass=lite` 手动降级也做。去掉现有 `prefers-reduced-motion` 里一刀切的 `*{animation:none!important;transition:none!important}`，改成 B 写的降级方式。
2. **字体**：B 要点 2 的表格原样采用（Bahnschrift 窄体 + Segoe UI Variable + Noto Sans SC；最粗 500；300 只用于 ≥ 18px）。
3. **布局**：B 要点 6 的断点表；`Alt+C` 收起/展开两侧角色（记在 `localStorage`）；点角色 → 高亮她的泳道和流转图节点，并打开她最近一次任务的抽屉。
4. **角色舱**：双层 `<img>` 交叉淡化、16 张预加载、呼吸（周期 Claude 4.8s / ChatGPT 5.4s / Gemini 3.7s / DeepSeek 4.2s，工作中提速 15%，失败时停住）、眨眼用 B 的「方案 A」（瞳孔反光代替）。状态来自 `/api/runs` 的 `characters`，**前端不自己推导**。
   - 切换动画照 B 3.3 第 3 条，**但失败时不横抖**：只做 80ms 快切 + 玻璃边泛红。
   - 名牌：角色名（Bahnschrift 大写英文 + 中文身份：总指挥 / 执行·优先 / 副指挥 / 执行·后备）、状态词（`待命` / `工作中 · mm:ss` / `交付了` / `失败了`）、`detail`、当前任务标题一行。
   - 台词气泡：B 3.3 第 4 条的 16 句原样采用，切换状态后显示 3.5 秒；悬停角色时也显示。
   - 图片还没生成（404）时：显示一个角色色的剪影占位 + 名字首字母，不出现裂图。
5. **清空历史**：顶栏右侧 `⋯` 菜单 → `清空历史记录…`。弹窗标题和说明用 B 要点 5 第 4 条的文案（两种情况）；危险按钮 `清空历史`、次按钮 `取消`；完成后 10 秒内可以撤销的提示，文案用 B 的。`finished` 为 0 时菜单项禁用，显示 `暂无已结束的历史记录`。抽屉正开着被清掉的记录 → 关掉抽屉。
6. **角色色**跟随 `/api/runs` 里 `agents[].color`（已在 agents.toml 改好）。
7. `desktop.py`：`DEFAULT_W, DEFAULT_H = 1440, 880`。
8. 不加外链；所有动画只动 transform / opacity（`backdrop-filter` 不做动画）；`document.hidden` 时暂停指针监听和呼吸。

## 5. 验收
- `tests/test_history.py`（后端，Claude 已写）、`tests/test_glass_ui.py`（前端静态检查，Claude 已写），外加全部现有测试。
- Claude：1920 / 1440 / 1280 / 1100 / 960 五档截图；16 张图叠图检查眼睛高度。
- Gemini：审台词、角色表演、玻璃和字体的观感。
