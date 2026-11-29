# 执行者视角验收：共享乐理与作曲 skills（初版）

> 检查范围：`D:/Agents/skills/music/` 的 `SKILL.md`、`review-checklist.md`、`masters.md`；`music-theory`、`music-composition`、`music-edm`、`music-bass`、`music-hard-dance`、`music-rhythm-game`、`music-mixing`、`music-game-audio`、`music-code` 九个 `SKILL.md`；五路调研的规则汇总、分歧表与四位重点对象章节；`demo/score.py`、`demo/synth.py`、`demo/audio_build.py` 和 `demo/out/audio/build-report.json`。
> 只读检查，没有改动任何 skill / research / demo 文件；本文件是验收输出。
> 结论摘要：骨架和场景路由是对的，四位重点对象没有写错（brief 里「削除是另一个人」的前提是错的，skill 改对了）。但有几处会让执行者直接写错的地方：**DnB 鼓型图错一步、Dorian 少一个 b7、drop 判断句读反、副歌最高音两条规则打架**，再加上响度和人性化参数没有单一真值。先修这些，再补 8 条缺失，才能拿它当派活单。

---

## 0. 四位重点对象核对（先看这一段）

| 对象 | skill 的写法 | 与调研核对 | 结论 |
|---|---|---|---|
| **削除** | `music-rhythm-game` §8：削除 = Sakuzyo，本名吉田光貴，1994 年生，2007 年开始活动，Diverse System；Altale 2014、Destr0yer 2018、NotToNotice(); 2023 | r5 §0、§1.2 同 | ✅ 一致。brief 里「削除是 Sakuzyo 之外的另一位作曲家」是**错误前提**；skill 明确写成同一人，这是对的。 |
| **MEGAREX** | `music-bass` §3：日本同人电子厂牌，2012 年设立，核心 lapix；HiTECH ALLiON；FULLON 146/153、riddim techcore 172、abstract neuro 165 | r5 §1.1 同 | ✅ 身份正确（是厂牌，不是作曲家）。「10~14 首」在 r5 §1.1 也有，不是外推。 |
| **Yuta Imai** | `music-hard-dance` §5：1994 年生，今井祐太；2021 年 Dirty Workz 首位亚洲专属；2026 年加入 HARDCORE TANO*C；DAW 用 Studio One；5 首曲目表 | r5 §1.3 同（TANO*C 精确到 2026-05） | ✅ 一致。建议把「2026 年」补成「2026-05」。 |
| **BlackY** | `music-rhythm-game` §8：1993 年生，2011 年开始 DTM；Max Burning!! / ΑΩ / ΩVERSOUL / FINALLY BLAZE / Śiva；BPM 146~212 | r5 §1.4 同 | ✅ 一致。 |

补充两点：

- 四位（严格说是三位作曲家 + 一个厂牌）的资料主要来自日文 Wikipedia、RemyWiki、TuneCore 艺人页、FAMITSU 采访。skill 没有写错，但属于**单一来源**；以后别在这张表里再加没核过的作品或 BPM。
- brief 里「Yuta Imai 是不是 MEGAREX 系」「BlackY 是不是 MEGAREX 系」这两个陷阱，skill 都躲开了：Yuta 归 hard dance，BlackY 归 SDVX/IIDX，MEGAREX 只和 lapix / HiTECH 绑定。这一点没问题。

---

## 1. 蒸馏漏掉的 8 条（按优先级）

