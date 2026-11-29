# 复验：共享设计 skills（修订版）

> 复验范围：`skills/` 下全部 11 个文件（含新增的 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css)），对照上一轮验收意见 [2026-11-25-skills-gemini.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/reviews/2026-11-25-skills-gemini.md)。

总体评价：上一轮提出的所有问题几乎全部落地，文档之间的口径已经高度收敛，新增的 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css) 变量名与各 `SKILL.md` 中的引用 100% 对应。但在新引入的 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css) 与个别修订句中，仍有 3 处具体的数值/规则小漏洞，修完即可定稿。

---

## 1. 上一轮意见逐条核对

### 一、蒸馏丢掉的重要规则（8 条）

| # | 上一轮意见 | 状态 | 核对依据 |
|---|---|---|---|
| 1 | 响应时间与等待反馈三档红线（`<400ms` / `>1s` / `>10s`） | **已修** | [ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L93-L97)（§9 响应时限、§11 判定句 #7）及 [review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L28) |
| 2 | 禁止仅靠颜色传达状态（无障碍底线） | **已修** | [foundations/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/foundations/SKILL.md#L16)、[ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L52)（及 §11 #6）、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L24) |
| 3 | 导航/选项上限、渐进披露与破坏性操作权重约束 | **已修** | [ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L104-L111) 及 [review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L30) |
| 4 | 竖屏 9:16 平台安全区（上下 15%）与移动端字幕最小字号（`≥ 32px`） | **已修** | [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L104-L105)、[film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L109)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L49)（另见第 2 节关于「1080 宽画面」的小笔误） |
| 5 | 严禁 `transition: all`、`transform-origin` 绑定触发源、Tooltip 同组二次 0ms | **已修** | [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L24) & [L58-L59](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L58-L59)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L36-L37) |
| 6 | 剪辑 30° 法则 | **已修** | [film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L37) & [L116](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L116)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L46) |
| 7 | 中文全角标点与相邻西文/数字之间不额外加空格 | **已修** | [typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L86)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L18) |
| 8 | 暗色模式媒体降亮（`filter: brightness(.9)`）与响应式大字号重排不截断 | **已修** | [ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L29) & [L62](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L62)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L31) |

### 二、事实或数字错误（8 条）

| # | 上一轮意见 | 状态 | 核对依据 |
|---|---|---|---|
| 1 | `typography` 阶梯移除 `13`，单列高密度例外且不与 `14` 同屏 | **已修** | [typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L23-L24) & [L93](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L93)、[tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L23-L27)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L15) |
| 2 | `motion` `(0.2, 0, 0, 1)` 改标 `M3 standard`，内置曲线仅作回退 | **已修** | [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L43-L49)、[tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L136) |
| 3 | `ui-system` 暗底冷色倾向改用 OKLCH 彩度与色相范围，与二次元色相偏移分开 | **已修** | [ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L44) |
| 4 | `typography` / `review-checklist` 区分 `tabular-nums` 适用场景，不绝对化为「所有数字等宽」 | **已修** | [typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L65-L66) & [L95](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L95)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L17) |
| 5 | `film-and-anime` 拆清桌面 AVG（22~35 字/行）与短视频台词（≤ 22 字/行） | **已修** | [film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L87-L89) |
| 6 | `film-and-anime` / `review-checklist` 明确默认硬切、黑场可用于大幕切换与片尾 | **已修** | [film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L41-L46) & [L115](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L115)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L45) |
| 7 | `motion` §5 说明取十二法则中最相关的 10 条 | **已修** | [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L67-L69) |
| 8 | `masters.md` 精确标注视频链接仅读摘要、书目/笔记为二手、修正 APCA 出处 | **已修** | [masters.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/masters.md#L4) & [L61](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/masters.md#L61) |

### 三、跨 skill 互相矛盾（7 条）

| # | 上一轮意见 | 状态 | 核对依据 |
|---|---|---|---|
| 1 | 看板正文字号下限冲突（14px vs 13px） | **已修** | [foundations/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/foundations/SKILL.md#L16)、[typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L26)、[ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L79) 口径已统一 |
| 2 | 间距 4 的倍数 vs `6~8` | **已修** | [ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L13-L16) 统一为 `8（很紧凑时 4）`，`6` 明确进黑名单 |
| 3 | 高频操作动效时长冲突 | **已修** | [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L18-L19) & [L117](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L117)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L34) 拆清为「命令面板/Tab/高频列表 0ms，普通 hover ≤ 150ms」 |
| 4 | 中文行高冲突（≥1.6 vs AVG 1.4~1.5） | **已修** | [typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L33-L35)、[film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L86)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L16) 统一为长文 ≥ 1.6、界面/表格/AVG 1.5~1.6（注：`tokens.css` 的 `--leading-ui` 与此有新偏差，见第 2 节） |
| 5 | 颜色系统命名统一、补 `--info`、主按钮独立于 agent 色 | **部分修** | 文档侧已补全 `--info`、统一 `--bg/--panel/--card/--overlay` 并规定主按钮用 `--accent` 不借用 agent 色；但 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L89) 给 `--accent` 选的 `#5B8DEF`（HSL `219.7°`）与 `--agent-gemini` `#6E9BFF`（HSL `221.4°`）色相只差 **1.7°**，视觉上几乎同色，仍会与 Gemini 身份色撞车 |
| 6 | 图表「只高亮结论」vs「按 agent 上色」 | **已修** | [dataviz/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/dataviz/SKILL.md#L44-L47) & [L70](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/dataviz/SKILL.md#L70)、[review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L54) 拆清了「讲结论的图」与「监控图」 |
| 7 | 三处视频文字字数规范标清载体 | **已修** | [typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L45-L48) 已按普通旁白 / 动态标题 / AVG 对话框拆分并交叉引用 |

### 四、写得太虚的条目改写（7 条）与入口页「审美立场」

- **7 条抽象规则改写**：全部 **已修**（视觉重心 1.25× / `translateY(-4%)`、OKLCH 10 级具体参数、浅色两段式阴影、西文 `size-adjust`、轻重元素时长与弹簧 mass/stiffness、代码合成 5 层后期参数、40% 留白三项微细节均已落地为可执行数值）。
- **入口页「审美立场」润色**：**已修**（[skills/README.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/README.md#L8-L16) 融合了「平时不抢戏，该抢时只抢一次」与「收 / 放 / 留」结构，利落且有记忆点）。

---

## 2. 修订后引入的新矛盾或错误（重点核对 `tokens.css`）

首先确认：**各 `SKILL.md` 中提到的所有 CSS 变量名在 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css) 中全部存在**，没有拼写不一致或漏定义的变量名。

但逐项核对数值与规则后，发现以下 **4 处实际偏差 / 隐患**（含 1 处明确的代码逻辑 bug）：

1. **`tokens.css` 的 `prefers-reduced-motion` 漏改 `--dur-exit-*`（明确 bug）**
   - [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L130-L133) 定义了 `--dur-exit-2: 160ms`、`--dur-exit-3: 240ms`、`--dur-exit-4: 300ms`。
   - [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L194-L201) 的 `@media (prefers-reduced-motion: reduce)` 只把 `--dur-2/3/4` 压到 `150ms`，**遗漏了 `--dur-exit-2/3/4`**。
   - 结果：开启减弱动效后，弹窗/转场的离场时长（`240ms / 300ms`）既超过 [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L22) 的 `150ms` 淡入淡出上限，又**比进场（150ms）更慢**，直接违背 [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L38) 与 [review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L35) 的「离场比进场快」。

2. **`tokens.css` 的 `--leading-ui: 1.45` 与中文界面行高规范打架**
   - [typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L34) 与 [review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L16) 规定：中文界面正文 / 紧凑表格行高为 **`1.5~1.6`（验收底线 `≥ 1.5`）**；只有西文界面允许 `1.4~1.5`。
   - 但 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L41-L42) 把 `--leading-ui` 设为 `1.45`（注释写「界面正文、西文」），另设 `--leading-avg: 1.55`（注释写「AVG 对话框、紧凑中文」）。本项目界面以中文为主，执行者按直觉给中文看板正文/表格写 `line-height: var(--leading-ui)` 会直接跌破 `1.5` 被验收判 `✗`。

