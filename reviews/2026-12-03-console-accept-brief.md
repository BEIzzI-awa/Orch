# 验收：Claude 指挥席的交互和文案（Gemini）

只读审查，不要改任何文件。

## 看什么
- `dashboard.html`：左翼指挥席（`#commander-pane`）、`?view=commander` 独立小窗视图、顶栏按钮、快捷条、状态条、Claude 角色联动（倾听 / 回应中 / 等你确认 / 派活进度条 / 长回复完成）、空状态和报错卡、`指挥台设置…` 弹窗、退出确认、网页副屏里的指挥席。
- `desktop.py`：托盘「等你确认」的悬停文案和通知、托盘菜单新增项。
- 实机截图结论（Claude 已看过）：指挥席正常停靠在 Claude 角色舱右侧，里面跑着真的 Claude Code；窗口较窄时右侧两位角色收成顶部徽标。

## 对照
- 定稿：`plans/2026-12-03-claude-console-final.md` §3、§4
- 你的方案：`plans/20261203-1008-gemini.md` 要点 3~6（文案应与要点 5 一致，改得更好的请说明）
- `D:/Agents/skills/design/review-checklist.md`、`design-copywriting`、`design-motion`

## 输出（Markdown）
1. 第一行 `VERDICT: PASS` 或 `VERDICT: FIX`
2. 逐条：位置（文件 + 可搜索的原文）→ 问题 → 改成什么（文案给成品）→ 严重程度（高/中/低）
