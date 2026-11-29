# 调研 R3：数字产品 · UI · 交互 · 动效 · 数据可视化

## 0. 调研说明

- 抓取时间：2026-11。官方文档、品牌页、作者原文优先；JS 渲染页通过 `r.jina.ai` 读取正文。
- 视频只读了官方简介/文字稿，未逐帧观看，正文中标注「来源类型：视频简介」。
- 少数广泛流传但本次未逐字核对的数值，标注「[未逐条核对]」；凭印象的标注「[未验证]」。
- 本报告只做调研，没有改动仓库任何文件。

---

## 一、设计系统与规范

### 1. Apple Human Interface Guidelines

**定位**：Apple 官方跨平台设计规范，是「平台原生感」和「克制的高级感」最完整的公开教材；强项是层级、留白、排版与动效的**意图性**。

**代表作**
- Human Interface Guidelines（1987 初版，2022 起重构为现代文档站）：https://developer.apple.com/design/human-interface-guidelines/
- San Francisco / SF Pro 可变字体（2015 起）：https://developer.apple.com/fonts/
- SF Symbols（2019）：https://developer.apple.com/design/human-interface-guidelines/sf-symbols
- Liquid Glass 材质（2025，WWDC25）：https://developer.apple.com/videos/play/wwdc2025/356
- Dynamic Type（2015 起，随系统字号缩放）：https://developer.apple.com/design/human-interface-guidelines/typography

**核心原则（可执行）**
1. **按阅读顺序排重要性**：重要内容放上方与起始边（LTR 为左）；缩进表示从属，对齐表示同类——这两条不要用反。
2. **分组优先用负空间**，其次容器形状，最后才是分隔线；能用留白说清的关系不要画线。
3. **渐进披露**：首屏只放当前决策需要的信息，其余收进 disclosure、菜单、下一层视图或可滚动区。
4. **控件与内容分离**：控件要有独立材质/边缘效果（Liquid Glass、scroll edge effect），不要让按钮长得像内容。
5. **字号硬线**：iOS/iPadOS 正文默认 17pt、最小 11pt；macOS 13/10；tvOS 29/23；visionOS 17/12；watchOS 16/12。低于最小值的字不要出现。
6. **触控目标**：iOS/iPadOS 默认 44×44pt，最小 28×28pt；有 bezel 的控件周围留约 12pt，无 bezel 约 24pt。
7. **大字号必须重排**，不是等比放大：横排改竖排、行高变高、列数减少、不截断关键文本。
8. **动效三条件**：有目的、可关闭、简短精确；高频交互不加动画；不要让人等动画播完才能操作。
9. **降低动态**（Reduce Motion）：收紧弹簧、手势直接跟手、x/y/z 位移改淡入淡出、避免进出 blur。
10. **对比度**：≤17pt 文本 4.5:1；≥18pt 或粗体 3:1（HIG 采用 WCAG AA 口径）。

**反面清单**
- 小字用 Ultralight/Thin/Light（HIG 明确不推荐）。
- 一个界面混 3 种以上字体。
- 把动画当作唯一的信息通道（必须同时有文字/触觉/声音）。
- 自定义多指手势替代系统手势。
- 自动消失的提示（对认知/辅助技术用户不友好）。
- 用「高级灰」把正文压到 4.5:1 以下。

**落到产出**
- ① 网页/看板：先定「一屏一个主任务」，其余渐进披露；表格行高与点击区按 44pt 思路放大到 40–44px。
- ② 短视频/动画：每个动效写一句「它解释了什么」，写不出就删；高频操作只保留 100–150ms 的状态反馈。
- ③ 文档/文案：标题—正文—注释三级足够，靠字重和颜色分层，不靠不断加字号。

**教程 / 视频 / 演讲**
- *Get to know the new design system*（WWDC25，视频简介）：https://developer.apple.com/videos/play/wwdc2025/356 — 要点：① 新系统重塑界面与内容的关系；② 跨设备、跨输入方式保持一致；③ 强调动态、和谐、可适应。
- *Essential Design Principles*（WWDC17 Session 802，视频简介）：https://developer.apple.com/videos/play/wwdc2017/802 — 要点：① 设计原则服务于安全、意义、成就、美感；② 让界面「受欢迎、可理解、有力量、令人满足」；③ 原则要能指导取舍，不是口号。
- *Layout*（官方文档）：https://developer.apple.com/design/human-interface-guidelines/layout — 要点：① 用 size class 而非设备型号做布局决策；② 安全区不可侵犯；③ tvOS 安全区 60/80pt。

**来源（实际打开）**
https://developer.apple.com/design/human-interface-guidelines/ ・ https://developer.apple.com/design/human-interface-guidelines/layout ・ https://developer.apple.com/design/human-interface-guidelines/typography ・ https://developer.apple.com/design/human-interface-guidelines/motion ・ https://developer.apple.com/design/human-interface-guidelines/accessibility ・ https://developer.apple.com/tutorials/data/design/human-interface-guidelines/layout.json

---

### 2. Google Material Design 3

**定位**：目前**token 化最彻底**的设计系统：颜色有角色、动效有时长/曲线 token、字体有 30 个样式 token。它最值得抄的不是视觉，而是「把设计决策变成可计算的变量」。

**代表作**
- Material Design（2014）→ Material You / M3（2021）→ M3 Expressive（2025）
- Dynamic Color（2021，从壁纸取色生成整套可访问配色）
- M3 type scale（15 baseline + 15 emphasized）
- M3 motion tokens（duration + easing）
- Material Theme Builder（Figma 插件）

**核心原则（可执行）**
1. **字阶用 Major Second（1.125），基准 14**；15 个 baseline 样式：
   - Display：57/64、45/52、36/44
   - Headline：32/40、28/36、24/32
   - Title：22/28、16/24、14/20
   - Body：16/24、14/20、12/16
   - Label：14/20、12/16、11/16
   （格式：字号/行高，单位 px/sp）
2. **不要 15 个全用**：一个产品选 5–8 个样式就够；省下的层级用颜色和字重补。
3. **颜色用角色，不用色值**：26+ roles（primary / on-primary / primary-container / surface / surface-variant / outline…），组件只引用角色。
4. **Dynamic Color 的底线**：一个源色 → 算法生成整套 light/dark/三档对比度配色；语义色（错误、警告）允许固定不参与动态。
5. **表面用 tone，不绑 elevation**：light 默认 surface tone 98、neutral chroma 6；dark 表面整体压暗；层级靠 tone 差，不靠投影。
6. **动效 token**：
   - duration：short 50/100/150/200，medium 250/300/350/400，long 450/500/550/600，extra-long 700/800/900/1000（ms）
   - easing：emphasized `cubic-bezier(0.2, 0, 0, 1)`；emphasized-decelerate `(0.05, 0.7, 0.1, 1)`；emphasized-accelerate `(0.3, 0, 0.8, 0.15)`；standard `(0.2, 0, 0, 1)`
7. **成对使用**（官方推荐默认值）：
   | 场景 | easing | duration |
   |---|---|---|
   | 起止都在屏内 | Emphasized | 500ms |
   | 进场 | Emphasized decelerate | 400ms |
   | 永久离场 | Emphasized accelerate | 200ms |
   | 通用起止 | Standard | 300ms |
   | 标准进场 | Standard decelerate | 250ms |
   | 标准离场 | Standard accelerate | 200ms |
8. **时长按面积和进出定**：小面积 200ms、大面积 500ms；进场比离场长（进场 500 / 离场 200）。
9. **形状阶梯**：none 0、xs 4、sm 8、md 12、lg 16、xl 28、full 999（px），一个产品只用 2–3 档。

**反面清单**
- 把 15 个字号全排上（必然出现 13/15 这种差 2px 的无意义层级）。
- 手动挑色破坏角色对比（M3 的价值就在算法保证可访问）。
- 用阴影表达层级（M3 已改为 tone-based surface）。
- 所有转场都 500ms（只该给大面积/强调转场）。
- 每个 hover 都加动效。

**落到产出**
- ① 网页/看板：颜色先建「角色表」再写组件；暗色模式只换 token，不写两套 CSS。
- ② 短视频/动画：直接借用它的时长/曲线表，尤其「进场 400–500ms、离场 200ms」这条节奏。
- ③ 文档/文案：标题用 Title/Headline 档，正文只用 Body M/L 两档，注释用 Label。

