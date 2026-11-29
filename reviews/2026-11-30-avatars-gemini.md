VERDICT: FIX

整体完成度很高：Gemini 四张差分可直接定版，四位角色同人四态对齐稳、切换不跳；`dashboard.html` 的四层玻璃体系、本地细长字体栈、去掉一刀切 `prefers-reduced-motion`、以及清空历史的安全边界与抽屉联动都准确落了地。但有 **2 张立绘存在明显穿帮/隐形**，以及 **若干交互、排版与常驻性能问题** 需要修完再放行。

---

## 一、16 张立绘审查（[aligned-sheet.png](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/raw/aligned-sheet.png) + 单图核验）

> 总评：Gemini 4 张、Claude 前 3 张、ChatGPT 前 3 张、DeepSeek 前 2 张表情与性格贴合度都很高，同角色切换头肩稳定。建议重画 **3 张**（DeepSeek 失败、Claude 失败、ChatGPT 失败），另 1 张（DeepSeek 完成）需处理顶边裁切。

### 1. DeepSeek 失败态：胸口多出一块「双围裙」穿帮（建议重画）
- **位置**：[deepseek/failed.webp](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/deepseek/failed.webp)（[deepseek-failed.state](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/prompts/deepseek-failed.state)）
- **问题**：DeepSeek 的服装是「白色系扣衬衣 + 深蓝马甲 + 腰部以下白色荷叶边围裙」，但图里双手在胸口凭空抓出一块白色兜布，同时腰部下面还挂着原本的完整围裙，从任意状态切到 `failed` 时胸口突然多出一块白布，穿帮感很强。
- **改成什么**：重画该张，去掉容易诱发胸口画围裙的 `upper edges of her apron near her chest`，改为双手慌张地轻抓领结/胸前衣襟或举在脸颊两侧。将 `deepseek-failed.state` 的 `Pose` 片段改为：
  ```text
  Pose: both hands raised flusteredly near her collarbone/cheeks with fingers lightly curled (or gently gripping the ends of her navy collar ribbon), keeping her white buttoned bodice and waist apron completely unchanged and matching the idle portrait's exact outfit structure, no extra cloth over her chest.
  ```
- **严重程度**：高

### 2. Claude 失败态：脸颊裂纹脏点穿帮 + 警告符在暗底隐形 + 轮廓与空闲雷同（建议重画）
- **位置**：[claude/failed.webp](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/claude/failed.webp)（[claude-failed.state](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/prompts/claude-failed.state)）
- **问题**：
  1. 脸颊左侧下颌处多出一条褐红色锯齿状划痕（模型把 `loose orange hair strands` 和 `cracked` 混画成脸部伤痕），放大非常出戏；
  2. 右侧的裂开菱形警告符画成了极淡的灰白细线框，没有暗红发光，在暗底（[aligned-sheet.png](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/raw/aligned-sheet.png)）上几乎完全消失；
  3. 持棒的右手和身体姿态与 `idle` 几乎完全重叠，在小尺寸角色舱里与 `idle` 辨识度偏低。
- **改成什么**：重画该张，删掉易引发脸部穿帮的散落发丝描述，明确警告符为发光的裂开暗红菱形，并让另一只手动作与 `idle` 拉开区分。将 `claude-failed.state` 改为：
  ```text
  State: Failed, composed troubleshooting. Expression: brows clearly furrowed, lips pressed in calm self-reproach, eyes downcast toward the right (dignified, never comical, keep skin of cheeks completely clean). Pose: left hand raised with two fingertips lightly pressing her temple, right arm lowered naturally by her side holding the slim closed baton angled downward behind her skirt (distinct from idle pose). Effects: one clearly visible glowing translucent crimson-amber cracked warning diamond glyph with soft red edge glow floating beside her shoulder, high contrast against a dark background.
  ```
- **严重程度**：高

