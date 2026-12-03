VERDICT: FIX

以下逐条对照 `plans/2026-12-03-claude-console-final.md` §3~§4、`plans/20261203-1008-gemini.md` 要点 3~6 以及 `review-checklist.md` / `design-copywriting` / `design-motion` 给出验收意见。

---

### 1. 派活迷你进度条计时器永远卡在 `00:00`
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1659-L1660)
  `commanderElapsed(parseTime(run.started_at || run.created_at) || Date.now())`
- **问题**：`orch.py` 返回的 run 字段名为 `started` / `created`（页面其余位置如 `renderLanes`、`renderEvents`、`renderDrawerHead` 均读 `run.started || run.created`）。此处误写为 `started_at` / `created_at`，导致 `parseTime(...)` 恒为 `null`、永远回退到 `Date.now()`，指挥席顶栏进度条耗时始终停在 `00:00`。
- **改成什么**：改为 `commanderElapsed(parseTime(run.started || run.created) || Date.now())`。
- **严重程度**：高

---

### 2. 无项目欢迎页 / 状态页下，指挥席默认展开并压在居中卡片上方（且同屏出现两个主按钮）
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L668)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1302)
  `body:has(#welcome:not([hidden]),#state-card:not([hidden])) .commander-pane{z-index:31}`
  `open:commanderWindow || (lsGet("orch.commanderOpen") ?? (window.innerWidth >= 1200 ? "1" : "0")) === "1"`
- **问题**：桌面端无项目（展示 `#welcome`，`z-index: 30`）且窗口 ≥ 1200px 时，`#commander-pane` 默认展开，并被 `z-index: 31` 抬升到 `#welcome` 上方。1440px 宽下 `#commander-pane` 占据 `x = 232~652px`，直接遮挡居中 `#welcome-inner`（`x = 440~1000px`）左侧约 212px（同样遮挡 `#state-card`）；同时 `#welcome-pick` 与 `#commander-card` 各出现一个 `.btn-primary`「选择项目目录」，违反 `design-ui`「一屏只有一个主按钮」。
- **改成什么**：
  - 主窗口展示 `#welcome` 或 `#state-card` 时，不把 `#commander-pane` 叠压到全屏遮罩之上（移除上述 `z-index: 31` 规则；「未选项目」引导卡仅在 `?view=commander` 独立副窗，或主窗处于正常舞台但无项目时呈现）。
  - 若希望欢迎页也能点顶栏「指挥席」查看，应默认收起，且打开时将 `#welcome` / `#state-card` 右移避让或以遮罩抽屉形式覆盖，避免两套「选择项目目录」主按钮同屏重叠。
- **严重程度**：高

---

### 3. 独立副窗（`?view=commander`）置顶按钮状态每 4 秒被主窗口状态覆写
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L3065)
  `setPin(!!(runtime.window && runtime.window.pinned));`
- **问题**：`refreshRuntime()` 每 4 秒拉取 `/api/runtime` 并执行 `applyRuntime()`。在 `?view=commander` 独立副窗中，点击 `#commander-pin` 切换的是副窗自身的 `on_top`（不写入主窗 `runtime.window.pinned`），但不到 4 秒就会被 `applyRuntime()` 用主窗的 `pinned` 值覆盖，按钮高亮、`aria-pressed` 和提示文字全部错误跳回「置顶窗口」。
- **改成什么**：改为 `if (!commanderWindow) setPin(!!(runtime.window && runtime.window.pinned));`。
- **严重程度**：高

---

### 4. 网页副屏下指挥席在宽屏默认展开 420px 空框，且「收起」按钮被隐藏
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1302)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1492)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1588)
  `open:commanderWindow || (lsGet("orch.commanderOpen") ?? (window.innerWidth >= 1200 ? "1" : "0")) === "1"`
  `$("commander-controls").hidden = !desktop;`
- **问题**：
  1. 网页副屏没有 `window.pywebview`，宽屏（≥ 1200px）首次打开却默认展开 420px 的 `#commander-pane`，挤占看板与右翼角色空间，只显示一句「在桌面版里使用指挥席」。
  2. `#commander-hide`（「收起」）位于 `#commander-controls` 内部，网页副屏将其整体隐藏后，面板自身失去关闭入口（在 `< 1200px` 覆层占 92vw 时尤为严重），且 `setCommanderOpen(true, true)` 回退聚焦 `$("commander-hide")` 时因按钮隐藏导致焦点丢失。