| # | 必须补的规则 | 放进 | 依据 / 为什么现在缺 |
|---:|---|---|---|
| 1 | **其余曲风的 16 步鼓型数组**：House（kick 每拍；clap 第 5/13 步；open hat 第 3/7/11/15 步；closed hat 16 分）、Trance、Big Room、Future Bass、Hardstyle（kick 每拍 + reverse bass 反拍）、Frenchcore、Happy Hardcore、J-core。每个给 16 字符串，别只写「clap 2/4」。 | `music-edm` §1、`music-hard-dance` §1 | r2 §1 与 r3 §2/§7 有逐拍描述；现在只有 DnB/Hitech/Dubstep 有格子，其余是自然语言。「2/4」到底指第 5/13 步还是第 3/4 拍，代码 agent 只能猜，猜错整段错位。 |
| 2 | **BPM → 拍/小节/16 小节秒数表**：128 / 140 / 150 / 174 / 180 / 190 / 200 / 222；公式 `beat = 60/BPM`、`bar = 60×beats/BPM`、`bars = seconds/bar`。 | `music-code` §2（或 `music-bass` §1） | r5 §3.4 有 174/190/140/200/222 的完整表；现在 skill 只给 174/190/140 三个值和「240/BPM」。200/222 的 frenchcore/uptempo 要手算，而且 `240/BPM` 只对 4/4。 |
| 3 | **SATB 上三声部间距与连接**：S–A、A–T 相邻间距 ≤ 12 半音；有共同音保持不动；无共同音时外声部反向；平行五/八度禁令照旧。 | `music-theory` §3 | r1 §七.9/§七.10；现在只有「低音与上方相邻声部 ≥ 纯五度」，没有上三声部上限。写四部合唱或多轨芯片时，上三声部会挤在同一八度。 |
| 4 | **人性化参数分档**：音游/高速电子 0~2 ms；流行/EDM 5~15 ms；抒情钢琴 15~35 ms；伴奏 0~8 ms；力度 ±10~20（MIDI 0~127）。 | `music-code` §3 | r1 §七.20 给的是「抒情旋律 ±15~35 ms」，r4 §9.20 给的是「±5~15 ms」；现在 skill 只取了窄的那组。写抒情段会太机械，写音游段又太松。 |
| 5 | **鼓组三层频段/电平**：sub 40~60 Hz、mid 60~100 Hz、click 2~5 kHz；三层各自高通 30~40 / 100 / 2 kHz；给出三层的大致电平比。 | `music-mixing` §2 | r2 §1/§6、r5 混音表；现在只有「至少三层」，没说每层放什么。代码里的 `add_kick` 只有一层正弦 + 噪声，正好缺这个分工。 |
| 6 | **supersaw 用墙还是用层 / drop 长度**：progressive/trance 用一层 supersaw；情绪 drop 用和弦墙；big room/短视频 drop 16 小节，trance/长视频 32 小节。 | `music-edm` §2/§6 | r2 §六的分歧表；现在只有配方，没有场景裁决。不写的话 agent 会一律堆墙，progressive 会糊。 |
| 7 | **对白避让的动态参数**：sidechain 3:1~4:1、attack 10~20 ms、release 100~200 ms、depth 6~10 dB；混响/延迟回送轨同 duck；AAC 导出再留 1 dB TP。 | `music-composition` §5、`music-mixing` §6 | r4 §9.9 只给静态 EQ 和「低 6~10 dB」；`demo/audio_build.py:87` 用的是 3.5:1/20/140，实测平均只压 3.5 dB（`build-report.json`）。现在代码不知道用什么压缩器参数，也不知道怎么验。 |
| 8 | **四度 / Barry Harris voicing 的音级集合**：So What `[0,5,10,15,19]`；Maj6dim `[0,2,4,5,7,8,9,11]`；Min6dim `[0,2,3,5,7,8,9,11]`；Drop 2 = 次高音降 12。 | `music-theory` §4 | r1 §七.13/14；现在只有文字。代码无法复现「四度叠置」到底是哪几个音。 |

---

## 2. 事实或数字错误

**1. `music-bass/SKILL.md` §2「鼓型（two-step）」：Kick 行第 10 步。**
- 原图：`Kick x . . . | . . . . | . x . . | . . . .`，`x` 落在第 10 步。
- 问题：第 10 步是第 3 拍的第 3 个 16 分（beat 3.25），two-step 的第二个 kick 应在第 11 步（beat 3.5）。同一节文字写「半拍变体：kick 仍 1/11」，`music-hard-dance` §5 写「kick 第 1、11 步」，r5 也是 1/11。整份 skill 只有这张图是 10。
- 建议：把 `x` 移到第 11 步；并在图下加一行「本图 Kick = 1/11，和文字一致」，防止再错。
- 顺带：同节 Dubstep 图里第 11 步已经是 kick，文字又说「kick 可在第 11、15 步加花」，代码会叠两次；建议改成「第 15 步加花，第 11 步是图里的固定 kick」。

**2. `music-edm/SKILL.md` §4「Drop 的两种写法」判断句。**
- 原句：「判断：去掉 lead 还记得住 → 主旋律型；去掉 bass 就空了 → 主低音型。」
- 问题：两个分句的判据不是同一个东西——前一句用「记忆」，后一句用「空」。按字面读，去掉 lead 还记得住，说明 lead 不是 hook，应该是主低音型，正好读反。
- 建议：统一成「去掉 X 就认不出这首歌 → X 型」：去掉 lead 就认不出 → 主旋律型；去掉 bass 就认不出 → 主低音型。或者用「单独放 X，能不能哼出全曲」当测试。

**3. `music-theory/SKILL.md` §1 调式表「Dorian」行。**
- 原句：「Dorian | b3、还原 6」。
- 问题：少了 **b7**。若按「大调改这些音」实现，会得到 `1 2 b3 4 5 6 7`（Dorian #7 / 旋律小调上行），不是 Dorian（`1 2 b3 4 5 6 b7`）。r1 §七.11 写的是「b3、还原 6、b7」。另外 Phrygian/Locrian 只列 b2/b5，若按同样基准也缺 b3/b6/b7——表头没写基准。
- 建议：加一列「相对大调全改动」：Dorian `b3 b7`；Phrygian `b2 b3 b6 b7`；Locrian `b2 b3 b5 b6 b7`；「特征音」一列保留。