### 3. ChatGPT 失败态：与完成态姿势/法球过于雷同，缺乏裂解感（建议重画）
- **位置**：[chatgpt/failed.webp](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/chatgpt/failed.webp)（[chatgpt-failed.state](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/prompts/chatgpt-failed.state)）
- **问题**：与 [chatgpt/done.webp](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/chatgpt/done.webp) 一样是「右手向左伸出、掌心上方浮着一颗完整圆球绳结」，只是略暗且多了几粒黑点（在黑底看板上看不见）；表情和龙翼变化也偏弱，从 `done` 切到 `failed` 时一眼难辨是受挫态。
- **改成什么**：重画该张，把完整圆球改成明显裂成碎片、带暗红微光的残缺绳结，龙翼收紧更明显，手势改为略低或手指微蜷以和 `done` 的平稳托举拉开剪影。将 `chatgpt-failed.state` 改为：
  ```text
  State: Failed, cold setback. Expression: clear composed frown with brows knitted and mouth downturned, eyes glancing down in quiet displeasure and reluctance. Pose: dragon wings folded tightly inward and drooping lower behind her back, left hand pressed lightly against her chest, right hand held lower near waist height with fingers slightly curled downward as a fractured silver rope-knot sigil splits apart into 3–4 separated shards above her palm. Effects: clearly visible glowing dull-crimson and pale-silver broken knot fragments dissolving into faint red-violet sparks (readable against a dark background), dignified and restrained.
  ```
- **严重程度**：中

### 4. DeepSeek 完成态：头顶心形水花紧贴画布顶边，在角色舱会被裁切
- **位置**：[deepseek/done.webp](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/deepseek/done.webp)（配合 [dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L408) 的 `object-position: 50% 14%`）
- **问题**：心形水花紧贴 `y = 0` 顶边。角色舱按 `object-fit: cover; object-position: 50% 14%` 裁剪且完成态会触发 `translateY(-5px)` 上弹，心形水花在 1440 / 1280 档会被顶部裁掉大半甚至完全看不见。
- **改成什么**：二选一（建议前者更稳）：
  - 重画或微调 `deepseek-done.state` 的 `Effects`，把水花移到呆毛侧上方并留顶距：
    ```text
    Effects: a small cute glowing aqua heart-shaped water splash curving gracefully just beside her ahoge and upper-left of her head (keeping at least 6% clear margin below the top canvas edge so it is never cropped), with a few tiny sparkling droplets.
    ```
  - 或在前端给 DeepSeek 单独收紧顶裁偏移（如 `.char-deepseek .char-still img{object-position:50% 4%}`），确保头顶水花完整露出。
- **严重程度**：中

### 5. Claude 完成态：指挥棒突然变粗（小瑕疵，可选顺手修）
- **位置**：[claude/done.webp](file:///C:/Users/zhang/Desktop/agent-workflow/assets/characters/claude/done.webp)
- **问题**：`idle` / `working` 里指挥棒是纤细锥形棒，`done` 里突然变成粗三倍、两端带粗金套的圆筒状短棍，切换时道具形态有轻微跳变。
- **改成什么**：若后续重刷顺手在 `claude-done.state` 的 `Pose` 里补一句 `holding the same very slim, tapered black-and-gold conductor's baton as in the idle portrait`；不单独为此耗额度也可接受。
- **严重程度**：低

---

## 二、`dashboard.html` 审查

### 6. `watchOptics()` 无条件 60fps 永驻空转，违背性能预算
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2671-L2708)
- **问题**：页面打开且可见时，`watchOptics` 无论鼠标/陀螺仪有没有动，每帧都在末尾无条件 `requestAnimationFrame(watchOptics)`。看板长时间挂在副屏静止不动时也会持续每秒 60 次唤醒主线程，和方案要点 1「仅由 `pointermove` 触发、节流在 `rAF` 内」不符。
- **改成什么**：改成按需调度——只在 `onOpticalPointer` / `onOrientation` / `invalidateOptics` 置 `opticalDirty = true` 且 `!opticsFrame` 时才申请一帧 `requestAnimationFrame(drawOpticsFrame)`；帧率降级检测仅在连续有输入驱动渲染时统计（例如两次连续渲染间隔 `< 120ms` 才计入连续帧样本），鼠标静止时 `rAF` 彻底停转。
- **严重程度**：高