3. **`tokens.css` 暗色下的 `--accent` 与 `--agent-gemini` 撞色，且 `--line-interactive` 在 `--overlay` 上对比度略低于 3:1**
   - `--accent: #5B8DEF`（H `219.7°`, S `82%`, L `65%`）与 `--agent-gemini: #6E9BFF`（H `221.4°`, S `100%`, L `72%`）色相仅差 **1.7°**，与 [foundations/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/foundations/SKILL.md#L46) / [ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L41)「主按钮不借用任何一个 agent 颜色」的隔离意图相悖。
   - 按 WCAG 相对亮度实测：`--line-interactive: #5C6B82` 对 `--card: #171C27` 为 `3.15:1`（达标），但对弹窗/浮层底 `--overlay: #1D2431` 为 **`2.88:1`**（略低于 WCAG 1.4.11 的 `3:1`）。若弹窗里的输入框使用 `--line-interactive`，会轻微不达标。

4. **两处次要文字/数值微小偏差（不构成严重冲突，可顺手对齐）**
   - [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L104)：`字号（1080 宽画面）：竖屏 9:16 ≥ 32px，横屏 ≥ 24px`——横屏 1080p 是 `1920` 宽 × `1080` 高，不是「1080 宽画面」，应写成「（1080p 画面）」。
   - [typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L16-L17) 的默认字体栈比 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L13-L14) 少了 `"Microsoft YaHei"` 和等宽栈里的中文回退 `"PingFang SC", "Microsoft YaHei UI"`（`tokens.css` 的版本更完整，建议让 `typography` 与之一致）。

---

## 3. 仍值得改的地方（3 条）

1. **修复 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L194-L201) 的 `prefers-reduced-motion` 块**：补充 `--dur-exit-2: 120ms; --dur-exit-3: 120ms; --dur-exit-4: 120ms;`（或统压至 `≤ 120ms`），保证减动效模式下离场仍短于进场且不超过 `150ms`。
2. **理顺 [tokens.css](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/tokens.css#L41-L42) 的行高变量**：把 `--leading-ui` 改为 `1.55`（直接满足中文界面正文/表格/AVG 的 `1.5~1.6` 规范），西文紧凑需要另设 `--leading-latin: 1.45`（或明示 `--leading-ui-en: 1.45`），避免中文界面默认引用 `--leading-ui` 踩坑。
3. **拉开暗色 `--accent` 与 `--agent-gemini` 的视觉区分，并微调 `--line-interactive`（顺手改掉 `motion` §8「1080 宽画面」笔误）**：
   - 多 agent 暗色界面中，将 `--accent` 改为中性反白高亮（如 `#E8E6E1` 配 `--accent-text: #0D0F14`，类似 Linear/Vercel 风格）或选一个与橙 `#E07A55` / 蓝 `#6E9BFF` / 青 `#3FC8B4` 色相明确错开的品牌强调色；
   - 将暗色 `--line-interactive` 从 `#5C6B82` 略提亮到 `#64748B`（对 `--card` `3.56:1`，对 `--overlay` `3.25:1`，同时覆盖卡片与弹窗）；
   - 将 [motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L104) 的「（1080 宽画面）」改为「（1080p 画面）」。

VERDICT: NEEDS_FIX
