# orch 看板大修 · 方案 A（Claude）：四位角色立绘 + 玻璃指挥台 + 清空历史

需求见 [brief](2026-11-30-avatars-brief.md)。用到的 skill：`design-film`（§8 AVG 立绘）、`design-ui`、`design-motion`、`design-typography`、`design-copywriting`。

---

## 0. 一句话
**四位角色站在两侧，中间是一块悬在她们之间的玻璃指挥台。谁在干活，谁身后的光就亮起来，透过玻璃映到台面上。**

玻璃不是装饰：它解决「四个角色 + 一个高密度看板」挤在一屏的问题。台面半透明，角色和她们的光能「透」进来，但文字仍然在一层干净的底上，阅读层是收的（design-film §8：氛围层放，阅读层收）。这正面回应了 `design-foundations`「说不出要表达什么的玻璃拟态」那一条：**这里的玻璃表达的是「谁在工作」**。

---

## 1. 四位角色

| 角色 | 一句话性格 | 在 orch 里的身份 | 标志动作 / 道具 |
|---|---|---|---|
| **Claude**（橙发、花饰长裙） | 沉静的指挥家，话少，掌控全场 | 总指挥 | **指挥棒**（orch = orchestra） |
| **ChatGPT**（白发龙娘） | 高贵、可靠、力量感，平时有点慵懒 | 执行·优先 | **龙翼 + 淡紫色的符文光阵** |
| **Gemini**（蓝紫猫娘，异色瞳） | 好奇、灵感多、有点调皮 | 副指挥·灵感和文案 | **星形羽毛笔**，在空中写出星光 |
| **DeepSeek**（深蓝鲸鱼女仆） | 勤快、认真、有点冒失 | 执行·后备 | **托盘和茶杯**；鲸尾、喷水 |

### 1.1 十六张差分

统一规则（design-film §8）：**同一角色 4 张的头身位置像素级对齐**，四个角色的**眼睛高度一致**；只换表情、手、道具和特效，**站位、取景、服装不变**。
左侧两位面朝右（看向中间的看板），右侧两位面朝左。

| | 空闲 | 工作中 | 已完成 | 失败 |
|---|---|---|---|---|
| **Claude** | 双手交叠在腰前，指挥棒横握；眼睛半垂、嘴角很浅的笑，看向观众 | 右手举起指挥棒指向画面中央，左手掌心朝外；目光专注看向中央；棒尖拖出一缕橙色光迹 | 指挥棒收到胸前，微微欠身、闭眼浅笑；几片橙色花瓣飘落 | 指挥棒垂下，左手按着太阳穴，眉头皱起、视线落在手里一张派活单上；一滴冷汗 |
| **ChatGPT** | 双翼半收，龙尾在脚边卷成一圈；手轻搭在身前，眼神有点困、平静 | 双翼张开，右手抬起，掌心浮着一圈淡紫色符文光阵；尾巴扬起；眼神锐利、嘴唇微张（念咒） | 一手叉腰、一手按在胸口，自信微笑；翼放松张开，周身一层淡淡的光 | 双翼耷拉、尾巴瘫在地上；抱着一个裂开的绳结饰品，眼角带泪、脸红（像是「力气用完了」——对应额度用完的交接） |
| **Gemini** | 手指拨弄头上的星形发饰，尾巴左右摇；猫嘴 ω 微笑，异色瞳看向观众 | 握着星形羽毛笔在空中书写，留下一串星光字迹；耳朵向前竖起、眼睛发亮 | 双手比猫爪「喵」的手势，闭眼笑成 >< ；身边迸出几颗星星 | 耳朵向后压平、尾巴炸毛；抱着一颗揉皱的纸星星，嘟嘴、眼泪汪汪 |
| **DeepSeek** | 双手端着托盘放在身前，托盘上一杯茶；歪头、礼貌微笑；鲸尾放松 | 袖子挽起，一手抱一摞文件、一手拿笔飞快地写；身边冒出小气泡；鲸尾翘起 | 提裙行礼，温柔微笑；头顶喷出一小束心形水花 | 托盘打翻、茶杯在半空，慌乱哭脸「呜哇」；耳鳍耷拉 |

### 1.2 生图（交给 GPT，即 Codex 的 image generation）
- 工具：`~/.claude/skills/dakimakura-print/scripts/codex_image.py`（调用 `codex exec`，图从 `~/.codex/generated_images` 取出）。由 Claude 在本机跑，不派给沙箱。
- 规格：**1024×1536 竖图、透明背景、膝上构图（头顶到膝盖）**，头顶留 6% 边，眼睛在距顶 22% 的水平线上；四分之三侧身，左侧角色朝右、右侧角色朝左。
- 一致性做法：
  1. 每位角色先出「空闲」，参考图 = 用户给的三视图；
  2. 其余三张以「空闲」+ 三视图为参考，prompt 写 `recreate as faithfully as possible, keep the same framing, scale and head position, change ONLY the expression, hands, props and effects`；
  3. 出完跑一个对齐脚本：按透明通道找到头顶和左右边界，统一缩放、平移到同一坐标，输出 `assets/characters/<agent>/<state>.webp`（压到每张 ≤ 250 KB）。
