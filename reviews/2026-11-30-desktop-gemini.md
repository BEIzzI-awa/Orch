VERDICT: FIX

> 本次为只读审查，对照 `plans/2026-11-29-desktop-final.md` §4/§5、`plans/20261129-2342-gemini.md` §2.3、`D:/Agents/skills/design/review-checklist.md` 与 `design-copywriting`。

---

## 一、需要修复的问题

### 1. 目录或 `agents.toml` 缺失时误走配置报错卡，输出「第 ? 行」且恢复卡不可达
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1550-L1596)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1980-L1989)
  - 原文：`if (ap.error) { showState("config", ap, ap.error); return; }`
  - 原文：`if (r.status === 422) { setSync(true); showState("config", activeProject(), r.data && (r.data.detail || r.data.error)); return; }`
  - 原文：`descText = "第 " + info.line + " 行附近格式有误：" + info.err + "。修正后点击重新加载即可恢复。";`
- **问题**：后端 [orch.py](file:///C:/Users/zhang/Desktop/agent-workflow/orch.py#L1600-L1601) 在目录或 `agents.toml` 被删除时返回 `error: "找不到 agents.toml"` 且 `/api/runs` 返回 `422`。前端只要看到 `ap.error` 或 `422` 就全部进了 `showState("config")`，页面会渲染出「`agents.toml 解析失败` / `第 ? 行附近格式有误：找不到 agents.toml。修正后点击重新加载即可恢复。`」，并给一个无效的「打开配置文件」按钮；原本写好的目录失效恢复卡（`重新定位` / `从列表移除`）完全走不到。另外，如果配置报错本身不含行号（如文件读取/编码失败），`parseBadDetail` 也会拼出 `第 ? 行`。
- **改成什么**：
  - 当 `detail` 或 `ap.error` 包含 `找不到 agents.toml`（或 `!ap.valid && !ap.error`）时，路由到 `showState("invalid", ap)`，展示已有成品文案：
    - 标题：`找不到「{project}」的目录或 agents.toml`
    - 说明：`原路径 {path} 可能已被移动或删除。`（若 `path` 为空，改为 `原路径未知，可能已被移动或删除。`，避免出现 `原路径 （未知） 可能已被移动或删除。` 的全角括号多余空格）
  - 配置报错 `parseBadDetail` 没有匹配到行号时，不输出 `第 ? 行附近`，改为：
    - `{err}。修正后点击重新加载即可恢复。`
- **严重程度**：高

### 2. 系统通知正文承诺了本期未实现的「点击跳转」
- **位置**：[desktop.py](file:///C:/Users/zhang/Desktop/agent-workflow/desktop.py#L99-L118)
  - 原文：`f"{name} · 副指挥已完成并列方案，点击打开详情。"`
  - 原文：`f"{name} · {branch} 需要返工，点击查看审查意见。"`
  - 原文：`f"{name} · 「{title}」退出异常，点击查看日志。"`
- **问题**：定稿规范 §4 明确「点通知跳抽屉这次不做（pystray 不支持点击回调）」。继续写「点击打开详情 / 点击查看审查意见 / 点击查看日志」，用户点击通知后毫无反应，违反 `design-copywriting` 的诚实原则。另两个细节：`branch` 为空时会出现双空格（`demo ·  第 1 轮审查通过。`）；`status == "lost"` 时写「退出异常」不如「进程失联」准确。
- **改成什么**（以下为成品文案，前缀 `prefix = f"{name} · " if name else ""`，分支 `br = f"{branch} " if branch else ""`）：
  - 方案就位正文：`f"{prefix}副指挥已完成并列方案，请回指挥台拍板。"`
  - 审查通过正文：`f"{prefix}{br}第 {rnd} 轮审查通过。"`
  - 审查返工正文：`f"{prefix}{br}需要返工，请回指挥台查看审查意见。"`
  - 任务失败/失联正文：
    - `status == "lost"`：`f"{prefix}「{title}」进程失联，请回指挥台查看日志。"`
    - 其他（`failed`）：`f"{prefix}「{title}」退出异常，请回指挥台查看日志。"`
- **严重程度**：高

### 3. 重复注册 `Escape` 监听，按一次 `Esc` 同时关掉弹层和底层抽屉
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1394) 与 [dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1915-L1922)
  - 原文（1394 行）：`document.addEventListener("keydown", e => { if (e.key === "Escape" && sel) closeDrawer(); });`
- **问题**：旧的 `Escape` 监听未删除，且先于新监听触发。当任务详情抽屉打开时，用户再打开 `Ctrl+K` 项目面板、副屏浮层或任意弹窗，按一次 `Esc` 会把弹层和底下的抽屉一起关掉。
- **改成什么**：删掉第 1394 行，只保留第 1915–1922 行按层级顺序关闭的单一监听（并顺手在 `Escape` 顺序里补上收起 `#doctor-detail`）。
- **严重程度**：高

### 4. `Tray.seen` 未在启动或切换项目时初始化，容易把历史任务当新通知连发
- **位置**：[desktop.py](file:///C:/Users/zhang/Desktop/agent-workflow/desktop.py#L751)、[desktop.py](file:///C:/Users/zhang/Desktop/agent-workflow/desktop.py#L904-L914)
  - 原文：`self.seen: set = set()`
  - 原文：`events = notify_events(runs, self.seen, name)`
- **问题**：启动桌面版或在托盘切换到一个已有历史记录的仓库时，`self.seen` 不包含已有 run id。若此时窗口不在前台（或处于 WebView2 浏览器降级模式，`shell.hwnd` 为 `None`），2 秒后首次 `_tick()` 会把该项目历史上的所有已完成方案、审查和失败记录一口气全部弹出系统通知。
- **改成什么**：在 `Tray.start()` 以及检测到 `ctx.root` 切换时，先将当前项目已终态的 run id 加入 `self.seen`（不改纯函数 `notify_events` 的签名与单测行为）。
- **严重程度**：中

### 5. 关闭偏好弹窗缺少鼠标取消出口
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L426-L436)
  - 原文：`<button class="btn-primary" id="close-tray" type="button">收进托盘</button>` / `<button id="close-quit" type="button">直接退出</button>`
- **问题**：用户误点窗口 `×` 后弹出关闭偏好弹窗，此时点半透明遮罩无法关闭，弹窗内也没有「取消」按钮；不按 `Esc` 的鼠标用户无法取消关闭操作回到指挥台。
- **改成什么**：
  - 在按钮组末尾增加三级按钮（`.ghost`）：`取消`（点击隐藏弹窗），并允许点击 `.dialog-layer` 遮罩关闭 `#close-dialog`、`#quit-dialog`、`#init-card`。
  - 每次 `showCloseDialog()` 打开时重置 `$("close-remember").checked = false`，避免上次取消残留勾选。
- **严重程度**：中

### 6. 欢迎页在浏览器模式下文案矛盾，且无最近项目时没有下一步
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L385-L389)
  - 原文：`<p class="welcome-sub">打开已有 agents.toml 的仓库，或选一个新目录当场初始化。</p>`
  - 原文：`<p class="welcome-note" id="welcome-note" hidden>在桌面版里可以打开新目录。</p>`