### 7. 960–1199px 档位下台词气泡遮挡名牌，且 `working` 缩放 / `done` 扫光溢出立绘区
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L504-L509)
- **问题**：960–1199px 档角色舱高 `108px`（左图 36% + 右名牌 64%）。为让 `.char-bubble` 变宽，`.char-art` 被设成了 `overflow: visible`：
  1. 说话或悬停时，宽约 `155px` 的 `.char-bubble` 压在 108px 横条内部，**同时盖住角色脸部和右侧名牌文字**；
  2. `.char-pose`（`scale(1.025)`）和 `.char-art::after`（`inset: -35%` 完成扫光）在 `.char-blink` 外层，失去 `.char-art` 裁切后会溢出盖到 `.char-plate` 上。
- **改成什么**：该档位保持 `.char-art{overflow:hidden}`，将 `.char-bay` 改为 `overflow:visible`（反光层 `.glass-optics` 和 `.char-bay::before` 本身已有 `border-radius:inherit`），并将 `.char-bubble` 移为 `.char-bay` 的直接子元素（或在该断点改为垂挂在舱体下缘外侧）：
  ```css
  @media (max-width:1199px){
    .char-bay{overflow:visible}
    .char-art{overflow:hidden;border-radius:var(--radius-lg) 0 0 var(--radius-lg)}
    .char-plate{border-radius:0 var(--radius-lg) var(--radius-lg) 0}
    .char-bubble{top:calc(100% + 4px);bottom:auto;left:0;right:0;width:auto;z-index:15}
  }
  ```
- **严重程度**：高

### 8. Claude 气泡占位符逻辑有误，且一般角色名牌在 `working` 时「工作中」重复两行
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2447-L2451)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2487)
- **问题**：
  1. 当 Claude 自己运行审查或执行任务（后端 `detail` 为 `"审查中"` / `"执行中"`）时，`parallel` 正则匹配不到，fallback 成 `"1"`，导致名牌写「审查中」，气泡却说「统筹推演中 · 1 项并行」——既与名牌矛盾，「1 项并行」也不合汉语习惯；
  2. 一般角色（ChatGPT / Gemini / DeepSeek）进入 `working` 时，后端 `detail` 为 `"工作中"`，前端 `.char-state` 已显示 `▶ 工作中 · 01:23`，紧接着下一行 `.char-detail` 又显示一行 `工作中`，内容完全重复还多占一行高度。
- **改成什么**：
  1. 保留 `CHARACTERS.claude.lines.working` 原句不动（兼容定稿文案），仅在替换时按 `detail` 兜底：
     - `detail` 含 `N 项并行` 且 `N >= 2` → `统筹推演中 · {N} 项并行`
     - `detail` 为 `"审查中"` → `正在审查变更与边界，请稍候`
     - `detail` 为 `"执行中"` → `正在亲自处理任务 · {elapsed}`
     - 其余单任务统筹（`N === 1`）→ `统筹推演中 · 1 项进行中`
  2. L2487 去重：
     ```js
     const detailText = bay.view.detail && bay.view.detail !== CHAR_STATUS[pose] ? bay.view.detail : "";
     setCharacterText(bay.detail, detailText);
     ```
- **严重程度**：中

### 9. 瞳孔反光 `.char-glint` 落在刘海/额头上，且未避开 Claude 闭眼态
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L421-L428)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2423-L2433)
- **问题**：`.char-glint` 使用 `top: var(--eye-y, 18%)`，而 `--eye-y` 在全文件里从未赋值。在 `object-fit: cover; object-position: 50% 14%` 下，四位角色的实际眼高落在 `.char-art` 的 `22%–30%` 处，导致白色光点每隔 5 秒在角色的额头/刘海上闪一下；且 `claude` 处于 `done`（闭眼）时也会继续闪。
- **改成什么**：按角色配置 `--eye-y`（如 `.char-claude{--eye-y:23%}`、`.char-gemini{--eye-y:30%}`、`.char-chatgpt{--eye-y:26%}`、`.char-deepseek{--eye-y:27%}`），并在 `scheduleBlink(bay)` 里跳过 `bay.key === "claude" && bay.view.state === "done"`。
- **严重程度**：中