- prompt 模板（英文，示例：Claude · 工作中）：
  ```
  Anime character illustration, the same girl as in the reference sheet: long straight orange hair,
  orange flower hair ornament with black ribbon, amber eyes, white blouse with frilled collar and black
  cravat, cream long dress with orange and black layered panels and floral embroidery, black corset belt.
  Knee-up portrait, three-quarter view facing right, transparent background, 1024x1536, clean cel shading,
  soft rim light, same art style as the reference.
  Pose: raising a slim conductor's baton toward the right with her right hand, left palm open,
  focused eyes looking right, a thin orange light trail following the baton tip.
  ```
- 16 张 + 重画，大约要用 20~30 次生图额度（ChatGPT 账号）。

### 1.3 状态怎么算（从 runs 推出来）
| 角色 | 对应的 agent | 工作中 | 已完成 / 失败 |
|---|---|---|---|
| Claude | `claude`、`claude-review`，以及**整体流程** | 有任何任务在跑（她在指挥）或 claude 自己的任务在跑 | 看板 stage 为 `waiting_decision` / `approved` → 已完成；`error` → 失败 |
| ChatGPT | `codex` | 有 codex 任务在跑 | 最近一次结束的 codex 任务 done → 已完成；failed / lost / 额度交接 → 失败 |
| Gemini | `gemini` | 同上 | 同上 |
| DeepSeek | `deepseek` | 同上 | 同上 |

- 「已完成 / 失败」保持 **20 分钟**，之后回到「空闲」；点角色会打开她最近一次任务的抽屉。
- 角色下面有一张玻璃名牌：名字、身份（总指挥 / 执行·优先 …）、状态词（`待命` / `工作中 · 02:14` / `交付了` / `失败了`）、当前任务标题一行。

### 1.4 微表演（design-motion，全部只动 transform / opacity）
- 呼吸：立绘整体 `scaleY` 1 → 1.006，4.2 s 一个周期，四人相位错开。
- 切换差分：两张图 100 ms 交叉淡化 + 2 px 上弹（design-film §8）。
- 工作中：身后的光斑亮度在 0.55 ↔ 0.8 之间 2.4 s 呼吸。
- 已完成：一次 600 ms 的高光扫过名牌；失败：名牌左边框变红，**不抖动**（抖动太吵）。
- `prefers-reduced-motion`：关掉呼吸和扫光，差分切换改为直接替换。

---

## 2. 玻璃指挥台

### 2.1 层级（从后到前）
1. **背景**：`#0B0D12`，四个角落各一团大的柔光（角色色，模糊 120 px，平时透明度 0.18；该角色工作中时 0.45）。
2. **立绘层**：左右两栏的角色，站在光前面。
3. **玻璃层**：中间看板的每块面板（顶栏、播报条、流转图、泳道、事件流、抽屉）。
   - `background: rgb(255 255 255 / .045)`，`backdrop-filter: blur(18px) saturate(140%)`
   - 1 px 边：上沿 `rgb(255 255 255 / .16)`、其余 `rgb(255 255 255 / .07)`（光从上方来）
   - 内阴影 `inset 0 1px 0 rgb(255 255 255 / .06)`，外阴影 `0 12px 40px rgb(0 0 0 / .35)`
   - 圆角 12 px（大面板）/ 8 px（卡片）
4. **反光层**：每块玻璃上一个 `::before`，`radial-gradient(420px circle at var(--mx) var(--my), rgb(255 255 255 / .10), transparent 60%)`。

### 2.2 物理反光
- 鼠标移动时，用一个 `requestAnimationFrame` 节流的监听更新各面板的 `--mx/--my`（相对面板坐标），高光跟着鼠标走——像台灯照在玻璃上。
- 面板**不倾斜**（倾斜会让文字发虚，看板要能读）；只有角色名牌做 ≤ 2° 的 3D 倾斜。
- 鼠标离开窗口时，高光 600 ms 缓回到左上角的默认位置。
- 性能：玻璃面板 ≤ 10 块；`backdrop-filter` 本身不做动画（motion 规范：动画只用 transform/opacity）；`document.hidden` 时停掉监听。
- `prefers-reduced-motion`：高光固定在左上角，不跟鼠标。
- 不支持 `backdrop-filter` 时退回到不透明的 `#141822`。