- **问题**：浏览器模式下「选择项目目录」按钮被隐藏，但副标题仍说「或选一个新目录当场初始化」，紧接着下一行又说「在桌面版里可以打开新目录。」，自相矛盾；若此时 `projects` 也为空（如直接运行 `orch dashboard`），页面完全没有告诉用户下一步该做什么。
- **改成什么**：
  - 桌面模式保持现有文案不变。
  - 浏览器模式下：
    - 有最近项目时，副标题改为：`从下方最近项目切换，或用桌面版打开新目录。`（不再单独挂一行冲突提示）
    - 无最近项目时，副标题改为：`还没有最近项目。在项目目录运行 orch init 与 orch dashboard，或在桌面版里选择目录。`（可附一个 `复制命令` 按钮，复制 `orch init && orch dashboard`）。
- **严重程度**：中

### 7. `Ctrl+K` 项目面板：当前项缺少非颜色标识、空态不区分未搜索/浏览器端、键盘选择不滚动
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L208)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1662-L1678)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1862-L1876)
  - 原文：`.palette-row.current{background:rgba(255,255,255,.03)}`
  - 原文：`box.innerHTML = '<div class="palette-empty">没有匹配的项目。' + (desktopUI ? "点「打开其他目录…」换一个。" : "") + '</div>';`
