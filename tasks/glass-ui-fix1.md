# 派活单：玻璃看板返工 1（按 Gemini 验收意见）

类型：复杂

## 背景
glass-ui 已交付，Gemini 验收 `VERDICT: FIX`。立绘的问题（第 1~5 条）由主控重画，你只管界面。

## 要做什么
只改 `dashboard.html`，修复 `reviews/2026-11-30-avatars-gemini.md` 「二、dashboard.html 审查」的 **第 6~16 条**，按那份文件里写的改法和成品文案做。另外加两条：

- **A. 960~1199px 档顶栏太挤**：「指挥台」徽标、「同步」、计数的「执行中 / 排队 / 已完成 / 异常」在这一档被挤成两行。这一档要保证顶栏所有文字单行：可以隐藏「指挥台」徽标和「同步」文字（只留状态点，`title` 里保留文字）、计数标签缩成「执行 / 排队 / 完成 / 异常」，项目名截断。≥ 1200px 的样子不变。
- **B. 四位角色眼睛高度对齐**：立绘原图里四人的眼睛高度不同（大约：Claude 25%、Gemini 33%、ChatGPT 26%、DeepSeek 26%，以 1024×1536 原图高度计）。给每位角色配一个变量（例如 `--eye`），用它同时决定 `object-position`（或等效的位移）和第 9 条的 `--eye-y`，让四个角色舱里的眼睛落在同一条水平线上，且第 4 条 DeepSeek 头顶的水花不被裁掉。

几条补充：
- 第 6 条（光效按需调度）最重要：鼠标、陀螺仪都不动时 `requestAnimationFrame` 必须完全停下。保留主控刚改过的降级判定思路（前 3 秒不算、单帧间隔 > 250ms 不算、连续 45 帧 > 34ms 才降级），只在「有输入、连续渲染」时统计。
- 第 10 条的短标识用 `CL / GM / GP / DS`。

## 接口（必须严格遵守）
- 不改任何后端接口和 `/api/runs` 的用法；`window.orchDesk`、元素 id 不改（测试会查）。

## 设计规范
- 遵守 `D:/Agents/skills/` 里的：design-film §8、design-ui、design-motion、design-typography；对照 `D:/Agents/skills/design/review-checklist.md`

## 不要做
- 不要改 `orch.py`、`desktop.py`、`tests/`、`assets/`
- 不加外链；最粗字重 500；动画只动 transform / opacity

## 验收标准
- [ ] `python -m unittest tests.test_glass_ui tests.test_dashboard tests.test_desktop_shell -v` 全部通过（沙箱跑不了就写进回执）
- [ ] 回执 notes 里按 6~16、A、B 逐条写「已改 / 怎么改的」

## 相关文件
- `reviews/2026-11-30-avatars-gemini.md` 第 6~16 条
- `dashboard.html`
