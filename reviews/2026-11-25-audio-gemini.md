VERDICT: FIX

基于 [score.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py)、[synth.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/synth.py)、[audio_build.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/audio_build.py)、[build-report.json](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/out/audio/build-report.json) 及波形/频谱图（[_check_wave.png](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/out/audio/_check_wave.png)、[_check_spec.png](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/out/audio/_check_spec.png)），实测存在多处硬性乐理冲突、音效逻辑 Bug 与动态结构缺陷，需要返工修复后再进入人工终验。

---

## 一、编曲与乐理问题（对照方向 B 设计）

### 1. 半小节和弦与 S6 审讯段严重越界重叠（致命和声打架）
- **主循环每 4 小节炸一次半音冲突**：[score.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L131) 在 `bar % 4 == 1` 返回半小节切换 `Am7 (0.8s) | D7b9 (0.8s)`，但 [L233–L238](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L233-L238) 调用的 `_bass_bar` 和 `_comp_bar` **完全忽略 `length`**，一律按满小节 `1.6s` 渲染：
  - `Am7` 的后两拍（`+0.8s / +1.2s`）叠进 `D7b9`；
  - `D7b9`（从 `+0.8s` 起）的后半段直接溢进下一小节 `Gm9`（`+1.6s / +2.0s`），导致 `B2` 撞 `Bb3`、`F#4` 撞 `F4`、`Eb5` 撞 `D4`（全片多处持续半音冲突）。
- **S6 审讯段（`38.45–43.5s`）三重灾难**：
  1. **主循环 F 大调 Pad 全程没停**（[L199–L207](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L199-L207)）：`38.4–43.5s` 底下仍在持续铺 `Bbmaj7 → Am7/D7b9 → Gm9 → C13`，直接和 D 小调审讯和声打架（如 `F#4/Eb5` 撞 `Dm/C`、`Bb3` 撞 `G7/B`）。
  2. **和弦重叠且与节拍错位**（[L272–L291](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L272-L291)）：5 个和弦间隔 `1.0s`，却调用 `1.6s` 的 `_bass_bar`/`_comp_bar`，每个和弦向后重叠 `0.6s`；同时 `1.0s` 换和弦与 `0.8s` 底鼓、`0.4s` 旋律完全脱节。
  3. **`_bass_bar` 固定「根–纯五–大六–八度」在减七/转位/变化属和弦上唱跑调**（[L157–L165](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L157-L165)）：在 `C#dim7` 吹出 `G#3`（半音撞 `G4`）、在 `G7/B` 吹出 `F#3 / G#3`（撞 `F4 / G4`）、在 `A7alt` 吹出 `F#3`（撞 `F4`），并把 `Dm | C#dim7 | Dm/C | G7/B | A7alt` 最核心的**下行半音贝斯线（`D → C# → C → B → A`）**破坏殆尽。
- **改法**：`_bass_bar` 和 `_comp_bar` 必须接收 `length` 按拍截断；S6 停掉主循环 Pad，改用 `0.8s`（2 拍）或 `1.6s`（4 拍）对齐 150 BPM 网格，贝斯按和弦内音/半音下行线编写（如 `Dm` 走 `D-A`，`C#dim7` 走 `C#-G`，`Dm/C` 走 `C-A`，`G7/B` 走 `B-G`，`A7alt` 走 `A-G-F-E`）。

### 2. 关键转折点与高潮的小节边界错位
- **S7 `18/18` 爆发（`46.80s`）和声撞车**：`bar 29`（`46.4–48.0s`）在播 `Am7 / D7b9`（含 `F#4, Eb5`）的贝斯、电钢与 Pad，而 `46.80s` 的凯旋和弦与旋律强砸 `Fmaj9`（[L301–L305](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L301-L305)），全片最高潮出现 `F#` vs `F`、`Eb` vs `E` 冲突。应在 `46.80s` 强制将底轨切至 `Fmaj9`（并在 `46.4–46.8s` 做好 `C13` 属准备）。
- **S7 开头（`43.5–44.8s`）缺鼓缺贝斯 1.3 秒**：[L231](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L231) `sprint = 43.5 <= bt` 跳过了 `bar 27`（`bt = 43.2s`），直到 `bar 28`（`44.8s`）节奏组才进来——在 [_check_spec.png](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/out/audio/_check_spec.png) 与 [_check_wave.png](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/out/audio/_check_wave.png) 约 `44s` 处清晰可见一个意外低谷；同时 `43.5–46.8s` 仍用 F 大调主循环，偏离方向 B「D 小调高速像素冲刺 → `C13 → Fmaj9`」设计。
- **S3 悬停（`15.55–18.10s`）进出双错位**：`bar 9`（`14.4s`）的鼓/贝斯/`D7b9` 溢过 `15.55s` 拖到 `16.8s`；`18.10s` 裁定锁定后，`bar 11`（`17.6s`）仍判为 `hold`，鼓与贝斯拖到 `bar 12`（`19.2s`，**晚 1.1 秒**）才重进（波形图上 `18.2–19.2s` 锁完瞬间又掉回谷底）。
- **S6 潜行低频碰撞**：[L259–L262](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L259-L262) 在 `35.0–38.1s` 叠加 `D2/D3` 持续音，与 `bar 23`（`36.8s`）的 `C13` 根音 `C2` 在 `65–73 Hz` 形成大二度低频混浊。

