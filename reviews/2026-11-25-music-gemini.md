整体框架清晰、去冗余做得很好，四位重点对象（MEGAREX/lapix、削除/Sakuzyo、Yuta Imai、BlackY）的身份与作品核对基本准确，但存在若干**硬性乐理/时值/混音错误**与**跨文件数值冲突**，需修完再定版。

---

## 1. 蒸馏丢掉的重要内容（按重要性排序，共 8 条）

1. **无共同音时的「反向进行」法则 & SATB 间距上限**（来源：[r1-theory-piano.gemini.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r1-theory-piano.gemini.md#L47)）
   - 放进：[music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L32-L38) §3
   - 原因：目前只留了「共同音保持、其余走最近」和「禁平行五八度」，缺了 Piston 最关键的机械化防错规则——**相邻根音无共同音（如 `IV → V`）时，上三声部必须与低音反向进行**，以及巴赫 SATB **上方相邻声部间距 ≤ 12 半音**。不补这两条，代码生成和声连接时极易踩平行五八度或声部过宽。

2. **跨作曲家分歧的「冲突裁决表」**（来源：五份调研报告的「共识与分歧」章节，如 [r1](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r1-theory-piano.gemini.md#L642-L651)、[r3](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r3-rhythm-game.gemini.md#L1029-L1036)、[r4](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r4-score-anime.deepseek.md#L796-L806)、[r5](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r5-focus.deepseek.md#L776-L789)）
   - 放进：[music/SKILL.md](file:///D:/Agents/skills/music/SKILL.md)（作为总路由前的裁决表，或分摊到对应 skill）
   - 原因：五路调研都重点总结了风格冲突时听谁（例如「清澈分轨演奏派 dj TAKA/Nhato vs 极限音墙派 Laur/kors k」「旋律主导 vs 音色主导」「功能和声 vs 静态调式」「恒定 BPM vs 叙事变速」）。蒸馏版几乎全砍掉了，agent 遇到技巧冲突时无从取舍。

3. **爵士 Voicing 与 8 音阶的精确半音公式**（来源：[r1-theory-piano.gemini.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r1-theory-piano.gemini.md#L298-L368)）
   - 放进：[music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L39-L48) §4
   - 原因：丢掉了可直接转代码的精确公式：① Bill Evans **Dom7** 的 `A: 3-13-7-9` / `B: 7-9-3-13`；② So What 四度结构 **`[0, 5, 10, 15, 19]`** 与 Herbie 斜杠 **`m7 / 低纯四度根音 = 9sus4`**；③ Barry Harris 8 音阶 **`Maj6dim [0,2,4,5,7,8,9,11]`** / **`Min6dim [0,2,3,5,7,8,9,11]`**（原版只剩一句概念描述，代码 agent 无法实现）。

4. **Rawstyle 的 Gated Kick 与 Zaag Kick 合成步骤**（来源：[r3-rhythm-game.gemini.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r3-rhythm-game.gemini.md#L685-L689)）
   - 放进：[music-hard-dance/SKILL.md](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L29-L38) §2
   - 原因：§1 表格要求 Rawstyle「用 gated kick、zaag kick，每 4~8 小节换一颗」，但 §2 只写了 Hardstyle 与 Gabber kick 的合成步骤，导致 agent 拿到 Rawstyle 需求时无配方可用。需补上 Gated（重削波 909 → 快 Attack / 短 Hold / 陡 Release 的 Noise Gate 截尾）与 Zaag（多声部失谐锯齿/方波 + FM + 音高弯折 → 多级硬削波 → Bitcrush → 包络低通）。

5. **半随机 Stem Gating（抗循环疲劳）与动作时值映射**（来源：[r4-score-anime.deepseek.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r4-score-anime.deepseek.md#L30)、[L256](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r4-score-anime.deepseek.md#L256)）
   - 放进：[music-game-audio/SKILL.md](file:///D:/Agents/skills/music-game-audio/SKILL.md#L25-L42) §3
   - 原因：Hades 案例里最适合代码复用的一招——在每个 loop 边界半随机门控中层乐器（全奏/稀疏/近乎空白）以防循环听觉疲劳——被蒸馏丢了；近藤浩治「将核心操作时长（如跳跃）直接映射为音符时值」也被漏掉。

6. **音色标签绑定、主题碎片化、恐怖/可剪辑 BGM 专项规则**（来源：[r4-score-anime.deepseek.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r4-score-anime.deepseek.md#L98)、[L418-L420](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r4-score-anime.deepseek.md#L418-L420)、[L487](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r4-score-anime.deepseek.md#L487)）
   - 放进：[music-composition/SKILL.md](file:///D:/Agents/skills/music-composition/SKILL.md#L51-L59) §5
   - 原因：需补四条高实战价值的配乐硬规：① 角色/场景绑定固定音色标签（钢琴=内心/雪、大提琴=旅人等，下村/Raine/Morricone）；② 主题片头/片尾完整呈现、中间碎片化（Williams）；③ 恐怖配乐「不要听起来像音乐」，用环境声 + 低频 drone + 长静音替代旋律（川井宪次/Morricone）；④ 供剪辑复用的 TV/通用 BGM 不转调、不写长展开部、保持可循环（川井宪次）。

7. **Schoenberg 的「液化（Liquidation）」与常见情绪和弦模板**（来源：[r1-theory-piano.gemini.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r1-theory-piano.gemini.md#L87)、[L555-L563](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r1-theory-piano.gemini.md#L555-L563)）
   - 放进：[music-composition/SKILL.md](file:///D:/Agents/skills/music-composition/SKILL.md#L24-L37) §2-§3 与 [music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L59-L70) §6
   - 原因：段落结束或切段前逐步剥离动机特征（液化）是解决「生硬硬切」的核心技法；`bVI–bVII–I`（Mario 史诗终止）与 `I–III–IV–iv`（Creep 苦甜半音拱形）是极高频模板，应补入常用进行表。

8. **EDM 鼓组密度上限与 Clap 处理细节**（来源：[r2-edm.deepseek.md](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r2-edm.deepseek.md#L671-L678)）
   - 放进：[music-edm/SKILL.md](file:///D:/Agents/skills/music-edm/SKILL.md#L75-L84) §6
   - 原因：Attack Magazine 拆解中经实测核验的实用规则被丢掉——**每个 16 分格最多 2~3 个鼓元素同时响**（靠留白做出「大」）、clap 约 550 Hz 以下滚降防撞 kick、微提前触发增急迫感。

---

## 2. 事实或数字错误

### A. 乐理、时值、频率与结构算术错误

1. **[music-mixing/SKILL.md](file:///D:/Agents/skills/music-mixing/SKILL.md#L52)**：`触发源用 kick 的短触发（10~30 ms）；kick、sub、bass 必须侧链，pad 可选，lead 通常不侧链（高速 hard dance 例外）。`
   - → 问题：**把 kick 自己写进了「必须被侧链」的轨道**（误抄自 [r2](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r2-edm.deepseek.md#L1039) 笔误）。kick 是触发源，对自己侧链会把底鼓压瘪；且 Hitech 的 bass 并非必须侧链。
   - → 建议：改为 `触发源用 kick 的短触发（10~30 ms）；持续低音轨（sub、bass）通常对 kick 侧链（Hitech KBBB 例外），pad 可选，lead 通常不侧链（高速 hard dance 例外）。`

2. **[music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L17-L20)**：Dorian 特征音 `b3、还原 6`；Aeolian `b3、b6、b7`；Phrygian `b2`；Locrian `b2、b5`。
   - → 问题：**参照基准混用，且 Dorian 漏了 `b7`**（对比 [r1](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r1-theory-piano.gemini.md#L14) 原文为 `b3, 还原6, b7`）。Aeolian 是相对大调列全部变音，Dorian 却漏掉 `b7`（照此建音阶会变成旋律小调），Phrygian/Locrian 又改成了相对小调只列特征音。
   - → 建议：统一按「大调族 / 小调族」标注特征音，并附完整 7 音半音偏移数组（如 Dorian：`小调 + 还原 6`，`[0,2,3,5,7,9,10]`；Phrygian：`小调 + b2`，`[0,1,3,5,7,8,10]`）。

3. **[music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L44)**：`ii–V–I 中交替用 A 型（3-5-7-9）和 B 型（7-9-3-5），每次连接 guide tone 只动 0~1 个半音。`
   - → 问题：**漏了属七和弦（Dom7）用 13 音替代 5 音**（与 [r1](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r1-theory-piano.gemini.md#L298-L300) 矛盾）。`G7` 若用 `7-9-3-5` 而非 `7-9-3-13`，会丢掉 Bill Evans 标志性的共同音保留（`Dm7(A): F-A-C-E → G7(B): F-A-B-E`）。
   - → 建议：写清 `m7/maj7：A 型 3-5-7-9、B 型 7-9-3-5；属七（Dom7）：A 型 3-13-7-9、B 型 7-9-3-13`。

4. **[music-theory/SKILL.md](file:///D:/Agents/skills/music-theory/SKILL.md#L56) & [L77](file:///D:/Agents/skills/music-theory/SKILL.md#L77)**：`平行调借用` / `平行调（C ↔ Cm）`
   - → 问题：**中英文乐理术语歧义**。中文乐理教材里「平行大小调」指关系大小调（`C ↔ Am`），`C ↔ Cm` 叫**同主音大小调**（仅英文叫 parallel key）。调研 [r4](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r4-score-anime.deepseek.md#L592) 自己就因此写错了（`平行调（C→Am）：同主音大小调互换`）。
   - → 建议：改为 `同主音调（英文 parallel key，C ↔ Cm）`。

5. **[music/SKILL.md](file:///D:/Agents/skills/music/SKILL.md#L51)、[review-checklist.md](file:///D:/Agents/skills/music/review-checklist.md#L8)、[music-composition](file:///D:/Agents/skills/music-composition/SKILL.md#L64)、[music-bass](file:///D:/Agents/skills/music-bass/SKILL.md#L22)、[music-code](file:///D:/Agents/skills/music-code/SKILL.md#L64)**：`每小节秒数 = 240 ÷ BPM` / `总时长是否等于「小节数 × 240 ÷ BPM」`
   - → 问题：**缺少「4/4 拍」前提**。`music-theory` §8 和 `music-rhythm-game` §8 都教了 3/4、6/8、5/4、7/4，非 4/4 拍套 `240 ÷ BPM` 会算错时长并导致 `music-code` 单元测试误报。
   - → 建议：统一改为 `每小节秒数 = 每小节拍数 × 60 ÷ BPM（4/4 拍为 240 ÷ BPM）`。

6. **[music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L65)**：`每 8 小节最后 1~2 小节把 b B B 改成 1/32 双跳 b B b B 或三连`
   - → 问题：**时值少算了一拍的 1/4**。`b B B` 占 3 个 1/16 = **6 个 1/32**，改成 4 颗 1/32（`b B b B`）只填满 2 个 1/16，少了一个 1/16 格（继承自 [r5](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r5-focus.deepseek.md#L475) 笔误）。
   - → 建议：改为 6 颗 1/32（`b B b B b B`），或写明「把其中一颗或两颗 1/16 拆成 1/32 双跳（如 `b B [bB]`）」。

7. **[music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L69-L70)**：`音量包络 A 0、D 40~80 ms、S 0、R 20~40 ms。每个音必须短于一个 1/16（190 BPM 下 1/16 ≈ 79 ms）。` + `滤波包络 A 0、D 80~150 ms。`
   - → 问题：**把 140 BPM Psytrance 参数直接套给了 190 BPM Hitech**（源自 [r5](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r5-focus.deepseek.md#L520) 的 138~148 BPM 教程）。190 BPM 下 1/16 仅 79 ms，音量 `D 80 + R 40` 会超长重叠；滤波衰减 `80~150 ms` 比音量衰减还慢，音符响完时滤波还没闭下来，打不出短促颗粒感。
   - → 建议：分速度标明：185~200 BPM Hitech 用 `音量 D 35~65 ms / R 10~20 ms（总长 < 1/16）`、`滤波 D 25~60 ms`；145~155 BPM HiTECH FULLON 才可用 `滤波 D 80~150 ms`。

8. **[music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L106)**：`3/16 三连 LFO 做出「wub-wub」`
   - → 问题：**拍值概念错误**。`3/16` 是**附点八分音符**（3 个十六分，制造跨拍切分），不是三连音（三连音是 `1/4T = 1/6`、`1/8T = 1/12`）。该误读源自 [r5](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r5-focus.deepseek.md#L609)。
   - → 建议：改为 `3/16（附点八分跨拍）或 1/8T（八分三连）LFO 做出「wub-wub」`。

9. **[music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L96-L100)**：鼓型格第 11 步已标 `x`，L100 又写 `kick 可在第 11、15 步加花`。
   - → 问题：自相矛盾（同 [r5](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r5-focus.deepseek.md#L560) vs [L587](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r5-focus.deepseek.md#L587)）。
   - → 建议：基础格把第 11 步改为 `.`（仅 1、7 步为 `x`），再写「可在第 11、15 步加花」。

10. **[music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L132-L133)**：模板 C `0~16 → 16~18 两小节 fill → 18~48`；模板 D `32~64 → 64~66 两小节 fill → 66~96`。
    - → 问题：**违背同节 L120「切换落在 8 或 16 小节边界」与「段落为 8 的倍数」**——把 2 小节 fill 单独外插，导致新 Drop 落在第 18 / 第 66 小节，且只剩 30 小节。
    - → 建议：2 小节 fill 放在上一段末尾（如 `0~14 + 14~16 fill → 16~48`；`32~62 + 62~64 fill → 64~96`）。

11. **[music-edm/SKILL.md](file:///D:/Agents/skills/music-edm/SKILL.md#L16)**：`Future Bass | 130~150（半拍感） | ... | kick 1、3 拍，snare 第 3 拍`
    - → 问题：**与半拍感矛盾**。半拍感下第 3 拍（第 9 步）是重 snare 位，kick 常规不落在第 3 拍（会每小节与 snare 重叠撞车，系 [r2](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r2-edm.deepseek.md#L695) 笔误）。
    - → 建议：改为 `kick 第 1 拍为主（常在切分位如 16 步格第 7/11 步加踢），snare/clap 第 3 拍（第 9 步）`。

12. **[music-edm/SKILL.md](file:///D:/Agents/skills/music-edm/SKILL.md#L35-L38)**：俱乐部版 `intro 32 · groove 32 · build 16 · drop 32 · break 16 · build 16 · drop 32 · outro 32` + L38 `段落边界落在 32 小节的整数倍`。
    - → 问题：**算术不符**。按 L35 累加，Drop 1 起点在第 **80** 小节、Drop 2 在第 **144** 小节、Outro 在第 **176** 小节，都不是 32 的倍数（仅是 16 的倍数）。
    - → 建议：L38 改为「落在 16 或 32 小节的整数倍」，或把 `groove 16 + build 16` 合并为 32 小节 phrase。

---

### B. 四位重点对象的身份与作品核对结论

- **MEGAREX（厂牌，lapix）**（[music-bass/SKILL.md](file:///D:/Agents/skills/music-bass/SKILL.md#L81-L90)）：身份（2012 年创立的同人厂牌，lapix 为核心成员）、《HiTECH ALLiON》（2024）及 4 首 lapix 曲目与 BPM（146 / 153 / 172 / 165）**全部准确**。小瑕疵：L84 将 `Welcome to the Mosh Pit`（riddim techcore）与 `Glitch Angel`（abstract neurofunk）列在「MEGAREX / lapix 的 HiTECH」标题下，紧接着 L89 又说「没有 16 分滚动低音…不算 HiTECH」，易引起归类混淆；建议注明这两首属于 MEGAREX/lapix 厂牌下的跨界子类型，而非狭义 KBBB HiTECH。
- **削除（= Sakuzyo）**（[music-rhythm-game/SKILL.md](file:///D:/Agents/skills/music-rhythm-game/SKILL.md#L74-L95)）：身份（吉田光贵，1994 年生，2007 年活动，所属 Diverse System，削除 = Sakuzyo 为同一人）、`Altale`（2014，BPM 83~90，正确避开了 [r3](file:///C:/Users/zhang/OneDrive/桌面/agent-workflow/research/music/r3-rhythm-game.gemini.md#L133) 误标的 180）、`Destr0yer`（2018，G2R2018 个人战第 1 名，feat. Nikki Simmons）、`NotToNotice();`（2023，《CRYMACHINA》主题歌，colour bass）、`《14 Scores》` **全部准确**。
- **Yuta Imai**（[music-hard-dance/SKILL.md](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L54-L76)）：身份（今井祐太，1994 年生，2021 年 Dirty Workz 首位亚洲专属艺人，2026 年加入 HARDCORE TANO*C，DAW 为 Studio One）及 5 首代表作（`HIGH VOLTAGE` 155、`P.O.W.E.R.` 160、`ABSOLUTE EVIL` 200、`ENDGAME` 222、`SPLASH!!!!!!!!!` 175 IIDX 33）**全部准确**。
- **BlackY**（[music-rhythm-game/SKILL.md](file:///D:/Agents/skills/music-rhythm-game/SKILL.md#L96-L117)）：拼写（大写 Y）、1993 年生、2011 年开始 DTM、BlackY's BEATFLOOR 及 6 组代表作（`Max Burning!!` 190、`ΑΩ` 208、`ΩVERSOUL` 155、`Feel 7he Emotion` 175 / `Alpharise` 180 / `Last Fate` 146、`FINALLY BLAZE` 185、`Śiva` 212）**全部准确**。建议在 `Śiva` 处补上合作名义 `Diceros Bicornis` 方便检索。

---

## 3. 互相矛盾（跨 skill / 同 skill 冲突）

| 冲突点 | 位置 A | 位置 B | 冲突与建议 |
|---|---|---|---|
| **Happy/UK Hardcore Kick 长度** | [music-hard-dance](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L18)：170~175 BPM，`总长 160~220 ms` | [music-hard-dance](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L27) & [music-mixing](file:///D:/Agents/skills/music-mixing/SKILL.md#L58)：硬规则 `≤ 1/8 拍（175 BPM 约 170 ms）` | 220 ms 比 175 BPM 的 1/8 拍长出近 50 ms。建议 §1 统一收紧为 `130~170 ms（≤ 1/8 拍）`；顺带注明 Frenchcore 200 BPM 为 `≤ 150 ms`。 |
| **副歌最高音位置** | [music-composition](file:///D:/Agents/skills/music-composition/SKILL.md#L17) & [review-checklist](file:///D:/Agents/skills/music/review-checklist.md#L12)：`整段副歌只有一个最高音，落在 60%~75%，不在第 1 小节` | [music-composition](file:///D:/Agents/skills/music-composition/SKILL.md#L43)：`副歌第一句就是最高音或最长音` | 同文件正面打架。建议把 J-pop「头高型副歌」明确列为通用拱形（60%~75%）的风格例外，或区分「单乐句最高音」与「整段高点」。 |
| **Supersaw 低频单声道/高通口径** | [music-hard-dance](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L43) & [music-mixing](file:///D:/Agents/skills/music-mixing/SKILL.md#L36)：`300 Hz 以下单声道/收窄` | [music-code](file:///D:/Agents/skills/music-code/SKILL.md#L70)：`低于约 150 Hz 收成单声道`；[music-edm](file:///D:/Agents/skills/music-edm/SKILL.md#L79)：`150~250 Hz 以下切掉` | 三处口径不一。建议统一为：`150~250 Hz 以下高通切净，250~300 Hz 以下收成单声道`（全局底线：主总线 120 Hz 以下单声道，大系统/Hitech 保守到 150 Hz）。 |
| **响度与 True Peak 规则** | [music-mixing](file:///D:/Agents/skills/music-mixing/SKILL.md#L70)：`比 -14 LUFS 更响时用 -2 dBTP` | [music-mixing](file:///D:/Agents/skills/music-mixing/SKILL.md#L73-L74) & [music-hard-dance](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L52)：音游 `-10~-8 LUFS` 却写 `-1 dBTP`；俱乐部写 `-1 ~ -0.3 dBTP` 而 HDM 写死 `-1 dBTP` | 需明确区分「上流媒体（Spotify 等，比 -14 更响时留 `-2 dBTP` 防转码失真）」与「无转码本地/街机/WAV 发行（`-1 dBTP`，极限俱乐部可到 `-0.3 dBTP`）」。 |
| **游戏 BGM 与 UI 峰值/响度物理冲突** | [music-mixing](file:///D:/Agents/skills/music-mixing/SKILL.md#L72)：游戏 BGM `-16 ~ -14 LUFS`，音乐总线峰值 `-3 dBFS` | [music-mixing](file:///D:/Agents/skills/music-mixing/SKILL.md#L79) & [music-game-audio](file:///D:/Agents/skills/music-game-audio/SKILL.md#L58)：UI 感知响度比 BGM 高 `3~6 dB`，但峰值 `≤ -6 dBFS` | 若 BGM 为 `-14 LUFS`，UI 要高 6 dB 即 `-8 LUFS` 却被限死峰值 `-6 dBFS`（波峰因数仅 2 dB），物理上几乎失真削方。建议改为：游戏内总混音下 BGM 设在 `-20 ~ -16 LUFS`（压低推子给 SFX 留动态），UI 瞬态峰值不超 `-6 ~ -3 dBFS` 且感知高出 3~6 dB。 |
| **Sidechain 深度（Hard Dance）** | [music-hard-dance](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L49) & [music-mixing](file:///D:/Agents/skills/music-mixing/SKILL.md#L49)：Hardstyle/高速 hardcore `6~10 dB` | [music-hard-dance](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L73)（Yuta Imai）：bass `3~5 dB`；[music-code](file:///D:/Agents/skills/music-code/SKILL.md#L71)：泛称 `3~6 dB` | 建议明确区分：`lead/pad/回送轨 6~10 dB`（为重 kick 清路） vs `反拍 bass 3~5 dB`（已在时间上错开）；`music-code` 改为「按 `music-mixing` §4 查表」。 |
| **Swing 基准与起始值** | [music-code](file:///D:/Agents/skills/music-code/SKILL.md#L44)：`Swing（8 分）54%~58% 轻微、62% 明显、66.7% 硬` | [music-edm](file:///D:/Agents/skills/music-edm/SKILL.md#L14) & [L20](file:///D:/Agents/skills/music-edm/SKILL.md#L20)：House `50%~65%`、Lo-fi `55%~65%`（未写 8 分还是 16 分） | `50%` = 无 swing，且 House 经典是 **16 分 swing** 而非 8 分。建议标明网格单位（House 16 分 `52%~65%`，Lo-fi 8 分/16 分 `55%~65%`）。 |
| **每 4/8 小节终止式** | [music-code](file:///D:/Agents/skills/music-code/SKILL.md#L30)：`每 4 或 8 小节一个终止（V–I、IV–I）；循环曲除外` | [music-edm](file:///D:/Agents/skills/music-edm/SKILL.md#L15-L18) & [music-theory](file:///D:/Agents/skills/music-theory/SKILL.md#L63-L67)：四和弦循环（`i–VI–III–VII`、`I–V–vi–IV`、王道进行）均不用 V–I/IV–I | `music-code` 应把「循环曲、EDM 四和弦循环与调式静态段除外」写全。 |

---

## 4. 能不能执行（太虚的规则与可执行改写）

以下规则对人类音乐人很直观，但作曲 agent（写代码/MIDI/编曲步骤）拿到后无法执行或只能敷衍打勾：

1. **「哼唱测试：关掉伴奏，30 秒内能哼出来才算过」**（[music](file:///D:/Agents/skills/music/SKILL.md#L53)、[music-composition](file:///D:/Agents/skills/music-composition/SKILL.md#L22)、[music-code](file:///D:/Agents/skills/music-code/SKILL.md#L35)、[review-checklist](file:///D:/Agents/skills/music/review-checklist.md#L11)）
   - 问题：agent 不会哼唱，无法执行门禁。
   - 改写：**「可唱性程序校验（人耳抽检前的必过门禁）：① 单句音域 ≤ 12 半音；② 级进占比 70%~80%；③ 核心动机（2~8 音）在 8 小节内至少复现或模进 2 次；④ 无连续 ≥ 3 次 ≥ 纯四度同向大跳，且 ≥ 纯五度大跳后必反向级进；⑤ 休止与 ≥ 2 拍长音占 15%~25%。全部通过后再由人类做哼唱抽检。」**

2. **「手机喇叭上听得到 kick 和主旋律 / 先把 kick 调到手机喇叭上也听得清」**（[review-checklist](file:///D:/Agents/skills/music/review-checklist.md#L37)、[music-hard-dance](file:///D:/Agents/skills/music-hard-dance/SKILL.md#L68)）
   - 问题：agent 无法用手机外放试听。
   - 改写：**「小喇叭可听性频谱检查：对导出音频做临时 `250 Hz 高通 + 4 kHz 低通` 检查（或 FFT 校验）：① kick 在 `2~5 kHz` 存在明显瞬态峰（不低于 50~70 Hz 基频峰值 `-18 dB`）；② bass 在 `120~400 Hz` 具备可测谐波能量（不低于 sub 峰值 `-15 dB`），否则叠高八度或补轻饱和。」**

3. **「单声道下听过一遍，音量不应明显下降」**（[music-mixing](file:///D:/Agents/skills/music-mixing/SKILL.md#L38)、[review-checklist](file:///D:/Agents/skills/music/review-checklist.md#L34)）
   - 问题：「听过」「不明显」无量化阈值。
   - 改写：**「单声道兼容检查：计算 `M = (L + R) / 2`，对比原立体声的积分响度及 30~150 Hz 频段 RMS——衰减 `> 3 dB` 或立体声相位相关度 `< 0` 即判定相位抵消，必须收窄对应轨宽度或重设失谐相位。」**

4. **「循环曲连续循环 10 分钟听不出接缝」**（[music-game-audio](file:///D:/Agents/skills/music-game-audio/SKILL.md#L23)、[review-checklist](file:///D:/Agents/skills/music/review-checklist.md#L29)）
   - 问题：agent 无法坐着听 10 分钟。
   - 改写：**「循环接缝校验：拼接音频「末 2 秒 + 首 2 秒」生成 4 秒接缝切片，校验接缝采样点差值 `< -40 dBFS`（零交叉/淡化生效）、末尾混响不突断、且最末小节非完全正格终止；代码验证通过后再交人工循环听检。」**

5. **「每 8 小节至少变一样东西」**（[music](file:///D:/Agents/skills/music/SKILL.md#L54)、[music-edm](file:///D:/Agents/skills/music-edm/SKILL.md#L29)）
   - 问题：太宽泛，agent 容易只微调 0.5 dB 音量敷衍过关。
   - 改写：**「每 8 小节必须从下列动作中至少执行 1 项（且不连续两段重复同一项）：① 增/减一条独立声部；② 主旋律或伴奏移八度；③ 切换鼓型（直拍↔半拍、加减 ghost snare、末小节换 fill）；④ 滤波器 cutoff 跨度变化 ≥ 1 个倍频程；⑤ 换主 bass 音色或 LFO 速率。」**

6. **「用彩色的声音堆密度，不用响度堆」/「冷、机械、留白的前奏压低温度」**（[music-bass](file:///D:/Agents/skills/music-bass/SKILL.md#L87)、[music-rhythm-game](file:///D:/Agents/skills/music-rhythm-game/SKILL.md#L129)）
   - 问题：偏比喻，agent 不知转成何种轨道或 DSP 参数。
   - 改写（以前者为例）：**「高频多声部错峰叠加：FM lead 占 `1~3 kHz`、短 16 分 arp 占 `2~5 kHz`（gate ≤ 50%）、vocal chop 占 `0.8~2.5 kHz`（只落空拍）、FX 占 `4~12 kHz`；同一 16 分格内只留 1 个主角，总轨 limiter 压低量 ≤ 3 dB。」**

7. **「先定旋律，再让和弦围绕旋律转位」**（[music-rhythm-game](file:///D:/Agents/skills/music-rhythm-game/SKILL.md#L113)）
   - 问题：缺少操作步骤。
   - 改写：**「旋律驱动转位三步：① 标出每小节第 1、3 拍的旋律骨干音，确保其落在新和弦的 1/3/5/7/9 音上（避开 avoid note）；② 让低音线优先走级进下行或五度下行（如 `I → V/7 → vi → V/4 → IV`）反推转位；③ 伴奏最高音压在主旋律下方至少小三度，不抢顶音。」**

---

## 5. 文案优化：入口页「创作立场」

原版的问题：① 「先有一个能哼的东西」对低音主导（Noisia/Skrillex/Rawstyle）和恐怖/氛围配乐不完全适用，且对 agent 不可测；② 四条长短失衡，第一条括号列人名偏拖沓，第四条突然跳到混音细节。

以下提供 3 个更紧、更全风格兼容的短版本：

### 版本 A（工匠风，稳健全覆盖）
> **先定场景与骨架，再立记得住的核心，其余全部让位。**
>
> - **场景定尺**：在哪放、放多久、给谁听，先决定结构、密度和响度。
> - **核心先行**：先写 1~2 小节的主动机（旋律、节奏或低音型），和声、音色与变奏都为它服务。
> - **先减后炸**：高潮的冲击来自前面的克制——撤鼓、静音、留白，比堆音量有效。
> - **空间靠让**：低频单声道且 kick/bass 二选一主导，中高频同一时刻只有一个主角。

### 版本 B（极简口号风，最适合 agent 顶部强约束）
> **先问在哪放，再写记得住的 2 小节，然后学会做减法。**
>
> - **场景优先**：15 秒短片、2 分钟音游、6 分钟舞池，结构和响度完全不同。
> - **动机驱动**：先有一条立得住的旋律或节奏型，再展开和声与音色。
> - **对比造势**：Drop 的力量来自前面的撤层与停顿；没有呼吸，就没有冲击。
> - **频段让位**：低频单声道、kick 与 bass 不抢同一区，高频不同时塞两个主角。

### 版本 C（直白实用风，保留原版「能哼」的辨识度但补齐边界）
> **先写一个记得住的钩子，再让它贴合场景响起来。**
>
> - **动机先行**：旋律曲先立 1~2 小节可唱动机，低音/氛围曲先立标志节奏或音色，配器都围着它转。
> - **场景决定一切**：写之前先写清投放场景与时长，再选 BPM、小节尺度和响度目标。
> - **对比制造力量**：副歌与 drop 的高度来自前面的「减」（撤鼓、静音、关滤波），不是一路拉满。
> - **低频是让出来的**：kick 和 bass 永远只有一个占主导，低频单声道，中频给主角或对白留通道。

---

VERDICT: NEEDS_FIX
