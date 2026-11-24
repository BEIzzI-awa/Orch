VERDICT: FIX

> 本次只读验收，未修改任何文件。核对依据：[plans/20261125-0023-gemini.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/plans/20261125-0023-gemini.md)、[plans/2026-11-25-final.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/plans/2026-11-25-final.md)、[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html)（含 `SCENE_META` 与渲染逻辑）及 9 张关键帧 `demo/out/stills/s0.png`–`s8.png`。已排除主控已知 4 项问题。

---

## 一、总评（4 项核查结论）

1. **台词**：`SCENE_META` 中 16 句角色台词与 Gemini 方案及 `final.md §7` 修正**逐字一致**，无增删改错；但 **S6 漏掉了教学命令条**（`python orch.py run gemini --title "验收：交互和文案"`）。
2. **人设**：三名角色的口癖、敬语与语气全片在线（Claude 工整克制无颜文字、Gemini 句尾语气词与 `✦`/`(✧ω✧)` 完整、DeepSeek 敬语+硬核工程词到位）；唯独 **S4 漫符情绪不符**（自信接单配了汗滴）。
3. **节奏**：按 9 汉字/秒测算，**3 句台词明显读不完**（S3 Gemini、S7 Gemini、S8 Gemini），另有 4 句偏紧；核心根因是短台词分配时长不足 + 打字机固定 `0.045s/字符` 吃掉了 50%–68% 时长。
   - **关键帧“打字中”逐帧诊断**：
     - **`s3.png`（`t=19.8s`）**：**时长确实不够**（叠加截帧偏早）。该句 `19.2–21.2s` 仅 `2.00s`（还比 `final.md` 顺延后的 `21.3s` 少了 `0.1s`），21 汉字 + `(✧ω✧)` 需 ≥ `2.33–2.56s`；打字耗时 `1.31s`，打完到结束只剩 `0.69s`。
     - **`s5.png`（`t=32.5s`）**：**属于正常的打字过程**。该句 `31.9–34.8s` 共 `2.90s`，23 汉字需 `2.56s`，`33.12s` 打完后还有 `1.68s` 完整停留，只是 `STILLS[5]=32.5` 刚好截在开说后 `0.6s`。
     - **`s8.png`（`t=55.0s`）**：**时长确实不够**（叠加截帧偏早）。该句 `54.5–56.2s` 仅 `1.70s`，18 汉字需 `2.00s`；打字耗时 `0.95s`（`55.45s` 打完），而对话框在 `56.0s` 就开始淡出，**整句完整可见仅 `0.55s`**。
     - 附：`s2.png`（`t=13.0s`）也在打字中，属偏紧边缘（`11.4–14.8s` 共 `3.40s`，41 字符打字需 `1.80s`，`13.20s` 才打完；同时 `s2-egg` 403 彩蛋条 `13.1s` 才入场，所以 `s2.png` 里未出现）。
4. **画面与角色演出**：右侧立绘漫符全部被 1920px 右边界裁切（S2/S3/S4 均有明显穿帮），S3 压暗遮罩误伤欢呼中的 Gemini，S5 两人左右站位突变且逆于看板流向，S6 感叹号压住印章红框、底部 Bug 卡紧贴对话框顶边，S8 谢幕主位角色被强压暗且 `init` 命令偏心。

---

## 二、问题清单与修改建议

### 1. [高] 3 句台词时长不足、读不完，且打字机占比过高
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2283-L2318)（`SCENE_META`）及 [demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2863-L2879)（对话框淡出与打字步长）
- **问题**：
  - **S3 Gemini（`19.2–21.2s`，`2.00s`）**：21 汉字 + `(✧ω✧)`（30 字符），9 汉字/秒需 `2.33–2.56s`，打字占 `1.31s`，满字仅留 `0.69s`（且比方案顺延后的 `21.3s` 少了 `0.1s`）。
  - **S7 Gemini（`49.3–50.4s`，`1.10s`）**：9 汉字 + `PASS`（17 字符），需 `1.22s`，打字占 `0.72s`，`50.02s` 打完后仅 `0.30s` 斜线拉幕就开始扫过（`50.32s`），同期还要看右下角 `PASS` 绿章，根本读不完。
  - **S8 Gemini（`54.5–56.2s`，`1.70s`）**：18 汉字（22 字符），需 `2.00s`，打字占 `0.95s`，且 `dlgAlpha` 在 `56.0s` 即开始淡出，满字仅可见 `0.55s`。
  - **次级偏紧句**：S2 Gemini（41 字符 / 约 30 等效字，`3.40s` 偏紧）、S6 Claude（23 汉字需 `2.56s`，仅给 `2.50s`）、S7 DeepSeek 第 2 句（16 等效字需 `1.78s`，仅给 `1.80s`）、S8 Claude/DeepSeek（各仅剩 `0.07–0.13s` 余量）。