**4. `music-code/SKILL.md` §2.4 音高权重。**
- 原句：「主音和五度各约 30%，其余音各 10%~15%。」
- 问题：七声音阶时总权重 = 60 + 5×(10~15) = **110%~135%**，只有五声音阶才接近 100%。代码若直接按权重抽，等于没归一化（虽然可以事后归一化，但规则本身不自洽）。
- 建议：分成两组：五声 `30 / 30 / 13.3×3`；七声 `25 / 25 / 10×5`。或者明确写「先给相对权重，再归一化」。

**5. `music-composition/SKILL.md` §1 与 §4 的最高音位置。**
- 原句：§1「最高音落在全长 60%~75% 处」；§4「副歌第一句就是最高音或最长音」。
- 问题：作用域没写清。若副歌 8 小节、第一句 1~2 小节，最高音落在 12%~25%，和 60%~75% 直接冲突。
- 建议：改成「副歌第一句可以用最高音区/最长音，但全曲唯一最高音仍在段落的 60%~75%；如果要用头サビ，把『峰值』定义到副歌内部第 5~7 小节，第一句只负责音色/音区记忆」。

**6. `music-hard-dance/SKILL.md` §2 与 `music-mixing/SKILL.md` §5 的八分音符毫秒。**
- 原句：「180 BPM 约 165 ms，175 BPM 约 170 ms」。
- 问题：精确值是 **166.7 ms / 171.4 ms**；公式 `30000/BPM`。165/170 是向下取整的保守值，但写成「约」会让代码常量取错 1.7~1.4 ms。
- 建议：写成「180 BPM = 166.7 ms；175 BPM = 171.4 ms；上限 = `30000/BPM`，要留余量取 0.95 倍」，别只给两位有效数字。

**7. `music-mixing/SKILL.md` §4 的 release 括号。**
- 原句：「release 不超过一拍的一半（128 BPM 一拍 469 ms）」。
- 问题：括号里是「一拍」不是「一半」；代码 agent 可能把 469 ms 当上限，实际上限是 **234 ms**。
- 建议：改成「不超过半拍（128 BPM：半拍 ≈ 234 ms，一拍 469 ms）」。

**8. `music/SKILL.md` 创作立场：巴赫、勋伯格。**
- 原句：「（巴赫、勋伯格、植松伸夫、BlackY、Sakuzyo 都是这个顺序）」。
- 问题：巴赫/勋伯格没有「先哼动机再配和声」的创作记录，这是分析结论；植松、BlackY、Sakuzyo 有访谈支撑。把分析结论写成创作顺序，容易被当成史料。
- 建议：改成「（从动机出发：巴赫的赋格主题、勋伯格的动机发展，到植松伸夫、BlackY、Sakuzyo 的旋律先行）」，或只留后三人。

---

## 3. 互相矛盾（同一件事的多个值）

| 冲突点 | A 处 | B 处 / 来源 | 建议单一值 |
|---|---|---|---|
| **kick 与 bass 共享频段** | `music-mixing` §1：60~120 Hz 二选一主导；§2：60~100 Hz 只能有一个主导 | `music-bass` DnB：kick punch 50~70 Hz；`music-hard-dance`：kick tail 40~80 Hz | 统一 `SHARED = (50,100)`；100~120 Hz 归「mud」，不参与主导判定；kick 基频 50~70，sub 30~60。 |
| **低频单声道阈值** | `music-mixing` §3：120 Hz（俱乐部 150；supersaw 300） | `music-bass` Hitech：150 Hz；`music-code` §5：supersaw 低于 150 Hz 收 mono；checklist：120 Hz | 拆成两个常量：`MONO_BELOW_HZ`（default 120 / club 150 / hitech 150）和 `WIDTH_MONO_BELOW_HZ`（supersaw 300）。写清「电平单声道」和「宽度收窄」不是同一件事。 |
| **人性化时间抖动** | `music-code` §3：旋律 ±5~15 ms；伴奏 ≤ ±8 ms | r1 §七.20：抒情旋律 ±15~35 ms；`music-rhythm-game`：音游 ≤ ±2 ms | 按风格/声部分档，见 §1 第 4 条。 |
| **动机长度** | `music-composition` §2：2~8 个音，1~2 小节 | `music-code` §2.3：2~4 个音，1 小节内 | 写清适用范围：「人工写作 2~8 音；代码生成 2~4 音，便于机械变奏」。两个都对，但不能混着用。 |
| **副歌最高音** | `music-composition` §1：60%~75% | 同文件 §4：副歌第一句就是最高音 | 见 §2 第 5 条：第一句用最高音区，全曲唯一最高音仍在 5~7 小节。 |
| **响度目标** | `music-mixing` §6：音游 -10~-8；俱乐部 -8~-5 | r2 §七.18：俱乐部 -8~-6；r5 DnB：-6~-4、Dubstep：-6~-3；r3：游戏/流媒体 -8~-10、俱乐部 -5~-7；r4：游戏 -16 | 按「投放平台 + 是否归一化」拆表：流媒体 -14；游戏 -16~-14（总线 -3 dBFS）；音游自发行 -10~-8；俱乐部 DnB/Dubstep -6~-4；常规俱乐部 -8~-6；广播 -23。注明「同一首投两个平台要出两版」。 |
| **Hitech 的 BPM** | `music-bass` §1：185~195（180~200） | `music-bass` §3：MEGAREX HiTECH FULLON 146~153；`music-rhythm-game` §6：146~160 HiTECH FULLON（lapix） | 明确定义：**Hitech（psytrance）= 180~200**；**MEGAREX 的「HiTECH」是厂牌标签**，含 146~153 FULLON、165 neuro、172 riddim techcore。音游里两者都可能出现，写曲前先问「是 psytrance 的 hitech 还是厂牌标签」。 |
| **`240/BPM` 的适用拍号** | `music/SKILL.md` 流程 2、checklist A：小节数 × 240 ÷ BPM | `music-rhythm-game` 与 `music-theory` 又鼓励 7/4、5/4、6/8 | 公式改成 `60 × 每小节拍数 ÷ BPM`；240 只在 4/4 成立，并在 checklist 注明。 |
| **「段落都是 8 的倍数」** | `music/SKILL.md`、`music-edm` §2、checklist A | `music-rhythm-game` outro 2~4 小节；`music-theory` 7/4 | 写「主体段落 8 的倍数；outro/fill/奇数拍段可 2/4/5/7，但必须在段落地图里标出来」。 |

