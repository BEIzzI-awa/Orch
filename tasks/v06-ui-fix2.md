# 派活单：v06 界面返工 2——Gemini 验收里的一般问题和建议

类型：简单

## 背景
`reviews/2026-12-06-v06-ui-gemini.md` 是 Gemini 对 `dashboard.html` 的验收报告，每条都写了位置、现状和**期望的改法**。严重 1~4、一般 5、一般 7.3、一般 9.4 已经由 Claude 修好（commit cb97ae2），**不要再动**。这张单只做下面列的条目，照报告里「期望」那一行改即可。报告里的行号已经漂移，按代码片段搜索定位。

## 要做什么（逐条对应报告编号）
1. **一般 6**：`@media (prefers-reduced-motion: reduce)` 里给 `.drawer` 写全 `transition: opacity 150ms var(--ease-out), visibility 0s linear 150ms;`，给 `.drawer.open` 写 `transition: opacity 150ms var(--ease-out), visibility 0s;`。
2. **一般 7.1**：日志抽屉切到非日志页签时，等 `loadTab()` 把内容填进去之后再调用 `tabIn(body)`。
3. **一般 7.2**：`.welcome` 加上和 `.state-layer` 一样的 `opacity` + `allow-discrete` 淡变过渡（进 220ms `--ease-out`，出 160ms `--ease-in`）。
4. **一般 7.4**：`#auto-model-off` 不再直接切 `hidden`，改为和页面里已有的 `.expander` 一样的折叠过渡（`grid-template-rows: 0fr ↔ 1fr`）。
5. **一般 7.5**：`button:not(:disabled)` 的 `transition` 列表加入 `border-color 120ms var(--ease-out), background-color 120ms var(--ease-out)`。
6. **一般 8**：`#mode-seg` 点击已激活的按钮时直接返回；`tabOut` 和 `toggleCharacterStage` 生成新的 `.tab-out-copy` 前先移除上一个还没播完的副本，`closeDrawer()` 时也清掉；`.tab-out-copy` 的 `z-index` 改为 20（低于抽屉和指挥席的 21）。
7. **一般 9.1**：看板「按成员」的 `.card` 和事件流的 `.ev` 加 `tabindex="0"`、`role="button"`，按 `Enter` 或空格时和点击一样打开详情。
8. **一般 9.2**：非原生的模态层（`#accounts-dialog`、`#palette`、`#init-card`、`#close-dialog`、`#quit-dialog`）打开时加焦点循环：Tab 到最后一个可聚焦元素后回到第一个，Shift+Tab 反之。写一个通用函数 `trapFocus(layer)`，在这几个层显示时启用、隐藏时解除。
9. **一般 9.3**：`openRun` 打开抽屉时记下当前 `document.activeElement`，把焦点移到抽屉的关闭按钮 `#d-close`；`closeDrawer` 时把焦点还给记下的元素（元素还在页面上的话）。
10. **建议 10**：工具全部就绪时，切换项目不要再弹出 3 秒的环境自检条。只在这几种情况展开：有缺失项、有安装任务、用户手动点「重新检测」、从「有缺失」变成「全就绪」（这种情况 3 秒后收起）。
11. **建议 11**：指挥席检测到缺 claude 时，主按钮改为「一键安装 Claude Code」，点击调用页面里已有的安装函数（搜 `requestInstall` 或 `/api/install` 的调用处）安装 `claude`；原来的「复制安装命令」保留为次级按钮。
12. **建议 12**：
    - 只缺 1 项时，环境自检条右侧直接显示「安装 {工具名}」按钮（调用同一个安装函数）；
    - 档位徽章的 tooltip 在有 `tier_from` 时末尾加「（由{原档位中文}自动升档）」，例如「（由轻量自动升档）」；
    - 单句 Toast 统一不带句号（只改 Toast 文案末尾的「。」）；
    - `@starting-style{#undo-toast.show{...}}` 里补上 `transform:translate(-50%,4px)`。

## 接口（必须严格遵守）
不改任何后端接口。只改 `dashboard.html`。

## 设计规范
- 遵守 `D:/Agents/skills/design-motion`、`design-ui`（键盘与焦点一节）。

## 不要做
- 只改 `dashboard.html`。不要碰 `orch.py`、其他文件。
- 不要动星空（`const starfield`）、未安装驾驶舱（`.neon-*`、`.bay-install*`、`paintBayInstallCopy`、`updateBayInstall`）、弹窗碎片（`.dialog-shards`、`dialog.shatter-dialog`）这几处的代码——Claude 刚改过。
- 不要改任何文案内容（第 12 条的句号除外）。

## 验收标准
- [ ] `python -m unittest tests.test_v06_ui tests.test_dashboard tests.test_glass_ui tests.test_console_ui tests.test_desktop_shell tests.test_threads tests.test_accounts` 全部通过
- [ ] 回执里逐条写 1~12「已改 / 未改 + 理由」

## 相关文件
- `dashboard.html`
- `reviews/2026-12-06-v06-ui-gemini.md`
