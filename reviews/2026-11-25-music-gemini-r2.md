# 复验：共享乐理与作曲 skills（修订版）

> 只读复验，未修改任何文件。已核对 `D:/Agents/skills/music*/` 全部文件与 [music_constants.py](file:///D:/Agents/skills/music-code/music_constants.py)，并运行 `python D:/Agents/skills/music-code/music_constants.py` 通过自检（`ok: 11 patterns, 21 genres`）。

---

## 1. 上一轮第 2、3 节意见逐条核对

### 第 2 节：事实或数字错误（12 条 + 2 条重点对象小建议）

| # | 上一轮问题 | 状态 | 复验依据 |
|---:|---|---|---|
| 2.1 | `music-mixing` 把 kick 写进被侧链轨道、漏 Hitech 例外 | **已修** | [music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L55) 明确「kick 自己不被侧链」「Hitech 的 KBBB 例外」。 |
| 2.2 | `music-theory` 调式表基准混用、Dorian 漏 `b7` | **已修** | [music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L12-L20) 补齐完整半音数组、`和大调比改了哪些音` 与 `特征音` 三列，Dorian 已补 `b7`。 |
| 2.3 | `music-theory` Bill Evans 属七漏用 13 音替 5 音 | **已修** | [music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L46) 已补 `属七用 13 音代替 5 音：A 型 3-13-7-9、B 型 7-9-3-13` 及 `Dm7(A) → G7(B)` 实例。 |
| 2.4 | `music-theory`「平行调」中英文术语歧义 | **已修** | [music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L58) & [L81](file:///D:/Agents/skills/music-theory/SKILL.md#L81) 均改为「同主音借用 / 同主音调（英文 parallel key，C ↔ Cm）」并加中文歧义提示。 |
| 2.5 | 5 处 `240 ÷ BPM` 缺少 4/4 拍前提 | **已修** | [music/SKILL.md](file:///D:/Agents/skills/music/SKILL.md#L51)、[review-checklist.md](file:///D:/Agents/skills/music/review-checklist.md#L8)、[music-code/SKILL.md](file:///D:/Agents/skills/music-code/SKILL.md#L70) 改为通用公式；[music-composition/SKILL.md](file:///D:/Agents/skills/music-composition/SKILL.md#L78) 与 [music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L22) 已限定「4/4 拍」。 |
| 2.6 | `music-bass` Hitech `1/32` fill 少算 1/16 | **已修** | [music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L66) 改为拆成 `b B [bB]` 或换成 6 颗 `1/32`（小瑕疵：「整拍换成 6 颗 1/32」严格应指该拍的 bass 部分，因第 1 个 1/16 仍为 kick）。 |
| 2.7 | `music-bass` Hitech 包络照搬 140 BPM 致超时/滤波比音量慢 | **部分修** | [music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L71) 已修好 185~200 BPM 档（`D 35~65 / R 10~20 / 滤波 D 25~60 ms`）；但同节 [L72-L73](file:///D:/Agents/skills/music-bass/SKILL.md#L72-L73) 的 145~155 BPM 档仍留着 `音量 D 40~80、R 20~40、滤波 D 80~150 ms`，既可能超 `1/16`（100 ms），又与紧邻的 L73「滤波包络不要比音量包络慢」正面矛盾；且 [music-code/SKILL.md](file:///D:/Agents/skills/music-code/SKILL.md#L79) 未同步分速，仍写 `D 40~80 ms`。 |
| 2.8 | `music-bass` Dubstep「`3/16` 三连 LFO」拍值错误 | **已修** | [music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L114) 区分了 `1/8T（八分三连）` 与 `3/16（附点八分，跨拍切分）`。 |
| 2.9 | `music-bass` Dubstep 鼓型格第 11 步与加花文字冲突 | **已修** | [music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L104-L108) 基础格改为仅第 1、7 步，文字保留「第 11、15 步加花」。 |
| 2.10 | `music-bass` 切换模板 C/D 外插 2 小节 fill 破坏 8/16 边界 | **已修** | [music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L140-L143) 改为 `0~14 + 14~16 fill → 16~48` 与 `32~62 + 62~64 fill → 64~96`。 |
| 2.11 | `music-edm` Future Bass kick 1、3 拍与半拍感矛盾 | **已修** | [music-edm/SKILL.md](file:///D:/Agents/skills/music-edm/SKILL.md#L16) 改为「kick 第 1 拍为主（可在第 7、11 步加），snare/clap 第 3 拍（第 9 步）」。 |
| 2.12 | `music-edm` 俱乐部版边界写死 32 倍数与累加不符 | **已修** | [music-edm/SKILL.md](file:///D:/Agents/skills/music-edm/SKILL.md#L42) 改为「落在 16 或 32 小节的整数倍」。 |
| 2.B | MEGAREX 跨界子类型归类 & BlackY `Śiva` 合作名义 | **已修** | [music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L89) 已区分 psytrance Hitech 与 MEGAREX 厂牌标签/跨界子类型；[music-rhythm-game/SKILL.md](file:///D:/Agents/skills/music-rhythm-game/SKILL.md#L109) 已补 `Diceros Bicornis`。 |

### 第 3 节：互相矛盾（8 条）

| # | 冲突点 | 状态 | 复验依据 |
|---:|---|---|---|
| 3.1 | Happy/UK Hardcore Kick 长度（160~220 ms vs ≤ 1/8 拍） | **已修** | [music-hard-dance/SKILL.md](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L18) 收紧为 `130~170 ms`；[L27](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L27) 补齐精确公式（175 BPM 171.4 ms、180 BPM 166.7 ms、200 BPM 150 ms）。（注：[music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L62) 括号里仍留 `180 BPM 约 165 ms`，建议顺手对齐。） |
| 3.2 | 副歌最高音位置（60%~75% vs 第一句就是最高音） | **已修** | [music-composition/SKILL.md](file:///D:/Agents/skills/music-composition/SKILL.md#L31) & [L53](file:///D:/Agents/skills/music-composition/SKILL.md#L53)、[review-checklist.md](file:///D:/Agents/skills/music/review-checklist.md#L12) 统一明确了作用域与 J-pop 第一句高音区例外。 |
| 3.3 | Supersaw 低频单声道 / 高通口径三处不一 | **已修** | [music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L38-L41)、[music-edm/SKILL.md](file:///D:/Agents/skills/music-edm/SKILL.md#L84)、[music-code/SKILL.md](file:///D:/Agents/skills/music-code/SKILL.md#L76)、[music-hard-dance/SKILL.md](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L48) 全部统一为「150~250 Hz 高通 + 300 Hz 以下收单声道；全局电平单声道 120 Hz / 俱乐部与 Hitech 150 Hz」。 |
| 3.4 | 响度与 True Peak 规则（-2 vs -1 vs -0.3 dBTP） | **已修** | [music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L71-L83) 明确区分有损导出/流媒体过响（`-2 dBTP`）、无损发行（`-1 dBTP`）、俱乐部极限（`-0.3 dBTP`）。 |
| 3.5 | 游戏 BGM 与 UI 峰值/响度物理冲突 | **已修** | [music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L76-L77) & [L87](file:///D:/Agents/skills/music-mixing/SKILL.md#L87)、[music-game-audio/SKILL.md](file:///D:/Agents/skills/music-game-audio/SKILL.md#L62) 已拆分「BGM 单独交付 `-16~-14`」与「游戏内总混音 `-20~-16`」，UI 瞬态峰值放宽到 `-6 ~ -3 dBFS`。 |
| 3.6 | Sidechain 深度（Hard Dance 6~10 vs 3~5 vs 3~6 dB） | **已修** | [music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L52) & [L56](file:///D:/Agents/skills/music-mixing/SKILL.md#L56)、[music-hard-dance/SKILL.md](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L54-L55)、[music-code/SKILL.md](file:///D:/Agents/skills/music-code/SKILL.md#L77) 统一区分 `lead/pad/回送轨 6~10 dB` 与 `反拍 bass 3~5 dB`。 |
| 3.7 | Swing 基准与起始值（50% = 无 swing、缺网格单位） | **已修** | [music-edm/SKILL.md](file:///D:/Agents/skills/music-edm/SKILL.md#L14) 改为 `16 分 swing 52%~65%`，[L20](file:///D:/Agents/skills/music-edm/SKILL.md#L20) 标明 `8 分或 16 分 swing 55%~65%`。 |
| 3.8 | `music-code` 每 4/8 小节终止式漏列例外 | **已修** | [music-code/SKILL.md](file:///D:/Agents/skills/music-code/SKILL.md#L34) 已补齐循环曲、EDM/J-pop 四和弦循环与调式静态段例外。 |

---

## 2. 修订是否引入新错误或矛盾 & `music_constants.py` 一致性核对

### A. `music_constants.py` 核对结果

- **运行自检**：`python D:/Agents/skills/music-code/music_constants.py` 退出码 `0`，输出 `ok: 11 patterns, 21 genres`，8 个常用 BPM 的拍长/16 分/小节秒数/2 分钟小节数均计算准确。
- **与各 SKILL.md 一致的部分**：
  - `BPM`（21 个条目）与 `music-edm` / `music-bass` / `music-hard-dance` §1 完全一致（`deep_house` 为额外补充，区间合理）。
  - `PATTERNS`（11 套 16 步鼓型）全部校验通过：`dnb` kick `[1, 11]` / snare `[5, 13]` / ghost `[3, 8, 10, 16]`、`hitech` `.bxx`、`dubstep` kick `[1, 7]` / snare `[9]` / hat 避开第 9 步、`future_bass` kick `[1, 7, 11]` / snare `[9]`，与各 skill 100% 对齐。
  - `ENV`、`BANDS`、`MONO_BELOW_HZ`、`NARROW_BELOW_HZ`、`HIGHPASS_HZ`、`SIDECHAIN`、`HUMANIZE_MS`、`SWING` 与各 skill 完全一致。
  - `SCALES`（含 7 调式与 Barry Harris `major6dim` / `minor6dim`）、`CHORDS`、`VOICINGS`（`evans_m7_A/B`、`evans_dom7_A/B`、`so_what`）、`PROGRESSIONS` 的半音数组全部数学正确。
- **发现的小问题**：
  1. **`check_peak_position` 漏检唯一性**（[music_constants.py](file:///D:/Agents/skills/music-code/music_constants.py#L287-L292)）：仅取 `pitches.index(max(pitches))`，若最高音重复出现（如在 65% 和 100% 各出现一次）仍会误判通过，违反 [music-composition/SKILL.md](file:///D:/Agents/skills/music-composition/SKILL.md#L17)「只有**一个**最高音」；且按音符序号而非拍/时间位置计算，节奏疏密不均时会偏移。
  2. **`VOICINGS` 缺少 `evans_maj7_A/B`**（[music_constants.py](file:///D:/Agents/skills/music-code/music_constants.py#L216-L222)）：[music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L46) 写了 `ii–V–I` 交替用 A/B 型，但常量表里只有 `m7` 和 `dom7`，缺 `maj7`（`[4, 7, 11, 14]` 与 `[11, 14, 16, 19]`），无法直接拼完一整条 `ii–V–I`。
  3. **`LOUDNESS["game_bgm_in_mix"]` 单位混放**（[music_constants.py](file:///D:/Agents/skills/music-code/music_constants.py#L163-L170)）：字典表头写的是 `(integrated LUFS, true peak dBTP)`，但 `game_bgm_in_mix` 的第二项 `-3.0` 实为音乐总线峰值 `-3 dBFS`（虽有注释说明，但字段语义不同）。

### B. 修订引入的新错误 / 残留矛盾

1. **[music-rhythm-game/SKILL.md](file:///D:/Agents/skills/music-rhythm-game/SKILL.md#L115) 和弦低音线示例错误**（系采纳了我上一轮第 4 节改写中的笔误，需一并纠正）：
   - 原文：`低音线优先走级进下行或五度下行，倒推出转位（例如 I → V/7 → vi → V/4 → IV）`
   - 问题：① 若以 `/` 表示低音级数，`I → V/7 → vi → V/4 → IV` 的低音是 `1 → 7 → 6 → 4 → 4`，跳过了 5 级且末两和弦低音原地重复（且大三和弦 V 不含 4 级音；若是 `V4/2` 常规应解决到 `I6` 而非 `IV`），正确级进下行应是 `1 → 7 → 6 → 5 → 4`（例如 C 大调 `C → G/B → Am → C/G → F` 或 `Am7/G → F`）；② 在 [music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L57) & [L68](file:///D:/Agents/skills/music-theory/SKILL.md#L68) 中，罗马数字后的 `/` 表示副属和弦（`V7/vi`、`V7/IV`），此处用 `V/7` 容易与记号体系冲突。
2. **[music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L70-L73) 邻行自相矛盾 + [music-code/SKILL.md](file:///D:/Agents/skills/music-code/SKILL.md#L79) 未同步**：
   - 见第 1 节 2.7：145~155 BPM 档的 `音量 D 40~80、R 20~40、滤波 D 80~150 ms` 与 L70（`D + R < 1/16`）和 L73（`滤波包络不要比音量包络慢`）直接打架；`music-code` §5 的 Hitech bass 仍写旧的 `D 40~80 ms`。
3. **少量细节未同步（非阻塞）**：[music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L62) 仍写 `180 BPM 约 165 ms`（`music-hard-dance` 已改为 `166.7 ms`）；部分单篇 skill 末尾自查条目（如 [music-code/SKILL.md](file:///D:/Agents/skills/music-code/SKILL.md#L89)）仍写「通过哼唱测试」而未指向「可唱性校验」。

---

## 3. 仍值得改的地方（3 条）

1. **修正 [music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L72-L73) 的 145~155 BPM 包络并同步 [music-code/SKILL.md](file:///D:/Agents/skills/music-code/SKILL.md#L79)**：将 145~155 BPM 档收紧为 `音量 D 45~75 ms、R 15~25 ms（D + R < 100 ms）；滤波包络 D 35~75 ms`（保证不慢于音量包络），并将 `music-code` §5 的 Hitech bass 改为指向 `music-bass` §3 的分速取值（或 `hitech_bass_fast / slow`）。
2. **修正 [music-rhythm-game/SKILL.md](file:///D:/Agents/skills/music-rhythm-game/SKILL.md#L115) 的低音下行示例**：将 `I → V/7 → vi → V/4 → IV` 改为具体调名示例 `C → G/B → Am → C/G → F`（或 `Am7/G → F`），避免罗马数字 `/` 与副属记号混淆，同时让低音线真正走出 `C → B → A → G → F` 级进下行。
3. **补强 [music_constants.py](file:///D:/Agents/skills/music-code/music_constants.py#L216-L222) 与 [L287-L292](file:///D:/Agents/skills/music-code/music_constants.py#L287-L292)**：① 在 `VOICINGS` 补上 `evans_maj7_A: [4, 7, 11, 14]` 和 `evans_maj7_B: [11, 14, 16, 19]`；② 在 `check_peak_position` 增加 `pitches.count(peak) == 1` 唯一性校验（并顺手把 [music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L62) 的 `约 165 ms` 统一为 `166.7 ms`）。

VERDICT: NEEDS_FIX