---

## 4. 能不能执行

### 4.1 已经能变成常量 / 函数 / 测试的

| 规则 | 代码形态 | 现在缺什么 |
|---|---|---|
| BPM 区间 | `BPM[genre] = (lo, hi, default)` + `check_bpm()` | 五个曲风没有 16 步鼓型；195/215/222 的边界没标来源 |
| 段落地图 | `SECTIONS = [(name, bars), ...]` + `bars_for_seconds()` | 只有 3 分钟/俱乐部两套；音游 2 分钟只有一段蓝图 |
| 16 步鼓型 | `PATTERNS[genre][part]` + `hits()` + `validate_pattern()` | 只有 DnB/Hitech/Dubstep 三套；其余是文字（见 §1 第 1 条） |
| 音域/高点 | `check_melody_range()` / `check_peak_position()` | 「重复 60~70%」「留白 15~25%」没有定义 |
| 和弦/级数 | `CHORDS` / `PROGRESSIONS` + 和弦音校验 | 四度/BH voicing 没有音级集合；avoid note 没有检测函数 |
| 侧链 | `Duck(depth, attack, release)` + `duck_envelope()` | 触发源/曲线/是否连回送轨未定 |
| 频段 | `FREQ_HZ` 常量 + `mono_below()` | 「减 2~3 dB」缺 Q/动态；kick/bass 共享带三处不同 |
| 响度 | `LOUDNESS` + ffmpeg loudnorm 测量 | AAC 过冲、平台归一化、游戏总线峰值未写 |
| 人性化 | `humanize(rng, part)` | 三个来源区间冲突；力度/时间是否叠加未写 |
| 循环 | `assert bar-aligned` + 5~20 ms crossfade | 接缝检测没有阈值/工具 |
| UI 同调 | `current_key(t)` + `chord_tone()` | 「和 BGM 同调」没有实现路径 |

能直接写成断言的：BPM 区间、鼓型长度/字符、音域、峰值位置、小节数×秒数、响度/TP、循环点对齐。不能直接写、必须先定义度量的：能量、密度、重复率、留白、「一主一副」。

### 4.2 还是太虚的规则（给改写）

1. **`music-edm` §2「能量曲线 0~100」** → 定义 `energy = 100 × (0.5×density + 0.3×min(layers,6)/6 + 0.2×rms_norm)`，其中 `density = onsets/(bars×16)`，`rms_norm = clamp((rms_db + 24)/18, 0, 1)`。这样 intro 25~40、drop 95~100 才有得测。
2. **`music-rhythm-game` §3「密度 30% → 50% → 80% → 25% → 100%」** → 定义 `density = onsets/(bars×16)`，给每段目标区间；断言 `drop1 > verse + 0.2`、`break < 0.35`。
3. **「每 8 小节至少变一样」** → 枚举 `CHANGES = {add_layer, remove_layer, kick_swap, half_time, filter_open, octave_double, rest_1_2}`；相邻两个 8 小节必须命中至少一项，同一项不能连续用两次。
4. **`music-mixing` §2「低频只有一个主导」** → 在 50~100 Hz 做 1/3 倍频程 RMS，比较 kick 与 bass；差值 < 3 dB 时给 bass 加 3~6 dB sidechain，或在 kick 基频处给 bass EQ -3 dB。渲染后断言。
5. **`music-rhythm-game` §4「2~8 kHz 一主一副」** → 数 2~8 kHz 频段 RMS 与最响轨相差 6 dB 以内的轨数，断言 ≤ 2；超过就动态 EQ 压 2~4 dB。
6. **`music-composition` §1「重复 60~70%」「留白 15~25%」** → `repeat_ratio = 匹配音数/总音数`（2 小节窗口内节奏型 + 音程级相同）；`rest_ratio = (休止拍 + ≥2 拍长音)/总拍数`；断言 0.55~0.75、0.15~0.25。
7. **`music-composition` §4「副歌第一句就是最高音」** → 改成「第一句用最高音区/最长音；全曲唯一最高音在段落 60~75%；头サビ 时把峰值定义到副歌内部第 5~7 小节」。
8. **`music-game-audio` §4「和 BGM 同调」** → `key_at(t)` 从和弦表取当前调；UI 音取根/五度/九度；1 小节内要转调时改用噪声/无音高。测试：`pc(ui_tone) in chord_pcs(key_at(t))`。

