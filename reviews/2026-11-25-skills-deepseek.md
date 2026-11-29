# 执行者视角验收：共享设计 skills（初版）

> 检查范围：`skills/README.md`、7 个 `SKILL.md`、`review-checklist.md`、`masters.md`；对照 `research/design/` 三份调研、`plans/2026-11-24-final.md`（看板 token）、`plans/2026-11-25-final.md` 与 `demo/index.html`（短片定稿）。
> 只读检查，没有改动任何 skill 文件；本文件是验收输出。
> 结论摘要：骨架能用，但还不能直接当派活单的验收依据。**角色色过期、几处数字和来源对不上、跨文件规则打架**这三类必须先修。

---

## 1. 蒸馏漏掉的 8 条（按优先级）

以下每条都建议同时补进 `review-checklist.md` 的对应小节。

| # | 必须补的规则 | 放进 | 依据 / 为什么现在缺 |
|---|---|---|---|
| 1 | **响应式断点和栅格**：断点 320 / 672 / 1056 / 1312 / 1584；本项目 12 栏（Carbon 原版 16 栏）；页面边距 16 / 24 / 32 / 32 / 48；<672 单列；表格横向滚动，不缩字号；1440 和 375 各截一张验收。 | `ui-system` §2 | r3 Carbon 的 2x Grid 有完整断点表；现在只有「12 栏、边距 16/24~32/32~48」，执行者写 `@media` 时仍然要自己猜。 |
| 2 | **反馈时限**：按下 100ms 内必须有可见反馈；>400ms 给 loading（骨架/转圈）；>1s 给进度或分步状态；>10s 必须有进度 + 取消 + 超时提示。任何操作不得 1s 无反馈。 | `ui-system` §9 | r3 Norman「>1s loading，>10s 进度+取消」、Laws of UX Doherty「<400ms 保持心流」。现在只列了「加载/错误」状态，没有时限。 |
| 3 | **键盘与焦点规范**：Tab 顺序 = DOM 顺序；`focus-visible` 2px 环 + 2px offset，对相邻色 ≥3:1；Enter/Space 触发；Esc 关弹层；模态焦点陷阱并归还焦点；提供 skip link；禁止 `outline:none` 且无替代。 | `ui-system` §9 | WCAG 2.4.7 / 2.1.1、r3 Norman「不能只靠 hover」。现在只有一句「焦点状态必须可见」，没有宽度、颜色、offset 和键盘行为。 |
| 4 | **破坏性操作**：删除/覆盖/停止/批量操作必须二次确认，标题写「对象 + 后果」；能撤销的改用 5~10s undo toast；危险按钮不与主按钮同权重；确认按钮写动词（删除/停止），不写「确定」。 | `ui-system` §9、`copywriting` §4 | r3 Norman「可撤销、破坏性操作二次确认」、Polaris「破坏性操作必须二次确认」。现在只有确认弹窗的文案例子，没有触发规则。 |
| 5 | **动态字幕安全区和移动字号**：9:16 竖屏文字放在中间 70% 安全区，避开顶部 15% / 底部 15%；移动端字号 ≥32px，横屏 ≥24px；每屏 ≤2 行；底板要保证最差帧仍有 4.5:1。 | `motion` §8 | r2 动态排版明确给了「9:16 字号 ≥32px」和平台 UI 遮挡问题；现在只有字数和时长，没有安全区。 |
| 6 | **图表动画与图形诚实**：图表动画只做生长/擦除/数值滚动，≤300ms；不做弹跳、3D 旋转、飞入；lie factor（图形尺寸变化/数据变化）应接近 1；面积、体积不编码一维数值；小多图必须同尺度、同坐标。 | `dataviz` §2/§3 | r3 Tufte 的 lie factor、面积/体积失真；现在只写了「不用 3D」，没写图表动画和比例失真。 |
| 7 | **选项预算与渐进披露**：主导航 ≤5 项；同级选项 >7 就分组，>12 加搜索/推荐；首屏只放当前决策需要的信息，其余收进下一层；高频/危险操作靠近内容，点击目标 ≥44px。 | `ui-system` §9 | r3 Laws of UX（Hick / Fitts）、Apple HIG「渐进披露」。现在只讲「一屏一个主张」，没讲导航和选项数量。 |
| 8 | **30° 规则**：同一主体连续切镜，机位角度变化 ≥30°（或景别跨两档），否则会像跳切；已有 180° 轴线，缺这一条。 | `film-and-anime` §3 | r2 StudioBinder 的「180° + 30°」双红线。做视频分镜时这条和 180° 一样常用。 |