- **问题**：
  1. 当前打开的项目只用 `rgba(255,255,255,.03)` 底色标记，在 `#1D2431` 上肉眼几乎不可见，且与 `.sel` 重叠时完全消失，违反 `review-checklist.md`「状态不只靠颜色区分」。
  2. 最近项目为 0 且搜索框为空时，提示「没有匹配的项目。」不合事实；浏览器端空态没有任何下一步引导。
  3. 列表可滚动时按方向键 `↑/↓` 移动选中行，未调用 `scrollIntoView({block: "nearest"})`，高亮行会跑出视口。
- **改成什么**：
  - 当前项目行在项目名后增加轻量文字/图标标记：`当前`（或行首 `✓`）。
  - 空态分情况给出成品文案：
    - 有搜索词（`q` 非空）：`没有匹配「{q}」的项目。清空搜索词，或点下方按钮打开其他目录。`（浏览器端：`没有匹配「{q}」的项目。清空搜索词查看全部最近项目。`）
    - 无搜索词且 `projects.length === 0`：桌面端 `还没有最近项目。点「打开其他目录…」选一个仓库。`；浏览器端 `还没有最近项目。在桌面版里打开目录，或在项目目录运行 orch dashboard。`
  - 方向键更新 `paletteSel` 后，对 `.palette-row.sel` 执行 `scrollIntoView({block: "nearest"})`。
- **严重程度**：中

### 8. 副屏胶囊与浮层：二次点击不能收起、底栏文案缺主语且含死按钮
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L379)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1770-L1793)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1880-L1887)
  - 原文：`<div class="pop-sync"><span id="pop-sync">跟随桌面项目</span><button id="pop-unlock" type="button" hidden>解除锁定</button></div>`
  - 原文：`if (desktopUI) { openScreenPop(); return; }`
- **问题**：
  1. `#screen-pop` 已展开时再点 `#screen-pill` 无法收起（因为 `openScreenPop` 无条件打开）。
  2. `#screen-pop` 仅在 `desktopUI` 下打开，而桌面端永远不会有 `lockedId`，所以 `#pop-unlock` 是死按钮；底栏单独写一句「跟随桌面项目」缺少主语，像一个点不动的开关。
- **改成什么**：
  - 点击 `#screen-pill` 改为切换开关：`if (!$("screen-pop").hidden) { closeScreenPop(); return; } openScreenPop();`
  - 底栏文案改为成品句：`副屏默认跟随当前项目，切换时可在浏览器单独锁定。`（并删去桌面浮层里永远不会显示的 `#pop-unlock`）。
- **严重程度**：中

### 9. 环境体检条：多 agent 同命令重复计数、「查看指引」状态不切换、「重新检测」无反馈
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1816-L1836)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1900-L1902)
  - 原文：`if (!agent.ok) missing.push(agent.missing || agent.name);`
  - 原文：`rows.push('<div class="d-row"><b>' + esc(agent.name) + '</b><code>' + esc(agent.missing || "未在 PATH 中找到") + '</code></div>');`
  - 原文：`$("doctor-more").onclick = () => { $("doctor-detail").hidden = !$("doctor-detail").hidden; };`
  - 原文：`$("doctor-recheck").onclick = () => { doctorDismissed = false; loadDoctor(); };`
- **问题**：
  1. 多个 agent 共用同一缺失命令时（例如 `deepseek` 与 `review` 都用 `dsh`），`missing` 未去重，会显示 `缺少 2 个依赖命令（dsh、dsh）`。
  2. 展开详情后按钮文字仍是「查看指引」（无 `aria-expanded`，不切「收起指引」），点击外部区域也无法收起。
  3. 点击「重新检测」时，若依赖仍缺失，界面没有任何视觉变化，用户不知道是否真的检测过（违反 `design-ui` §9 按下 100ms 内可见反馈）。
  4. 详情里 agent 行只裸放了 `<code>dsh</code>`，git 行却把中文「未在 PATH 中找到」塞进了 `<code>`。
- **改成什么**：
  - `missing` 去重后再计数和拼接。
  - 展开/收起同步更新按钮文案 `查看指引` ↔ `收起指引` 与 `aria-expanded`，支持点外部或 `Esc` 收起。
  - 手动点「重新检测」时短暂显示 `检测中…`，完成后弹出轻提示：全部通过时 `环境检测通过，所有依赖命令均已就绪`；仍有缺失时 `检测完成，仍缺少 {n} 个依赖命令`。
  - 详情行改为：`<b>{agent}</b><span>未找到命令 <code>{cmd}</code></span>` 与 `<b>git</b><span>未在 PATH 中找到</span>`。