- **改成什么**：
  1. 网页副屏（`!desktopUI`）下默认 `open = false`（待 `desktopUI` 就绪且 `lsGet("orch.commanderOpen") == null` 时，再在桌面端宽屏默认展开）。
  2. 网页副屏下仅隐藏桌面专属按钮（`#commander-window`、`#commander-external`、`#commander-restart`），保留 `#commander-controls` 与 `#commander-hide`（「收起」）可见可聚焦。
- **严重程度**：高

---

### 5. 独立副窗原生标题栏缺少项目名
- **位置**：[desktop.py](file:///C:/Users/zhang/Desktop/agent-workflow/desktop.py#L922)、[desktop.py](file:///C:/Users/zhang/Desktop/agent-workflow/desktop.py#L881-L889)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1601)
  `window = webview.create_window("orch · 指挥席", self.url + "?view=commander",`
  `if (commanderWindow) document.title = "orch · 指挥席（" + projectName + "）";`
- **问题**：方案 B §5.1 要求独立副窗窗口标题为 `orch · 指挥席（{项目名}）`。pywebview 不会自动同步网页 `document.title` 到 Windows 标题栏，`desktop.py` 创建副窗时写死了 `"orch · 指挥席"`，`_sync_title()` 也只同步主窗 `self.window`；另无项目时 `dashboard.html` 会拼出 `orch · 指挥席（未选择项目）`。
- **改成什么**：
  - `desktop.py` 增加 `_console_window_title(self)`，有项目时返回 `f"orch · 指挥席（{name}）"`，无项目时返回 `"orch · 指挥席"`；创建 `console_window` 时传入该标题，并在 `_sync_title` 中同步更新 `self.console_window.set_title(...)`。
  - `dashboard.html` 改为：`if (commanderWindow) document.title = project ? "orch · 指挥席（" + project.name + "）" : "orch · 指挥席";`。
- **严重程度**：中

---

### 6. 会话断开时 Claude 气泡提示「点『重启会话』」，但该按钮此时被禁用
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1299)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1594)
  `exited:"刚才连接断了，点「重启会话」我马上回来。"`
  `$("commander-restart").disabled = commander.busy || !project || !["ready","listening","responding","awaiting_approval"].includes(stateName);`
- **问题**：会话退出后（`stateName === "exited"`），Claude 气泡引导点击「重启会话」，但顶栏「重启会话」按钮此时处于 `disabled` 状态，而主体卡片上的按钮叫「继续上次对话」和「开启新会话」，文案与真实操作路径冲突。
- **改成什么**：将 `commanderLines.exited` 改为成品文案：
  `刚才连接断了，点「继续上次对话」我马上回来。`
  （与退出卡片的主按钮一致，且能保留上下文；若同时放开顶栏 `#commander-restart` 也请避免引导用户误开空白新会话。）
- **严重程度**：中

---

### 7. 收起指挥席时角色舱回应耗时卡在 `00:00`，「等你确认」气泡超 3.5 秒后回退为待命台词
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1770-L1774)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1911-L1915)
  `live === "responding" && !dispatching ? "回应中 · " + commanderElapsed(commander.responseAt || Date.now())`
  `if (commander.bubbleUntil > Date.now() && live !== "listening") bay.bubble.textContent = commander.bubble;`
- **问题**：
  1. 指挥席收起后 `pollCommander` 暂停，`setCommanderState` 不会收到 `/api/runs` 里的 `commander.summary` 状态变化，导致 `commander.responseAt` 为 `0`，Claude 铭牌停在 `回应中 · 00:00`，且进入 `awaiting_approval` 或长回复完成时不会触发对应气泡与庆祝光扫。
  2. 处于 `awaiting_approval` 超过 3.5 秒后 `commander.bubbleUntil` 过期，`tickCharacters()` 会把气泡文本刷回 `idle` 台词「架构就绪，静候下一条指令」，此时悬停在琥珀色「◆ 等你确认」的 Claude 舱上会看到待命台词。