---

## 2. 事实或数字错误

**1. `skills/foundations/SKILL.md:40`、`skills/film-and-anime/SKILL.md:27`：角色色过期。**
- 原句：「新视频沿用它的角色色（Claude `#E07A55`、Gemini `#6E9BFF`、DeepSeek `#3FC8B4`）」／「本项目角色色：Claude `#E07A55`…」
- 问题：`plans/2026-11-25-final.md`（0:32 定稿）和 `demo/index.html` 已经改成 **Claude `#F08A4B`、Gemini `#8A7BFF`、DeepSeek `#3E6FDB`**。skills 写的是看板 / `agents.toml` 的 agent 标识色，把两套色混成了一套。照着写新视频会和现有 demo 资产撞色。
- 建议：分成两组并写清用途：`--agent-*`（看板 / agents.toml）和 `--char-*`（demo / 视频，取 `plans/2026-11-25-final.md`）。`foundations` §4 和 `film` §2 都改成最新角色色，并加一句「两套色不通用」。

**2. `skills/foundations/SKILL.md:12`：「Persona 系 UI 死守三色」。**
- 原句：「Experimental Jetset 只用黑白红蓝；Persona 系 UI 死守三色」
- 问题：调研只论证了 **Persona 5** 的红 + 黑 + 白（r2 第 10 节）。Persona 3 是蓝，Persona 4 是黄，「Persona 系」并不都是三色，这是把单作结论扩成了系列规律。
- 建议：改成「Persona 5 的红黑白三色 + ≥7:1 对比」。

**3. `skills/typography/SKILL.md:32`：西文正文行高上限偏松。**
- 原句：「正文 | 1.4~1.6 | 1.6~1.8」
- 问题：r1 的 Bringhurst / Butterick 口径是西文正文 **1.20~1.45**（网页常用 1.35~1.45）；r3 给的是 1.5~1.6。skills 取了 1.4~1.6，上限超过 r1，西文长文会散。两份调研本身不一致，skills 没有说明按哪份。
- 建议：西文改成 **1.35~1.5**（长文 1.4~1.45，UI 1.4~1.5）；中文保留 1.6~1.8；表下注明「西文 >1.5 只用于短行或大字号」。

**4. `skills/typography/SKILL.md:23`：阶梯里同时有 13 和 14。**
- 原句：「推荐网页阶梯（px）：`12 13 14 16 18 20 24 30 36 48 60 72`」
- 问题：r1、r3 的推荐阶梯都没有 13；13 是 Linear 这类高密度工具的实际正文值。13 和 14 同时进阶梯，很容易被拿去承担两个层级，正好违反下一句「差 2px 不能承担不同层级」。
- 建议：主阶梯写 `12 14 16 18 20 24 30 36 48 60 72`；把 13 单列成「仅高密度工具正文，和 14 二选一」。

**5. `skills/foundations/SKILL.md:16` 与 `skills/typography/SKILL.md:25` / `skills/ui-system/SKILL.md:69`：正文下限 14 和 13 打架。**
- 原句：「正文字号不低于 14px（看板）/16px（阅读）」；另一处「正文：看板/工具 13~14px」。
- 问题：同一套规范两个下限。r1 说网页正文 ≥15~16px，r3 说高密度工具 13~14px；来源有分歧，skills 取了 r3 的 13，却留了 r1 的 14。
- 建议：统一写「高密度工具 13px（只给表格/日志，行高 ≥1.5）；一般工具 14px；阅读 16px」，并在两处写同一句。