- **修改建议**（总时长维持 `57s` 不变，仅调场景内起止点、打字步长与微调 2 句文案）：
  1. **打字机步长封顶**：将 `n = Math.floor(local / 0.045) + 1` 改为按句长动态封顶，保证最晚在台词前 45% 时长内打完、至少留出 55% 完整阅读时间：
     ```js
     const step = Math.min(0.036, ((displayLine.end - displayLine.start) * 0.45) / Math.max(1, total));
     if (local >= 0) n = Math.floor(local / step) + 1;
     ```
  2. **重排紧绷句起止时间 + 微缩文案（成品文案）**：
     - **S2 Gemini（`11.3–14.8`，`3.5s`）**：微缩 5 字符减压，保留全部人设与信息：
       > `哼哼，光换皮多无聊嘛✦ 加了播报和浮标，还顺手抓到个 403 Bug 哦～`
     - **S3**：Claude 提前为 `15.2–17.8`（`2.6s`），选项锁定提前至 `18.1s`；Gemini 改为 **`18.7–21.3`**（`2.6s`），文案可保持原句或微去一字：
       > `喔！我的航道、浮标和文案全留下来了，算你识货呐 (✧ω✧)`
     - **S6 Claude**：改为 **`35.2–38.0`**（`2.8s`），文案不变。
     - **S7 三句重分配**（同步将 `s7Burst` 提前至 `46.8s`、`s7Pass` 提前至 `48.9s`）：
       - DeepSeek #1：`43.7–46.4`（`2.7s`），文案不变
       - DeepSeek #2：`46.6–48.6`（`2.0s`），文案不变
       - Gemini：`48.8–50.4`（`1.6s`），文案不变
     - **S8 三句重分配**（同步将对话框淡出 `56.0s` 推迟至 `56.35s`、`dlgOn` 延至 `56.6s`，与 `56.4s` 黑屏淡出贴合）：
       - Claude：`50.7–52.6`（`1.9s`），文案不变
       - DeepSeek：`52.7–54.2`（`1.5s`），文案不变
       - Gemini：`54.3–56.4`（`2.1s`），文案不变
  3. **附调 `window.STILLS`**：将 `s2 / s3 / s5 / s8` 分别微调为 `13.4 / 20.4 / 33.4 / 55.6`，静态验收帧即可看到完整台词及 S2 弹出后的黄色 403 彩蛋条。

---

### 2. [高] 右侧立绘的漫符全部被 1920px 画布右边界裁切
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2829)，实帧见 `s2.png`、`s3.png`、`s4.png` 画面最右侧边缘
- **问题**：漫符横坐标写死为 `const bx = cfg.x + cfg.w - 24;`。右侧立绘位于 `x = 1572, w = 340`，算得 `bx = 1888px`，而 `.emote` 宽 `92px`（延伸至 `1980px`），导致 S2/S3 Gemini 的黄色四角星和 S4 DeepSeek 的蓝色汗滴约 70%–85% 掉出画外，仅剩一小块尖角贴在画边。
- **修改建议**：右侧立绘的漫符改贴在立绘框**左上角**（朝向舞台内侧，视觉也更指向对话区）：
  ```js
  const bx = cfg.x > 960 ? cfg.x - 52 : cfg.x + cfg.w - 24;
  ```

---

### 3. [中] S6 漏掉了验收命令条
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2063-L2093)（`#scene-6`），实帧见 `s6.png`
- **问题**：Gemini 方案要点 4 明确要求 S6 屏幕文字包含 `python orch.py run gemini --title "验收：交互和文案"`，`final.md §7` 未删除该条。目前 S2、S4、S5、S7、S8 均有真实命令行，唯独 S6 缺失，观众看不出是用什么命令触发副指挥独立验收的；而且 `s6.png` 顶部标题（`y≈125`）与异色瞳横幅（`y=266`）之间正好空着大片空白。
- **修改建议**：在 `#scene-6` 顶部增加命令条（位于 `top: 158px`，可在 `t >= 38.0s` 或整幕常驻显示），成品文案：
  > `❯ python orch.py run gemini --title "验收：交互和文案"`

---

### 4. [中] S3 压暗遮罩未回弹且压暗了正在欢呼的 Gemini
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2784-L2800)，实帧见 `s3.png`
- **问题**：`dimFactor = 1 - 0.55 * dim3` 在选定选项后未恢复，且无差别乘到正在说话的角色身上。导致 `s3.png` 中 Gemini 正在得意欢呼时亮度却被压到 `0.45`，整张脸发灰，左边的 Claude 更是暗到 `0.28`，违背「说话角色亮度 100%」的 AVG 演出规范。
- **修改建议**：
  - 说话角色不受场景压暗影响：`const bright = speaking ? 1 : 0.62 * dimFactor;`；
  - 并且在「裁定已锁定」（`t >= 18.1s`）后将 `s3Dim` 与 `dim3` 平滑回弹减轻（如压暗系数从 `0.55` 退回 `0.18`），配合锁定瞬间的爽快释放感。

---