- **改成什么**：
  1. 在 `apply()` 更新 `commander.summary` 后，若 `!commander.open` 且当前项目有会话摘要，调用 `setCommanderState(commanderSession(commander.project?.id)?.state || null)` 以同步计时起点和气泡触发。
  2. 在 `paintCommanderCharacter(bay)` 中，当 `live === "awaiting_approval"` 时始终保持 `bay.bubble.textContent = commanderLines.awaiting_approval`（`这一步需要你点头放行，我在指挥席等你。`）。
- **严重程度**：中

---

### 8. 打开右侧日志抽屉时，`#scrim` 黑幕仍压在左翼指挥席之上
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L161)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L669)
  `.scrim{position:fixed;inset:0;z-index:20;background:rgba(5,7,10,.56);...}`
  `body:has(.has-commander) #scrim.open{pointer-events:none}`
- **问题**：宽屏并排看日志时，虽然 `#scrim.open` 放行了指针事件，但 `#commander-pane` 仍处于 `z-index: 20` 之下，56% 黑色遮罩直接盖在终端上，导致等宽文字对比度大幅下降、看起来像不可交互状态。
- **改成什么**：在 `@media (min-width:1200px)` 下给 `.stage.has-commander #commander-pane` 设置 `z-index: 21`（与 `.drawer` 同级、高于 `#scrim`），确保并排翻日志时指挥席保持全亮可读。
- **严重程度**：中

---

### 9. 终端引擎失败时状态条误报「未检测到 Claude」，且轮询偶发异常后错误卡无法自动恢复
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1578)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1789-L1832)
  `else if (unavailable) label = "未检测到 Claude";`
  `if (epoch === commander.epoch) commander.error = e.message || "终端连接断开";`
- **问题**：
  1. 本机已装 `claude` 但 `pywinpty` 初始化失败时，卡片提示「内置指挥席未能启动」，下方状态条却显示「未检测到 Claude」，两处信息矛盾。
  2. `pollCommander` 捕获一次异常设置 `commander.error` 后，后续 `console_poll` 恢复成功时未清零 `commander.error`，终端会被持续隐藏在报错卡后面。
- **改成什么**：
  1. 将 `cliMissing` 判定提前，状态条改为：`else if (unavailable) label = cliMissing ? "未检测到 Claude" : "内置终端不可用";`。
  2. 在 `pollCommander` 成功拿到 `result` 后重置 `commander.error = "";`。
- **严重程度**：中

---

### 10. 居中弹窗误用左侧滑入动效，且「重启会话」确认弹窗说明与主次权重不足
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L734)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L742)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1208-L1215)
  `#settings-dialog[open],#commander-restart-dialog[open]{animation:commander-enter var(--dur-2) var(--ease-out)}`
  `<p class="card-desc">当前会话会结束。下次可以继续上次对话。</p>`
- **问题**：
  1. 违反 `design-motion` §0/§4：居中模态弹窗复用为左侧抽屉写的水平滑入动画 `commander-enter`（`translateX(-8px)`），方向缺乏因果且与同页 `#history-dialog` 不一致。
  2. 点「重启会话」实际会立即结束当前会话并开启一个全新会话（`console_restart(false)`），原文「当前会话会结束。下次可以继续上次对话。」表述模糊；确认按钮未设 `.btn-primary` 与「取消」拉开权重；弹窗关闭后也未显式归还焦点至触发按钮。
- **改成什么**：
  1. 将两个 `<dialog>` 的入场动画改为 `animation: history-dialog var(--dur-2) var(--ease-out)`（与 `#history-dialog` 一致，减弱动效下自动退化为 150ms 淡入）。
  2. `#commander-restart-dialog` 说明改为成品文案：
     `将结束当前 Claude 会话并开启新会话。之前的对话记录仍会保存在本地。`
     给 `#commander-restart-confirm` 增加 `class="btn-primary"`，并在 `close` 事件中（取消关闭时）将焦点还回 `$("commander-restart")`。
- **严重程度**：中

---

### 11. `.commander-decision` 缺少胶囊边框样式，且项目切换器同时存在运行中与待确认时网格错行
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L718)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L220)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L3333-L3343)
  `.commander-decision,.char-badge[data-console="awaiting_approval"]{color:var(--warn);border-color:var(--warn)}`
  `.palette-row{display:grid;grid-template-columns:minmax(0,1fr) auto auto;...}`