- **严重程度**：中

### 10. 缺少 `:focus-visible` 焦点环、弹窗打开未移入焦点、多处说明文字对比度不达标
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L191)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L232)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L250)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1833)
  - 原文：`.pop-sync{...color:var(--faint)...}` / `.welcome-note{...color:var(--faint)}` / `.card-note{...color:var(--faint)...}` / `style="margin-top:6px;color:var(--faint)"`
- **问题**：
  1. 全页没有 `:focus-visible` 规则；`#init-card`、`#close-dialog`、`#quit-dialog` 打开后未将焦点移入弹窗主按钮，关闭 `#screen-pop` 后未把焦点还给 `#screen-pill`（对照 `review-checklist.md` C-9）。
  2. 上述 4 处均是可读提示文案而非禁用/装饰元素，使用 `--faint`（`#5C6475`）在 `--overlay`（`#1D2431`）上对比度仅 ~2.6:1、在 `--bg` 上仅 ~3.2:1，低于 WCAG AA 4.5:1。另 `#doctor-detail` 末行 `margin-top:6px` 不在 4px 间距阶梯内。
- **改成什么**：
  - 补全局焦点环：`:focus-visible{outline:2px solid var(--accent);outline-offset:2px}`；对话框打开时聚焦其主按钮，浮层关闭时归还焦点给触发按钮。
  - 上述 4 处说明文字的颜色从 `var(--faint)` 改为 `var(--muted)`；`margin-top:6px` 改为 `margin-top:8px`。
- **严重程度**：中

### 11. 「清理失效路径」按钮与提示文案术语不统一
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L407)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1711)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1719)
  - 原文：`<button id="palette-clean" type="button">清理失效路径</button>`
  - 原文：`showToast("没有失效记录");` / `showToast("已清理 " + done + " 条失效记录");`
- **问题**：同一概念在按钮上叫「失效路径」，在结果提示里叫「失效记录」，违反 `design-copywriting`「同一概念全站一个词」。
- **改成什么**：统一跟随定稿规范的「失效路径」，两条 toast 改为：
  - `没有失效路径`
  - `已清理 {done} 条失效路径`
- **严重程度**：低

### 12. 浏览器端「桌面主机在线 · 唤回窗口」胶囊误用等宽字体
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L175)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1457)
  - 原文：`.screen-pill{...font-family:var(--font-mono);...}`
  - 原文：`text.textContent = "桌面主机在线 · 唤回窗口";`
- **问题**：桌面端显示 `:8765 · 1` 用等宽合适，但浏览器端显示的是纯中文按钮文案，继承了 `--font-mono`，不符合 `design-typography` §1（等宽只给代码、日志、ID、命令/端口）。
- **改成什么**：`.screen-pill` 默认用 `var(--font-ui)`，仅在桌面端口态（如加 `.mono` 类）切回 `var(--font-mono)`。
- **严重程度**：低

---

## 二、和原表不一致但改得更好的地方（请保留，不要改回去）

1. **`Ctrl+K` 搜索框占位文案**（[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L403)）：从原表 `搜索最近项目，或把文件夹拖进窗口……` 改为 `搜索最近项目……`——本期不做拖放，删掉未实现能力的承诺更诚实。
2. **托盘「切换项目」子菜单与分隔线**（[desktop.py](file:///C:/Users/zhang/Desktop/agent-workflow/desktop.py#L787-L790)、[desktop.py](file:///C:/Users/zhang/Desktop/agent-workflow/desktop.py#L818)）：去掉了定稿规范里的字面箭头 `▸`（避免与 Windows 原生子菜单箭头重复变成双箭头），在「退出 orch」上方加了分隔线隔离破坏性操作，且无最近项目时补了禁用占位项 `（还没有项目）`，细节处理得很好。
3. **退出确认弹窗在 0 个活跃任务时的兜底文案**（[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1852)）：补充了 `退出 orch 后，网页副屏与任务通知会停止。`，克制准确，防御到位。
4. **操作反馈 toast 补充**（[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1626)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1725)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1767)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1885-L1886)）：原表未列出的 `已恢复跟随桌面项目`、`正在唤回桌面窗口`、`桌面主机没有响应，请确认 orch 桌面版还在运行`、`切换失败，请确认指挥台仍在运行`、`初始化失败，请检查目录权限后重试` 都符合「结论清晰 + 报错给下一步」的文案标准。
