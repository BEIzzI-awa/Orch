VERDICT: FIX

---

## 一、派活单 1–15 逐条核对

| # | 结果 | `orch.py` 行号证据与说明 |
|---|---|---|
| 1 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2062-L2063)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2084)：请求前记录 `isFirst = logOff === 0` 与 `atBottom`，末尾改为 `if (isFirst || (atBottom && j.text)) body.scrollTop = body.scrollHeight;`，去掉了 `logOff === j.size` 强制拉底。 |
| 2 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1628)（事件流开始事件）与 [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1712)（统计模式标签）均已改用 `WF_LABEL`；`KIND` 仅保留在泳道卡片标签（[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1536)）。 |
| 3 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1697-L1717)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1806-L1812)：`statsEdges()` 按 agent 合并为单条边，按固定顺序拼出 `并列方案 ×1 · 交互验收 ×2`；`edgeKey` 已包含 `e.label`，计数变化会触发重绘，`addStaticLabel` 不再重复拼 `×count`。 |
| 4 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1198)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1734-L1736)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1751)：`.edge.recent .edge-line` 与 `.edge.on .edge-line` 共用样式（来源 agent 色、2px 实线、`drop-shadow(0 0 6px var(--c))`、`animation:none`），且 `marker-end` 同步使用来源 agent 色。 |
| 5 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1195-L1199)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1734-L1755)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1899-L1905)：`need` 的 `--c` 设为 `var(--user)`，`baseline`/`stats` 设为 `agentColor(e.to)`；默认描边与箭头为 `--line-2`（`#323A4A`），`.edge.hl` 置于最后以 `--c` 覆盖并由 `setHover` 切换高亮箭头。 |
| 6 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2058)：`loadLog` 顶部已加 `if (!r || logBusy) return;`。 |
| 7 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1566)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1568)：`queued` 显示 `排队中`、`running` 显示 `正在做`；`data-live` 已改为 `cur.started || cur.created || ""`。 |
| 8 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1452-L1455)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1498-L1516)：`working` 标题使用 `cut(title, 36)`，`#bc-text` 的 `title` 写入含并行后缀的全文 `fullText`。 |
| 9 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1219)：已改为 `grid-template-columns:repeat(auto-fit,minmax(230px,1fr))`（1440 宽可用宽约 1044px ≥ 4×230+3×14=962px，4 条泳道排一行；1920 宽自动铺满无空列）。 |
| 10 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1218-L1220)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1233)：单行 4 泳道时下半区占满剩余高度（1440×900 下约 472px，`.cards` 可用约 312–356px，可显示 ≥4 张卡片）且每条泳道 `.cards` 独立滚动。（注：多行换列时引入了一个高度压缩问题，见下方问题 1。） |
| 11 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1193)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1390-L1398)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1646-L1686)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1760-L1767)：节点改为 `240×60`、`pathFor` 端点改 `±120`；名字 `fitText(n.label, 15, 200, 18)`；角色 12px + `fitText(n.role, 12, 200)` 并在 `<title>` 放完整 `label · role`；圆弧（2–4 个）与两列（5–10 个）坐标均无节点重叠。 |
| 12 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1616-L1618)：事件流为空时显示 `暂无动态 — 下发第一条任务后会在这里实时记录`。 |
| 13 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1506)：`error` 态取不到 `run` 时显示 `最近一条任务失败了 — 点这里查看日志`。 |
| 14 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1383-L1385)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2038-L2051)、[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2170)：按 `status` / `netErr` 区分 404、403 与网络异常三条指定文案，且 `apply()` 仅对 404 和网络异常自动重试（不重复请求 403），空文件 `""` 也不会误判为失败。 |
| 15 | ✓ | [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L2001)：抽屉副标题已改为 `' · 退出码 ' + esc(r.exit_code)`。 |

---

## 二、重点复查项结论

- **日志滚动**：无新问题（首次加载、滚到底部且有新输出、用户上翻停留、空日志等待首包均行为正确）。
- **统计模式合并后的边**：无新问题（合并逻辑、`edgeKey` 失效触发重绘、悬停高亮与箭头切换均正常）。
- **`recent` 边的样式**：无新问题（实线、2px、来源 agent 色、发光、箭头及 1 个光点/浮标均正常）。
- **`loadTab` 的错误分支**：无新问题（404/403/网络异常/空文件/切 tab 竞态保护与自动恢复均正确）。

---

## 三、修改引入的新问题

1. **[中] 泳道网格换行（≥2 行）时，所有泳道被强行压缩进单屏高度，`.cards` 几乎不可见且 `.lanes` 无法纵向滚动**
   - **位置**：[orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1219)
   - **问题**：`.lanes` 设了 `grid-auto-rows:minmax(0,1fr)` 且位于固定高度的 `.workspace` 内。在 4 泳道排成 1 行（如 1440×900、1920×1080）时正常占满高度；但只要发生换行——例如默认 4 泳道在常见 1280×800（1100–1357px，仍在桌面端断点之上）下排成 2 行，或在 1440×900 下出现第 5 个 agent / 历史席位排成 2 行——CSS Grid 会把剩余高度平分给两行（1280×800 下每行仅约 `179px`，1440×900 下仅约 `229px`）。运行态泳道扣除色条、头部与焦点槽（约 `158px`）后，`.cards` 仅剩 `~21px`（0 张卡片）或 `~70px`（约 1 张卡片），同时 `.lanes` 的 `overflow-y:auto` 因行高下限为 `0` 永远不会触发滚动。
   - **建议**：将 [orch.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/orch.py#L1219) 中的 `grid-auto-rows:minmax(0,1fr)` 改为 `grid-auto-rows:minmax(320px,1fr)`（或 `minmax(300px,1fr)`）。单行时 `1fr` 仍自动撑满视口剩余高度（472px / 652px），多行时每条泳道保底有可读高度并由 `.lanes` 正常纵向滚动。