**教程 / 视频 / 演讲**
- *Easing and duration – Applying*（官方文档）：https://m3.material.io/styles/motion/easing-and-duration/applying-easing-and-duration — 要点：① 给出 6 组缓动/时长配对；② 离场必须比进场快；③ 时长随转场面积缩放。
- *Color system*（官方文档）：https://m3.material.io/styles/color/system/overview — 要点：① 26+ 角色映射到组件；② 动态色保证对比度；③ 三档对比度（standard/medium/high）。
- *Type scale tokens*（官方文档）：https://m3.material.io/styles/typography/type-scale-tokens — 要点：① 1.125 音阶、基准 14；② baseline 与 emphasized 配对使用；③ 字体分 brand/plain 两套。

**来源（实际打开）**
https://m3.material.io/styles/typography/type-scale-tokens ・ https://m3.material.io/styles/color/system/overview ・ https://m3.material.io/styles/motion/easing-and-duration/applying-easing-and-duration ・ https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-sys-motion.scss

---

### 3. IBM Carbon

**定位**：企业级、数据密集界面的最佳参照。它把「8px 网格 + 2x 逻辑 + 双字阶（productive/expressive）」做成了可执行的工程规范。

**代表作**
- Carbon Design System（2018 开源）
- IBM 2x Grid
- IBM Plex（2017，Sans/Serif/Mono）
- Carbon Charts（含 sparkline、bullet、gauge 等企业图表）
- Carbon for AI（2024）

**核心原则（可执行）**
1. **8px mini unit 是唯一几何单位**：列宽、行高、margin、padding 全是 8 的倍数（细节可用 2/4）。
2. **2x 逻辑**：流动网格靠「除 2」分列，固定网格靠「乘 2」铺砖；断点处两者对齐。
3. **断点固定**：320 / 672 / 1056 / 1312 / 1584 px；列数 4 / 8 / 16 / 16 / 16；margin 0 / 16 / 16 / 16 / 24；padding 全断点 16。
4. **间距阶梯**：2、4、8、12、16、24、32、40、48、64、80、96、160 px。
5. **类型阶梯从 12px 起算**：12、14、16、18、20、24、28、32、36、42、48、54、60、68、76、84、92 px；公式 `Xn = Xn-1 + (INT[(n-2)/4]+1)*2`。
6. **双字阶**：productive（`-01`，产品内，紧凑）与 expressive（`-02`，营销/编辑，断点响应式放大）。
7. **正文保持中性色**，蓝色只给主操作和链接；颜色不做装饰。
8. **字重只用 300/400/600**；Semibold 给区块标题，不用于长文。

**反面清单**
- 自创 13px、18.5px 这类破坏网格的值。
- 把 expressive 字阶用进数据表格。
- 正文使用品牌色/彩色。
- 用插画和装饰挤占数据区。
- 每个卡片都加边框（Carbon 用背景与间距分层）。

**落到产出**
- ① 网页/看板：先画 8px 基线，再排组件；表格密度用行高与 padding 调节，不用缩小字号。
- ② 短视频/动画：用它的「productive/expressive」区分信息型动画与品牌型动画，前者短、后者可长。
- ③ 文档/文案：正文 16px、行高 1.5；标题 24/32；表格数字右对齐。

**教程 / 视频 / 演讲**
- *2x Grid*（官方文档）：https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/overview — 要点：① 8px mini unit；② 流动/固定/混合三种网格；③ 断点表齐全。
- *Spacing*（官方文档）：https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview — 要点：① 间距表达关系与层级；② 不要偏离 scale；③ 用 stack 统一 gap。
- *Typography*（官方文档）：https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview — 要点：① IBM Plex；② 单一公式生成字阶；③ productive/expressive 双轨。

**来源（实际打开）**
https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/overview ・ https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview ・ https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview ・ https://www.carbondesignsystem.com/building-blocks/data-visualization/simple-charts

---

### 4. 三个补充参照（只取最有用的部分）

**GitHub Primer**
- 定位：开发者工具的事实标准；最值得学的是「primitives → semantic tokens」两层命名，以及 light/dark/high-contrast 三套主题。
- 可用规则：间距以 4px 为基（`space-1 = 4px`）；颜色只引用语义 token（`fg.default` / `bg.muted` / `border.default`）；代码/数字用 mono。
- 来源：https://primer.style/ [未逐页核对]

**Radix / shadcn**
- 定位：无样式可访问原语 + 复制到项目里的组件源码；dashboard 类产品落地最快。
- 可用规则：Radix Colors 的 **12 步色阶角色固定**——1–2 页面背景、3–5 组件背景、6–8 边框、9–10 实心色块、11–12 文本；组件用 CSS 变量，暗色模式只换变量。
- 来源：https://www.radix-ui.com/colors [未逐页核对] ・ https://ui.shadcn.com/ [未逐页核对]

**Shopify Polaris**
- 定位：电商后台；强项是「内容规范」（按钮文案、错误信息、空状态）与 4px 网格。
- 可用规则：破坏性操作必须二次确认；空状态必须包含「下一步做什么」；表单错误就近显示。
- 来源：https://polaris.shopify.com/ [未逐页核对]

---

## 二、人物与方法论

### 5. Refactoring UI（Adam Wathan & Steve Schoger）

**定位**：把「审美」拆成**可复制的战术**，是开发者转向 UI 设计最有效的一本书；Tailwind 的设计尺度基本就是这本书的工程化。

**代表作**
- *Refactoring UI*（2018，50 章）：https://refactoringui.com/
- *7 Practical Tips for Cheating at Design*（2018）：https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886
- Tailwind CSS（2019 起，Wathan）
- Steve Schoger 的 UI tips 系列（Twitter/X）

**核心原则（可执行）**
1. **间距/尺寸体系**：4px 基准，常用 4、8、12、16、24、32、48、64；组件内 4–16，区块间 32–64。
2. **类型阶梯**：12、14、16、18、20、24、30、36、48、60、72；正文 16，行高 1.5；大标题行高 1.1–1.2。
3. **行宽 45–75 字符**（约 20–35em）；超过就加 max-width，不要靠拉宽窗口。
4. **层级不靠字号**：2–3 个文本色 + 2 个字重（400/500 与 600/700）足够；小字不要低于 400 字重。
5. **每个颜色做 8–10 个 shade**（50–900），不要临时调色；灰色要带一点色相（冷灰/暖灰）。
6. **阴影两段式**：一层大而软 + 一层小而紧，且必须有 Y 偏移；例：`0 1px 2px rgba(0,0,0,.06), 0 1px 3px rgba(0,0,0,.1)`。
7. **少用边框**：优先用阴影、相邻背景色差、加大间距来分隔。
8. **按钮按层级不按语义**：一页一个 primary（实心高对比），其余 secondary（描边/低对比底）、tertiary（链接样式）；破坏性操作只有它是主操作时才用大红。
9. **空状态要设计**：说明这是什么、为什么空、下一步点哪里。

**反面清单**
- 纯黑 `#000` 正文（用近黑，如 `#1a1a1a`）。
- 彩色背景上用灰字（应降低白字透明度或取同色相深色）。
- 把 16–24px 画的小图标放大 3–4 倍当插画。
- 每个按钮都给背景色。
- `transition: all`。
- 用「尺寸」解决所有层级问题。

**落到产出**
- ① 网页/看板：先定 4/8 间距尺和 8 个字号，再写页面；卡片分隔先试「去边框」。
- ② 短视频/动画：阴影/边框的克制同样适用，字幕条不要用重描边，用半透明底 + 轻阴影。
- ③ 文档/文案：二级标题用字重而非加大字号；正文 16px/1.6，行宽 65ch。

**教程 / 视频 / 演讲**
- *Refactoring UI* 官网目录（书）：https://refactoringui.com/ — 要点：① 先功能后布局；② 限制选择（limit your choices）；③ 用「去边框/加留白/两段阴影」这类战术。
- *7 Practical Tips*（文章）：https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886 — 要点：① 用颜色和字重代替字号；② 阴影加 Y 偏移；③ 按钮按层级设计。

**来源（实际打开）**
https://refactoringui.com/ ・ https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886

---

### 6. Edward Tufte

**定位**：统计图形批评的奠基人；他定的「数据墨水比 / chartjunk / 小多图」至今是图表设计的第一性原理。