### 2.3 字体（简洁、细长）
| 用途 | 字体 | 字重 |
|---|---|---|
| 西文和数字 | `Segoe UI Variable Display`（≥ 20 px）/ `Segoe UI Variable Text` | 大字 **300**，正文 400，强调 600 |
| 中文 | `Noto Sans SC`（可变字重），后备 `DengXian`、`Microsoft YaHei UI` | 大字 **300**，正文 400，强调 500 |
| 计数和计时 | 同上 + `tabular-nums`，字距 +0.02em | 300 |
| 代码和日志 | 保持 `Cascadia Code` | 400 |

- **细体只用在 ≥ 20 px 的字**（顶栏计数、角色名、面板标题、计时），13~15 px 的正文和标签仍然用 400——这样遵守 `design-typography`「小字不用 300 及以下」，同时整体观感是细长的。
- 西文大标题字距 +0.04em，中文不加字距。

### 2.4 颜色微调（可选，需要你定）
角色设定和现在的 agent 色有两处对不上：DeepSeek 立绘是深海蓝，看板里却是青绿 `#3FC8B4`；ChatGPT 立绘是白银带淡紫，看板里是偏粉的紫 `#C792EA`。建议改成：
Claude `#E07A55`（不变）· ChatGPT `#C9C3F0`（白银淡紫）· Gemini `#9B7BFF`（猫娘的紫）· DeepSeek `#3E6FDB`（深海蓝，和视频规范里的角色色一致）。

---

## 3. 布局

```
┌──────────┬───────────────────────────────────────────┬──────────┐
│  Claude  │  顶栏（玻璃）                                │ ChatGPT  │
│  立绘     │  播报条                                     │  立绘     │
│ [名牌]    │  协作流转图                                  │ [名牌]    │
├──────────┤  泳道 · 事件流                              ├──────────┤
│  Gemini  │                                           │ DeepSeek │
│  立绘     │                                           │  立绘     │
│ [名牌]    │                                           │ [名牌]    │
└──────────┴───────────────────────────────────────────┴──────────┘
```
- 两侧栏宽 `clamp(220px, 17vw, 340px)`；每格上下各占一半高度，立绘按格子高度等比缩放，名牌压在立绘膝盖处。
- 立绘的头可以**越过**格子上边界一点（立体感），但不压到顶栏的文字上。
- 1920 宽：栏宽 340；1440：260；1280：220。
- **< 1180 宽**：两侧栏收成顶栏下方一条 56 px 高的「头像条」（四个圆形头像 + 状态点），立绘不显示。
- 协作流转图里原来的四个 agent 节点保留（它表达的是流转关系），但节点颜色跟着新角色色。

---

## 4. 清空历史
- 入口：顶栏右侧新加一个 `⋯` 菜单 → `清空历史记录…`；命令行 `orch clear`（加 `--yes` 跳过确认）。
- 确认弹窗：
  - 标题：`清空历史记录？`
  - 正文：`会清掉 {n} 条已结束的记录和它们的日志。正在运行的 {m} 个任务不受影响。派活单、回执、方案和审查报告都不会动。`
  - 按钮：`清空`（危险色）/ `取消`
- **可以撤销**：不是直接删，而是把记录和日志移到 `.orch/archive/<时间>/`。清完弹提示 `已清空 {n} 条记录` + `撤销` 按钮（8 秒内）。
- 后端：`POST /api/history/clear {"project"?}` → `{"ok":true,"archived":n,"kept":m,"archive":"<id>"}`；`POST /api/history/restore {"archive"}`。都要 `X-Orch: 1`。
- 归档超过 30 天的自动删掉（启动服务时检查一次）。

---

## 5. 分工
| 派活单 | 类型 | 内容 |
|---|---|---|
| `avatars-art`（Claude 自己做） | — | 用 codex_image.py 出 16 张图、对齐、压缩；你先看 4 张「空闲」再出剩下 12 张 |
| `history-clear` | 后端 | `orch clear`、两个接口、归档清理、单测 |
| `glass-ui` | 前端 | 玻璃层级、反光、字体、布局、角色栏和状态推导、清空历史的界面 |

按新分道都是 Codex 优先。`history-clear` 和 `avatars-art` 可以和 `glass-ui` 并行（`glass-ui` 先用占位图）。

## 6. 验收
- 自动化：状态推导函数的单测（四种状态 × 四位角色）、清空/撤销接口测试、看板不引用外链、立绘文件都在且尺寸统一。
- 人工：Claude 截图（1920 / 1440 / 1280 / 1100）；**16 张差分并排对齐检查**（眼睛高度线）；Gemini 审文案和角色表演；你最后看一遍。
