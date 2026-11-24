VERDICT: FIX

---

## 一、问题清单

1. **[高] 实时日志每 1.5 秒被强行拉回底部，无法向上翻阅历史日志**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2039)
   - **问题**：`if (atBottom || logOff === j.size) body.scrollTop = body.scrollHeight;`。后端 `/api/log`（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1069-L1072)）单次最多读 1MB，绝大多数日志每次返回的 `j.offset` 都等于 `j.size`。因此每 1.5 秒轮询时，即使任务已结束、用户手动向上滚动（`atBottom === false`），`logOff === j.size` 依然恒为 `true`，滚动条会被反复拽回底部，「回到底部」按钮也失去意义。
   - **建议**：在请求前记录 `const isFirst = logOff === 0;`，改为仅在首次加载或用户原本就在底部且有新增输出时自动滚动：`if (isFirst || (atBottom && j.text)) body.scrollTop = body.scrollHeight;`。

2. **[中] 事件流开始事件与统计模式误用 `KIND` 短标签，规范里的边 `label`（`WF_LABEL`）定义后未用**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1362)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1606)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1686)
   - **问题**：§4 定稿表要求开始事件格式为 `▶ {from} → {to} · {label} · {title}`，§2.4 要求统计模式去程边中点显示 `label ×count`。按 §1.1，去程边 `label` 是 `并列方案 / 派活执行 / 代码审查 / 交互验收 / 通用调用`；代码中已声明 `WF_LABEL` 却通篇未调用，上述两处均误用了卡片短标签 `KIND`（`方案 / 派活 / 审查 / 验收 / 调用`）。
   - **建议**：将 [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1606) 和 [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1686) 中的 `KIND[...]` 替换为 `WF_LABEL[...]`。

3. **[中] 统计模式下同一 agent 存在多种任务类型时，边中点文字完全重叠**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1673-L1687)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1769-L1775)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1804-L1812)
   - **问题**：`statsEdges()` 按 `(agent, kind)` 拆出多条边（例如 `gemini` 同时有 `plan`、`accept`、`call`），但 `pathFor()` 对同一对 `(from, to)` 计算出完全相同的曲线，`addStaticLabel()` 会把多条 `label ×count` 叠画在同一个 `(mid.x, mid.y - 7)` 位置，文字糊成一团。
   - **建议**：在统计模式下按 `agent` 合并为一条边，把标签拼成 `并列方案 ×1 · 交互验收 ×2`；或按同向边序号给 `pathFor` 曲率 / 标签 `y` 坐标加错开偏移。

4. **[中] `recent` 回程边缺少高亮样式，未按规范显示为来源 agent 色**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1197-L1198)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1718)
   - **问题**：规范 §2.4 要求「边在 active 或 recent 时：描边改成来源 agent 色，2px，加 `drop-shadow(0 0 6px 色)`」。`1718` 行只给 `active` 加了 `on` 类，`recent` 只加了 `recent` 类，导致 8 秒内的回程边仅应用了 `opacity:.9`，线条仍保持暗灰虚线（`--line-2`、1.4px、dash 4 6）。
   - **建议**：将 [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1197) 改为 `.edge.on .edge-line, .edge.recent .edge-line{...}`（或在 `1718` 行让 `recent` 同时加上 `on` 类）。

5. **[低] 悬停空闲节点时，相连的常驻虚线边几乎没有高亮反馈**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1199)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1706)
   - **问题**：`need` / `baseline` / `stats` 边的 `--c` 被设成了 `#323A4A`（即 `--line-2`），悬停节点加上 `.edge.hl` 后 `stroke: var(--c)` 依然是暗灰色，在 `#0D0F14` 底色上几乎看不出加亮。
   - **建议**：`baseline` / `stats` 边的 `--c` 设为目标 `agentColor(e.to)`，`need` 边设为 `var(--user)`，默认仍走 `.edge-line` 的 `var(--line-2)`，仅在 `.edge.hl` 时使用 `var(--c)` 高亮。

6. **[低] `apply()` 轮询时若 `sel` 对应任务不在列表中，会抛异常并误触发「失联」提示**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2013-L2016)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2122-L2126)
   - **问题**：若当前打开的任务因超过 200 条上限或被删而使 `curRun()` 返回 `null`，`loadLog(curRun())` 在读取 `r.id` 时会抛 `TypeError`，不仅会被 `poll()` 的 `catch` 捕获误报「与 orch 失联」，还会把 `logBusy` 永久锁死为 `true`。
   - **建议**：在 `loadLog` 顶部加 `if (!r || logBusy) return;`，或在 `apply()` 中先判断 `const r = curRun(); if (r)`。

7. **[低] 泳道焦点槽在 `queued` 状态下标题与计时表现不一致**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1545-L1551)
   - **问题**：任务处于 `queued` 时焦点槽顶部仍写「正在做」、底部写「排队候场」；且 `data-live` 传入 `cur.started || ""`（排队时为空），导致每秒时钟无法递增耗时，只在 1.5 秒轮询重建 DOM 时跳动。
   - **建议**：`queued` 时顶部标签区分显示（见下方润色建议），并将 `data-live` 改为 `cur.started || cur.created || ""`。

8. **[低] 超长任务标题会挤掉播报条末尾的 `· 共 N 项并行`**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1176)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1486)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1495-L1497)
   - **问题**：`#bc-text` 为单行省略，当 `stage === "working"` 且 `run.title` 较长同时有多任务并行时，末尾拼接的 ` · 共 N 项并行` 会被 `text-overflow: ellipsis` 截掉。
   - **建议**：对 `working` 中的 `run.title` 做适当截断（如 `cut(run.title, 36)`），并给 `#bc-text` 补上 `title` 属性显示全文。