**代表作**
- *The Visual Display of Quantitative Information*（1983 / 2nd ed. 2001）：https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/
- *Envisioning Information*（1990）：https://www.edwardtufte.com/book/envisioning-information/
- *Visual Explanations*（1996）
- *Beautiful Evidence*（2006，提出 sparkline）
- *The Cognitive Style of PowerPoint*（2003）

**核心原则（可执行）**
1. **数据墨水比 = 数据墨水 / 总墨水**，目标是趋近 1；每一笔不承载数据的墨水都要问「删掉会损失什么」。
2. **消灭 chartjunk**：3D、渐变背景、装饰网格、图标化柱子、阴影、花体字一律删。
3. **高数据密度**：在单位面积放更多数据，而不是更少；小而密的图往往比大而空的图更可读。
4. **小多图（small multiples）**：同一模板、同一尺度、按序重复，让读者自己看出趋势与异常。
5. **图形完整性**：lie factor = 图形尺寸变化 / 数据变化，应接近 1；**柱状图必须从 0 开始**，折线图可以不从 0（但要在标题/标注里说清）。
6. **直接标注**：标签放在数据旁边，少用图例和编号；图例迫使眼睛往返。
7. **图表是论证**：标题写结论，注释写「为什么」，箭头指向关键点。
8. **少即是多，但不是空**：删装饰，不删数据；一页可以放多图，只要每张都在说话。

**反面清单**
- 3D 柱/饼、透视、阴影。
- 双 Y 轴（除非两个量纲关系被明确论证）。
- 彩虹色板、无意义的渐变。
- 用面积/体积编码一维数值（会平方/立方失真）。
- 把 dashboard 做成「仪表盘贴纸墙」。

**落到产出**
- ① 网页/看板：每张图先写一句「读者应该带走什么」，再选图型；去掉外框、背景、纵向网格线。
- ② 短视频/动画：图表动画只做「生长/擦除」以引导注意力，不做弹跳和 3D 旋转。
- ③ 文档/文案：图题写结论（「Q3 转化率回升 2.1pt」），不写「Q3 转化率图」。

**教程 / 视频 / 演讲**
- *Books and Essays*（官网）：https://www.edwardtufte.com/books/ — 要点：① 五本书覆盖数据图形/信息密度/证据叙事；② 强调「graphical integrity」；③ 小多图与 sparkline 是核心工具。
- *VDQI* 书籍页（官网）：https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/ — 要点：① 数据墨水比；② 图形欺骗的检测；③ 高分辨率显示与小多图。
- *Chartjunk*（维基百科，二手整理）：https://en.wikipedia.org/wiki/Chartjunk — 要点：① chartjunk 的原始定义与例子；② 装饰会削弱可信度；③ 后续研究对「装饰增强记忆」的反驳/补充。

**来源（实际打开）**
https://www.edwardtufte.com/books/ ・ https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/ ・ https://en.wikipedia.org/wiki/Chartjunk

---

### 7. Don Norman

**定位**：认知科学家、「以人为中心设计」的命名者；他给的是**诊断界面为什么让人困惑**的词汇表（示能、意符、映射、反馈、概念模型、两个海湾）。

**代表作**
- *The Design of Everyday Things*（1988；修订版 2013）：https://en.wikipedia.org/wiki/The_Design_of_Everyday_Things
- *Emotional Design*（2004）
- *Living with Complexity*（2010）
- *Design for a Better World*（2023）
- jnd.org 随笔与 NN/g（与 Jakob Nielsen 共同创立）

**核心原则（可执行）**
1. **可见性**：系统状态和「现在能做什么」必须一眼可见；隐藏功能等于不存在。
2. **示能 + 意符**：物体「能做什么」是示能，「看起来能做什么」是意符；可点击的东西必须有可点击的视觉信号，不能只靠 hover。
3. **映射**：控制与结果在空间/逻辑上对应（上下对应上下、左对应左）。
4. **反馈**：每个动作立即有反馈；>1s 给 loading，>10s 给进度 + 可取消。
5. **概念模型**：界面要能让人形成「系统怎么运作」的正确心智模型；隐喻要一致。
6. **约束**：用限制防止错误（禁用、约束输入、不可逆操作加确认），而不是事后报错。
7. **为错误设计**：可撤销、可恢复；破坏性操作二次确认；错误信息说「怎么修」。
8. **两个海湾**：执行海湾（想做但不知道怎么操作）、评估海湾（做了但不知道结果）；每加一个功能，两个海湾都会变宽。

**反面清单**
- 「Norman door」：需要说明书才能开的门/按钮。
- 只靠颜色表示状态。
- 报错只写「操作失败」。
- 把复杂度藏起来而不是解释清楚（Norman 反对「为简单而简单」）。
- 责怪用户。

**落到产出**
- ① 网页/看板：每个空状态/错误态都写「发生了什么 + 下一步」；危险按钮不与主按钮同权重。
- ② 短视频/动画：动画要解释因果（从哪来到哪去），不要炫技；转场结束要停稳。
- ③ 文档/文案：用用户的语言写概念模型，不用内部术语。

**教程 / 视频 / 演讲**
- *Essay & Articles*（官网）：https://jnd.org/essay-articles/ — 要点：① 先问「是不是正确的问题」；② 复杂性应在世界里、简单在头脑里；③ 为真实的人设计，不为理想的人设计。
- *The Design of Everyday Things*（维基，二手整理）：https://en.wikipedia.org/wiki/The_Design_of_Everyday_Things — 要点：① 示能/意符的定义与门把手例子；② 七个行动阶段；③ 执行海湾与评估海湾。
- *The Two UX Gulfs*（NN/g，[未验证]）：https://www.nngroup.com/articles/two-ux-gulfs-evaluation-execution/ — 要点：① 两个海湾是可用性问题的分类器；② 执行海湾靠意符/映射；③ 评估海湾靠反馈/状态可见。

**来源（实际打开）**
https://jnd.org/essay-articles/ ・ https://en.wikipedia.org/wiki/The_Design_of_Everyday_Things

---

### 8. Bret Victor

**定位**：交互式解释与「可探索的媒介」的先驱；他关心的是**让人能看见自己正在想的东西**，而不是把界面做得更漂亮。

**代表作**
- *Explorable Explanations*（2011）：https://worrydream.com/ExplorableExplanations/
- *Up and Down the Ladder of Abstraction*（2011）：https://worrydream.com/LadderOfAbstraction/
- *Inventing on Principle*（2012 演讲）：https://vimeo.com/906418692
- *Learnable Programming*（2012）：https://worrydream.com/LearnableProgramming/
- *Media for Thinking the Unthinkable*（2013）：https://worrydream.com/MediaForThinkingTheUnthinkable/
- Dynamicland（2014–）：https://dynamicland.org/

**核心原则（可执行）**
1. **即时反馈**：改一个参数，结果在 100ms 内可见；不要让用户「编译—等待—再看」。
2. **可探索的解释**：读者能改假设、看后果（reactive document），而不是只读结论。
3. **上/下抽象梯子**：既给俯瞰全貌的抽象视图，也能点回具体实例；只上不下会失去直觉。
4. **多表征联动**：同一系统给 3–6 种视角（数值、曲线、轨迹、指标），互相高亮。
5. **控制时间**：可暂停、回放、跳转、比较，不做「实时播放」的奴隶。
6. **降低好奇心的成本**：把「查证一个疑问」的步骤压到一次点击/一次拖拽。
7. **解释必须有作者**：不是丢一个 sandbox 让用户自己玩；作者要给出结构和引导。
8. **先具体，再抽象**：用可感知的例子建立直觉，再上升到公式/指标。

**反面清单**
- 只有静态截图和结论的长文。
- 「交互式图表」只是加了个 hover tooltip。
- 把用户丢进空白 sandbox。
- 强制实时播放、不能暂停。
- 用动画掩盖因果不清。

**落到产出**
- ① 网页/看板：筛选器一变，图表/数字立即联动；关键指标旁给 sparkline 和「对比基准」。
- ② 短视频/动画：用「同一参数连续变化」的镜头代替切很多张静态图；让观众看见因果链。
- ③ 文档/文案：教程里放可改参数的 demo；解释「为什么」而不是只给「怎么做」。