**6. `skills/ui-system/SKILL.md:44`、`review-checklist.md:22`：「边框 ≥3:1」和自家 token 矛盾。**
- 原句：「图标、边框、图表线 ≥ 3:1（WCAG 2.2 AA）」；checklist「图标和边框 ≥ 3:1」。
- 问题：同文件 §5 的 `--line #262C38` 对 `--card #171C27` 只有约 **1.2:1**（按 WCAG 相对亮度算）。如果所有边框都要 3:1，看板 token 自己就不合格。WCAG 1.4.11 要求的是「识别组件和状态所必需的边界」3:1，纯分隔线不在此列。
- 建议：改成「可交互控件 / 表达状态的边界 ≥3:1；纯分隔线 ≥1.5:1，且不能作为唯一分组手段」。另外补一个 `--line-interactive: #5C6B82`（对 `#171C27` 约 3.2:1）给输入框、可点击卡片用。

**7. `skills/motion/SKILL.md:85`：「任何文字停留不少于 6 帧」没有写 fps。**
- 原句：「任何文字停留不少于 6 帧。」
- 问题：r2 的 6 帧是 24fps（约 250ms）；60fps 下 6 帧只有 100ms，低于同段「每词 0.3~0.4 秒」的红线。
- 建议：改成时间口径：「任何文字最短停留 250ms；按 fps 换算：24fps ≥6 帧、30fps ≥8 帧、60fps ≥15 帧」。

**8. `skills/motion/SKILL.md:85`：「每 2~3 个汉字 0.3~0.4 秒」是改写过的口径。**
- 原句：「每个词/每 2~3 个汉字至少 0.3~0.4 秒」
- 问题：r2 的原规则是「每词 0.3~0.4s」，中文一屏 4~10 字；按「每 2~3 个汉字 0.3~0.4s」算，10 字要 1.5~2s，比来源慢一倍，节奏会拖。
- 建议：「英文每词 0.3~0.4s；中文每字 0.1~0.15s，一屏 4~10 字给 1.0~1.5s；最短 250ms。」

**9. `skills/film-and-anime/SKILL.md:22`：色彩脚本 6~10 格只适用于短片。**
- 原句：「先…画成一排 **6~10 格纯色块**」
- 问题：r2 说整片 **6~20 张**，30 秒以上短片才用 6~10。skills 把短片值写成了通例，长片/多段会不够用。
- 建议：「短片 / 单段 6~10 格；长片 / 多段 6~20 格；每格标段落、主色、强调色、明暗、情绪词。」

**10. `skills/typography/SKILL.md:43`：视频字幕 16~22 字没有出处。**
- 原句：「视频字幕：每行不超过约 16~22 个中文字，一屏不超过 2 行。」
- 问题：调研里没有这个数；r2 横屏动态字是 12~18，AVG 对话是 22~35。16~22 夹在中间，没标「经验值」，执行者不知道什么时候用哪条。
- 建议：标成「普通旁白字幕：16~22 字/行（经验值）」，并加一行交叉引用：动态标题用 `motion` §8，AVG 用 `film` §8。

**11. `skills/motion/SKILL.md:28`：弹窗 / 大转场时长只取了 R3 的快档。**
- 原句：「弹窗、抽屉 200~300ms」「页面或大区域转场 300~400ms」
- 问题：r2 给的是「常规组件 250~400ms、大面积 400~500ms」，M3 默认进场 400ms；skills 取了 r3 / M3 中偏快的一档，但没有写取舍。做移动端或大面积弹层时 300ms 会偏急。
- 建议：把表改成三列：「桌面工具 200~300 / 移动端 300~400 / 大面积或叙事 400~500」，并写一句「本项目的桌面看板取快档」。