### 4.3 demo/score.py 与 demo/synth.py 违反 skill 的地方（只列，不改）

**1. 没有 kick→bass 侧链。**
`demo/score.py:244-254`（`_bass_bar`）在每拍（含 kick 的 1、3 拍）都发 bass；`demo/score.py:281-285` 的 kick 同时在 1、3 拍；`demo/audio_build.py:87` 的 sidechain 触发源是 `duck_key.wav`（对白用的 1 kHz 导引），不是 kick。违反 `music-mixing` §2/§4「60~100 Hz 只有一个主导 + sidechain 3~6 dB」。

**2. 对白避让的验收指标错位。**
`demo/audio_build.py:87` 用 3.5:1 / attack 20 ms / release 140 ms；`demo/out/audio/build-report.json` 实测 `duck_avg_db = -3.517`、`duck_max_db = -0.051`（有一句几乎没压）。skill 要的是「音乐比对白低 6~10 dB」，demo 只测了 duck 量，没测 voice/BGM 的比值。违反 `music-composition` §5 / `music-mixing` §6 的验证要求。建议逐句断言 ≥6 dB，并按 §1 第 7 条改参数。

**3. kick 的频段不对。**
`demo/synth.py:189` 扫频 120→42 Hz（尾音 42 Hz），`:194` 的 click 是 `sin(i*0.9)` ≈ **6.9 kHz**；skill 要 kick punch 50~70 Hz、click 2~5 kHz、HP 30~40 Hz。违反 `music-mixing` §2，也没有 30~40 Hz 高通。建议 click 换 3 kHz 短脉冲，sub 单独一层。

**4. 波表没有带限，高音会混叠。**
`demo/synth.py:57-62` 的 `square25` 有 40 个谐波、`saw` 24 个；`demo/score.py:536-541` 在 F6（1397 Hz）用 square25，第 39 次谐波 ≈ **54.5 kHz**，远超 Nyquist；`demo/score.py:143-146` 的 GEMINI_MOTIF 到 E6。违反 `music-code` §5 的防混叠原则——而且 skill 只写了「失真过采样」，没写「波表按音高带限」，这本身也是缺口。建议 `min(harmonics, 0.45×Fs/f0)` 截断，或 2× 过采样。

**5. 鼓 one-shot 没有收尾淡化。**
`demo/synth.py:178-196` kick 长 0.30 s，末端包络 ≈ 2.9%；`:199-217` snare 0.20 s ≈ 2.6%；`:220-239` hat ≈ 2%。都在非零处截断。违反 `music-code` §5「每个音的起止加 1~5 ms 淡入淡出」。建议末端乘 2~5 ms 余弦窗，或把缓冲延到 -60 dB。

**6. 旋律音域超限。**
`demo/score.py:145-146` 的 `DEEPSEEK_MOTIF` 从 G4 到 A5 = **14 个半音**；`music-composition` §1 要求单句 ≤12 半音，「动机 2~8 音、1~2 小节」也适用。建议把 A5 改成 F5/G5，或拆成两个 7 半音的小句。

**7. pad 与 Rhodes 同音重复。**
`demo/score.py:261`（`_comp_bar`）用 `CHORDS[name][2:]`；`:378-381`（pad）用 `CHORDS[name][1:]`，两者在 D4/F4/A4 上完全重叠，并且同时触发（`:376-377`）。违反 `music-theory` §3「前景/中景/背景分开」和 `music-mixing` §1「pad、钢琴、lead 不要都堆在 250~500 Hz」。建议 pad 降八度或只留根/五度，把 3/7 音留给 Rhodes。

**8. 没有单测，也没有响度断言。**
`demo/` 的源码只有 `audio_build.py`、`index.html`、`render.mjs`、`score.py`、`synth.py`；`audio_build.py:221-225` 只 print 成品 LUFS/TP，没有 assert。`music-code` §4 要求覆盖和弦、音域、时长、循环点。建议至少加 `test_score.py`：和弦音校验、音域、`bars×bar_seconds == DURATION`、循环点对齐、响度范围。