### 10. 窄屏角色徽章和兜底占位里，Claude 与 ChatGPT 同为字母 `C`
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L304-L307)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L616-L621)
- **问题**：`< 960px` 播报条右侧 4 枚状态徽章分别是 `C / G / C / D`，在 `idle` 态下边框颜色也相同，仅凭文字根本无法区分两个 `C` 谁是 Claude 谁是 ChatGPT，不符合 `design-ui §4`「不只靠颜色区分」和 `review-checklist C`。
- **改成什么**：将 4 位角色的短标识改为互不冲突的两字母或单字区别：`CL` / `GM` / `GP`（或 `CX`）/ `DS`（同步改 `.char-*` 的 `--identity` 和 `.char-badge` 按钮文字；字号设为 `11px` 或宽 `30px` 保持正圆），并给 `.char-badge` 在默认态加一条极细的角色色左点或文字色提示。
- **严重程度**：中

### 11. 角色名牌缺少 `design-film §8` 要求的角色色色条；`.char-bay` 外框过亮压过切面反光
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L369)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L437-L441)
- **问题**：
  1. 对照 `design-film §8`「名牌用角色色做一条色条」，目前 `.char-plate` 在 `idle` 和 `done` 态下完全没有角色色标识，和中间对应泳道（顶部有 `2px solid var(--c)`）的视觉配对偏弱；
  2. `.char-bay` 全边框用了 `1px solid var(--line-interactive)`（`#64748B` 亮灰），而 `.topbar` / `.flow-wrap` / `.lane` / `.events-panel` / `.card` 都是 `rgba(255,255,255,.08~.10)`。四块大侧舱顶着粗亮的灰框，反而抢了中央指挥台层级，也把 `.glass-edge` 的 1px 指针切面反光盖住了。
- **改成什么**：
  1. 在 `.char-plate` 左侧增加角色色色条：`border-left: 2px solid var(--character-color)`（右侧两舱也可以放右侧或统一放名牌左侧，与 `.char-bubble` 统一）；
  2. `.char-bay` 默认边框改回 `1px solid var(--glass-line)`（与其余 L1 玻璃块统一，切面反光才能透出来），仅在 `:hover` / `:focus-visible` 提亮到 `var(--character-color)`，并给名牌底部的状态行或交互焦点保持清晰可见的 `:focus-visible` 焦点环。
- **严重程度**：中

### 12. 点击角色舱高亮泳道后常驻不消，无法取消
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2568-L2577)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L1576-L1589)
- **问题**：点击某个角色舱会把 `characterHighlight` 设为她的泳道 key，之后无论关闭抽屉还是点击页面空白区，这个高亮永远不会清除（鼠标移到别的泳道时临时覆盖，移开后旧高亮又弹回来）。
- **改成什么**：在 `closeDrawer()` 时清空 `characterHighlight = null; paintHighlight();`，且当用户再次点击已高亮的同一角色舱（或没有对应任务可开抽屉时在 2.5 秒后自动淡回）允许取消高亮。
- **严重程度**：中

### 13. `⋯` 菜单每次打开都闪现「正在读取历史记录…」，违背 400ms 响应时限规则
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2769-L2786)
- **问题**：本地 `/api/history/count` 通常几毫秒返回，但 `readHistory()` 每次都会立刻写入 `"正在读取历史记录…"` 并禁用菜单项，几毫秒后再删掉文字、菜单高度收缩一次，肉眼可见闪跳。违背 `design-ui §9`「400ms 内能完成的操作，直接完成，不加 loading」。
- **改成什么**：用 300ms 延迟计时器控制 loading 文案——请求发起后若 300ms 内返回则直接渲染最终状态，超过 300ms 仍未返回才显示 `"正在读取历史记录…"`；且首次打开时可先基于当前 `state.runs` 中已结束条数设初始禁用态减少按钮状态跳变。
- **严重程度**：低