**12. `skills/copywriting/SKILL.md:12`：颜文字例子和项目人格不一致。**
- 原句：「本项目的颜文字（`(ง •̀_•́)ง`）属于「点缀」：每个页面最多一两处」
- 问题：项目人格文件用的是 `(｡•̀ᴗ-)✧`、`(￣▽￣)ゞ` 这一套，没有 `(ง •̀_•́)ง`；而且「每个页面最多一两处」是 UI 文案规则，不该覆盖角色台词和聊天。
- 建议：例子换成项目现用的一套；规则改成「界面文案最多 1~2 处；角色台词 / 聊天按人格文件，不受此限」。

---

## 3. 规则冲突

| # | 冲突 | A 文件 | B 文件 | 建议 |
|---|---|---|---|---|
| 1 | 正文下限 14px 还是 13px | `foundations` §1.7：≥14px（看板） | `typography` §2、`ui-system` §7：13~14px | 按场景拆：高密度 13（仅表格/日志）、工具 14、阅读 16；两处写同一句。 |
| 2 | 中文行高 1.6 还是 1.4~1.5 | `typography` §3：中文正文 1.6~1.8 | `film-and-anime` §8：AVG 正文 1.4~1.5 | AVG 短行可以放宽，但中文不要低于 1.5；建议 AVG 用 1.5~1.6，并在 checklist 里注明「AVG 短行例外」。否则 checklist B 的「中文行高 ≥1.6」会直接判 AVG 不合格。 |
| 3 | 间距必须 4 的倍数，但图标文字 6~8 | `ui-system` §1、`review-checklist` C | `ui-system` §1 常用值「图标与文字 6~8」 | 二选一：统一成 8；或允许 2/6 只做「图标-文字」微调，并从「5/7/9/13/18/22」黑名单里排除 6。不改的话，执行者按哪边都会被另一边判错。 |
| 4 | agent 色不准大面积用，但角色登场可以拿它做主色 | `ui-system` §3：「不用作大面积背景」 | `film-and-anime` §2：「角色登场的那一段可以用他的颜色做主色」 | 这是「界面 vs 视频」的适用范围问题，不是真冲突，但要写明：视频/立绘区例外；界面组件仍只用于色条、焦点、图表、头像描边。 |
| 5 | 旧看板 token 的字号阶梯和新 typography 不一致 | `foundations` §4：「新界面优先沿用它的 token」；看板定稿只允许 12/13/15/20/28 | `typography` §2 阶梯：12/13/14/16/18/20/24/30/36… | 指定 source of truth：新页面按 typography 阶梯；旧看板的 15/28 标为 legacy，不写进新规范。否则「沿用 token」和「字号来自阶梯」互相打架。 |
| 6 | 图表 5~7 种类别色 vs 全站 1 强调 + 4 状态 | `dataviz` §4：一张图 ≤5~7 类 | `ui-system` §3：灰阶 + 1 强调 + 4 状态 | 图表分类色是唯一例外：在 tokens 里固定 6 色 palette，并注明「只用于图表系列，不进 UI 组件」。 |
| 7 | 「只动 transform / opacity」但有 blur 例外 | `review-checklist` D | `motion` §4：`filter: blur()` 少量（≤4px） | checklist 改成「只动 transform / opacity（`filter: blur ≤4px` 例外）」。 |
| 8 | 视频字幕字数三套数 | `typography` §4：16~22 字/行 | `motion` §8：竖屏 4~10、横屏 12~18；`film` §8：AVG 22~35 | 按用途分三档写清，并互相引用：普通旁白 / 动态标题 / AVG 对话。 |
| 9 | 阴影冷色 5%~10% 与暗部偏 15°~35° 单位不同 | `ui-system` §3：蓝/靛紫偏 5%~10% | `film` §6：暗部偏冷色/紫蓝 15°~35° | 不是冲突，但会被误读。UI 写「色相角度 + 等效色值」，插画写「角度 + 提饱和」；两处都标单位。 |
| 10 | 「边框 ≥3:1」和看板 `--line` 1.2:1 | `ui-system` §4、checklist C | `ui-system` §5 的 token 示例 | 见第 2 节第 6 条：区分「状态边界」和「分隔线」。 |
| 11 | 高频操作上限 100ms 还是 150ms | `motion` §1：高频 hover/命令面板「直接切换，或 ≤100ms」 | `motion` §2、checklist D：按下/hover 100~150ms，高频 >150ms 才算失败 | 写清：命令面板 / Tab / 列表项直接切换；普通 hover/按压 ≤150ms；checklist 加「命令面板无动画」。 |

