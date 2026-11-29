# 验收：玻璃看板 + 四位角色（Gemini）

只读审查，不要改任何文件。

## 看什么
1. 16 张立绘：`assets/characters/raw/aligned-sheet.png`（行：Claude / Gemini / ChatGPT / DeepSeek；列：空闲 / 工作中 / 已完成 / 失败）。请打开看图：
   每张的表情、动作是否符合定稿 `plans/2026-11-30-avatars-final.md` §1 的设计和你方案里的角色性格；四张之间切换会不会突兀；哪几张建议重画（说清楚改什么）。
2. `dashboard.html`：角色舱、名牌、16 句台词气泡、清空历史的菜单 / 弹窗 / 撤销提示、玻璃和字体的写法。
   对照定稿 §4 和你自己的方案 `plans/20261130-0101-gemini.md` 要点 1、2、3.3、5、6。
3. 已知问题（不用再报）：960~1199px 档顶栏文字被挤成两行；不同角色的眼睛高度差几个百分点。

## 对照
- `D:/Agents/skills/design/review-checklist.md`、`design-film` §8、`design-copywriting`

## 输出（Markdown）
1. 第一行 `VERDICT: PASS` 或 `VERDICT: FIX`
2. 逐条：位置 → 问题 → 改成什么（文案直接给成品；重画给出要改的 prompt 片段）→ 严重程度（高/中/低）