> 响度本身是达标的：`build-report.json` 成品 **-14.48 LUFS / -1.94 dBTP**，在 -14/-1 的目标内。问题在于代码里的 TP 目标写的是 **-2.0**，和 skill 的 **-1** 不一致——常量没统一，不是成品不合格。

---

## 5. 入口页「创作立场」润色

现在的版本意思对，但「对的场景里响」偏散文，四条要点里「动机先行」和「低频是让出来的」都带了人名/解释，读起来像注释。给三个更短、更像规范的版本。

**版本 A（推荐，保留原来的节奏）**
> 先有一句能哼的，再决定它在哪儿响。
> - 动机先行：1~2 小节，关掉伴奏还能哼。
> - 场景定形：先问在哪儿放，再定长度和响度。
> - 减法造势：drop 之前先撤，留白比加层狠。
> - 低频让位：kick 和 bass 只有一个说了算。

**版本 B（更像工程规范）**
> 能哼的动机，合身的场景，干净的低频。
> - 先动机：2~8 个音，1~2 小节。
> - 再场景：15 秒 / 2 分钟 / 6 分钟，结构不同。
> - 后对比：drop 前撤鼓、静音、关滤波。
> - 最后混音：50~100 Hz 只留一个主导。

**版本 C（最短，适合放页首）**
> 先写钩子，再写场面。
> - 能哼再往下走。
> - 先定场景，再定长度。
> - 冲击来自减法。
> - 低频只留一个主。

三个版本都去掉了人名堆叠，把「对的场景」换成了可执行的动作。要保留人名的话，放在 `masters.md` 里，不要放在入口页。

---

## 6. 附：`music_constants.py` 草稿（只写在验收里，没有创建文件）