---

## 4. 能不能执行

### 4.1 可以直接变成 CSS 变量或代码的

| 规则 | 落地方式 |
|---|---|
| 4/8 间距阶梯 | `--space-1…32`，用 `gap` / `padding` 取值，禁止裸值 |
| 字号 / 行高 / 字重 | `--text-*`、`--leading-*`、`--fw-*`；13 单独标「高密度」 |
| 圆角 6/8/12 | `--radius-sm/md/lg` |
| 动效时长 / 曲线 | `--dur-*`、`--ease-*`；离场单独一套 |
| 焦点 | `--focus-width`、`--focus-offset`、`--focus-color` |
| 暗色表面 / 文字 / 状态色 | `--bg`、`--panel`、`--card`、`--text`、`--muted`、`--ok/warn/bad` |
| 图表 6 色、网格线、轴标签 | `--chart-1…6`、`--chart-grid`、`--chart-axis` |
| 容器 / 行长 | `--container: 1280px`、`--measure: 65ch` |
| 颗粒 / 纸纹 | `--grain-opacity` + `::after` 的 `feTurbulence` data-URI |
| 断点 | **不能**做成 CSS 变量（变量不能进 `@media`）；只能写死，所以断点表必须进文档 |
| 强调色 ≤10% | **不能** token 化；用截图取色或「主按钮 ≤1、实心色块 ≤2、强调文字 ≤3 处」做验收 |
| 一屏一个主按钮 | **不能** token 化；DOM 里数 `[data-variant="primary"]` |
| 动画可中断 | 代码模式，不是变量；见 4.3 |

### 4.2 还缺的具体数值

| 缺什么 | 建议值 | 放哪 |
|---|---|---|
| 断点 / 列数 / 页边距 | 320 / 672 / 1056 / 1312 / 1584；4 / 8 / 12 栏；16 / 24 / 32 / 32 / 48 | `ui-system` §2 |
| 控件高度 / 表格行高 | 32 / 36 / 40；行高 36 / 40 | `ui-system` §7 |
| 弹窗 / 抽屉宽度 | `560px` / `min(840px, 94vw)` | `ui-system` §6 |
| 焦点环 | 2px，offset 2px，`#8A7BFF`（暗色） | `ui-system` §9 |
| 阴影 | `0 1px 2px rgb(0 0 0/.18), 0 1px 3px rgb(0 0 0/.12)` 起 | `ui-system` §6 |
| 图层 z-index | 10 / 20 / 40 / 50 | `ui-system` §9 |
| 9:16 字幕字号 / 安全区 | ≥32px；上 15% 下 15% 避开 | `motion` §8 |
| AVG 对话框 | 1080p 下高 28%~32%，底部安全 40px，正文 24~32px，行高 1.55 | `film` §8 |
| 颗粒 | 透明度 .03~.05，平铺 180px | `ui-system` §10 |
| 空状态 | 上下 padding 48，图标 48，标题 18，正文 14，按钮 36 | `ui-system` §9 |
| 可交互边框色 | `#5C6B82`（暗色），对卡片约 3.2:1 | `ui-system` §4 |

### 4.3 写得太虚、agent 拿到不知道怎么做——逐条改写

**1. `ui-system` §2：「视觉重心略高于几何中心……往上提一点」**
→ 改成：「容器内垂直居中后整体上移 4%（`transform: translateY(-4%)`），或 `padding-bottom = padding-top × 1.25`；弹窗底部留白至少是顶部的 1.25 倍。」

**2. `ui-system` §6：「阴影轻、软、往下偏移」**
→ 改成：
```css
--shadow-1: 0 1px 2px rgb(0 0 0 / .18), 0 1px 3px rgb(0 0 0 / .12);
--shadow-2: 0 8px 24px rgb(0 0 0 / .24), 0 2px 6px rgb(0 0 0 / .16);
```
Y 偏移 ≥ blur 的 1/2；暗色界面不用这两层，改用表面亮度 + 1px 边框。