**教程 / 视频 / 演讲**
- *Explorable Explanations*（文章）：https://worrydream.com/ExplorableExplanations/ — 要点：① 主动阅读 vs 被动消费；② reactive document / explorable example / contextual information 三类；③ 交互必须与解释融合，不是独立 sandbox。
- *Ladder of Abstraction*（交互文章）：https://worrydream.com/LadderOfAbstraction/ — 要点：① 控制参数→抽象→再下钻；② 多表征带来洞察；③ 洞察发生在「上下梯子的转换」之间。
- *Inventing on Principle*（演讲视频页）：https://vimeo.com/906418692 — 要点：① 创作者需要即时看到结果；② 原则比点子更重要；③ 工具应当扩展人的思考。

**来源（实际打开）**
https://worrydream.com/ ・ https://worrydream.com/ExplorableExplanations/ ・ https://worrydream.com/LadderOfAbstraction/

---

### 9. Laws of UX（Jon Yablonski）

**定位**：把心理学定律整理成设计师可查的卡片库；价值不在定律本身，而在**把定律翻译成界面参数**。

**代表作**
- *Laws of UX*（2020；2nd ed. 2024）：https://lawsofux.com/
- Laws of UX 海报/卡片
- 与 Google/设计社区的合作课程 [未验证]

**核心原则（可执行）**
1. **Fitts**：`T = a + b·log2(2D/W)`；目标越大、越近越快；把高频操作放屏幕边缘/角落（目标等效无限大）。
2. **Hick**：`RT = b·log2(n+1)`；选项越多越慢；超过 7 个选项就分组、给推荐、渐进披露。
3. **Jakob**：用户大部分时间在别的产品上；沿用惯例（logo 回首页、搜索在右上、购物车图标）。
4. **Miller**：7±2 是过时说法，工作记忆实际约 4 个 chunk；用分组/分块降低负担，不要堆 7 个以上同级项。
5. **Doherty**：<400ms 保持心流；超过 1s 必须有反馈；超过 10s 必须给进度和取消。
6. **Aesthetic-Usability**：好看会被认为更好用；但别用美感遮盖可用性问题。
7. **Von Restorff**：一个界面只突出一个元素；突出两个等于没突出。
8. **Tesler**：复杂度守恒，必须有人承担；把它放进系统（默认值、自动化），不要丢给用户。
9. **Peak-End**：用户按峰值和结尾评价体验；成功页/结束动画和空状态一样重要。
10. **Goal-Gradient / Zeigarnik**：显示进度条、剩余步骤、未完成提示，能推动完成。

**反面清单**
- 把所有设置平铺给用户（Hick 灾难）。
- 用「7 个一级菜单」当分组依据。
- 让用户等 3 秒才看到任何反馈。
- 同屏两个主按钮。
- 把复杂度和责任推给用户。

**落到产出**
- ① 网页/看板：主导航 ≤5 项；危险/高频操作放大并靠近内容；所有异步操作 400ms 内给状态。
- ② 短视频/动画：开头 3 秒给「峰值」，结尾给明确落点（Peak-End）。
- ③ 文档/文案：步骤分块，每块 ≤4 步；给进度感（「第 2/5 步」）。

**教程 / 视频 / 演讲**
- *Fitts's Law*（条目）：https://lawsofux.com/fittss-law/ — 要点：① 目标大小/距离决定获取时间；② 触控目标要够大且间距足够；③ 放在易获取区域。
- *Hick's Law*（条目）：https://lawsofux.com/hicks-law/ — 要点：① 减少关键路径选项；② 拆步骤；③ 给推荐项，但别简化到抽象。
- *Laws of UX 首页*（索引）：https://lawsofux.com/ — 要点：① 30 条定律/效应；② Doherty <400ms；③ Miller 7±2 的常见表述。

**来源（实际打开）**
https://lawsofux.com/ ・ https://lawsofux.com/fittss-law/ ・ https://lawsofux.com/hicks-law/

---

### 10. Rauno Freiberg

**定位**：Vercel 的交互设计师，「不可见细节」的代表人物；他研究的是**手感**——手势、动量、可中断性、空间一致性。

**代表作**
- Vercel 设计工程（2022–）
- *Invisible Details of Interaction Design*（2023）：https://rauno.me/craft/interaction-design
- *Craft* 作品集（2021–2026）：https://rauno.me/craft
- *Devouring Details*（2025）：https://devouringdetails.com
- *History of Software Design*（2026）：https://historyofsoftware.org

**核心原则（可执行）**
1. **隐喻复用**：一个手势只教一次，就能推导出整个系统（上滑 = 关闭/回到层级）。
2. **可中断**：动画必须能被反向或打断；不能「等它播完」。
3. **跟手**：按下即响应；超过阈值再吸附/触发，不要从 0 开始播一段动画。
4. **保留动量与角度**：抛掷的速度和方向要延续，不要总是水平/居中。
5. **空间一致性**：从触发源长出来（从图标、从按钮），不要永远从屏幕中心缩放。
6. **频率决定动不动**：每天几百次的命令菜单/右键菜单不加动画；低频率的、有叙事性的才值得动。
7. **原点感知**：popover/dropdown 的 `transform-origin` 必须是 trigger 的位置。
8. **触摸遮挡**：手指挡住内容时给放大镜/浮层/位移补偿。
9. **不要 scale(0)**：从 0.9 以上开始，像气球泄气也仍有形状。

**反面清单**
- 不可打断的转场。
- 所有弹层都从中心缩放。
- 高频操作加 300ms 动画。
- 手势结束才响应（该跟手的时候）。
- 动画与空间来源无关（「从天上掉下来」）。

**落到产出**
- ① 网页/看板：下拉/弹窗从按钮原点展开；hover 只做 100–150ms 的颜色/位移；命令面板不加动画。
- ② 短视频/动画：转场要有「从哪来、到哪去」；保留运动惯性，不要每个镜头都从头加速。
- ③ 文档/文案：交互说明写清「手势的隐喻」，让用户迁移已有经验。

**教程 / 视频 / 演讲**
- *Invisible Details of Interaction Design*（长文）：https://rauno.me/craft/interaction-design — 要点：① 可中断性是真实世界交互的核心属性；② 频率/新奇度决定是否该动；③ 空间一致性与跟手比「好看」更重要。
- *Craft*（作品索引）：https://rauno.me/craft — 要点：① 大量微交互原型；② 关注 origin、morph、blur reveal；③ 细节是复利的。
- *Devouring Details*（课程/站点）：https://devouringdetails.com — 要点：① 系统化拆解界面细节；② 从观察到可复用模式；③ 强调「看不见的细节叠加起来才高级」。

**来源（实际打开）**
https://rauno.me/ ・ https://rauno.me/craft ・ https://rauno.me/craft/interaction-design

---

### 11. Emil Kowalski

**定位**：Linear / Vercel 出身的设计工程师，Sonner、Vaul 作者；网页动效工艺最实用的「参数派」。

**代表作**
- Sonner（toast 组件）：https://sonner.emilkowal.ski/
- Vaul（drawer 组件）：https://vaul.emilkowal.ski/
- *7 Practical Animation Tips*：https://emilkowal.ski/ui/7-practical-animation-tips
- *animations.dev*（课程）：https://animations.dev/
- 在 Linear / Vercel 负责产品与营销界面的视觉

**核心原则（可执行）**
1. **按压反馈**：`:active` 用 `scale(0.97)`，让界面「听见」点击。
2. **不要从 scale(0) 开始**：起点 ≥0.9（他用 0.93）；scale(0) 像凭空出现。
3. **tooltip 首次延迟，后续 0ms**：同一组内第二次 hover 直接显示，且不加动画。
4. **进场 ease-out，退场 ease-in**；不要用 CSS 内置曲线，自定义更「有劲」。
5. **UI 动画一般 <300ms**；同一个 select，180ms 就是比 400ms 显得快。
6. **高频交互不加动画**：hover、列表、命令菜单；「每天几百次」是删除动画的信号。
7. **blur 2px 救场**：两个状态差异大、怎么调曲线都别扭时，加一点 blur 过渡。
8. **origin-aware**：`transform-origin` 默认 center 在多数场景是错的，要用 trigger 的位置。
9. **性能**：只动 transform/opacity；不要动 width/height/top/left。

**反面清单**
- `scale(0)` 进场。
- 每次都播 300ms 的 hover。
- 用 `ease-in` 做进场（会显得慢）。
- 所有弹层从中心放大。
- 用 `transition: all` 或动 layout 属性。
- 为了「高级」给高频操作加动效。

