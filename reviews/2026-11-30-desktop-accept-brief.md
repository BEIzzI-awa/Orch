# 验收：桌面版的交互和文案（Gemini）

请只读审查，不要改任何文件。

## 看什么
- `dashboard.html`：新加的项目胶囊、Ctrl+K 项目面板、副屏胶囊和浮层、图钉、跟随与锁定提示、欢迎页、初始化确认卡、关闭偏好弹窗、退出确认、环境体检条、各种错误和空状态。
- `desktop.py`：托盘菜单文字、三种系统通知的标题和正文、WebView2 缺失时的降级文案。

## 对照
- 定稿规范：`plans/2026-11-29-desktop-final.md` §4、§5（这次不做雷达条、拖放、开机自启）
- 你自己写的文案表：`plans/20261129-2342-gemini.md` §2.3
- 设计规范：`D:/Agents/skills/design/review-checklist.md`、`design-copywriting`

## 输出（Markdown）
1. 第一行写 `VERDICT: PASS` 或 `VERDICT: FIX`
2. 逐条列问题：位置（文件 + 搜索得到的原文）→ 问题 → 改成什么（直接给成品文案）→ 严重程度（高/中/低）
3. 文案和你的表不一致、但改得更好的，也说一声，避免误改回去