### 14. `.char-bubble` 缺少 `tabular-nums`，倒计时/计时每秒跳宽
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L450-L456)
- **问题**：ChatGPT 和 DeepSeek 工作中台词包含 `{elapsed}`（如 `正在编织代码 · 01:23`），每秒更新一次，但 `.char-bubble` 未加入 `font-variant-numeric: tabular-nums`（[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L52) 漏了它），数字每秒跳动导致气泡文字轻微左右抖动，违背 `design-typography §6` / `review-checklist B`。
- **改成什么**：在 `.char-bubble`（或 L52 的选择器列表）加上 `font-variant-numeric: tabular-nums`。
- **严重程度**：低

### 15. 鼠标离开窗口时玻璃高光硬跳回顶边正中；`#more-menu` 开关未走淡入淡出
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2620-L2624)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2658-L2661)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2756-L2761)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L2877-L2884)
- **问题**：
  1. 指针离开窗口触发 `resetOpticalPointer` 时，`opticalInput = null` 会把每块玻璃的高光瞬间硬跳到 `(50%, 0px)`，且无鼠标状态下每块面板顶边正中都挂着一团很亮的 `0.44` 白斑；
  2. `#more-menu` 复用了 `.popover` 的过渡样式，但打开时同步 `hidden = false` + `classList.add("show")` 跳过了入场动画，关闭时 `closeMore` 没有移除 `.show`。
- **改成什么**：
  1. 给 `.glass-optics` 增加活跃态类名（如 `.is-lit`），仅在指针进入或陀螺仪激活时 `opacity: 1`，指针离开后用 `transition: opacity 240ms var(--ease-out)` 柔和淡出回静默态（保留顶沿 1px `--glass-cut` 即可）；
  2. `#more-menu` 打开和关闭参照 `openScreenPop` / `closeScreenPop` 的 `rAF` + 移除 `.show` 写法（或 0ms 瞬开瞬关并去掉 `.popover` 过渡，保持行为一致）。
- **严重程度**：低

### 16. `prefers-reduced-motion` 下抽屉开关没有 150ms 淡入淡出
- **位置**：[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L159-L160)、[dashboard.html](file:///C:/Users/zhang/Desktop/agent-workflow/dashboard.html#L570)
- **问题**：减弱动效规则里给 `.drawer` 写了 `transition: opacity 150ms var(--ease-out)`，但 `.drawer` 本身仍靠 `transform: translateX(103%)` 显隐、并未在关闭态设 `opacity: 0; pointer-events: none`，结果减弱动效下抽屉实际是 0ms 硬闪。
- **改成什么**：在 `@media (prefers-reduced-motion:reduce)` 内补上：
  ```css
  .drawer{transform:none;opacity:0;visibility:hidden;pointer-events:none;transition:opacity 150ms var(--ease-out),visibility 0s linear 150ms}
  .drawer.open{opacity:1;visibility:visible;pointer-events:auto;transition:opacity 150ms var(--ease-out),visibility 0s}
  ```
- **严重程度**：低

---

### 核验通过项（无需改动）
- **16 句台词原文**：与方案 B 要点 3.3 第 4 条逐字一致；切态 3.5s 自动显现 + 悬停显示逻辑正确。
- **清空历史文案与安全边界**：菜单项（`清空历史记录…` / `暂无已结束的历史记录`）、弹窗标题与两种正文说明、按钮（`清空历史` / `取消`、`autofocus` 落安全项、`#151017` 配 `--bad` 对比度 ~6.3:1 达标）、10 秒撤销提示与恢复失败文案全部与方案一致；抽屉正看被清记录会自动关闭、运行中记录不断流。
- **字体与无外链**：`Bahnschrift` + `Segoe UI Variable` + `Noto Sans SC` + `Cascadia Code` 全部本地零外链，最粗 500，300 仅用于 `≥ 18px`，旧 `15px` 非阶梯字号已清除。
- **角色呼吸与失败态**：四位互质周期（4.8s / 5.4s / 3.7s / 4.2s）、工作提速 15%、失败静止且不横抖（80ms 快切 + 暗红内框）、404 剪影占位、`document.hidden` 暂停动画均已到位。