**落到产出**
- ① 网页/看板：按钮 0.97 按压、弹层 origin-aware、tooltip 二次 0ms、列表不加动画。
- ② 短视频/动画：进场快、退场更快；状态切换用 2px blur 过渡。
- ③ 文档/文案：给动效参数表（时长/曲线/属性），不要写「加个动画」。

**教程 / 视频 / 演讲**
- *7 Practical Animation Tips*（文章）：https://emilkowal.ski/ui/7-practical-animation-tips — 要点：① 7 条可直接抄的参数；② 缓动比时长更重要；③ 高频交互要删动画。
- *You Don't Need Animations*（文章，[未逐页核对]）：https://emilkowal.ski/ui/you-dont-need-animations — 要点：① 大多数动画是不必要的；② 动画会拖慢感知性能；③ 只在状态变化需要解释时动。
- *animations.dev*（课程）：https://animations.dev/ — 要点：① 交互式练习；② 弹簧与曲线；③ 从「感觉对」到「参数对」。

**来源（实际打开）**
https://emilkowal.ski/ ・ https://emilkowal.ski/ui/7-practical-animation-tips

---

### 12. Josh W. Comeau

**定位**：前端教育者，把 CSS 动画/弹簧物理讲到「可计算」；适合把动效从「感觉」变成「参数 + 可访问性」。

**代表作**
- *An Interactive Guide to CSS Transitions*（2021，持续更新）：https://www.joshwcomeau.com/animation/css-transitions/
- *A Friendly Introduction to Spring Physics*：https://www.joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/
- *An Interactive Guide to Keyframe Animations*：https://www.joshwcomeau.com/animation/keyframe-animations/
- *CSS for JavaScript Developers*（课程）：https://css-for-js.dev/
- *Whimsical Animations*（课程）：https://whimsy.joshwcomeau.com

**核心原则（可执行）**
1. **ease-out 用于进场**（从屏外来、落定）；**ease-in 用于离场**（离开视口）；**ease-in-out 用于循环**；linear 几乎不用。
2. **不要 `transition: all`**：明确列出属性，避免未来新增属性被意外动画化。
3. **只动 transform/opacity**：这两者走合成层；width/height/top/left 触发布局，掉帧。
4. **弹簧参数化**：stiffness（刚度）、damping（阻尼）、mass（质量）；临界阻尼 = 无回弹，欠阻尼 = 有回弹；UI 默认用临界阻尼， playful 场景才允许回弹。
5. **中断时从当前状态继续**（action-driven motion），不要跳回起点重播。
6. **prefers-reduced-motion 不是「全关」**：把位移改成淡入、去掉视差/缩放/自动播放，保留状态反馈。
7. **延迟用于串联**：只在「因果关系需要顺序」时加 delay；不要用 delay 制造节奏。
8. **性能取舍**：CSS 动画适合简单过渡；复杂编排用 JS/WAAPI，但要控制主线程。

**反面清单**
- `transition: all`。
- 动画 width/height。
- 打断后跳回起点。
- 忽略 `prefers-reduced-motion`。
- 用 delay 堆「高级感」。
- 无限循环的装饰动画。

**落到产出**
- ① 网页/看板：所有过渡列属性清单；`@media (prefers-reduced-motion: reduce)` 统一降级。
- ② 短视频/动画：进场 ease-out、退场 ease-in；循环呼吸用 ease-in-out。
- ③ 文档/文案：把弹簧参数写进设计规范（stiffness/damping），不要只写「Q 弹」。

**教程 / 视频 / 演讲**
- *CSS Transitions*（交互教程）：https://www.joshwcomeau.com/animation/css-transitions/ — 要点：① 四种缓动的适用场景；② action-driven motion；③ reduced-motion 的具体做法。
- *Spring Physics*（教程）：https://www.joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/ — 要点：① 弹簧三参数；② 临界阻尼/欠阻尼；③ 用物理而不是贝塞尔模拟自然感。
- *Animation 目录*（索引）：https://www.joshwcomeau.com/animation/ — 要点：① 13 篇动画文章；② 从 CSS 到弹簧到 keyframes；③ 强调可交互 demo。

**来源（实际打开）**
https://www.joshwcomeau.com/animation/ ・ https://www.joshwcomeau.com/animation/css-transitions/

---

## 三、当代顶级产品的视觉风格

> 说明：以下「为什么高级」的拆解，基于 2026-11 抓取的官网/品牌页与公开设计资料；字体、色值等未在页面明示的，标注为观察/推断。

### 13. Linear

**一句话定位**：把「高频专业工具的密度」和「消费级产品的精致」同时做到的标杆；暗色 UI 的当代范式。

**代表作**
- Linear 产品（2019–）
- Linear Method（工程文化文档）：https://linear.app/method
- Linear Brand Guidelines：https://linear.app/brand
- *Conversations on Quality*（2024）：https://linear.app/quality

**为什么看起来高级（拆解）**
- **字体**：Inter 系无衬线，UI 基准 13px 左右，行高紧（~20px）；标题与正文靠字重/灰度分层，不靠大字号。
- **灰阶**：近黑底（约 `#08090A`）+ 5–6 级灰面；分隔用 1px 半透明白（约 6%–10%），几乎不用投影。
- **强调色**：品牌页明确说主色是「subtle desaturated blue」（低饱和蓝），只给主操作、选中态、链接；一屏强调色占比很低。
- **圆角**：6–8px 为主，按钮/输入 6px，卡片 8px；不大不小。
- **阴影**：几乎没有；层级靠「表面亮度 + 1px 边框」。
- **密度**：列表行高 32–40px，信息密度高但区块间留 24–32px 呼吸。
- **微交互**：100–150ms 的 hover/active；命令面板（⌘K）几乎不加动画；键盘优先。

**核心原则**
1. 暗色不是反色：用「表面亮度阶梯」而不是阴影。
2. 1px 边框是最便宜的分层工具，但只画一次（不要父子都画）。
3. 强调色只出现在「可操作/已选中」上。
4. 高频操作去动画，靠即时状态变化。
5. 键盘可达性是一等公民。

**反面清单**：彩色大面积渐变、重投影、圆角 >12px 的卡片、每个图标都上色、hover 放大。

**落到产出**
- ① 看板：深色主题用 3–4 级表面 + 1px 边框；强调色只给主按钮和选中行。
- ② 短视频：录屏时保持这个灰度，字幕用白/70% 白，不要加彩色描边。
- ③ 文档：用 13/14px 正文 + 紧凑行高，代码块用 mono。

**来源**：https://linear.app/brand ・ https://linear.app/method ・ https://linear.app/quality

---

### 14. Stripe

**一句话定位**：把「金融基础设施」讲成「值得信赖的科技品牌」；营销页的排版与留白是行业模板。

**代表作**
- Stripe 官网与 Dashboard（2011–）
- Stripe Sessions 年度大会视觉
- Stripe Press（出版品牌）
- Stripe 文档（开发者体验标杆）

**为什么看起来高级（拆解）**
- **字体**：大标题用高对比无衬线，字号跨度大（48–72px）；正文 16–18px，行高 1.5–1.6；营销页字重克制。
- **灰阶**：白底为主，正文近黑，辅助文字中灰；分区靠留白和极浅灰底，不靠边框。
- **强调色**：紫/靛蓝作为品牌色，只出现在 CTA、链接、图表高亮；大面积仍是白/灰。
- **圆角**：卡片 8–12px，按钮 6–8px；营销图形可用更大圆角。
- **阴影**：轻、软、Y 偏移；卡片 hover 才略微增强。
- **密度**：营销页极疏（每屏一个主张），Dashboard 极密（表格/表单），两种密度分开治理。
- **微交互**：表单内联校验、支付成功动效、代码块一键复制——都服务于「信任」。

**核心原则**
1. 一屏一个主张，标题即结论。
2. 数字和客户 logo 是最强信任元素，给它们留白。
3. 品牌色只做「行动/链接/高亮」，不做背景装饰。
4. 开发者文档与营销页同一套排版语言。

**反面清单**：营销页堆功能列表、Dashboard 用营销字体、每个卡片都加渐变。

**落到产出**
- ① 宣传页：大标题 + 一句副标题 + 一个 CTA；数据用大字号单独成行。
- ② 短视频：开头 3 秒给一个「信任数字」或「结果画面」。
- ③ 文案：动词开头，少形容词；数字带单位和基准。

**来源**：https://stripe.com/

---

### 15. Vercel

