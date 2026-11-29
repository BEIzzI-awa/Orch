整体蒸馏质量很高：结构清晰（入口路由 + 7 个专项 skill + 验收清单 + 大师速查）、去除了大部分空话，且与本项目已有看板/示范短片 token 做了对齐。但逐文件对照三路调研后，存在几处**跨文件规则冲突、数字/事实偏差、以及高价值执行规则遗漏**，建议修完再定稿。

---

## 1. 蒸馏丢掉的重要规则（按重要性排序，共 8 条）

1. **响应时间与等待反馈三档红线（<400ms / >1s / >10s）**
   - **来源**：R3（Don Norman #4、Laws of UX #5 Doherty）
   - **缺失内容**：`<400ms` 内直接完成以保持心流；`>1s` 必须出现加载反馈；`>10s` 必须提供进度指示与「可取消」入口（对本项目长时间运行的 agent 任务看板尤为关键）。
   - **应放进**：[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md)（§9 交互状态）

2. **禁止仅靠颜色传达状态（无障碍底线）**
   - **来源**：R3（Don Norman 反面清单）、R2（Game Accessibility Guidelines）
   - **缺失内容**：[skills/dataviz/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/dataviz/SKILL.md) 和 [skills/film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md) 都写了「颜色之外加区分方式」，但最常用的 [skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md) 漏了这一条——成功/警告/错误/运行中等状态不能只靠红绿点或变色，必须同时配图标或文字标签。
   - **应放进**：[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md)（§4 对比度）及 [skills/review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md)（§C）

3. **导航/选项上限、渐进披露与破坏性操作权重约束**
   - **来源**：R3（Apple HIG #3、Laws of UX Hick/Miller、Refactoring UI #8、Shopify Polaris）
   - **缺失内容**：工作记忆约 4 个 chunk，主导航 ≤ 5 项，同级选项 > 7 个必须分组/给推荐/渐进披露；**破坏性操作（删除/停止）必须二次确认，且只有当它是当前弹窗主操作时才用实心红按钮**，常规页里降级为次级/文字危险态，防止抢主按钮权重。
   - **应放进**：[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md)（§9 交互状态）

4. **竖屏 9:16 平台安全区与移动端字幕最小字号**
   - **来源**：R2（#4 动态排版 反面清单 & 落到产出）
   - **缺失内容**：竖屏短视频顶部与底部各 **15%** 为平台 UI 遮挡高危区（进度条、点赞栏、标题），核心文字与关键信息不得落入该区域；9:16 移动端视频字幕字号 `≥ 32px`。代码渲染短视频时极容易踩坑。
   - **应放进**：[skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md)（§8 动态排版）及 [skills/film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md)（§8）

5. **严禁 `transition: all`、`transform-origin` 绑定触发源与 Tooltip 同组二次 0ms**
   - **来源**：R3（Josh W. Comeau #2、Emil Kowalski #3/#8、Rauno #7）
   - **缺失内容**：CSS 必须显式列举过渡属性，禁止 `transition: all`；弹层展开需把 `transform-origin` 设到触发按钮位置（[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md) 只说了效果，[skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md) 漏了 CSS 实现）；工具栏同组 Tooltip 首次延迟展示，相邻二次 hover 直接 0ms 无动画切换。
   - **应放进**：[skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md)（§1、§4）

6. **剪辑 30° 法则（防 Jump Cut 卡顿跳切）**
   - **来源**：R2（#13 电影分镜 原则 4）
   - **缺失内容**：[skills/film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md) 保留了 180° 轴线法则，但丢了同级的 30° 法则——对同一主体连续切镜，机位角度变化需 `≥ 30°` 或景别跨两档，否则会产生像卡顿失误的跳切。
   - **应放进**：[skills/film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md)（§3 景别和构图）

7. **中文全角标点与相邻西文/数字之间不额外加空格**
   - **来源**：R1（§四.6 W3C CLREQ #2）
   - **缺失内容**：现在只写了「汉字与英文、数字之间留空隙」，agent 执行时常机械加空格，写出 `「 Claude 」`、`运行， 耗时 8s`。必须明确：全角中文标点自带留白，与紧邻西文/数字间**不加空格**。
   - **应放进**：[skills/typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md)（§9 中西文混排）

