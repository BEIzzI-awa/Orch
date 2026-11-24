# orch 介绍短片 · 分镜与视觉规范（Claude）

一句话主题：**一个主控，一支 AI 小队。**
规格：1920×1080，30fps，约 34 秒，无声（不配音、不配乐）。

---

## 1. 视觉语言

气质：深色终端 + 看板的冷静感，靠「三种 agent 颜色」做唯一的彩色信息。克制、留白多、动作少但干净。

### 颜色（全部用 CSS 变量）
| 变量 | 值 | 用途 |
|---|---|---|
| `--bg` | `#0D0F14` | 背景 |
| `--bg-2` | `#151922` | 卡片底 |
| `--line` | `#262C38` | 描边、分隔线、网格 |
| `--text` | `#E8E6E1` | 主文字（暖白，不要纯白） |
| `--muted` | `#8A90A0` | 次要文字 |
| `--claude` | `#E07A55` | Claude（主控，珊瑚橙） |
| `--gemini` | `#6E9BFF` | Gemini（蓝） |
| `--deepseek` | `#3FC8B4` | DeepSeek（青绿） |
| `--ok` | `#7BD88F` | 通过 / done |

背景：`--bg` 上铺一层极淡的点阵网格（点 1px，间距 32px，`--line` 色，透明度 40%），再加一个从画面中心偏上的大径向暗角，四角更暗。全片背景不动。

### 字体（只用本机字体，不联网）
- 中文/标题：`"Microsoft YaHei UI", "Microsoft YaHei", sans-serif`，标题 font-weight 700，字距 0.02em
- 英文/代码：`"Cascadia Code", "Cascadia Mono", Consolas, monospace`
- 字号基准：大标题 160px、副标题 44px、卡片标题 40px、正文 28px、代码 30px

### 动效原则
- 所有动画都是**时间 t 的纯函数**（见 §4），缓动统一用 `easeOutCubic`（入场）和 `easeInOutCubic`（位移）
- 入场 = 透明度 0→1 + 向上位移 24px→0，时长 0.5s；元素之间错开 0.12s
- 转场 = 上一幕整体淡出 0.4s，同时下一幕淡入（交叉 0.4s），不要花哨转场
- 不要旋转、弹跳、缩放过冲

---

## 2. 分镜

| # | 时间 | 画面 | 文案（逐字使用） |
|---|---|---|---|
| 1 | 0.0–3.0 | 画面中央一个终端提示符 `❯`，光标闪烁（周期 1s）。0.6s 起逐字打出命令，每字 0.05s | `python orch.py dashboard` |
| 2 | 3.0–7.0 | 终端上移淡出。大标题 `orch` 居中（等宽字体，`--text`），标题下方一条 3 段彩色细线（claude/gemini/deepseek 三色，各占 1/3，从中间向两边展开 0.6s）。再出副标题；最后右下角小号颜文字 | 标题：`orch`<br>副标题：`一个主控，一支 AI 小队`<br>颜文字：`(ง •̀_•́)ง` |
| 3 | 7.0–13.0 | 三张 agent 卡片：Claude 居上居中，Gemini 左下，DeepSeek 右下，呈三角。卡片 = `--bg-2` 底、1px `--line` 描边、左侧 6px 本色竖条、圆角 16px。卡片依次入场后，从 Claude 卡向另外两张画连线（虚线，本色，0.8s 画完），连线上各有一个小光点沿线来回流动 | Claude：`主控` / `读需求 · 写方案 · 拍板 · 写前端`<br>Gemini：`独立出方案` / `审交互和文案`<br>DeepSeek：`写成块的后端` / `审查 PR` |
| 4 | 13.0–21.0 | 横向流程图，5 个节点等距排一行，节点 = 圆角胶囊，下方一行等宽小字写对应命令。一个 `--claude` 色光点从左走到右（7s 匀速），光点经过的节点描边点亮为该步负责 agent 的颜色，并保持亮 | 1 `说需求` · `你`<br>2 `双方案对比` · `orch plan`<br>3 `拍板` · `你`<br>4 `派活` · `orch dispatch`<br>5 `审查合并` · `orch review`<br>顶部小标题：`工作流` |
| 5 | 21.0–27.5 | 看板模拟：顶部条写 `orch dashboard · 127.0.0.1:8765`。三列（Claude / Gemini / DeepSeek），每列顶部一行「正在做」，下面 2~3 张任务卡。卡片上的状态标签按时间变化（见下）。右侧 1/3 是一个日志面板，等宽字逐行滚出 | 见 §3 |
| 6 | 27.5–31.0 | 四个卖点，2×2 网格居中，每个是一个 `--line` 描边小方块：上面一个大号等宽字符图标，下面一行文字。依次入场 | `1` 单文件<br>`0` 不用 pip install<br>`⌘ ⊞` macOS / Windows 通用<br>`≡` 每次调用都留记录 |
| 7 | 31.0–34.0 | 回到终端风格：中央 `orch`（比第 2 幕小一号，96px）+ 三色线；下方一行命令；最底部一行很小的 `--muted` 字（片尾署名）。最后 0.6s 整体淡到黑 | 命令：`python orch.py init`<br>署名：`本片由 orch 制作 —— Claude 设计 · Gemini 渲染` |

---

## 3. 第 5 幕看板细节

三列「正在做」：
- Claude：`对比两份方案…`
- Gemini：`plan · 登录页方案`
- DeepSeek：`dispatch · login-api`

任务卡（每张：标题 + 右侧状态标签，标签是小圆角胶囊）：
- Claude 列：`合成 final 方案` [running → 21.0s 起]；`写前端` [queued]
- Gemini 列：`独立方案` [running → 23.0s 变 done]；`审交互和文案` [queued → 24.0s 变 running]
- DeepSeek 列：`login-api` [running → 25.0s 变 `回执:done`]；`review #1` [queued → 26.0s 变 `通过`]

标签颜色：running = 对应 agent 色描边 + 呼吸透明度；done / 回执:done / 通过 = `--ok`；queued = `--muted`。

日志面板（每 0.35s 出一行，最多显示 10 行，超出向上滚）：
```
[gemini]   reading plans/brief.md
[gemini]   drafting plan…
[deepseek] tasks/login-api.md received
[deepseek] writing src/api/login.py
[deepseek] pytest tests/test_login.py
[deepseek] 6 passed
[gemini]   plan → plans/1124-gemini.md
[deepseek] receipt → receipts/login-api.json
[review]   verdict: 通过
[orch]     all tasks done (๑•̀ㅂ•́)و✧
```
每行前缀 `[xxx]` 用对应 agent 色（`[orch]` 和 `[review]` 用 `--muted`），其余 `--text`。

---

## 4. 技术约束（给执行方）

- 整片是**一个 HTML 页面**，暴露 `window.renderAt(t)`：传入秒数，同步把画面画成该时刻的样子。不得使用 CSS transition / animation / requestAnimationFrame / setTimeout 驱动画面，否则逐帧截图会错乱
- 用无头浏览器逐帧调用 `renderAt(i/30)` 截图，再编码成 mp4
- 文案必须逐字照抄上面的表格，不要自己改写或加字