**一句话定位**：极简黑白 + 高对比 + 工程感的代表；Geist 设计系统把「灰阶角色化」做到了极致。

**代表作**
- Vercel 官网/Dashboard（2020–）
- Geist Design System：https://vercel.com/geist/introduction
- Geist Sans / Geist Mono / Geist Serif / Geist Pixel：https://vercel.com/font
- Next.js 文档与营销页

**为什么看起来高级（拆解）**
- **字体**：Geist Sans 做 UI，Geist Mono 做代码/指标/标签；字号小（12–14px）但字重和字距调得干净。
- **灰阶**：10 个色阶，且**按角色分配**：Color 1–3 组件背景（默认/hover/active）、4–6 边框（默认/hover/active）、7–8 高对比背景、9–10 文本/图标（次级/主级）。这是最值得抄的一条。
- **强调色**：蓝/红/琥珀/绿/青/紫/粉各 10 阶，但页面主色仍是黑白；彩色只给状态和图表。
- **圆角**：6–8px；按钮/输入 6px。
- **阴影**：极少；用 1px 边框和背景差；阴影必须半透明，避免灰边。
- **密度**：高；表格/命令行密集，但行高和分组清楚。
- **微交互**：几乎无动画；hover 只变背景/边框；复制按钮给即时对勾。

**核心原则**
1. 灰阶不是「一堆灰」，是 10 个有角色的槽位。
2. 边框只画一次；父子容器不要都画。
3. 阴影用半透明，别用不透明灰（会有光晕）。
4. Mono 字体承担「工程可信度」。
5. 高对比黑白本身就是品牌。

**反面清单**：彩色渐变背景、重阴影、圆角过大、正文用 mono、每个区块都加边框。

**落到产出**
- ① 看板：先建 10 级灰阶角色表；卡片=背景色+1px 边框，不加阴影。
- ② 短视频：黑白底 + 一个强调色；数字用 mono。
- ③ 文档：代码/命令用 mono，正文 sans；标题不超过 2 档。

**来源**：https://vercel.com/geist/introduction ・ https://vercel.com/geist/colors ・ https://vercel.com/font

---

### 16. Arc / The Browser Company

**一句话定位**：把浏览器做成「有性格的空间」；品牌驱动型产品的典型，也是「品牌先行」风险的案例。

**重要事实**：Arc 将于 **2026-12-22 停止服务**，团队转向 Dia；新账号自 2026-10-22 起停止注册。作为「当代风格」参照，它已从进行时变成过去时。

**代表作**
- Arc（2022–2026）
- Arc Search（2024）
- Dia（2025–，继任者）
- The Browser Company 品牌与官网：https://www.thebrowser.company/

**为什么看起来高级（拆解）**
- **字体**：大字号、圆润无衬线；标题与插画风格统一。
- **灰阶**：浅色底 + 柔和阴影；允许低对比的「氛围色」。
- **强调色**：多色渐变/柔和色块，品牌插画大量使用；不克制，但统一。
- **圆角**：大圆角（12–20px+），侧边栏/卡片都是「软」的。
- **阴影**：柔和、扩散大，营造悬浮感。
- **密度**：低；侧边栏 + 大留白，强调「空间」而非「列表」。
- **微交互**：侧边栏展开/收起、space 切换、彩色主题；动效偏叙事。

**核心原则**
1. 先建立空间模型（Spaces/侧边栏），再谈视觉。
2. 品牌人格可以压倒惯例，但只适合「低频、可挑选」的产品。
3. 大圆角 + 柔和阴影 = 亲和；代价是专业感/密度。
4. 动效服务于「空间转换」，不是装饰。

**反面清单**：把消费级品牌的玩心带进高频工具；用低对比氛围色牺牲可读性；把导航藏进手势。

**落到产出**
- ① 宣传页：可以用大圆角和插画建立人格；但产品内页要收回。
- ② 短视频：品牌片可以叙事化；教程片要回到 Linear/Vercel 的克制。
- ③ 文案：第一人称、口语化可以，但关键操作说明要直白。

**来源**：https://thebrowser.company/ ・ https://arc.net/

---

### 17. Things 3（Cultured Code）

**一句话定位**：把「纸的安静」做成软件；动效与留白的节制教科书。

**代表作**
- Things 3（2017，多次 Apple Design Award）
- Things for iPhone/iPad/Mac/Watch
- Cultured Code 官网：https://culturedcode.com/things/

**为什么看起来高级（拆解）**
- **字体**：系统 SF，字号偏大（正文 16–17pt），字重克制。
- **灰阶**：白/浅灰纸面，正文近黑，辅助信息中灰；几乎无边框。
- **强调色**：单一蓝色（系统蓝）用于勾选/链接，偶尔用黄/红做标签。
- **圆角**：卡片 8–12pt，按钮圆润。
- **阴影**：极轻，主要用于浮层。
- **密度**：低；大量留白，一屏只做一件事。
- **微交互**：勾选时的弹簧/折叠动画是核心记忆点；「每个动画都有目的」。

**核心原则**
1. 一屏一个任务，留白就是功能。
2. 动效只给「完成/移动/展开」这些有意义的状态变化。
3. 系统字体 + 系统色，减少决策。
4. 键盘快捷键与手势并存，不强制一种。

**反面清单**：塞满侧边栏、用颜色分类一切、给每个点击都加弹跳。

**落到产出**
- ① 看板：留白优先，弱化边框；完成态给一个短促的确认动效。
- ② 短视频：用「完成」瞬间做节奏点，不要全程动效。
- ③ 文案：短句、动词、少解释。

**来源**：https://culturedcode.com/things/

---

### 18. Teenage Engineering

**一句话定位**：把「工程玩具」做成审美符号；工业设计语言直接搬到网页。

**代表作**
- OP-1 / OP-1 field（2011/2022）
- EP-133 K.O. II（2023）
- TP-7、CM-15、TX-6（2022–2023）
- 官网：https://teenage.engineering/

**为什么看起来高级（拆解）**
- **字体**：全小写、等宽/技术感标签；字号小、字距紧。
- **灰阶**：产品摄影的中性灰底 + 黑/白；页面几乎无彩色背景。
- **强调色**：产品本身的高饱和色（橙/黄/红）是唯一色彩来源；UI 用功能色（红/绿）做状态。
- **圆角**：产品圆角与页面直角形成对比；页面元素多为直角。
- **阴影**：几乎没有；靠产品摄影和留白。
- **密度**：参数表式排版，信息密集但网格严格。
- **微交互**：极少；以静态产品和规格列表为主。

**核心原则**
1. 产品即视觉，页面退后。
2. 规格表就是文案：把参数写成卖点。
3. 全小写 + 技术标签 = 工程感。
4. 颜色只从产品来，不从 UI 来。

**反面清单**：给工业产品页加圆角卡片和渐变、用营销形容词代替参数、彩色按钮。

**落到产出**
- ① 宣传页：产品大图 + 规格网格；标题小写、字号克制。
- ② 短视频：产品特写 + 参数字幕；不要花哨转场。
- ③ 文案：写参数、写材质、写接口，少写「颠覆」。

**来源**：https://teenage.engineering/

---

### 19. 横向拆解表

| 产品 | 字体 | 灰阶 | 强调色用量 | 圆角 | 阴影 | 密度 | 微交互 |
|---|---|---|---|---|---|---|---|
| Linear | Inter 系，13px 基准 | 近黑 + 5–6 级灰面 | 极低，仅主操作/选中 | 6–8px | 几乎无，靠 1px 边框 | 高 | 100–150ms，命令面板不动 |
| Stripe | 高对比无衬线，大标题 | 白底 + 中灰辅助 | 低，CTA/链接/图表 | 8–12px | 轻软、Y 偏移 | 营销低/后台高 | 表单内联校验、成功动效 |
| Vercel | Geist Sans/Mono | 10 级灰，角色固定 | 低，状态色 | 6–8px | 极少，半透明 | 高 | 几乎无，hover 变色 |
| Arc | 圆润无衬线 | 浅色 + 氛围色 | 高（品牌插画） | 12–20px+ | 柔和扩散 | 低 | 侧边栏/空间切换，叙事化 |
| Things 3 | SF | 纸白 + 中灰 | 极低，单一蓝 | 8–12px | 极轻 | 低 | 勾选/折叠弹簧 |
| Teenage Engineering | 小写/技术标签 | 中性灰 + 黑白 | 中（产品色） | 页面直角 | 无 | 高（规格表） | 极少 |