### 5. [中] S4 DeepSeek 自信接单却配了「汗滴」漫符，情绪不符
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2507)，实帧见 `s4.png`
- **问题**：S4 DeepSeek 的台词是元气接单（`派活单收到！前端样式和后端接口都包在我身上，马上开工！`），配蓝色汗滴（`sweat`）在二次元语境里偏慌张/吃力，与台词和人设反差不合。
- **修改建议**：`SCENE_EMOTE[4]` 改为 `{ who: 'deepseek', icon: 'note' }`（轻快元气接单）或给前半段 Claude 配 `sun`；将 `sweat` 专注汗滴严格留给 S5（埋头写码）和 S7 第一句（`呜哇，被抓得好准……马上修！`）。

---

### 6. [中] S5 两人左右站位突变，破坏连续性且逆于看板弧线方向
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2487-L2490)，实帧见 `s4.png` → `s5.png`
- **问题**：S1–S4 及 S6 中总指挥 Claude 始终站在左侧（`x=8`）、被派活的 DeepSeek 在 S4 刚从右侧滑入（`x=1572`）；切到 S5 后两人突然左右互换（DeepSeek 跳到左、Claude 跳到右），而中间看板截图的发光弧线正好是从**左 Claude → 右 DeepSeek**，角色站位与舞台流向完全拧巴。
- **修改建议**：`PORTRAIT_LAYOUT[5]` 改为 Claude 在左（`x: 8, dirX: -1`）、DeepSeek 在右（`x: 1572, dirX: 1`），保持 S4→S5→S6 空间连续并与看板弧线同向。

---

### 7. [中] S6 感叹号漫符压在印章红框上，印章轻擦眼角，且 Bug 卡贴死对话框顶边
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L1308-L1358) 及 [demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2838-L2846)，实帧见 `s6.png`
- **问题**：
  1. `emote-exclaim`（`left: 1568px, top: 286px`）正好骑在 `VERDICT FIX` 红章右上边框线上，感叹号竖杠与圆点被红线横穿。
  2. `s6-stamp`（`left: 1186px`）旋转 `-7deg` 后左缘轻擦 Gemini 红色右眼外眼角。
  3. `s6-bugs`（`top: 576px`，3 张 80px 卡片 + 间距）下缘落到 `838px`，距离 `#dialog`（`top: 840px`）仅 `2px` 几乎贴死，在修复名牌裁切后视觉会更局促。
- **修改建议**：
  - 将 `s6-banner` 上移至 `top: 236px`（给上方命令条留空，同时给下方 Bug 卡腾空间）；
  - 将 `s6-stamp` 右移至 `left: 1260px, top: 318px`，彻底避开 Gemini 右眼；
  - 将 `emote-exclaim` 移至印章外侧清晰处（如 `left: 1786px, top: 244px`，或异色瞳左侧 `left: 440px, top: 248px`）；
  - 将 `s6-bugs` 上移至 `top: 534px`、每张 `.bug-card` 的 `min-height` 缩至 `72px`，与底部对话框留出约 `60px` 呼吸区。

---

### 8. [中] S8 三人谢幕镜头中，非发言主角被过度压暗
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L2797-L2800)，实帧见 `s8.png`
- **问题**：S8 是三人并排的收官谢幕镜头，但仍沿用普通对话的 `brightness(0.62)` 强压暗，导致 `s8.png` 里正中央的 Claude 和右侧 DeepSeek 显得灰暗沉闷，失去全员合照收官的明亮感。
- **修改建议**：S8 单独放宽非发言角色亮度与缩放，如 `sceneIndex === 8` 时 `bright = speaking ? 1.04 : 0.88`、`sat = speaking ? 1.04 : 0.94`、`scale = speaking ? 1.04 : 0.98`，既保留说话焦点又让三人同框有高光。

---

### 9. [低] S8 结尾命令框偏右 50px，且星屑粒子遮挡文字
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L1610-L1651)，实帧见 `s8.png`
- **问题**：
  1. `.s8-cmd` 设了 `left: 760px; width: 500px;`，在 1920px 画布上水平居中应为 `left: 710px`，当前整体偏右 50px，与上方居中立绘和下方署名明显错位。
  2. `.s8-stars` 的 `z-index: 4` 高于 `.s8-cmd` / `.s8-summary` / `.s8-credit`，`s8.png` 中一颗蓝色四角星正好挡在 `python orch.py init` 的 `i` 字上。
- **修改建议**：`.s8-cmd` 改为 `left: 710px; position: absolute; z-index: 6;`（`.s8-summary`、`.s8-credit` 同设 `z-index: 6`），`.s8-stars` 降为 `z-index: 1; pointer-events: none;`。

---

### 10. [低] S0 角色英文副标 `TOTAL COMMANDER` 措辞别扭
- **位置**：[demo/index.html](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/index.html#L1858)，实帧见 `s0.png`
- **问题**：`Claude · 总指挥` 下方小字写了 `TOTAL COMMANDER`，属直译且撞名知名文件管理软件，略微出戏。
- **修改建议**：改为更贴合指挥室设定的成品文案：
  > `CHIEF COMMANDER`（或 `LEAD COMMANDER`）