**3. `ui-system` §3：「OKLCH 固定 H，L 等距取值；两端降低彩度」**
→ 改成可执行的 10 级：固定 H=265，L 从 0.98 到 0.20 等距（步长约 0.087）；C 取 `[0.004, 0.006, 0.009, 0.012, 0.015, 0.016, 0.015, 0.013, 0.011, 0.009]`，亮端和暗端各降一档；生成后逐级查 4.5:1。

**4. `ui-system` §10：「2%~5% 透明度的颗粒/纸纹」**
→ 改成：
```css
.grain::after {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  background-image: url("data:image/svg+xml,...feTurbulence...");
  background-size: 180px 180px;
  opacity: .04;
  mix-blend-mode: overlay;
}
```
静态，不参与动画；打印和 `prefers-reduced-data` 下关掉。

**5. `ui-system` §3：「强调色面积不超过一屏的 10%」**
→ 改成可验收的：「1440×900 下 ≤129,600 CSS px²；落地检查：主按钮 ≤1 个、实心强调色块 ≤2 个、强调色文字 ≤3 处；超了先降到 5%。」

**6. `motion` §4：「动画要可中断，从当前位置转向」**
→ 改成三种写法：① 状态切换优先用 CSS `transition`（天然可中断）；② 关键帧只做一次性不可逆动画；③ 必须用 WAAPI/JS 时，记录 `animation.currentTime` 或当前 `x/v` 作为初值重算，禁止 `reset()` 回 0。

**7. `typography` §5：「大标题略收紧 −0.01em ~ −0.03em」**
→ 改成按字号取值：「≥48px 用 −0.03em；24~36px 用 −0.02em；20px 用 −0.01em；正文 0；全大写 +0.06em。」

**8. `film` §8：「图形越狂野，颜色越少，对比越高」**
→ 改成：「氛围层文字/底板最差帧 ≥7:1；工作层 ≥4.5:1；主色 ≤3 种；用亮度而不是色相区分主体。」

**9. `copywriting` §4：「空状态 / 错误状态必须告诉用户下一步」**
→ 改成固定四段：「一句现状 + 一句原因 + 一个可点的动作（按钮或命令）+ 一个可选文档链接」；例：「还没有任务。运行 `orch plan` 开始第一份方案」后面补「查看示例」链接。

**10. `motion` §8：「任何文字停留不少于 6 帧」**
→ 改成时间表：「最短 250ms；24fps ≥6 帧、30fps ≥8 帧、60fps ≥15 帧；每词 0.3~0.4s 与这条同时满足，取更长者。」

### 4.4 建议的 `tokens.css` 草稿（只写在输出里，没有创建文件）