- **问题**：
  1. `.commander-decision` 只写了 `border-color` 而无 `border-style` / `padding` / `border-radius` / `white-space: nowrap`，边框实际未渲染，窄宽下还可能折行。
  2. `.palette-row` 是 3 列网格，当项目同时满足 `waitingProject(p.id)` 和 `active_runs > 0` 时会出现 4 个子项，把 `.palette-pin` 挤到第二行。
- **改成什么**：为 `.commander-decision` 补齐与 `.proj-lock` 协调的胶囊样式（`flex:none;font-size:12px;line-height:1.5;padding:0 6px;border:1px solid color-mix(in srgb,var(--warn) 45%,transparent);border-radius:999px;white-space:nowrap`）；在 `renderPalette` 中将 `decision` 放进 `.p-name`（紧随 `.p-current`）或与 `badge` 共用同一列容器，保持 `.palette-row` 恒为 3 列。
- **严重程度**：低

---

### 12. 细节文案、动效节奏与排版微调
- **位置 1**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1464) — `$("follow-text").textContent = project.name + " 有新任务 ·";`
  - **问题**：按钮「切过去看」本身已有边框与间距，前面多出一个悬空中点 ` ·`（与 `undo-toast` 和 `showActivitySwitch` 不统一）；且 6 秒后 toast 消失，停靠态下没有留存按钮将 `held` 的指挥席切回跟随。
  - **改成什么**：文案改为 `「${project.name}」有新任务`；建议当 `commander.held` 为真时，在 `#commander-project` 旁保留一个轻量的「切回当前」按钮。
- **位置 2**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L689) — `animation:commander-pulse 1.6s ease-in-out infinite`
  - **问题**：`design-motion` §7 建议运行态呼吸周期为 2~3 秒，同页 `sync-dot`、`node.busy`、`card.running` 均用 `2.4s`，`1.6s` 偏急。
  - **改成什么**：改为 `2.4s`。
- **位置 3**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L707)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1197) — `.commander-card code{overflow-wrap:anywhere}` 与 `<output id="settings-width"></output>`
  - **问题**：`.commander-card code` 缺 `font-family: var(--font-mono)`，会回退到系统默认等宽体；`#settings-width` 未开 `tabular-nums` 且被 `.settings-field` 折到单独一行。
  - **改成什么**：`.commander-card code` 补 `font-family:var(--font-mono);color:var(--text)`；`#settings-width` 加 `font-variant-numeric:tabular-nums` 并与「指挥席宽度」同行对齐。
- **位置 4**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L990-L993) — `<button type="button" data-command="运行 orch status 汇报当前进度" data-submit aria-label="查看任务进度">查看进度</button>`
  - **问题**：`aria-label` 与可见文字不完全一致，且 4 枚快捷按钮未在 `title` 中区分「仅填入」与「立即发送」。
  - **改成什么**：移除该 `aria-label`，并为 4 枚按钮补 `title`：
    - `规划新需求`：`title="填入输入框，不自动发送"`
    - `查看进度`：`title="立即发送：运行 orch status 汇报当前进度"`
    - `验收`：`title="填入输入框，不自动发送"`
    - `压缩上下文`：`title="立即发送：/compact"`
- **严重程度**：低

---

### 核对通过与优于原方案之处
- **`desktop.py` 托盘交互与文案**：`tray_state` / `tray_detail`（`orch · Claude 等你确认操作（{项目名}）`）、系统通知（标题 `Claude 等你确认操作`、正文 `{项目名} · 指挥席里有待批准的步骤，点此返回确认。` 及单次去重）与托盘新增菜单项（`打开独立指挥席`、`在终端打开 Claude（{项目名}）`）均与定稿 §3 和 B §5.4 完全一致。
- **相对 B 原案改得更好的地方**：
  1. 快捷条按定稿 §4 扩展为 4 枚并新增 `验收`，`查看任务进度` 精简为 `查看进度` 在窄宽下更不易折行；
  2. 设置弹窗按定稿 §2 补齐了 `启动时继续上次对话` 与 `指挥席宽度` 滑块，且指挥席额外补了手动启动态卡片（`指挥席待命` / `启动 Claude`）、启动期可点 `停止启动`，以及拖拽分隔柄的完整键盘无障碍操作（`ArrowLeft` / `ArrowRight` / `Home` / `End`）。