---

## 二、逐项验收核对

### 1. 文案表（§4）核对
- **完全一致（已用上且一字不差）**：
  `<title>`、`执行中 / 排队 / 已完成 / 异常`、`每 1.5 秒同步`（tooltip）、断线播报、`协作流转 / 实时 / 统计 / 收起 / 展开`、`你 / 需求 · 拍板`、全部 10 条 stage 播报及 ` · 共 {N} 项并行`、`(｡-ω-)zzz 待命中`、`还没有出场记录`、`主控在终端里指挥 · 派出的活见其他席位`、`历史席位（已不在 agents.toml 中）`、`调用 / 方案 / 派活 / 审查 / 验收`、`审查通过 / 结论待定 / 需返工`、全部回执标签、`⚠ 注意`（tooltip 放 warning 原文）、全部 6 条带颜文字及去颜文字状态文案、5 个抽屉标签页、`中止任务 / 确认中止？ / 正在中止…`、`复制 / 已复制 ✓`、`回到底部`、`── 已省略较早日志，以下为最新输出 ──`、`暂未生成该文件，任务完成后会自动出现`、`事件流`、结束事件格式。
- **改动 / 未用上**：
  - **开始事件 `{label}`**（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1606)）与**统计模式边标签**（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1686)）：误用了 `KIND`（2 字），`WF_LABEL`（4 字边 `label`）在 [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1362) 定义后未用。
- **多余 / 表外文案**：
  - [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1304)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1439)：同步点旁新增可见文案 `同步` / `失联`（规范 §4 只定了 tooltip `每 1.5 秒同步`）。
  - [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1490)：`error` 态 `run` 缺失时的兜底会拼出 `任务 的任务失败了 — 点这里查看日志`（语义重复）。
  - [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1568)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1952)：`title="任务数"`、`（无标题）`（无害兜底）。

### 2. 交互核对
| 交互项 | 实现情况 | 说明 |
|---|---|---|
| 停止按钮两步确认 | 已实现 | 首次点击切 `确认中止？` 并设 3 秒窗口，再点发 `POST /api/stop` 并显 `正在中止…`，超时自动复原（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2085-L2111)）。 |
| 复制按钮 | 已实现 | 复制当前 tab 内容，含 clipboard 降级方案，显示 `已复制 ✓` 1.5 秒后复原（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2056-L2077)）。 |
| 回到底部 | **有高优 Bug** | 仅在 `实时日志` 显示且点击有效，但因 `2039` 行自动拉底 Bug，用户无法向上停留，按钮实际无用武之地。 |
| Esc / 点遮罩关闭抽屉 | 已实现 | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2082-L2084)，逻辑正常。 |
| 点浮标 / 点事件打开抽屉 | 已实现 | 浮标点击 `stopPropagation` + `openRun`（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1797-L1800)），事件流点击 `openRun`（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1616)）。 |
| 悬停节点联动泳道 | 已实现（有小瑕疵） | 节点和泳道双向 `setHover`（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1578-L1579)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1736-L1737)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1860-L1868)）；空闲边高亮偏暗（见问题 5），且每 1.5 秒重建泳道 `innerHTML` 时偶发丢 `mouseleave`。 |
| 折叠和统计模式记忆 | 已实现 | `orch.collapsed` / `orch.stats` 读写均包在 `try/catch` 中（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1388-L1389)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1896-L1914)），`展开` 按钮正确调用 `stopPropagation()`。 |
| 断线提示 | 已实现 | 1.5 秒轮询失败时播报条切换断线文案并清除点击事件，恢复后自动还原（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2128-L2141)）。 |

### 3. 播报与并行拼接逻辑核对
- 后端 `compute_workflow`（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L956-L983)）对活跃任务按 `created` 取最新、非活跃按 `ended` 取最新，不受 8 秒时间窗限制，各 `stage` 与 `stage_run` 计算符合 §1.1。
- 前端 `renderBroadcast`（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1450-L1499)）覆盖全部 10 个 `stage`，`reviewing` 有/无 `round` 切换正确，`error` 点击打开 `stage_run` 抽屉正确，`wf.active_count > 1` 且处于活跃态时追加 ` · 共 {N} 项并行` 的条件逻辑正确（仅需防长标题截断，见问题 8）。

---

## 三、副指挥润色建议（可直接替换）

1. **事件流空状态**（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1598)，目前无任务时右侧完全空白）：
   - 成品文案：`暂无动态 — 下发第一条任务后会在这里实时记录`

2. **泳道焦点槽排队态小标题**（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1548)，区分运行中与排队中）：
   - 成品文案：running 显示 `正在做`，queued 显示 `排队中`

3. **播报条 `error` 缺省兜底文案**（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1490)，消除「任务 的任务失败了」重复词）：
   - 成品文案：`run ? run.agent + " 的任务失败了 — 点这里查看日志" : "最近一条任务失败了 — 点这里查看日志"`

4. **抽屉非 404 文件读取失败提示**（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2004-L2005)，避免 403 或断网时误导用户「任务完成后会自动出现」）：
   - 成品文案：
     - 404：`暂未生成该文件，任务完成后会自动出现`
     - 403：`该路径不在可预览范围内`
     - 网络异常：`读取失败，请确认终端里的 dashboard 仍在运行`

5. **抽屉副标题退出码文案**（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1960)，统一中英文风格）：
   - 成品文案：将 `' · exit ' + esc(r.exit_code)` 替换为 `' · 退出码 ' + esc(r.exit_code)`