8. **暗色模式下图片/媒体降亮（`filter: brightness(.9)`）与响应式大字号重排不截断**
   - **来源**：R3（#22 暗色模式、#1 Apple HIG 原则 7）
   - **缺失内容**：暗色界面里的亮色截图/图片需略降亮度防刺眼；窄屏或系统大字号时必须重排布局（横排改竖排、减列数），不得粗暴等比缩放或截断关键文本。
   - **应放进**：[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md)（§5 暗色模式、§2 网格）

---

## 2. 事实或数字错误

1. **[skills/typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L23)**：`推荐网页阶梯（px）：12 13 14 16 18 20 24 30 36 48 60 72。`
   - **问题**：R3（Refactoring UI 与 §21 推荐 Web 阶梯）原文不含 `13`，IBM Carbon 反面清单甚至明确把 `13px` 列为破坏网格的典型反例；把 `12 13 14` 塞进同一个阶梯直接制造了 1px 步进，与紧接着第 24 行「差 2px 的两档不能承担不同层级」矛盾。
   - **建议**：从通用阶梯中移除 `13`，在下方「正文」处单列说明：「高密度工具（如 Linear 风格看板）可将基准正文设为 13px，但此时不与 12px/14px 混作相邻层级。」

2. **[skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L40-L42)**：`| 屏内移动 | cubic-bezier(0.2, 0, 0, 1)（M3 emphasized）或 ease-in-out |`
   - **问题**：事实错误（沿袭了 R3 第 85 行的笔误）。在 Material Design 3 规范中，`cubic-bezier(0.2, 0, 0, 1)` 是 **M3 `standard`** 曲线，不是 `emphasized`（M3 `emphasized` 是一条两段拼接路径）；且 `(0.2, 0, 0, 1)` 属于强减速曲线，与对称的 `ease-in-out` 体感差异很大。此外 Emil Kowalski（R3 #11）明确建议不要用 CSS 内置的 `ease-out`/`ease-in`（偏软），此处用「或」并列容易让 agent 偷懒退回内置曲线。
   - **建议**：将 `(0.2, 0, 0, 1)` 改标为 `M3 standard`；注明「优先用自定义贝塞尔，CSS 内置 `ease-out`/`ease-in` 仅作回退」。

3. **[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L39)**：`阴影和暗部带一点冷色（蓝/靛紫偏 5%~10%），不要用纯灰黑。（二次元上色的色相偏移原则，界面同样适用）`
   - **问题**：混淆了两个概念与单位。R2 中二次元上色的色相偏移是角度 `15°~35°`；而网页 UI 的 `5%~10%` 指的是中性暗底的**冷色饱和度/彩度倾向**，不是色相偏 5%~10%。在 OKLCH 体系里写「偏 5%~10%」无法直接换算。
   - **建议**：改为「UI 暗底与中性灰带极低彩度冷蓝/靛紫倾向（OKLCH `C` 取 `0.01~0.025`，`H` 约 `250°~275°`，如看板 `#0D0F14`）；二次元绘画暗部色相偏移按 `film-and-anime` 取 `15°~35°`。」

4. **[skills/typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L82)** & **[skills/review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L16)**：`所有数字等宽` / `数字一律等宽`
   - **问题**：把 R1（Bringhurst / Tschichold）的规则过度绝对化了。来源明确区分：表格、看板 KPI、计时、价格等**需要列对齐或动态跳动的数字**用等宽数字（`font-variant-numeric: tabular-nums`），而**连续正文里的普通数字**（如年份）用比例数字更自然；且「等宽」二字容易让 agent 误把正文数字改成 `monospace` 字体。
   - **建议**：改为「表格、看板、计时、价格、指标数字一律开启 `tabular-nums`（对齐列右对齐）；长文正文中的普通数字保持比例字宽」。

5. **[skills/film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L75)**：`每行 ≤ 22~35 个汉字，每框 ≤ 2~3 行`
   - **问题**：「`≤ 22~35`」在逻辑上不通（上限到底是 22 还是 35？）。R2 原文是两套场景：网页/桌面 AVG 对话框每行 **22~35 字**，短视频渲染 AVG 台词每行 **≤ 22 字**。
   - **建议**：拆清为「桌面/网页对话框每行 22~35 个汉字、每框 ≤ 3 行；短视频 AVG 台词每行 ≤ 22 字、每框 ≤ 2 行」。