```css
/* ============================================================
   tokens.css — 执行者建议稿 v0.1
   把 skills 里能落成变量的规则集中在这里。
   不能落成变量的（强调色 10%、一屏一主按钮、可中断）见 4.3。
   断点不能用 CSS 变量，见文件末尾注释，@media 里写死。
   ============================================================ */

:root {
  color-scheme: dark;

  /* ---------- 字体 ---------- */
  --font-ui: "Segoe UI Variable Text", "Segoe UI", -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei UI", "Microsoft YaHei", sans-serif;
  --font-mono: "Cascadia Code", "SF Mono", Consolas, Menlo, "PingFang SC", "Microsoft YaHei UI", monospace;
  --font-display: var(--font-ui); /* 视频/海报另选 1 款，只改这里 */

  --fw-regular: 400;
  --fw-medium: 500;
  --fw-semibold: 600;
  --fw-bold: 700;

  /* 字号：13 只给高密度工具，和 14 二选一，不可同屏承担层级 */
  --text-caption: 11px;
  --text-xs: 12px;
  --text-sm: 13px;
  --text-body: 14px;
  --text-reading: 16px;
  --text-lg: 18px;
  --text-xl: 20px;
  --text-2xl: 24px;
  --text-3xl: 30px;
  --text-4xl: 36px;
  --text-5xl: 48px;
  --text-6xl: 60px;
  --text-7xl: 72px;

  /* 行高：西文 1.35~1.5；中文 1.6~1.8；AVG 短行 1.55 */
  --leading-tight: 1.1;
  --leading-title: 1.2;
  --leading-ui: 1.4;
  --leading-latin: 1.45;
  --leading-body: 1.6;
  --leading-reading: 1.7;
  --leading-avg: 1.55;

  --tracking-body: 0;
  --tracking-cjk: 0.02em;
  --tracking-title: -0.02em;
  --tracking-caps: 0.06em;

  /* ---------- 间距（4 的倍数；图标-文字也统一 8） ---------- */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-6: 24px;
  --space-8: 32px;
  --space-12: 48px;
  --space-16: 64px;
  --space-24: 96px;
  --space-32: 128px;

  --gap-icon: 8px;
  --control-h: 36px;
  --row-h: 36px;
  --card-pad: 16px;

  /* ---------- 圆角 ---------- */
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-pill: 999px;

  /* ---------- 暗色表面（看板沿用值） ---------- */
  --bg: #0D0F14;
  --panel: #121620;
  --card: #171C27;
  --overlay: #1D2431;
  --line: #262C38;               /* 分隔线，不表达状态 */
  --line-2: #323A4A;             /* hover 分隔线 */
  --line-interactive: #5C6B82;   /* 可交互边界，对卡片约 3.2:1 */
  --text: #E8E6E1;
  --muted: #8A90A0;
  --faint: #5C6475;              /* 仅装饰/禁用，不用于正文 */

  --accent: #5B8DEF;             /* 通用主操作；看板内可用 agent 色覆盖 */
  --accent-weak: #5B8DEF26;
  --ok: #7BD88F;
  --warn: #F2C46D;
  --bad: #F06A6A;
  --focus-color: #8A7BFF;

  /* agent 标识色：看板 / agents.toml */
  --agent-claude: #E07A55;
  --agent-gemini: #6E9BFF;
  --agent-deepseek: #3FC8B4;
  --agent-review: #2FA89A;

  /* demo / 视频角色色：plans/2026-11-25-final.md，勿与上面混用 */
  --char-claude: #F08A4B;
  --char-gemini: #8A7BFF;
  --char-deepseek: #3E6FDB;
  --char-user: #F5E6C8;

  /* ---------- 阴影（亮色/弹层；暗色优先表面 + 边框） ---------- */
  --shadow-1: 0 1px 2px rgb(0 0 0 / .18), 0 1px 3px rgb(0 0 0 / .12);
  --shadow-2: 0 8px 24px rgb(0 0 0 / .24), 0 2px 6px rgb(0 0 0 / .16);

  /* ---------- 动效 ---------- */
  --dur-1: 120ms;   /* 按下 / hover / 颜色 */
  --dur-2: 200ms;   /* 小弹层 / popover */
  --dur-3: 300ms;   /* 弹窗 / 页面 */
  --dur-4: 400ms;   /* 大面积转场 */
  --dur-exit-1: 100ms;  /* 离场 ≈ 进场 × 0.7~0.8 */
  --dur-exit-2: 160ms;
  --dur-exit-3: 240ms;
  --dur-exit-4: 300ms;
  --ease-out: cubic-bezier(.05, .7, .1, 1);
  --ease-in: cubic-bezier(.3, 0, .8, .15);
  --ease-inout: cubic-bezier(.2, 0, 0, 1);
  --ease-out-expo: cubic-bezier(.16, 1, .3, 1);
  --spring-stiffness: 300;
  --spring-damping: 24;
  --motion-shift: 12px;  /* 位移量；reduced-motion 时置 0 */

  /* ---------- 焦点 ---------- */
  --focus-width: 2px;
  --focus-offset: 2px;

  /* ---------- 布局（断点见末尾注释） ---------- */
  --container: 1280px;
  --measure: 65ch;
  --gutter: 24px;
  --page-pad: 32px;
  --modal-w: 560px;
  --drawer-w: min(840px, 94vw);
  --grid-cols: 12;
  --icon-sm: 16px;
  --icon-md: 20px;
  --icon-lg: 24px;

  /* ---------- 图表 ---------- */
  --chart-grid: #262C38;
  --chart-axis: #8A90A0;
  --chart-line: 2px;
  --chart-1: #6E9BFF;
  --chart-2: #F08A4B;
  --chart-3: #3FC8B4;
  --chart-4: #C792EA;
  --chart-5: #F2C46D;
  --chart-6: #F07F9C;

  /* ---------- 颗粒 / 纸纹 ---------- */
  --grain-opacity: .04;
  --grain-size: 180px;

  /* ---------- 层级 ---------- */
  --z-base: 0;
  --z-sticky: 10;
  --z-dropdown: 20;
  --z-modal: 40;
  --z-toast: 50;
}

/* 亮色：营销页 / 文档；工具界面默认暗色 */
[data-theme="light"] {
  color-scheme: light;
  --bg: #FAFAF7;
  --panel: #F1F0EB;
  --card: #FFFFFF;
  --overlay: #FFFFFF;
  --line: #DCD9D1;
  --line-2: #C7C3B9;
  --line-interactive: #8A867C;
  --text: #1A1A18;
  --muted: #5F6167;
  --faint: #8A8C93;
  --accent: #2F5FD0;
  --accent-weak: #2F5FD01A;
  --ok: #1F7A3A;
  --warn: #8A5A00;
  --bad: #B3261E;
  --focus-color: #2F5FD0;
  --shadow-1: 0 1px 2px rgb(0 0 0 / .06), 0 1px 3px rgb(0 0 0 / .10);
  --shadow-2: 0 8px 24px rgb(0 0 0 / .10), 0 2px 6px rgb(0 0 0 / .06);
}

@media (prefers-reduced-motion: reduce) {
  :root {
    --dur-1: 100ms;
    --dur-2: 150ms;
    --dur-3: 150ms;
    --dur-4: 150ms;
    --motion-shift: 0px; /* 位移归零，保留透明度/颜色反馈 */
  }
}

/* 断点（CSS 变量不能用于 @media，必须写死）：
   sm 672 / md 1056 / lg 1312 / xl 1584
   列数 4 / 8 / 12 / 12 / 12
   页边距 16 / 24 / 32 / 32 / 48
   验收：1440 桌面 + 375 手机各截一张。 */
```

