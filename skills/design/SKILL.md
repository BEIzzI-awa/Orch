---
name: design
description: 设计审美总入口（所有 agent 共用）。做界面、网页、看板、视觉、动效、视频、动画、图表或面向用户的文案前先读：审美立场、按场景该读哪几个 design-* skill、tokens.css 变量、验收清单。
---

# 设计审美 skills · 入口

> 做**界面、视觉、动效、视频、图表、面向用户的文案**之前，先读这一页，再按下面的索引读相关 skill。
> 规则后标「经验值」的是业内常用的起点，不是硬性标准，有理由可以调整。

---

## 审美立场

**平时不抢戏，该抢时只抢一次。**

- **收**：看板、日志、表单、数据、正文。中性灰阶、一个强调色、严格网格、几乎不动。（Rams · Müller-Brockmann · Vignelli · Linear / Vercel）
- **放**：片头、首屏、角色登场、任务完成的一刻。一个核心意象、2~3 种高对比色、卡节拍的大字。（Saul Bass · Paula Scher · 新海诚）
- **留**：平时压住饱和、动效和音量，把它们留给一两个高潮；没有停顿，就没有冲击。（Pixar 色彩脚本 · 宫崎骏的「間」）

拿不准的时候，再安静一点。

---

## 场景路由：先判断你在做哪一类

| 你在做 | 站队 | 先读 |
|---|---|---|
| 看板、开发工具、后台、日志 | 收 · 高密度 | `design-ui` → `design-typography` → `design-motion` |
| 宣传页、落地页、首屏 | 首屏放，正文收 | `design-foundations` → `design-ui` → `design-copywriting` |
| 短视频、片头、用代码渲染的动画 | 放 · 有节奏 | `design-film` → `design-motion` → `design-typography` |
| 带立绘/角色的界面、AVG | 氛围层放，阅读层收 | `design-film`（AVG 一节）→ `design-ui` |
| 数据图表、报告里的图 | 收 · 诚实 | `design-dataviz` |
| 长文档、方案、README、文案 | 收 · 直接 | `design-copywriting` → `design-typography` |

## 索引

| 文件 | 内容 |
|---|---|
| [design-foundations](../design-foundations/SKILL.md) | 所有大师的共识、四个判断问题、分歧时听谁、配色与设计样板 |
| [design-typography](../design-typography/SKILL.md) | 字号/行高/行长/字距硬规则，中西文混排 |
| [design-ui](../design-ui/SKILL.md) | 间距、网格和断点、颜色（OKLCH）、暗色模式、圆角阴影、交互状态、键盘与焦点 |
| [design-motion](../design-motion/SKILL.md) | 界面动效时长和曲线、动画十二法则、动态排版 |
| [design-film](../design-film/SKILL.md) | 分镜与剪辑、色彩脚本、二次元光影、AVG 界面 |
| [design-dataviz](../design-dataviz/SKILL.md) | 选图、配色、标注、图表动画、做减法 |
| [design-copywriting](../design-copywriting/SKILL.md) | 文案语气、标题、按钮、报错、空状态 |
| [tokens.css](tokens.css) | 上面的规则能写成变量的都在这里；新页面直接引入或复制 |
| [review-checklist](review-checklist.md) | 验收清单：设计验收时逐条对照 |
| [masters](masters.md) | 大师档案速查：每人一句话 + 能学什么 + 原始资料链接 |

## 三条用法约定

1. **在任务中写明适用的 skill**，例如「视觉遵守 design-ui 和 design-motion，变量取自 [tokens.css](tokens.css)」。
2. **偏离规范要说明**：在方案或回执里写一句「偏离了 X，因为 Y」。没说明的偏离在验收时按问题处理。
3. **规范可以改**：记录改动与理由，方便协作者更新各处的用法。