### 3. 三角波波表公式写错 + 声部同音域/跨和弦碰撞
- **`"tri"` 实际写成了未滤波方波**（[synth.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/synth.py#L53-L54)）：`(1.0 / k if k % 2 else 0.0)` 是 40 次谐波的 **50% 方波**，而非三角波（三角波应为 `((-1) ** ((k - 1) // 2)) / (k * k)`）。因为全部 Walking Bass 都用 `"tri"`，导致贝斯带大量刺耳高次谐波——在 [_check_spec.png](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/out/audio/_check_spec.png) 上可见每拍低音谐波直冲 2 kHz 以上挤占中频。
- **DeepSeek 16 分琶音不随和弦换音**（[score.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L318-L321)）：`23.0–34.8s` 固定循环 `G-Bb-D-F-A` / `Bb-D-F-A-C`，直接撞穿 `D7b9`（`F5` vs `F#4`）与 `Am7`（`Bb4` vs `A3`）。应按当前小节和弦内音（至少避开 `D7b9` 的 `F`、`Am7` 的 `Bb`）生成琶音。
- **主旋律声部同音域重叠**：`18.7–21.1s` 的 `THEME` 与 `20.0–21.3s` 的 `CLAUDE_MOTIF` 在 `C5–A5` 重叠产生 `C5/D5` 擦音（[L314–L315](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L314-L315)）；`8.0–10.4s` 的 `THEME` 与 `9.6s` 的 `DEEPSEEK_MOTIF` 也在 `C5–A5` 重叠，且 S2 剧情中 DeepSeek 尚未登场。

### 4. 方向 B 特征与角色音色偏离
- **摇摆（Swing）拍点自相矛盾**：[L188–L189](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L188-L189) 仅对 `dense=False` 的 8 分踩镲加了 `+24ms` 摇摆，而所有旋律（`THEME`/`GEMINI_MOTIF`）、电钢、琶音和 `dense=True` 16 分踩镲全是 50:50 平直网格，造成踩镲反拍与平直 8 分旋律每拍错位 `24ms`。应写统一 `_swing(t)` 函数，让同级律动的踩镲、旋律、琶音一致摇摆。
- **Chiptune（`square25`）存在感几乎为零**：全片 57 秒仅在 `43.6s` 出现 1 次（2.4s、`amp=0.035`，[L296](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L296)），其余 `THEME` 全用 `rhodes`/`glass`，不像方向 B「爵士 × 芯片音乐」。应让 `square25` 承担 S2/S4/S7 的主要领奏或叠高八度芯片副旋律。
- **角色旋律移调正确，但音色配错**：三条动机从 D 大调移小三度到 F 大调的音高（`CLAUDE_MOTIF` `F5-C5-D5-A5`、`GEMINI_MOTIF` `A5-C6-E6-D6-C6`、`DEEPSEEK_MOTIF` `G4-Bb4-D5-F5-A5`）均准确；但 `CLAUDE_MOTIF`（[L309, L315, L328](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L309-L328)）被给了 `"bell"`（应是 Claude 专属的 `"rhodes"`）。

---

## 二、音效清单与音色核对（对照要点 3 与要点 2）

1. **S6 3 条 Bug 卡警报逻辑 Bug（炸出三半音音簇）**：
   - [score.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L409-L411) 把整组 `[D4, Eb4, E4]` 传给了 `bug_0 (38.80s)`、`bug_1 (39.02s)`、`bug_2 (39.24s)` 三个事件，而 [synth.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/synth.py#L409-L413) 的 `alarm` 又按 `0.22s` 步长依次播完 `freqs`。结果 `39.02s` 同时响 `D4+Eb4`，`39.24s` 同时响 **`D4+Eb4+E4` 三半音锯齿音簇**，还多拖出 `39.46s / 39.68s` 两拍。
   - **改法**：三个事件分别只传单音 `[hz("D4")]`、`[hz("Eb4")]`、`[hz("E4")]`。
2. **`whoosh` 忽略传入的 `pan` 参数**：[synth.py](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/synth.py#L367-L369) 硬编码 `pan0=-0.3, pan1=0.5`，导致 S2 的 `card_a (-0.35)` / `card_b (+0.35)` 与 S0 的左右立绘完全没有左右声像区分。
3. **音色与设计明显不符的条目**：
   - **`arc_draw`（S5 `29.4s`，发光弧线）**：设计为「丝滑高频电弧延展音，声像左→右微移」，实际在 [L398](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L398) 调了 `noise_hit`（[synth.py L443](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/synth.py#L443) `highpass=False` 低通、固定 `pan=0.1` 的闷噪）。应改为左→右平移的高通扫频 + 高频正弦/泛音滑音。
   - **`tests_pass`（S7 `46.8s`，`18/18` 爆发）**：前 6 步通关铃声刚爬升到 `D6`，爆发 Fanfare（[L419–L421](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L419-L421)）最高音却只到 `A5`，缺了主音 `F6` 解决和 `G5` 九音（`Fmaj9`）。
   - **`bug_pop`（S2 `13.1s` 彩蛋弹窗）**：设计为 `520→1180Hz` 俏皮上滑「啵叮！」，实际只播了平直三音 `chime`（[L372](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L372)），缺 `add_sine_sweep` 上滑音。
   - **`pass_stamp`（S7 `48.9s` 绿章）**：只有 `chime` 闪光（[L422](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L422)），缺轻敲盖印的短促瞬态。
4. **遗漏与冗余**：
   - **台词拟声遗漏**（[L475](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L475)）：Gemini 只检测 `✦`，漏了 S3 `(✧ω✧)` 的 `✧` 和 S2/S6 的 `～` 星光泛音，也未启用 `add_note(..., slide=0.02)` 做俏皮微滑；另漏掉 S1 `3.8s` `sun` 漫符短叮、S5 `28.5s` `sweat` 小水滴滑音。
   - **S0 冗余双重叠加**：`0.0 / 0.8 / 1.6 / 2.4s` 的三卡和弦刺和标题冲击同时写在 `build_bgm`（[L210–L218](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L210-L218)）和 `cues()`（[L351–L358](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L351-L358)），应只在 `sfx_ui` 或 `bgm` 保留一份（建议冲击/风声留 `sfx_ui`，和弦刺留 `bgm`）。

---

## 三、动态与 LRA 诊断（实测 3.1 LU vs 目标 7–9 LU）

### 从图和数据看到的真实问题
- **波形/频谱图对比度严重不足**：
  - **S3 悬停（`15.55–18.10s`）不够干净且落点错位**：前 `0.9s` 被 `bar 9` 鼓/贝斯尾音填满，仅剩 `16.5–18.1s` 短暂变细；`18.1s` 锁定后又立刻掉回 `1.1s` 谷底（直到 `19.2s` 鼓才回）。
  - **S6 急停（`38.20–38.45s`）在成品波形上几乎消失**：虽然 `bgm.wav` 在 `38.20–38.45s` 清零，但 `sfx_ui` 的 `eye_cut`（[synth.py L400–L404](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/synth.py#L400-L404)）在 `38.20s` 叠了 `0.20s` 扫频 + 持续 `0.35s`（一直响到 `38.56s`）的 `amp=0.32` 重低音闷锤，把 `0.25s` 真空急停完全填平。
  - **全片宏观电平像一根等粗香肠**：`S1 → S2 → S4 → S5 → S7 → S8` 在 [_check_wave.png](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/out/audio/_check_wave.png) 上肉眼几乎分不出段落起伏。
- **LRA 只有 3.1 LU 的两条根因**：
  1. **编曲本身就平**：[build-report.json](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/out/audio/build-report.json#L8-L14) 显示 `loudnorm` 之前原始混音 `input_lra` 就只有 **`3.60 LU`**——全局 Pad 从 `0` 到 `56.6s` 恒定铺底、各段 Bass/Comp/Drums 几乎同一音量，且 **S8 谢幕（`50.5–55.2s`）被错归进 `sprint`**（[score.py L231–L236](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/demo/score.py#L231-L236)），导致本该轻收的尾声贝斯反而是全片最响（`0.11`）、鼓打到 `55.2s`。
  2. **S0 双重叠加拖垮了 `loudnorm` 线性模式**：原始混音 `input_i = -19.54 LUFS` 但 `input_tp = +0.48 dBTP`（被 S0 双重叠加的 4 根尖刺顶高），线性提升 `+5.5 dB` 会超过 `TP = -2.0 dBTP`，导致 FFmpeg `loudnorm` 静默回退到动态压缩模式，又把 LRA 从 `3.60` 压扁到 `3.10 LU`。

### 具体修改方案（把 LRA 拉回 7–9 LU，并做出 S3/S6 戏剧反差）

以 **Chorus（S4–S5）作为 `0 dB` 基准**，按段落拉开编配密度与电平阶梯（所有压低量在 `score.py` 中通过段落增益系数 + 声部开关实现）：

| 段落 | 相对基准电平 | 具体声部增减与改法 |
|---|---:|---|
| **S0 OP（`0.00–3.00s`）** | `-2 dB`（峰值受控） | **去掉全局 Pad**（不要在 `0–3s` 铺底）；消除 `bgm` 与 `sfx_ui` 重复叠加（风声/低频冲击留 `sfx_ui`，三卡和弦刺留 `bgm`），把混音前瞬态峰值压低 `4–5 dB`，避免触发 `loudnorm` 动态压限。 |
| **S1–S2 启程/双方案（`3.00–15.55s`）** | **`-4.5 dB`** | 去掉铺底 Pad（仅用 Rhodes Comp 留白呼吸）；S1（`3.0–8.0s`）仅保留轻底鼓（`-5 dB`）+ 8 分闭镲（去掉军鼓），贝斯改真三角波并压低 `-3 dB`；S2（`8.0–15.55s`）再加入轻军鼓与 `square25`/水晶八音盒旋律。 |
| **S3 悬停（`15.55–18.10s`）** | **`-11 ~ -12 dB`** | 在 `15.55s` 精确截断/淡出（`40ms`）所有鼓、贝斯与 Rhodes Comp（不能让 `bar 9` 溢过 `15.55s`）；去掉主循环 Pad，只保留极轻的单一 `Gm9 → C13sus4` 空气感 Pad（单音幅度降至 `0.014`，比现在低约 `-6 dB`）。**`18.10s` 锁定瞬间立刻起新小节（从 `18.10s` 起重对齐鼓与贝斯，不等 `19.2s`）**，打出 `+9 dB` 的锁定爆发落差。 |
| **S4–S5 派活/看板（`18.10–35.00s`）** | **`0 dB`（基准）** | 完整节奏组（真三角波贝斯 + Rhodes + 鼓组 + 随和弦换音的 DeepSeek 16 分马林巴琶音），Pad 仅在 S4/S5 轻铺（幅度降至 `0.015`）。 |
| **S6 潜行（`35.00–38.20s`）** | **`-7 dB` 渐强至 `-2 dB`** | **去掉主循环 Pad、Rhodes Comp 与全套鼓组**；只留单根低八度潜行贝斯（`D2` 脉冲，不与 `C13` 叠撞）+ `37.2–38.18s` 从极轻（`-14 dB`）线性渐强的小军鼓滚奏，为急停蓄力。 |
| **S6 急停（`38.20–38.45s`）** | **真空留白（`-∞` 后半段）** | 除 `bgm` 在 `38.20–38.45s` 清零外，把 `eye_cut`（`flash`）改为 **`38.20–38.30s`（仅 `100ms` 锐利高频金属划屏，删掉其中的 `add_thud`）**，把 `38.30–38.45s` 的 **`150ms` 留成彻底安静的真空**，让 `38.45s` 的 `VERDICT: FIX` 重锤在静默中炸出来。 |
| **S6 审讯（`38.45–43.50s`）& S7 高潮（`43.50–50.50s`）** | **`+2.5 ~ +3.5 dB`** | S6 用干净无重叠的 D 小调下行贝斯 + 锯齿 Lead + 强鼓点；S7 从 `43.50s` 准时进密集 16 分鼓与 D 小调 `square25` 像素冲刺，`46.80s` 准时解决到全员合奏 `Fmaj9`（带 `F6` 顶音），拉高全片 95% 响度分位。 |
| **S8 温柔谢幕（`50.50–57.00s`）** | **`-5 dB` 渐落至 `-12 dB`** | **把 S8 移出 `sprint`**：`50.5s` 起直接撤掉底鼓/军鼓与贝斯（或仅留前两拍极轻落点），只保留温暖 Rhodes + 玻璃马林巴 + 八音盒轻盈接力，并在 `54.5s` 起再抽掉电钢只留八音盒/星屑尾韵至 `56.25s` 淡出。 |

按上述阶梯调整后，安静窗（S3 悬停 / S6 前段潜行 / S8 后段谢幕）与高潮窗（S6 审讯 / S7 `18/18` 爆发）可自然形成 `10–14 dB` 瞬时落差，3 秒窗 LRA 会自然落在 **7–9 LU**；同时去掉 S0 双重叠加后，`audio_build.py` 的两遍 `loudnorm` 能真正以 `linear=true` 通过，不再暗中压扁动态。