6. **[skills/film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L40)** & **[skills/review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L38)**：`不用黑场淡入淡出和软件自带的花哨转场。用这三种：1. 形状匹配 2. 动作匹配 3. 屏幕嵌套` / `没有黑场淡入淡出和预设转场`
   - **问题**：R2 今敏反面清单反对的是「场景切换**只会用**黑屏淡入淡出」，不是彻底禁用；而且把转场锁死在这三种，字面上连电影最基础的「常规硬切（Straight Cut）」和「大幕结束黑场收束」都排除了。
   - **建议**：改为「镜头间以常规硬切为主，跨时空/跨场景优先用形状匹配、动作匹配或屏幕嵌套；不用软件花哨预设转场，不把黑场淡入淡出当常规切场手段（仅用于大幕切换或片尾收束）」。

7. **[skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L56-L69)**：`## 5. 动画十二法则 → 网页和代码动画`
   - **问题**：标题写「十二法则」，表格实际只列了 10 条（省略了 Solid Drawing 与 Appeal），未作说明。
   - **建议**：标题或首句补一句「（取与网页和代码动画最相关的 10 条）」。

8. **[skills/masters.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/masters.md#L4)**：`链接由调研 agent 在 2026-11 实际打开过；标「笔记」的是二手资料。`
   - **问题**：与三路调研标注不完全一致——R2 中的 YouTube/TED/Vimeo 视频仅读了检索摘要或官方简介，R1 的《Grid Systems in Graphic Design》为书目未读全文，R3 实际打开的是 `APCA in a Nutshell` 而非 `apcacontrast.com`（第 61 行）。
   - **建议**：改为「文档与官网链接经 2026-11 调研核验；视频链接仅读过简介/摘要；书目与标『笔记』的为二手整理」。

---

## 3. 不同 skill 之间的互相矛盾

1. **看板正文字号下限冲突（`foundations` vs `typography` / `ui-system`）**
   - [skills/foundations/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/foundations/SKILL.md#L16)：`正文字号不低于 14px（看板）/16px（阅读）`
   - [skills/typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L25) & [skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L69)：`看板/工具 13~14px`
   - **修法**：三处统一口径为「高密度看板/工具正文 13~14px（下限 13px），长文/营销 16~18px」。

2. **间距 4 的倍数硬规则与 `6~8` 推荐值自相矛盾（`ui-system` 内部 & `review-checklist`）**
   - [skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L12) & [L99](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L99) & [skills/review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L20)：阶梯 `4 8 12 16...`、「间距都是 4 的倍数」、「出现不在阶梯里的间距值 → 没有体系」。
   - [skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L16)：`图标与文字 6~8`（`6` 既不在阶梯里也不是 4 的倍数）。
   - **修法**：将「图标与文字」改为 `4~8`，或在阶梯里明确保留 R3 原文的「极紧凑组件微调允许 2 / 6」并同步修改验收清单。

3. **高频操作动效时长冲突（`motion` 内部 & `review-checklist`）**
   - [skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L16)：hover 列表项、命令面板、Tab 切换 → `直接切换，或 ≤100ms 的颜色变化`。
   - [skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L25)：`按下、hover、颜色变化 | 100~150ms`。
   - [skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L96) & [skills/review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L28)：`高频操作没有 >150ms 的动画`。
   - **修法**：按对象拆清——键盘/命令面板/Tab 切换/高频列表项：`0ms`（直接切换）或 `≤100ms` 纯色变；常规按钮按压与 hover：`100~150ms`；验收底线写清两档。

4. **中文行高冲突（`typography` / `review-checklist` vs `film-and-anime`）**
   - [skills/typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L81) & [skills/review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L15)：`中文行高 ≥ 1.6`。
   - [skills/film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L75)：AVG 对话框中文正文 `行高 1.4~1.5`。
   - **修法**：在 `typography` 与 `review-checklist` 中明确「长文正文中文行高 ≥ 1.6；紧凑数据表格与 2~3 行 AVG 对话框允许 1.45~1.6」。

5. **颜色系统命名与数量不统一（`ui-system` 内部 & 强调色 vs agent 色）**
   - [skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L28) 写 `1 个强调色 + 4 个状态色`，但 [L37](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L37) 只列了 3 个状态变量（`--ok / --warn / --bad`，缺 `--info`）。
   - 同文件先后出现三套灰阶命名：Geist 1~10 角色（L30）、`--surface-0/1/2`（L37）、本项目看板 `--bg / --panel / --card`（L55），未明示优先级。
   - 另外，多 agent 页面有 3 个 agent 色（橙/蓝/青），未规定**系统主按钮（CTA）应使用哪一个独立强调色（或反白高亮）**，容易与某个 agent 的身份色撞车。
   - **修法**：补全 `--info`；注明「Geist 1~10 为设计思路，本项目直接复用 `--bg / --panel / --card` 变量体系」；明确多 agent 看板主按钮用独立中性高对比色（如 `#E8E6E1` 底配深字）或统一品牌强调色，不借用任一 agent 身份色。

6. **图表「只给要讲的上色」vs「按 agent 上色」（`dataviz` 内部 & `review-checklist`）**
   - [skills/dataviz/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/dataviz/SKILL.md#L43) & [L63](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/dataviz/SKILL.md#L63) & [skills/review-checklist.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/review-checklist.md#L45) 要求「只有要讲的部分有颜色」；但 [skills/dataviz/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/dataviz/SKILL.md#L44) 同时要求「按 agent 区分时用 agent 色」（3 个 agent 并列监控图时三线皆有色）。
   - **修法**：区分「结论讲解图（默认全灰，仅高亮结论项）」与「多对象监控图（按固定语义色区分，≤ 5 色）」，同步更新验收清单。

7. **三处视频文字字数规范未标清适用场景（`typography` / `motion` / `film-and-anime`）**
   - `typography` §4 写「视频字幕：每行 ≤16~22 字」，`motion` §8 写「动态排版：横屏一屏 12~18 字、竖屏 4~10 字」，`film-and-anime` §8 写「AVG 对话框 22~35 字」。三者本质对应不同载体，但 `typography` 没注明「常规底部字幕」，agent 易混用。建议三处互相标明载体名称。

---

## 4. 写得太虚、难以直接执行的条目及改写

1. **[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L24)**
   - **原句**：`视觉重心略高于几何中心：弹窗、空状态的内容块往上提一点，底部留白大于顶部。`
   - **改写**：`视觉重心略高于几何中心：居中弹窗与空状态容器采用上紧下松的非对称留白（上下内边距约 2:3，例如 padding: 32px 24px 48px，或内容顶边落在视口 38%~45% 处而非几何居中 50%）。`

2. **[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L38)**
   - **原句**：`用 OKLCH 生成色阶：固定色相 H，按亮度 L 等距取值；两端降低彩度 C，避免亮部发灰、暗部发脏。`
   - **改写**：`用 OKLCH 生成 10 级色阶：固定色相 H，L 从 0.98 线性递减至 0.20；中性灰 C 保持 0.005~0.02；彩色中段（L 0.55~0.70）取主彩度 C 0.14~0.20，高亮端（L ≥ 0.92）将 C 收至 0.02~0.05，极暗端（L ≤ 0.25）将 C 收至 0.04~0.08，避免超出 sRGB 色域裁切。`

3. **[skills/ui-system/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/ui-system/SKILL.md#L61)**
   - **原句**：`宣传页、消费级界面：卡片 8~12px，阴影轻、软、往下偏移。`
   - **改写**：`宣传页、消费级浅色界面：卡片圆角 8~12px；阴影用两段式半透明黑且带正向 Y 偏移——常规卡片 0 1px 2px rgba(0,0,0,.06), 0 4px 12px rgba(0,0,0,.06)，弹窗/浮层 0 4px 8px rgba(0,0,0,.06), 0 12px 28px rgba(0,0,0,.10)。`

4. **[skills/typography/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/typography/SKILL.md#L74)**
   - **原句**：`西文字体在中文旁边常显小，必要时西文字号略大一点，或用 font-size-adjust 对齐。`
   - **改写**：`中西文混排西文显小时，禁止给正文英文手工套 span 改字号；优先选用 x-height 较大的无衬线（如 Inter、Segoe UI），必要时在 @font-face 中为拉丁字符范围设 size-adjust: 104%~108%，或开启 font-size-adjust 统一视高。`

5. **[skills/motion/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/motion/SKILL.md#L68)**
   - **原句**：`帧距决定重量：轻的东西快起快停，重的东西慢起慢停`
   - **改写**：`用时长与弹簧质量表达重量：轻元素（气泡、标签）短时长低质量（150~200ms，mass: 0.8，stiffness: 350）；重元素（抽屉、整页切换）长时长高质量（280~350ms，mass: 1.2~1.5，stiffness: 220）。`

6. **[skills/film-and-anime/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/film-and-anime/SKILL.md#L61)**
   - **原句**：`代码合成的统一后期层（经验值）：环境色叠加 + 角色边缘光 + 前后两层慢速浮尘粒子 + 轻微景深模糊。粒子要受光源方向影响，并分前后景。`
   - **改写**：`代码合成的统一后期层（由底到顶）：① 背景加 blur(2px~4px) 景深；② 角色后铺后景粒子（8~15 颗，2~4px，opacity 0.25~0.4）；③ 角色层叠 1~3px 环境色轮廓光；④ 全屏叠环境色渐变（mix-blend-mode: soft-light/overlay，opacity 0.12~0.25）；⑤ 顶层铺 4~8 颗大前景粒子（6~12px，blur(2px)，opacity 0.15~0.3，逆光侧提亮）。`

7. **[skills/foundations/SKILL.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/foundations/SKILL.md#L14)**
   - **原句**：`留白多的地方，细节（字距、对齐、材质）要更讲究，否则就是空。`
   - **改写**：`留白占比 ≥ 40% 的页面必须补齐三项微细节：大标题开启 font-kerning: normal 并微调字距（-0.02em）、所有元素严格对齐同一基线或左轴、底色带微弱暖/冷灰倾向或 2%~5% 纸纹/噪点（避免死白 #FFF 或纯黑 #000 裸排）。`

---

## 5. 入口页「审美立场」文案润色

原文在 [skills/README.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/skills/README.md#L8-L16) 方向已经很准，小问题在于标题写「（一句话）」下面却跟了五句、「工作的地方」略口语、「音量」在视觉语境里稍跳脱。给三个更短、更有锋芒的版本：

### 版本 A（凝练设计宣言 · 保留原意，去口水）
> ## 审美立场
> **常用处安静，关键帧响亮。**
> - **安静（工作层）**：看板、日志、表单、长文——中性灰、一强调色、严网格、高频不动。（Rams · Müller-Brockmann · Linear/Vercel）
> - **响亮（氛围层）**：片头、首屏、登场与完成——单核心意象、2~3 高对比色、卡拍大字。（Saul Bass · Paula Scher · 新海诚）
> - **节奏**：平时压住饱和与动效，把变化留给一两个高潮。（Pixar 色彩脚本 · 宫崎骏「間」）
>
> 犹豫时，选更静的那一版。

### 版本 B（极简工程风 · 最短，有行动感）
> ## 审美立场
> **干活的地方退后，出场的瞬间给足。**
> - **退后**：工具、看板、表单、文档——灰阶、单强调色、硬网格、不抢注意力。（Rams · Vignelli · Linear/Vercel）
> - **给足**：片头、首屏、角色登场、完成一刻——单一意象、强对比两三色、声画卡点。（Saul Bass · Paula Scher · 新海诚）
> - **托底**：日常够克制，高潮才炸得出来。（Pixar · 宫崎骏「間」）
>
> 拿不准时，收着做。

### 版本 C（收放两字诀 · 记忆点最强）
> ## 审美立场
> **平时收着，该响的地方一下打透。**
> - **收**：看板、日志、数据与正文——中性灰阶、单一强调色、严格网格、少动或不动。
> - **放**：片头、首屏、角色出场、任务完成——一个视觉意象、2~3 色强对比、卡节拍的大字。
> - **留**：克制是高潮的底色；没有停顿，就没有冲击。
>
> 拿不准时，先做减法。

---

VERDICT: NEEDS_FIX