---

## 5. 入口页「审美立场」润色

现在的版本意思是对的，但「工作的地方」「值得记住的瞬间」偏散文，而且四条里有两处在重复「克制」。给三个更短、更像规范的版本：

**版本 A（推荐，保留节奏感）**
> 大部分时间安静，少数瞬间响亮。
> 工具：灰阶、一个强调色、严格网格、几乎不动。
> 时刻：一个核心意象、两三种高对比色、卡拍的大字。
> 中间用节奏过渡；拿不准时，选安静。

**版本 B（更像工程规范）**
> 工具退后，瞬间上前。
> 安静 = 中性灰 + 一个强调色 + 严格秩序。
> 响亮 = 一个意象 + 高对比 + 卡点的运动。
> 先克制，高潮才有余量。

**版本 C（最短，适合放页首）**
> 平时不抢戏，该抢时只抢一次。
> 工作层守规矩；氛围层只留一个记忆点。
> 拿不准，就再安静一点。

三个版本都保留了「安静/响亮」的对立，但把「值得记住的瞬间」换成了可执行的「一个意象、2~3 色、卡拍」。

---

## 6. 结论

规范的方向对，但按现在这版派活，执行者会在字号、行高、间距、边框对比度和角色色上各踩一次坑；补完第 1 节的 8 条、修掉第 2、3 节的冲突后，可以再验一轮。

VERDICT: NEEDS_FIX