**读法**：密度和圆角/阴影是反向关系——越高密度越靠边框和灰阶，越低密度越可以用圆角和阴影。强调色用量和「品牌驱动程度」正相关，和「工具使用频率」负相关。

---

## 四、专项硬规则

### 20. 间距尺度

**基准**
- 4px 基准、8px 节奏；所有间距取 4 的倍数，主要区块取 8 的倍数。
- 推荐阶梯：`4, 8, 12, 16, 24, 32, 48, 64, 96, 128`（需要更细可加 2、6、20）。
- 组件内：图标与文字 6–8；按钮内边距 8–12（垂直）/12–16（水平）；输入框高 32/36/40/44。
- 区块间：24–32（相关内容）、48–64（章节）、96–128（营销页大节）。
- 页面边距：移动 16–20；平板 24–32；桌面 32–48；内容最大宽 1200–1280，正文 65ch。

**关系规则（比数值更重要）**
- 间距表达从属：组内 < 组间；同一组件内间距必须小于它与下一个组件的间距。
- 用间距分组，而不是用线；一条线会把「本可以不相关」的东西绑在一起。
- 8px 用于结构，4px 用于微调；不要在同一层级混用 12 和 16 表达同一关系。

**落地检查**：把页面所有 margin/padding 列出来，若出现 5、7、9、13、18、22、27 这类值，说明没有体系。

---

### 21. 字号阶梯（modular scale）

**比例选择**
| 比例 | 值 | 适用 |
|---|---|---|
| Major Second | 1.125 | 高密度产品 UI（Material 默认） |
| Minor Third | 1.2 | 通用后台/文档 |
| Major Third | 1.25 | 营销页、落地页 |
| Perfect Fourth | 1.333 | 编辑型长文、品牌站 |

**推荐 Web 阶梯（px）**：`12, 14, 16, 18, 20, 24, 30, 36, 48, 60, 72`
- 正文：16（营销/文档）、14（后台）、13（高密度工具，如 Linear）。
- 最小：正文不小于 12；标签/注释不小于 11；移动端不小于 12。
- 标题：H1 36–48、H2 24–30、H3 20–24；不要出现 26/28 这种「差 2px」的层级。

**行高**
- 正文：1.5–1.6（Latin）；CJK 1.6–1.75。
- 小字：1.4–1.5；标题：1.1–1.25；按钮/标签：1.0–1.2（单行）。

**行宽**
- Latin：45–75 字符（约 20–35em），最佳 65。
- CJK：25–40 字/行；超过 40 字读者会丢行。

**字距**
- 大字号收紧：`-0.01em ~ -0.03em`（Apple 在 34pt 用 +12/1000em 的正值，是因为 SF 的光学设计；通用规则是「大标题略收紧，小字略放开」）。
- 全大写标签：`+0.05em ~ +0.1em`。

**字重**
- 一个产品 2–3 个字重：400（正文）、500/600（强调/标题）、700（极少数）。
- 小字不要用 300；浅色背景上的细字会更难读。

---

### 22. 颜色

**OKLCH 用法**
- 语法：`oklch(L C H / a)`；L 0–1（感知亮度），C 0–0.37（sRGB/P3 实际上限），H 0–360。
- 色阶：固定 H，按 L 等距取 10 级（如 0.98 → 0.25），C 在两端收（高 L 低 C、低 L 略降 C），避免「亮部发灰、暗部发脏」。
- 语义映射：`--surface-0/1/2`、`--text-primary/secondary`、`--border`、`--accent`、`--danger`；组件只引用语义变量。
- P3：需要更饱和时用 `@media (color-gamut: p3)` 包一层，别让 sRGB 设备被裁切。

**对比度**
- WCAG 2.2 AA：正文 4.5:1；大字（≥18pt / 24px，或 ≥14pt / 18.66px 粗体）3:1；非文本（图标、边框、图表线）3:1；焦点可见 2.4.7；目标尺寸最小 24×24 CSS px（2.5.8）。
- APCA（WCAG 3 候选）：正文首选 Lc 90，最低 Lc 75；非正文内容 Lc 60；大标题 Lc 45；绝对最低 Lc 30；Lc 15 以下视为不可见。
- 实践：正文 4.5:1 是硬线，APCA 用来判断「暗色模式里 4.5:1 是否真的可读」；两者冲突时，以更严格的可读性为准。

**暗色模式**
- 不要反色。基底 surface 用 L 0.15–0.20，层级每升一级 L +0.02–0.04。
- 文本不用纯白：L 0.92–0.95；次级文本 L 0.65–0.75。
- 彩色降饱和：同一语义色在暗色下 C 降 10%–20%，否则会「发光」。
- 阴影在暗色下失效：改用 1px 顶部高光/边框 + 表面亮度差。
- 图片/视频略降亮度（`filter: brightness(.9)`），避免刺眼。
- 纯黑 `#000` 只用于 OLED/视频场景；常规 UI 用近黑。

**强调色预算**
- 1 个品牌强调色 + 4 个语义色（成功/警告/错误/信息）。
- 强调色占屏面积 ≤10%；只给主操作、选中态、链接、关键数据。
- 一屏只有一个主按钮；次级用描边/低对比底；三级用文字链接。

---

### 23. 动效

**时长（ms）**
| 场景 | 推荐 |
|---|---|
| 按压/ hover / 颜色变化 | 100–150 |
| tooltip / 小下拉 | 120–180 |
| popover / select | 150–220 |
| modal / drawer | 200–300 |
| 页面/大区域转场 | 300–400 |
| 大面积/强调转场（M3） | 400–500 |
| 超过 500 | 只在品牌叙事/视频里 |

- 通用上限：UI 动画 <300ms；超过 300ms 必须有理由（大面积、叙事、等待）。
- 进场 > 离场：进场 300–400，离场 150–200（Material 的 500/200 是同一逻辑的放大版）。

**曲线**
- 进场：`ease-out` / `cubic-bezier(0, 0, 0.2, 1)` / M3 emphasized-decelerate `(0.05, 0.7, 0.1, 1)`。
- 离场：`ease-in` / `cubic-bezier(0.4, 0, 1, 1)` / M3 emphasized-accelerate `(0.3, 0, 0.8, 0.15)`。
- 屏内移动：`ease-in-out` / `(0.4, 0, 0.2, 1)` / M3 emphasized `(0.2, 0, 0, 1)`。
- 弹簧：stiffness 200–400、damping 20–30、mass 1；需要回弹时 damping 15–20。

**属性**
- 只动 `transform` 和 `opacity`；`filter: blur()` 少量可用（≤4px）。
- 不动 `width/height/top/left/margin`；必要时用 `transform: scale` + `clip-path`。

**什么时候不该动**
- 键盘触发的高频操作（命令面板、Tab 切换）。
- 每天几百次的 hover/列表项。
- 用户明确开启 `prefers-reduced-motion: reduce`。
- 页面加载的「入场动画」超过 300ms（会拖慢感知）。
- 滚动劫持/视差（除非品牌站且可关闭）。

**reduced-motion 的做法**
- 位移 → 淡入淡出（150ms）；缩放 → 不变；视差/自动播放 → 关闭；弹簧 → 临界阻尼或直接切换。
- 不是 `animation: none` 一刀切，否则状态变化会失去反馈。

---

### 24. 图表

**先选关系，再选图型（FT Visual Vocabulary）**
| 关系 | 首选 | 避免 |
|---|---|---|
| 偏离（±基准） | 双向柱、surplus/deficit 填充线 | 饼图 |
| 相关 | 散点、气泡、连线散点 | 双 Y 轴 |
| 排序 | 排序条形、点条、斜率图 | 3D 柱 |
| 分布 | 直方图、箱线、小提琴、点图 | 平均值单点 |
| 时间变化 | 折线、柱（单序列）、面积（慎用） | 过多序列的折线 |
| 部分-整体 | 堆叠柱、100% 堆叠、树图 | >5 块的饼图 |
| 量级 | 条形/柱（从 0 开始）、比例符号 | 面积/体积编码 |
| 空间 | choropleth（用比率不用总量）、流向图 | 无地理意义的数据上地图 |
| 流动 | Sankey、瀑布、和弦、网络 | 装饰性网络图 |