```python
"""music_constants.py — 共享作曲常量（草稿 v0，执行者建议稿）

只放“可判定”的数字与数组，不放风格描述。
每条对应一个 skill 小节；带 [修正] 的行是本次验收建议改的值。
"""
from __future__ import annotations

from dataclasses import dataclass

SAMPLE_RATE = 48_000
A4_HZ = 440.0


# ---------------------------------------------------------------- BPM
# (lo, hi, default)，闭区间。来源：music-edm §1、music-bass §1、music-hard-dance §1
BPM: dict[str, tuple[int, int, int]] = {
    "house": (118, 128, 124),
    "progressive_house": (120, 130, 126),
    "future_bass": (130, 150, 145),
    "trance": (125, 140, 138),
    "big_room": (126, 132, 128),
    "synthwave": (80, 118, 100),
    "lofi": (60, 90, 78),
    "future_funk": (110, 130, 120),
    "kawaii_future_bass": (140, 160, 150),
    "dnb": (170, 176, 174),
    "hitech": (180, 200, 190),                 # psytrance 的 hitech
    "megarex_hitech_fullon": (146, 153, 150),  # 厂牌标签，不是 psytrance
    "dubstep": (132, 142, 140),
    "riddim": (140, 150, 145),
    "hardstyle": (150, 155, 150),
    "rawstyle": (150, 160, 155),
    "hardcore": (165, 185, 175),
    "frenchcore": (195, 215, 200),
    "happy_hardcore": (170, 175, 173),
    "jcore": (170, 220, 180),
}


# ---------------------------------------------------------------- 16 步鼓型
# 16 字符 = 一小节 16 个十六分音符；步 1 = 第 1 拍。
# x = 正常击打，g = ghost（低力度），o = open hat，. = 空。
PATTERN_LEGEND = {"x": "hit", "g": "ghost", "o": "open_hat", ".": "rest"}

PATTERNS: dict[str, dict[str, str]] = {
    "house": {
        "kick": "x...x...x...x...",
        "clap": "....x.......x...",
        "open_hat": "..x...x...x...x.",
        "closed_hat": "xxxxxxxxxxxxxxxx",
        "bass": "..x...x...x...x.",
    },
    "trance": {
        "kick": "x...x...x...x...",
        "clap": "....x.......x...",
        "offbeat_bass": "..x...x...x...x.",
        "rolling_bass": "xxxxxxxxxxxxxxxx",
        "hat": "x.x.x.x.x.x.x.x.",
    },
    "big_room": {
        "kick": "x...x...x...x...",
        "clap": "....x.......x...",
        "bass": "..x...x...x...x.",
    },
    "future_bass": {
        "kick": "x.......x.......",
        "snare": "........x.......",
        "hat": "xxxxxxxxxxxxxxxx",
        "sub": "x.......x.......",
    },
    "dnb": {
        # [修正] kick 在第 11 步，不是第 10 步
        "kick": "x.........x.....",
        "snare": "....x.......x...",
        "hat": "x.x.x.x.x.x.x.x.",
        "ghost": "..x....x.x.....x",
    },
    "dnb_half": {
        "kick": "x.........x.....",
        "snare": "........x.......",
        "hat": "x.x.x.x.x.x.x.x.",
    },
    "hitech": {
        "kick": "x...x...x...x...",
        "bass": ".xxx.xxx.xxx.xxx",
        "hat": "..x...x...x...x.",
    },
    "dubstep": {
        "kick": "x.....x...x.....",
        "snare": "........x.......",
        "hat": "x.x.x.x...x.x.x.",
    },
    "riddim": {
        "kick": "x.....x...x.....",
        "snare": "........x.......",
        "hat": "x.xxx.x.x.xxx.x.",
    },
    "hardstyle": {
        "kick": "x...x...x...x...",
        "reverse_bass": "..x...x...x...x.",
        "clap": "....x.......x...",
    },
    "frenchcore": {
        "kick": "x...x...x...x...",
        "offbeat_bass": "..x...x...x...x.",
        "clap": "....x.......x...",
    },
    "happy_hardcore": {
        "kick": "x...x...x...x...",
        "offbeat_bass": "..x...x...x...x.",
        "hat": "x.x.x.x.x.x.x.x.",
    },
    "jcore": {
        "kick": "x...x...x...x...",
        "snare": "....x.......x...",
        "hat": "xxxxxxxxxxxxxxxx",
    },
}


# ---------------------------------------------------------------- 包络
@dataclass(frozen=True)
class ADSR:
    attack: float
    decay: float
    sustain: float
    release: float


ENV: dict[str, ADSR] = {
    "kick": ADSR(0.001, 0.085, 0.0, 0.020),
    "sub": ADSR(0.005, 0.200, 0.90, 0.050),
    "pluck": ADSR(0.002, 0.120, 0.0, 0.150),
    "pad": ADSR(0.300, 1.800, 0.70, 1.500),
    "supersaw": ADSR(0.010, 0.300, 0.80, 0.500),
    "reese": ADSR(0.010, 0.400, 0.80, 0.200),
    "hitech_bass": ADSR(0.0, 0.060, 0.0, 0.030),
}


# ---------------------------------------------------------------- 频段
FREQ_HZ: dict[str, tuple[float, float]] = {
    "sub": (30, 60),
    "kick_punch": (50, 70),
    "kick_bass_shared": (50, 100),   # [修正] 统一 60~100 与 60~120 的口径
    "mud": (120, 250),
    "body": (250, 500),
    "box": (500, 1_000),
    "presence": (1_000, 3_000),
    "clarity": (3_000, 6_000),
    "air": (6_000, 10_000),
    "top": (10_000, 20_000),
}

MONO_BELOW_HZ = {"default": 120, "club": 150, "hitech": 150}
WIDTH_MONO_BELOW_HZ = {"default": 200, "supersaw": 300}
HPF_HZ = {"master": 25, "kick": 35, "non_rhythm": 150, "hats": 300, "distortion": 150}


# ---------------------------------------------------------------- 侧链
@dataclass(frozen=True)
class Duck:
    depth_db: float
    attack_ms: float
    release_ms: float


# 典型值；注释里是 skill 给的区间。
SIDECHAIN: dict[str, Duck] = {
    "house": Duck(4.5, 2.0, 90.0),           # 3~6 dB / 0.5~5 ms / 60~150 ms
    "dnb": Duck(4.5, 3.0, 90.0),             # 3~6 / 1~5 / 60~120
    "dubstep": Duck(3.0, 7.0, 120.0),        # 2~4 / 5~10 / 100~150
    "hitech": Duck(2.0, 2.0, 60.0),          # 0~3 / 1~3 / 40~80
    "hardstyle": Duck(8.0, 1.0, 100.0),      # 6~10 / 0.1~2 / 80~120
    "hard_dance_fast": Duck(8.0, 1.0, 60.0), # 6~10 / 0.1~2 / 40~90
    "dialogue": Duck(8.0, 15.0, 150.0),      # [修正] 音乐比对白低 6~10 dB
}


# ---------------------------------------------------------------- 响度
# (integrated LUFS, true peak dBTP)
LOUDNESS: dict[str, tuple[float, float]] = {
    "streaming": (-14.0, -1.0),
    "streaming_aac": (-14.0, -2.0),    # AAC 会过冲 ~1 dB
    "game": (-15.0, -1.0),             # -16~-14
    "rhythm_release": (-9.0, -1.0),    # -10~-8
    "club_dnb_dubstep": (-6.0, -1.0),  # -6~-4
    "club_general": (-7.0, -1.0),      # -8~-6
    "broadcast": (-23.0, -1.0),
}
GAME_BUS_PEAK_DBFS = -3.0
UI_PEAK_DBFS = -6.0
UI_ABOVE_BGM_DB = (3.0, 6.0)


# ---------------------------------------------------------------- 人性化
HUMANIZE_MS = {
    "game": (0, 2),
    "edm": (5, 15),
    "accompaniment": (0, 8),
    "ballad_piano": (15, 35),   # [修正] 补 r1 的抒情档
}
VELOCITY_JITTER = (10, 20)      # MIDI 0~127
SWING = {"light": 0.54, "medium": 0.58, "obvious": 0.62, "hard": 2 / 3}


# ---------------------------------------------------------------- 时间换算
def beat_seconds(bpm: float) -> float:
    return 60.0 / bpm


def bar_seconds(bpm: float, beats: float = 4) -> float:
    return beats * 60.0 / bpm


def beat_ms(bpm: float) -> float:
    return 60_000.0 / bpm


def eighth_ms(bpm: float) -> float:
    return 30_000.0 / bpm


def sixteenth_ms(bpm: float) -> float:
    return 15_000.0 / bpm


def bars_for_seconds(seconds: float, bpm: float, beats: float = 4) -> float:
    return seconds / bar_seconds(bpm, beats)


def seconds_for_bars(bars: float, bpm: float, beats: float = 4) -> float:
    return bars * bar_seconds(bpm, beats)


# ---------------------------------------------------------------- 校验
def hits(pattern: str) -> list[int]:
    """1-based 步号。"""
    return [i + 1 for i, c in enumerate(pattern) if c in "xgo"]


def validate_pattern(name: str, rows: dict[str, str]) -> None:
    for part, pat in rows.items():
        if len(pat) != 16:
            raise ValueError(f"{name}.{part}: 需要 16 字符，得到 {len(pat)}")
        bad = set(pat) - set("xgo.")
        if bad:
            raise ValueError(f"{name}.{part}: 非法字符 {bad}")


def validate_all() -> None:
    for name, rows in PATTERNS.items():
        validate_pattern(name, rows)


def check_bpm(genre: str, bpm: float) -> None:
    lo, hi, _ = BPM[genre]
    if not lo <= bpm <= hi:
        raise ValueError(f"{genre}: {bpm} BPM 不在 {lo}~{hi}")


def check_melody_range(midis: list[int], max_semitones: int = 12) -> None:
    if len(midis) >= 2 and max(midis) - min(midis) > max_semitones:
        raise ValueError(f"旋律跨度 {max(midis) - min(midis)} 半音 > {max_semitones}")


def check_peak_position(pitches: list[int], lo: float = 0.60, hi: float = 0.75) -> None:
    if len(pitches) < 2:
        return
    pos = pitches.index(max(pitches)) / (len(pitches) - 1)
    if not lo <= pos <= hi:
        raise ValueError(f"最高音位置 {pos:.0%} 不在 {lo:.0%}~{hi:.0%}")


# ---------------------------------------------------------------- 调式与和弦
SCALES: dict[str, list[int]] = {
    "ionian": [0, 2, 4, 5, 7, 9, 11],
    "dorian": [0, 2, 3, 5, 7, 9, 10],
    "phrygian": [0, 1, 3, 5, 7, 8, 10],
    "lydian": [0, 2, 4, 6, 7, 9, 11],
    "mixolydian": [0, 2, 4, 5, 7, 9, 10],
    "aeolian": [0, 2, 3, 5, 7, 8, 10],
    "locrian": [0, 1, 3, 5, 6, 8, 10],
}

CHORDS: dict[str, list[int]] = {
    "maj": [0, 4, 7],
    "min": [0, 3, 7],
    "maj7": [0, 4, 7, 11],
    "m7": [0, 3, 7, 10],
    "7": [0, 4, 7, 10],
    "m7b5": [0, 3, 6, 10],
    "dim7": [0, 3, 6, 9],
    "m9": [0, 3, 7, 10, 14],
    "add9": [0, 4, 7, 14],
    "sus4": [0, 5, 7],
}


if __name__ == "__main__":
    validate_all()
    print(f"patterns: {len(PATTERNS)}; bpm: {len(BPM)}")
    for bpm in (128, 140, 150, 174, 180, 190, 200, 222):
        print(f"{bpm:3d} BPM: beat={beat_ms(bpm):6.2f} ms, "
              f"bar={bar_seconds(bpm):.3f} s, "
              f"2min={bars_for_seconds(120, bpm):.1f} bars")
```

---

## 7. 结论

方向对：场景路由、曲风分层、重点对象、版权规则都能用。现在不能直接当派活单，原因不是「写得不好」，而是**有几处会被代码原样执行错的数字和判断**：

1. 先修四处硬伤：`music-bass` DnB 鼓型第 10 步、`music-theory` Dorian 的 b7、`music-edm` drop 判断句、`music-composition` 副歌最高音的作用域。
2. 再统一 §3 的九个数值口径，尤其是响度、低频单声道、人性化和 `240/BPM`。
3. 补 §1 的八条，至少先把 16 步鼓型和 BPM 换算表补上——这两条直接决定代码能不能跑。
4. demo 侧先补 kick→bass 侧链和一个 `test_score.py`，再谈下一轮。

修完这四步，可以再验一轮。

VERDICT: NEEDS_FIX