**硬规则**
- 柱状图必须从 0 开始；折线图可不从 0，但标题/标注要说明。
- 不用 3D、透视、阴影、渐变背景；网格线只保留水平、极浅。
- 颜色 ≤5–7 类；顺序色用单色相（L 递增），发散色用双色相 + 中性中点。
- 直接标注 > 图例；图例超过 4 项就改成直接标注。
- 标题写结论（「转化率回升 2.1pt」），副标题写口径/时间。
- 数字右对齐、等宽数字（`font-variant-numeric: tabular-nums`）。
- 无障碍：颜色之外加线型/点型/直接标签；图表线对比度 ≥3:1。
- 双 Y 轴只在「两个量纲有明确因果关系」时用，且要标清楚。

**做减法的顺序**
1. 删外框/背景。
2. 删纵向网格线。
3. 删图例（改直接标注）。
4. 删小数点后无意义的位。
5. 删与结论无关的序列。
6. 最后才考虑换图型。

---

### 25. 一页速查

```
间距：4 基准 / 8 节奏；4 8 12 16 24 32 48 64 96 128
字号：12 14 16 18 20 24 30 36 48 60 72；正文 16/1.6；行宽 65ch
颜色：OKLCH；L 定层级，C 定饱和；1 强调 + 4 语义；强调 ≤10% 面积
对比：正文 4.5:1；大字 3:1；非文本 3:1；APCA 正文 Lc 75+
暗色：不反色；surface L .15–.20；文本 L .92；彩色 C 降 10–20%
动效：100–150 微交互；200–300 弹层；300–400 页面；<300 为通则
曲线：进 ease-out；出 ease-in；屏内 ease-in-out；只动 transform/opacity
图表：柱从 0；直接标注；≤5 色；标题写结论；删 chartjunk
```

---

## 五、跨大师的共识与分歧

### 共识（可以直接写成硬规则）

1. **留白是结构，不是装饰**。Apple 用负空间分组，Carbon 用间距表达关系，RU 说「从太多留白开始」，Tufte 说「删掉非数据墨水」——本质相同：先删，再排。
2. **层级靠对比，不靠数量**。RU：颜色/字重 > 字号；Apple：字重/颜色/大小三者配合；Carbon：双字阶；Linear/Vercel：灰阶 + 1px 边框。
3. **颜色要克制**。Tufte 反对彩虹，Carbon 正文中性色，Linear/Vercel 强调色面积极低，Things 单一蓝。共识是「一个强调色 + 灰阶 + 语义色」。
4. **动效必须有目的、可中断、够快**。Apple「不要 gratuitous」、Rauno「可中断」、Emil「<300ms」、Josh「只动 transform/opacity」、Material「离场比进场快」——同一件事的五种说法。
5. **高频交互去动画**。Apple、Rauno、Emil 三人独立得出同一结论；这是最容易被忽略的一条。
6. **可访问性是设计约束**。Apple 的 44pt/对比度、WCAG 的 4.5:1、APCA 的 Lc、Material 的三档对比度，都是「先满足，再谈风格」。
7. **图表是论证**。Tufte 的 data-ink、FT 的「先选关系」、Carbon 的图表规范，都反对「为了好看而画」。

### 分歧（以及各自适用场景）

| 分歧 | 一方 | 另一方 | 什么时候用哪边 |
|---|---|---|---|
| **密度** | Apple / Things：大留白、一屏一事 | Carbon / Linear：高密度、信息优先 | 消费级/低频 → 疏；专业工具/高频 → 密。判断标准：用户每天用几次、是否需要同时比较多个对象 |
| **动效多少** | Apple / Things / Arc：动效是体验的一部分 | Rauno / Emil：高频操作不该动 | 首次/低频/叙事 → 可动；每天几百次 → 不动 |
| **动效时长** | Material：300–500ms 是常规 | Web 实践：<300ms | 移动端/大面积/品牌 → 300–500；桌面/工具/微交互 → 100–200 |
| **颜色来源** | Material：动态色，从用户壁纸生成 | Linear / Stripe / Vercel：固定品牌色 | 平台级/个性化产品 → 动态色；品牌/工具 → 固定色 |
| **阴影 vs 边框** | Material / RU：阴影表达层级 | Linear / Vercel：1px 边框，几乎无阴影 | 浅色消费级 → 软阴影；深色/高密度 → 边框 + 表面差 |
| **字号基准** | Apple：17pt 正文 | Linear/Carbon：13–14px | 触控 → 16–17；鼠标/高密度 → 13–14 |
| **图表装饰** | Tufte：删到只剩数据 | 品牌/营销：装饰增强记忆与传播 | 分析/决策 → Tufte；传播/科普 → 可适度装饰，但坐标与比例必须诚实 |
| **惯例 vs 新颖** | Jakob / Norman：沿用惯例 | Arc / TE：品牌人格优先 | 高频工具 → 惯例；品牌站/低频产品 → 可以破例 |

### 一条判断链（给 skills 用）

1. 这是**高频工具**还是**低频展示**？
   - 高频 → 密度高、动效少、边框分层、键盘优先（Linear/Vercel/Carbon）。
   - 低频 → 留白大、动效可叙事、圆角/阴影可柔和（Apple/Things/Arc）。
2. 这是**分析**还是**传播**？
   - 分析 → Tufte：删 chartjunk、直接标注、柱从 0。
   - 传播 → 可加注释/插画，但比例与基线必须诚实。
3. 这是**触控**还是**鼠标**？
   - 触控 → 16–17px 正文、44pt 目标、动效可稍长。
   - 鼠标 → 13–14px、24px 目标、动效 100–200ms。
4. 这是**暗色**还是**亮色**？
   - 暗色 → 表面亮度阶梯 + 1px 边框 + 降饱和；不要用阴影。
   - 亮色 → 软阴影 + 白底 + 灰阶分层。

---

## 六、可直接落进 skills 的判定句

1. 出现 5/7/9/13/18px 的间距，判定为「没有体系」，改为 4 的倍数。
2. 一屏超过 1 个主按钮，判定为「层级失败」。
3. 正文对比度 <4.5:1，或暗色模式直接反色，判定为「不可读」。
4. 一个小节里字号差 ≤2px 却承担不同层级，判定为「假层级」，改用字重/颜色。
5. 高频操作（hover、命令面板、列表项）有 >150ms 动画，判定为「拖慢」。
6. 动画不可中断、或从 scale(0) 开始，判定为「廉价的动效」。
7. 弹层从屏幕中心缩放而不是从触发源，判定为「空间不一致」。
8. 柱状图不从 0、或用 3D/双 Y 轴，判定为「图形不诚实」。
9. 图表需要图例超过 4 项才能读懂，判定为「标注失败」，改直接标注。
10. 彩色正文、彩色背景上的灰字、纯黑正文，判定为「颜色误用」。
11. 深色 UI 用大面积阴影表达层级，判定为「用错工具」，改表面亮度 + 边框。
12. 营销页每屏超过一个主张，判定为「没有主张」。
13. 动效无法用一句话说明「它解释了什​​么」，判定为「装饰」，删除。
14. 交互只能靠 hover 发现，判定为「意符缺失」，补可见状态。
15. 空状态/错误态没有「下一步」，判定为「死胡同」。

---

### 附：本次实际打开的来源清单

- Apple：HIG 首页 / Layout / Typography / Motion / Accessibility；WWDC25-356、WWDC17-802 视频页；HIG layout JSON。
- Material：Type scale tokens / Color system / Applying easing & duration；Material Web motion token SCSS。
- Carbon：2x Grid / Spacing / Typography / Simple charts。
- Refactoring UI：官网 + Medium《7 Practical Tips》。
- Tufte：Books 页、VDQI 书页、Wikipedia Chartjunk。
- Norman：jnd.org Essays、Wikipedia DOET。
- Bret Victor：worrydream.com 首页、Explorable Explanations、Ladder of Abstraction。
- Laws of UX：首页、Fitts、Hick。
- Rauno：rauno.me 首页、Craft、Invisible Details。
- Emil：emilkowal.ski 首页、7 Practical Animation Tips。
- Josh：joshwcomeau.com/animation/、CSS Transitions。
- 产品：linear.app/brand、linear.app/method、linear.app/quality；stripe.com；vercel.com/geist/introduction、/geist/colors、/font；thebrowser.company、arc.net；culturedcode.com/things；teenage.engineering。
- 标准：W3C WCAG 2.2 Contrast Minimum；APCA in a Nutshell；Evil Martians OKLCH；FT Visual Vocabulary README。
