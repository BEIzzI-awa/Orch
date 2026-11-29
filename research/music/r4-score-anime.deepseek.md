# M4 调研：游戏 / 动画 / 电影配乐 · J-pop 和声 · 芯片音乐 · 用代码写音乐

**阅读约定**
- 文中的 BPM、小节数、频段、毫秒、LUFS 等，除标注“来源”外，都是可执行的建议值或行业常见区间，不是物理定律。
- “核心手法”写成规则，是为了让写代码的 agent 能直接转成参数；风格判断仍要靠耳朵复核。
- 版权边界：本文只写和弦级数、结构、节奏型、音色思路，不逐音转写任何受版权保护的旋律；每位作曲家最多一句短引语。

---

## 0. 一页结论

1. **配乐的第一决策是“这段画面要观众感觉什么”，不是“用什么和弦”**。调式、配器、密度都由这句话反推。
2. **动机要短、要重复、要变形**：4~8 个音，全片/全游戏 3~5 个，每个出现 6 次以上；变形四法是调式、节奏、配器、方向。
3. **游戏音乐的核心不是“写一首歌”，是“写一套能在运行时重组的素材”**：2~4 个 stem、4/8/16 小节段落、只在 bar/beat 上切换。
4. **J-pop 的“日味”主要来自不停在主和弦上的进行**：王道進行 IV–V–iii–vi、小室進行 vi–IV–V–I、丸サ進行 IV–III–vi–I，以及副歌前/最后副歌的升调。
5. **芯片音乐是“限制反过来塑造型式”的教科书**：2 路方波 + 1 路三角 + 1 路噪声，琶音冒充和弦，回声冒充空间，短音符冒充颤音。
6. **代码生成音乐要“不像随机”，靠的是结构先于音符**：先定 8 小节和弦骨架，再让随机只发生在 20~30% 的参数上，并固定种子。

---

## 1. 游戏作曲家

### 1.1 近藤浩治（Koji Kondo）

**一句话定位**：任天堂声音的定义者；把“操作时值”和“互动分层”变成作曲规则的第一代人。

**代表作**：Super Mario Bros.（1985）、The Legend of Zelda（1986）、Super Mario World（1990）、Super Mario 64（1996）、The Legend of Zelda: Ocarina of Time（1998）。

**核心手法**
1. **先把动作时长翻成音符时值**：马里奥一次跳跃约等于一个八分音符；音乐的重音与跳跃、奔跑的节奏对齐，玩家会觉得“音乐在跟我一起操作”。
2. **垂直分层不改曲**：骑耀西时加打击乐；水下把弦乐推前；洞窟撤弦乐、换贝斯与打击——同一首曲子只换配器，不换和声与速度。
3. **水平重排用短句库**：Ocarina of Time 的平原曲有 12 个可拼接乐句，随机抽取；遇敌时缓慢过渡到不吉利的乐句，主题完整性不破。
4. **用主题引用做能力提示**：拿到金属帽时引用 NES 无敌主题，玩家不用看 UI 就知道“我现在很强”。
5. **让敌人跟拍**：New Super Mario Bros. 里栗宝宝在强拍起跳，画面与音乐共享同一个时钟。
6. **循环曲写 8/16 小节**：旋律 4 小节一句，最后 1~2 小节留过门，循环点落在整小节，避免接缝。

**反面清单**
- 不为“互动”直接换一首完全不同的歌（会切断场景连续感）。
- 不在音效密集的段落写高密度旋律（8-bit 时代音效会抢声道）。
- 不依赖复杂和声；NES 只有 3 个旋律声道 + 噪声，横向思维比纵向和声重要。

**落到我们的产出**
- ① 代码配乐：每个状态准备 2~4 个 stem，用布尔值切换；`score.py` 里把“跳跃/攻击”的时值映射成音符长度。
- ② 短视频 BGM：8 小节 loop + 第 8 小节 1 拍 fill，剪辑点对齐鼓。
- ③ 游戏/音游：谱面时值直接取自动作帧数，不要另起一套节奏。

**教程 / 访谈**
- 《GDC 07: Koji Kondo and the art of interactive music》— [链接](https://www.engadget.com/2007-03-08-gdc-07-koji-kondo-and-the-art-of-interactive-music.html)（类型：GDC 演讲文字报道）。要点：① 跳跃=八分音符；② 耀西加打击乐是“分层不改曲”；③ 平原曲 12 句随机拼接。
- 《Super Mario Bros. 主题分析》— [未验证]（类型：乐谱分析视频）。要点：① 4 小节一乐句；② 低音走分解和弦；③ 鼓只用噪声声道。

**来源**：[Engadget GDC 报道](https://www.engadget.com/2007-03-08-gdc-07-koji-kondo-and-the-art-of-interactive-music.html)、[Ricoh 2A03（声道规格）](https://en.wikipedia.org/wiki/Ricoh_2A03)。

---

### 1.2 植松伸夫（Nobuo Uematsu）

**一句话定位**：把游戏音乐写成“可以单独拿出来唱的歌”的人；FF 系列旋律记忆的最大来源。

**代表作**：Final Fantasy I（1987）、IV（1991）、VI（1994）、VII（1997）、IX（2000）。

**核心手法**
1. **旋律必须能脱离伴奏哼唱**：主题 8~16 小节，音域控制在一个八度 + 三度以内，跳进后必须级进回填。
2. **序破急结构**：前奏 4~8 小节 → 主题 8 小节 → 展开 8 小节 → 主题回归；游戏曲短，但骨架仍是三段。
3. **用固定音型补和声**：FC/SFC 声道少，伴奏用 16 分音符分解和弦或快速琶音，把“和弦”拆成时间上的音。
4. **画面能讲故事时，音乐主动退后**：FF VII 起他刻意降低旋律的抓耳度，避免音乐抢走剧情的焦点（“the music distracts... if the melody is too catchy”）。
5. **战斗曲 = 固定音型 + 铜管 fanfare**；BOSS 曲加合唱、管风琴、不协和音簇（One-Winged Angel 是典型）。
6. **主题变形靠调式与配器**：同一动机在大调/小调、弦乐/铜管、慢/快之间切换，而不是重新写旋律。

**反面清单**
- 不在过场动画里铺满主题旋律；留白比对位更重要。
- 不要求每首曲子都成为“主题曲”；功能性曲子可以只有 1 个 hook。
- 不在 FC 风格里堆叠七和弦；声道不够，听感会糊。

**落到我们的产出**
- ① 代码配乐：旋律轨单独输出 MIDI，伴奏轨用琶音器生成，方便后期替换音色。
- ② 短视频：15 秒内必须出现主 motif 的前 4 个音。
- ③ 游戏：战斗曲准备“普通/优势/劣势”三个配器层，共用同一主题。

**教程 / 访谈**
- 《Final Fantasy VII: Su legendario compositor explica la intencional 'sobriedad' musical》— [链接](https://juegosadn.es/final-fantasy-vii-su-legendario-compositor-explica-la-intencional-sobriedad-musical-en-comparacion-con-sus-trabajos-previos-no-128249/)（类型：GamesRadar/书的二手报道）。要点：① 画面进步后旋律要退；② “不 imposition 在剧情上”；③ FF VII→VIII 延续该思路。
- 《Nobuo Uematsu: On The Record》— [未验证]（类型：访谈书）。要点：① 作曲先哼旋律；② 受 prog rock/Elton John 影响；③ 管弦乐编曲是后期的事。

**来源**：[JuegosADN 报道](https://juegosadn.es/final-fantasy-vii-su-legendario-compositor-explica-la-intencional-sobriedad-musical-en-comparacion-con-sus-trabajos-previos-no-128249/)、[AUTOMATON 报道（One-Winged Angel 初期被嫌）](https://automaton-media.com/en/news/final-fantasy-vii-devs-initially-disliked-one-winged-angel-reveals-composer-nobuo-uematsu/)。

---

### 1.3 下村阳子（Yoko Shimomura）

**一句话定位**：Kingdom Hearts / Live A Live / 街霸 2；古典钢琴底子 + 迪士尼与 FF 双语言，最懂“主题刷印”。

**代表作**：Street Fighter II（1991）、Live A Live（1994）、Kingdom Hearts（2002）、Xenoblade Chronicles（2010）、Final Fantasy XV（2016）。

**核心手法**
1. **“刷り込み”（imprinting）**：全作只留 3~5 个核心动机，每个出现 6 次以上；用不同配器、调式、速度重述，让玩家“没刻意记却记得住”。
2. **一首曲只服务一个场景**：先输入画面、剧情、情绪、编制，再决定和弦；她自述写曲前大量时间花在“输入信息”，真正下笔可能只要 30 分钟到 1 小时。
3. **不为形式硬加副歌**：MEGALOMANIA 没有前奏、没有 A/B/サビ，她称之为“全部サビ”；如果加一段 catchy 副歌反而浪费。
4. **编曲 = 化妆**：重制时不跟原曲比“谁更美”，保留记忆点，换音色、织体、力度；原曲的美留在回忆里。
5. **角色主题用固定音色标签**：钢琴=内心，弦乐=命运，木管=童话，铜管=战斗；一耳朵能分辨“谁来了”。
6. **战斗曲用固定音型 + 切分**：低音 8 分脉冲，旋律用附点/切分制造“站不稳”的紧张感。

**反面清单**
- 不追求“50 首全不同”；她明确说曲数多不等于好，重复使用主题变奏更有效。
- 不在悲伤场景硬塞大调副歌。
- 不在重制中推翻原旋律；那会破坏玩家的记忆锚点。

**落到我们的产出**
- ① 代码配乐：建一个 `motif.json`，存 3 个动机的音程序列，所有曲子从它派生。
- ② 短视频：系列视频共用 1 个 4 音 logo，每期换配器。
- ③ 游戏：角色曲用“音色标签表”，不要让每个角色都上全编制。

**教程 / 访谈**
- 《作曲家・下村陽子×UNDERTALE トビー・フォックス スペシャルインタビュー》— [链接](https://www.jp.square-enix.com/music/sem/page/lalost/interview/)（类型：官方长篇对谈，日文）。要点：① “刷り込み”手法；② MEGALOMANIA 无前奏/无 A-B-サビ；③ 重制=化妆，不跟原曲打架。
- 《Kingdom Hearts composer didn’t express her own identity...》— [链接](https://automaton-media.com/en/news/kingdom-hearts-composer-didnt-express-her-own-identity-in-disney-world-tracks-pursuing-fan-mindset-instead/)（类型：英文报道，正文抓取被截断）。要点：① 迪士尼曲用“粉丝视角”而非自我表达；② 与 FF 曲的写法分开；③ 情绪优先于个人风格。

**来源**：[Square Enix 官方对谈](https://www.jp.square-enix.com/music/sem/page/lalost/interview/)、[AUTOMATON](https://automaton-media.com/en/news/kingdom-hearts-composer-didnt-express-her-own-identity-in-disney-world-tracks-pursuing-fan-mindset-instead/)、[Famitsu 对谈公告](https://www.famitsu.com/news/202210/11278930.html)。

---

### 1.4 光田康典（Yasunori Mitsuda）

**一句话定位**：Chrono / Xeno 系列；把民族乐器、模态旋律和 SNES 音色工艺写成“世界音乐式 RPG 配乐”。

**代表作**：Chrono Trigger（1995）、Xenogears（1998）、Chrono Cross（1999）、Xenoblade Chronicles 2（2017）、Sea of Stars（2023）。

**核心手法**
1. **先读脚本、再画角色关系图**：他自述会反复读剧本、必要时做人物关系图，等“游戏需要什么音乐”自己浮现，再动笔。
2. **SNES 风格是“工艺”不是“滤镜”**：8 音复调、采样音色受内存限制、短 echo 是特征；做复古曲时故意 32 kHz 重采样并套 SNES echo 设置。
3. **民族乐器做色彩，不做主角**：小提琴、风笛、手鼓、曼陀林；旋律仍用清晰的 4~8 小节乐句。
4. **调式优先于功能和声**：多利亚、弗里吉亚、和声小调；避免连续 V–I，让音乐“不落地”。
5. **拍号制造异域感**：6/8、3/4、7/8 与 4/4 交替；同一动机换拍号就换气质。
6. **主题复用**：全作 1 个“世界主题”，在不同曲目里变速度、变配器、变调式。

**反面清单**
- 不把所有曲子都写成管弦乐；小编制、独奏乐器更能留出画面空间。
- 不在 SNES 风格里追求现代高频宽；刻意保留低比特、窄声场。
- 不为了“民族感”堆乐器；一件特色乐器 + 弦乐就够了。

**落到我们的产出**
- ① 代码合成：采样率 32 kHz、位深 12~16 bit、加短 delay（80~150 ms）做“SNES 味”。
- ② 短视频：异域场景用 6/8 + 一件民族乐器，别整段管弦。
- ③ 游戏：世界主题只写 1 个，城镇/战斗/结局都用它变奏。

**教程 / 访谈**
- 《How Chrono Trigger’s Composer Yasunori Mitsuda Came To Work On Sea Of Stars》— [链接](https://gameinformer.com/exclusive/2023/03/29/how-chrono-triggers-composer-yasunori-mitsuda-came-to-work-on-sea-of-stars)（类型：邮件访谈）。要点：① SNES 8 音 + echo；② 32 kHz 重采样；③ 读剧本→关系图→等音乐浮现。
- 《Interview with Music Composer Yasunori Mitsuda》— [未验证]（类型：学术访谈 PDF，抓取失败）。要点：① 电影配乐影响；② 凯尔特音乐研究；③ 旋律先于编曲。

**来源**：[Game Informer](https://gameinformer.com/exclusive/2023/03/29/how-chrono-triggers-composer-yasunori-mitsuda-came-to-work-on-sea-of-stars)、[Zenodo 访谈记录页](https://zenodo.org/records/19099717)（PDF 未能抓取）。

---

### 1.5 Toby Fox

**一句话定位**：Undertale / Deltarune 的一人包办者；用最少素材、最强动机网络，做出玩家十年后还会哼的音乐。

**代表作**：Undertale（2015）、Deltarune Chapter 1（2018）、Chapter 2（2021）、Little Town Hero（2019）。

**核心手法**
1. **先写事件，再写曲**：故事/事件先成立，再为它写音乐；实装后自己玩一遍，感受不对就补写或改曲。
2. **全作共用动机网络**：一个 4~8 音动机贯穿多首曲子，靠速度、拍号、配器、调式区分场景；玩家会在不同曲子里“认出同一个人”。
3. **战斗曲可以没有前奏**：MEGALOVANIA 直接开打；结构服务“什么时候播”，不服务“歌曲格式”。
4. **不按 A/B/サビ 写**：他明确说作曲时不考虑 J-pop 三段式；该重复就重复，该停就停。
5. **用简单音色 + 失真/混音做冲击**：芯片音色、失真吉他、低采样鼓；不靠复杂和声。
6. **每场景至少 1 个 hook 音型，重复 3 次以上**；曲长 1:00~2:30，循环点落在 8/16 小节。

**反面清单**
- 不为“完整歌曲”硬加 bridge/outro。
- 不追求“音质高级”；lo-fi 是风格的一部分。
- 不让动机多到听众记不住；宁可少，不可散。

**落到我们的产出**
- ① 代码配乐：建动机表，所有 track 从同一组音程生成；用 `seed` 固定变奏。
- ② 短视频：前 3 秒必须出现 hook；15 秒版只保留 hook + 1 次变奏。
- ③ 游戏：战斗曲 0 前奏，直接进；循环点前留 1 拍静音。

**教程 / 访谈**
- 《下村陽子×トビー・フォックス 対談》— [链接](https://www.jp.square-enix.com/music/sem/page/lalost/interview/)（类型：官方对谈）。要点：① 先事件后音乐；② 不考虑 A/B/サビ；③ 动机复用受 Live A Live 影响。
- 《UNDERTALE 日本語版 1 周年特别留言》— [链接](https://www.famitsu.com/news/201807/29161581.html)（类型：Famitsu 报道）。要点：① 作曲不谈理论；② 曲目选择服务演出；③ 动机在终盘回收。

**来源**：[Square Enix 对谈](https://www.jp.square-enix.com/music/sem/page/lalost/interview/)、[Famitsu](https://www.famitsu.com/news/201807/29161581.html)。

---

### 1.6 Lena Raine

**一句话定位**：Celeste / Minecraft；用音色、速度和动态写“角色的内心状态”，而不是外部旁白。

**代表作**：Celeste（2018）、Minecraft Nether Update（2020）、Chicory: A Colorful Tale（2021）。

**核心手法**
1. **音乐 = 角色内心**：Celeste 的音乐不是“描述雪山”，是 Madeline 的焦虑、呼吸、自我对话；先问“她现在听到什么”。
2. **先降速，再谈配器**：早期版本是快节奏 chiptune，后来整体降速，给关卡“呼吸空间”。
3. **钢琴 = 雪/冰的固定标签**：用钢琴的颗粒感对应雪，重复后成为全作的音色锚点。
4. **恐慌场景用两条动态轨**：钢琴固定音型（mantra）不断重复；合成器渐强、变厚，最终淹没钢琴；平静后钢琴重新浮现。
5. **层数控制**：同时不超过 5 层；低频给 kick/bass，高频做 shimmer，中频留给旋律与对白。
6. **每关 1 个 4~8 小节 loop**，按进度加层；Boss 关才换曲。

**反面清单**
- 不用同一强度铺满整关；动态对比比“更 epic”有效。
- 不让和声进行抢戏；Celeste 很多段落只有 2~3 个和弦。
- 不堆 sidechain/压缩；留出钢琴的瞬态。

**落到我们的产出**
- ① 代码配乐：把“焦虑值”做成 0~1 参数，控制合成器层音量与低通截止，而不是直接换曲。
- ② 短视频：情绪片用钢琴 + 低频 drone，前 5 秒不要鼓。
- ③ 游戏：Boss 前 8 秒撤掉低频，再全奏进场。

**教程 / 访谈**
- 《Confronting Myself: Lena Raine on Soundtracking Celeste》— [链接](https://www.kexp.org/read/2019/3/29/confronting-myself-lena-raine-soundtracking-celeste-and-her-new-album-oneknowing/)（类型：KEXP 文字专访）。要点：① 降速给空间；② 钢琴=雪；③ 恐慌场景两层动态。
- 《Celeste composer Lena Raine talks video game music》— [链接](https://www.destructoid.com/celeste-composer-lena-raine-talks-video-game-music-philosophy-and-upcoming-projects/)（类型：文字访谈，未逐段抓取）。要点：① 个人经历进入配乐；② 先旋律后编曲；③ 保持小团队协作。

**来源**：[KEXP](https://www.kexp.org/read/2019/3/29/confronting-myself-lena-raine-soundtracking-celeste-and-her-new-album-oneknowing/)、[Destructoid](https://www.destructoid.com/celeste-composer-lena-raine-talks-video-game-music-philosophy-and-upcoming-projects/)。

---

### 1.7 Austin Wintory

**一句话定位**：Journey；让音乐成为关卡设计的输入，而不是后期贴上去的装饰。

**代表作**：Journey（2012）、The Banner Saga（2014）、Assassin’s Creed Syndicate（2015）、Abzû（2016）。

**核心手法**
1. **音乐与关卡同步开发**：先写一关的音乐 → 团队据此做 prototype → 他玩一遍 → 按体验重写；音乐是设计变量。
2. **单一主题贯穿**：Journey 全作围绕一个“旅人”主题，按场景变奏；不靠每关新主题堆量。
3. **独奏乐器代表角色**：大提琴=旅人，管弦乐=环境；独奏一出来，玩家就知道“这是关于我的”。
4. **动态留白**：探索段撤层，高潮段加层；解谜段不压过音效与提示音。
5. **loop 8~16 小节**，结尾留 2 拍 tail；循环点用整小节，避免相位漂移。
6. **混音目标**：音乐比对白低 6~10 dB；音效峰值不超过 -6 dBFS；音乐总线峰值 -3 dBFS。

**反面清单**
- 不写“电影配乐”式满编；游戏需要可循环、可撤层。
- 不让音乐承担解谜信息；音乐会盖住玩家需要听的线索。
- 不在同一关反复换主题；变奏比新写更有用。

**落到我们的产出**
- ① 代码配乐：把“关卡进度”作为参数，0~1 控制加层；不要按时间线硬编码。
- ② 短视频：独奏乐器 + 环境声，比全编制更容易共情。
- ③ 游戏：先做 30 秒可循环原型，再让关卡围绕它调时长。

**教程 / 访谈**
- 《Austin Wintory details artistic process behind “Journey” score》— [链接](https://music.usc.edu/austin-wintory-details-artistic-process-behind-journey-score-in-new-video/)（类型：USC 报道 + Polygon 视频）。要点：① 音乐先于 prototype；② 玩后重写；③ 终章难产。
- 《Journey ending soundtrack interview》— [未验证]（类型：Polygon 视频）。要点：① 大提琴主题；② 终章与玩法同步；③ 互动音乐不是背景。

**来源**：[USC Thornton](https://music.usc.edu/austin-wintory-details-artistic-process-behind-journey-score-in-new-video/)、[Polygon 视频页](https://www.polygon.com/videos/2019/11/18/20970945/journey-ending-soundtrack-austin-wintory-interview-video)（未打开）。

---

### 1.8 Darren Korb

**一句话定位**：Supergiant 的音频总监/作曲家；Hades 用 FMOD 的 stem 架构，把 2.5 小时素材做出 30 首曲子的耐听度。

**代表作**：Bastion（2011）、Transistor（2014）、Pyre（2017）、Hades（2020）、Hades II（2024 early access）。

**核心手法**
1. **每个 biome 只写 3~4 个 cue**，每个 cue 拆 2~4 个 stem；不写几十首 flat loop。
2. **垂直分层**：鼓+贝斯一轨、“其他”一轨；进战斗加鼓，清房间撤鼓，和声与速度不变。
3. **半随机 stem gating**：在每个 loop 边界随机决定吉他/贝斯是否出现，同一段音乐可能是全奏、稀疏或近乎空白；这是抗疲劳的核心。
4. **水平阶梯**：intro（synth pad + 脉冲贝斯）→ 民谣编制 → boss 摇滚段 → 结束 tag；同调同速，切换对齐小节。
5. **音色混血**：bağlama、lavta、bouzouki + 摇滚 band + Casio SK1（做 theremin 式纹理）；民族色彩不靠转调，靠音色。
6. **运行时变化代替作曲量**：2.5 小时 / 30 首，靠 stem 组合覆盖长流程。

**反面清单**
- 不写死循环；每次回到同一房间必须有变化。
- 不在 stem 切换时改调/改速；会破坏无缝。
- 不让 stem 渐入盖过战斗音效；音乐是底，音效是信息。

**落到我们的产出**
- ① 代码配乐：`stems = [drums, bass, pad, lead]`，按战斗状态与随机种子开关；切换点对齐 bar。
- ② 短视频：15 秒内至少一次“撤层再进”，比从头轰到尾更有记忆点。
- ③ 游戏：每区域 3 个 cue × 3 个 stem，足够覆盖 30 分钟。

**教程 / 访谈**
- 《Audio Design: Hades systems》— [链接](https://teemo.dev/game-design/hades/systems/audio-design/)（类型：二手系统分析，非官方）。要点：① 垂直分层；② 半随机 gating；③ 水平 section ladder。
- 《How Rock Band influenced Hades’ soundtrack》— [链接](https://www.lacedrecords.com/blogs/blog/how-rock-band-influenced-hades-soundtrack)（类型：Laced 访谈，正文抓取被截断）。要点：① 摇滚 band 编制；② 民族乐器；③ 游戏节奏影响编曲。

**来源**：[teemo.dev](https://teemo.dev/game-design/hades/systems/audio-design/)、[Laced Records](https://www.lacedrecords.com/blogs/blog/how-rock-band-influenced-hades-soundtrack)。

---

## 2. 动画 / 日本配乐

### 2.1 久石让（Joe Hisaishi）

**一句话定位**：宫崎骏/北野武的长期合作者；把极简主义的“重复 + 微变”与Large melody 结合，做出既好记又不廉价的影像音乐。

**代表作**：Nausicaä（1984）、My Neighbor Totoro（1988）、Princess Mononoke（1997）、Kikujiro（1999）、Spirited Away（2001）。

**核心手法**
1. **短动机 2~4 小节，重复 + 微变**：极简主义的核心是“同一短句反复，每次只偏一点点”；不是不动，是微动。
2. **旋律与极简各占一半**：纯旋律容易变成“娱乐”，纯极简容易没有记忆点；两者混合才有宽度。
3. **结构先行**：4~5 秒的乐句、8 小节旋律都不算结构；4~5 分钟的曲子、15 分钟的乐章必须“logistic”地安排。
4. **钢琴 + 弦乐 + 木管**：主题用钢琴八度或弦乐齐奏，副题用木管；不靠大编制堆气势。
5. **转调在再现时发生**：主题最后一次出现升半音/全音，或转关系调，情绪自然抬高。
6. **留白**：长音、休止、单音钢琴；不要把每个小节填满。

**反面清单**
- 不写“只有情绪没有结构”的曲子；感觉撑不起 4 分钟。
- 不堆不协和音簇；他的“现代”是克制的不协和。
- 不让配器盖过旋律；旋律是他的主角。

**落到我们的产出**
- ① 代码配乐：用 `pattern` 重复 4 次，第 3 次改 1 个音，第 4 次升调；这就是“极简 + 旋律”。
- ② 短视频：钢琴单音 + 弦乐长音，前 3 秒建立动机。
- ③ 游戏：城镇曲用 8 小节 loop，结尾 2 小节钢琴留白。

**教程 / 访谈**
- 《日本の音楽界が無視してきた「ミニマル・ミュージック」の重要性》— [链接](https://news.infoseek.co.jp/article/nipponhoso_481845/)（类型：广播节目文字稿）。要点：① 极简=短句反复+微变；② 旋律+极简各一半；③ 作曲要 logistic。
- 《作曲家・久石譲に訊く》— [链接](https://www.gqjapan.jp/culture/bma/20181105/joe-hisaishi)（类型：GQ 访谈，正文截断）。要点：① 卡内基厅挑战；② 古典与电影并行；③ 指挥视角反哺作曲。

**来源**：[Infoseek/ニッポン放送](https://news.infoseek.co.jp/article/nipponhoso_481845/)、[GQ Japan](https://www.gqjapan.jp/culture/bma/20181105/joe-hisaishi)。

---

### 2.2 梶浦由记（Yuki Kajiura）

**一句话定位**：黑暗奇幻动画的“造语合唱 + 弦乐脉冲”体系；用无意义人声绕过语言，让音乐贴合任何场景。

**代表作**：Kara no Kyoukai（2007–）、Puella Magi Madoka Magica（2011）、Fate/Zero（2011）、Sword Art Online（2012）、Demon Slayer（2019）。

**核心手法**
1. **造语合唱**：BGM 的人声几乎全用自创造语；真实语言会锁定意义，造语会随场景“变形”——战斗时听着凶，悲伤时听着悲。
2. **3~5 个固定动机**：用不同语言、不同和声、不同配器重述；动机不变，意义变。
3. **弦乐 ostinato + 女声独唱 + 打击**：低声部 16 分固定音型，高声部长音旋律，中间留空。
4. **调式**：自然小调、和声小调、多利亚；少用频繁转调，靠配器与节奏推进。
5. **战斗曲三段**：弦乐脉冲 → 合唱进入 → 全奏；每段 8~16 小节。
6. **人声混音**：合唱约 -12 dB、独唱约 -6 dB（相对音乐总线），确保不盖对白。

**反面清单**
- 不用可辨识语言唱 BGM；会锁死场景意义。
- 不让合唱盖过对白/音效。
- 不每首都写成“史诗”；日常场景需要小编制。

**落到我们的产出**
- ① 代码配乐：人声用元音合成（a/e/i/o/u），按场景切换元音权重，而不是写歌词。
- ② 短视频：暗黑/奇幻题材用弦乐脉冲 + 女声长音，少用鼓。
- ③ 游戏：Boss 曲三段式，第二段才进合唱。

**教程 / 访谈**
- 《梶浦由記が語る、『まどか☆マギカ』新作映画主題歌》— [链接](https://rollingstonejapan.com/articles/detail/45353/4/1/1)（类型：Rolling Stone Japan 访谈）。要点：① 造语起源（アクエリアンエイジ）；② BGM 合唱几乎全造语；③ 意义交给听众。
- 《梶浦由記×奈須きのこ 対談》— [未验证]（类型：对谈翻译）。要点：① 动机复用；② 歌词与世界观；③ 人声编制。

**来源**：[Rolling Stone Japan](https://rollingstonejapan.com/articles/detail/45353/4/1/1)。

---

### 2.3 泽野弘之（Hiroyuki Sawano）

**一句话定位**：动画剧伴的“音色/节奏优先”派；用合成器 + 管弦 + 人声 hook，把“好莱坞式”推向日本 TV 动画。

**代表作**：Mobile Suit Gundam UC（2010）、Attack on Titan（2013）、Kill la Kill（2013）、Xenoblade Chronicles X（2015）、Gundam Hathaway（2021）。

**核心手法**
1. **主题歌/插入歌优先**：先做 1 首有 vocal hook 的主题，再在全剧做 3~5 个变奏；观众记住的是“那首歌”。
2. **用 sound design 代替旋律**：低音脉冲、合成器 pad、鼓组推进；旋律只留 1 条，其他都是纹理。
3. **好莱坞式“去旋律”**：他明确说 Hathaway 参考 Zimmer，正片配乐排除旋律、用声音推；但主 theme 仍保留旋律（制作方要求）。
4. **悲壮 = 半音下行/小调；heroic = 大调五度跳进**；用最简单的音程关系传达情绪。
5. **频段分工**：40~80 Hz 给 sub，200~500 Hz 留给对白，2~6 kHz 给合成器刺；避免全频段打架。
6. **每集 6~8 个 cue，每个 30~90 秒**；TV 动画需要大量短素材，不是每集一首交响诗。

**反面清单**
- 不整集铺满；留白让对白呼吸。
- 不让 vocal 每集都出现；主题要稀缺。
- 不把响度推到 clipping；动画混音余量很小。

**落到我们的产出**
- ① 代码配乐：Boss 战用“低音脉冲 + 合成器刺 + 鼓”，旋律轨只留 20% 时间。
- ② 短视频：预告片用 1 个 vocal hook + 3 次变奏，最后 2 秒静音。
- ③ 游戏：把“悲壮/heroic”做成两个和弦/音程模板，快速切换。

**教程 / 访谈**
- 《『閃光のハサウェイ キルケーの魔女』澤野弘之インタビュー》— [链接](https://s.animeanime.jp/article/2026/01/30/95620_2.html)（类型：Anime Anime 访谈）。要点：① 参考 Zimmer/Interstellar/Blade Runner；② 正片去旋律、主 theme 保留旋律；③ 合成器 + 管弦做 SF。
- 《澤野弘之 劇伴作法》— [未验证]（类型：其他访谈/视频）。要点：① 先定音色；② 用节奏推；③ 人声当乐器。

**来源**：[Anime Anime](https://s.animeanime.jp/article/2026/01/30/95620_2.html)。

---

### 2.4 菅野洋子（Yoko Kanno）

**一句话定位**：Cowboy Bebop / 攻壳 SAC / Macross F；风格跨度极大，但每首都能“翻译”画面，而不是贴标签。

**代表作**：Cowboy Bebop（1998）、Turn A Gundam（1999）、Ghost in the Shell: Stand Alone Complex（2002）、Macross Frontier（2008）、Kids on the Slope（2012）。

**核心手法**
1. **把画面/台词“翻译”成音乐**：不先定风格，从“这段戏到底在说什么”找音色、节奏、编制；她称这是“翻译”工作。
2. **一首曲一个世界**：爵士、电子、管弦、民族、摇滚都可以，但整张 OST 用统一的混音/母带保持“同一世界”。
3. **与监督反复试错**：demo 贴画面 → 不合适就改；她喜欢“手探り”（摸索），不喜欢一开始就锁死。
4. **人声当乐器**：scat、无意义音节、假声；不依赖歌词叙事。
5. **节奏组优先**：鼓/贝斯先锁定，旋律自由；爵士底子让她的节奏有“呼吸”。
6. **建立自己的乐手/音色库**：1000+ 首的经验，靠固定合作者与采样库快速产出。

**反面清单**
- 不重复自己；每部作品换语汇。
- 不为了“统一”牺牲画面；画面需要什么就给什么。
- 不把 demo 当成品；她的 demo 只是沟通工具。

**落到我们的产出**
- ① 代码配乐：把“风格”做成音色/节奏模板，旋律生成器不变；换模板=换世界。
- ② 短视频：先定“这条片在说什么”，再选 jazz/electronic/orchestral。
- ③ 游戏：不同区域用不同风格，但共用同一混响/母带。

**教程 / 访谈**
- 《『マクロスF』など1000曲以上を作曲 - 菅野よう子が語る作曲作法》— [链接](https://news.mynavi.jp/article/20100729-kannoyouko/2)（类型：Mynavi 访谈）。要点：① 翻译式作曲；② 手探り/试错；③ 画与音“拮抗”。
- 《菅野よう子 インタビュー（MACC）》— [未验证]（类型：文化厅媒体艺术访谈）。要点：① 童年/音乐训练；② 与监督协作；③ 编曲观。

**来源**：[Mynavi](https://news.mynavi.jp/article/20100729-kannoyouko/2)、[MACC 系列目录](https://macc.bunka.go.jp/3036/)（未打开）。

---

### 2.5 川井宪次（Kenji Kawai）

**一句话定位**：攻壳/环/叶问；用民族打击、人声与低频做“原始感”，并能在 TV 动画的工业化流程里交付可编辑素材。

**代表作**：Patlabor（1988）、Ghost in the Shell（1995）、Ring（1998）、Gundam 00（2007）、Ip Man（2008）。

**核心手法**
1. **先定“primitive rhythm”**：亚洲太鼓 + 人声，把“原始/土俗”放在节奏层，而不是旋律层。
2. **民族人声**：攻壳的“謡”用西田佳づ美等民谣歌手的“振り”颤音；歌词从古事记/万叶集取材，用大和言葉。
3. **恐怖片：不让它听起来像音乐**：音乐/音效边界模糊，“啊，音乐在响”本身就破坏沉浸；Ring 里几乎不用和风乐器。
4. **用“静”做恐怖**：长静音、环境声（水滴、电报、风车）先建立现实感，再让音乐渗进来。
5. **TV 动画：不转调、不展开、可循环、交 stem**：方便音响监督剪辑；电影才做 1 帧对齐。
6. **动作戏利用“构え”**：中国武术的静止准备动作给音乐留呼吸；不要从头轰到尾。

**反面清单**
- 不炫技；他的风格是“克制地怪”。
- 不把恐怖写成旋律；越像音乐越不吓人。
- 不在 TV 动画里写发展部；会被剪碎。

**落到我们的产出**
- ① 代码配乐：恐怖场景用低频 drone + 环境采样，旋律轨静音；不要写“恐怖和弦”。
- ② 短视频：东方/民族题材用太鼓 + 人声长音，少用管弦。
- ③ 游戏：交付 stems（drums/bass/voice/fx），方便动态混音。

**教程 / 访谈**
- 《音を極める――作曲家・川井憲次［後編］》— [链接](https://macc.bunka.go.jp/5382/)（类型：文化厅 MACC 长篇访谈）。要点：① FC 3 音+噪声；② 攻壳太鼓+民谣人声；③ 恐怖片不要“像音乐”；④ TV 动画不转调。
- 《川井憲次 インタビュー（前編）》— [链接](https://macc.bunka.go.jp/5380/)（类型：同系列前篇，未逐段抓取）。要点：① 早期游戏音乐；② 与押井守合作；③ 音色选择。

**来源**：[MACC 后篇](https://macc.bunka.go.jp/5382/)、[MACC 前篇](https://macc.bunka.go.jp/5380/)。

---

## 3. 电影配乐

### 3.1 Hans Zimmer

**一句话定位**：当代好莱坞“音色/纹理/低频”派代表；用简单动机 + 声音设计 + 节奏堆叠，替代传统交响旋律。

**代表作**：The Lion King（1994）、Gladiator（2000）、Inception（2010）、Interstellar（2014）、Dune（2021）。

**核心手法**
1. **先定 sound palette**：3~5 个核心音色（synth、铜管、弦乐、人声、打击），整部片围绕它们变化；不靠旋律数量。
2. **主题 4~8 音**：可识别、可变形；用配器、节奏、和声背景变奏，而不是写长旋律。
3. **低频是叙事工具**：30~60 Hz 的 sub、五度/八度长音；用低频“体积”表达规模。
4. **ostinato 渐层**：16 分固定音型，逐层加鼓/铜管/人声；每 8 小节加一层，高潮前 2 小节撤低频。
5. **对白下让中频**：200~500 Hz 降 2~4 dB，1~4 kHz 留给台词；音乐靠高频/低频“包住”对白。
6. **结构**：5 分钟 cue = 1 个动机 × 3 次 + bridge；不写传统奏鸣曲式。

**反面清单**
- 不写满；留白和静音是配器。
- 不让旋律抢戏；他的很多 cues 根本没有“主题”。
- 不滥用铜管；铜管一响就要有理由。

**落到我们的产出**
- ① 代码配乐：低频用 40 Hz sine + 80 Hz saw，侧链给 kick；高频用 noise sweep。
- ② 短视频：预告片用 1 个 4 音动机 + 渐层 ostinato，最后 1 拍静音。
- ③ 游戏：Boss 阶段用“加层”而不是“换曲”。

**教程 / 访谈**
- 《Hans Zimmer Teaches Film Scoring》— [MasterClass 官方页](https://www.masterclass.com/classes/hans-zimmer-teaches-film-scoring) / [课程章节目录](https://teachab.com/teaches-film-scoring-by-hans-zimmer---masterclass)（类型：大师课；章节目录来自第三方，未逐课观看）。要点：① Themes/Story/Sound Palettes；② Scoring to Picture/Under Dialogue；③ Tempo/Character Theme。
- 《Hans Zimmer: The Interview》— [未验证]（类型：视频访谈）。要点：① 自学背景；② 与导演协作；③ 声音设计优先。

**来源**：[MasterClass](https://www.masterclass.com/classes/hans-zimmer-teaches-film-scoring)、[课程目录](https://teachab.com/teaches-film-scoring-by-hans-zimmer---masterclass)。

---

### 3.2 John Williams

**一句话定位**：交响配乐与 leitmotif 的集大成者；用 4~8 音的主题让观众“听见角色”。

**代表作**：Jaws（1975）、Star Wars（1977）、Indiana Jones（1981）、E.T.（1982）、Schindler’s List（1993）、Harry Potter（2001）。

**核心手法**
1. **每个主要角色 1 个动机**：4~8 音，铜管/弦乐/木管分色；角色一出现，动机就响。
2. **动机变形**：大调→小调、节奏扩大/缩小、配器换、方向反转；《帝国反击战》的 Imperial March 就是变形典范。
3. **5 个音是 signal，7~8 个音才是 melody**：Close Encounters 的五音主题是“信号”，不是旋律；短信号更易记、更易复用。
4. **对白下找 register/tessitura**：音乐要让出 1~4 kHz，写在对白音域的上方或下方。
5. **95% 先看片，5% 可以先写**：Hedwig’s Theme 是先写主题、后拍片的例外；主题可以先于画面成立。
6. **主题在片头/片尾完整呈现，中间碎片化**：观众先记住“完整版”，再在剧情里被碎片唤醒。

**反面清单**
- 不让每个角色都上全编制；会变成噪音。
- 不把主题写成 16 小节长旋律；短才可变形。
- 不在动作段堆旋律；动作段让节奏与铜管说话。

**落到我们的产出**
- ① 代码配乐：建 `leitmotif` 表（角色→音程序列），所有 cue 从表里取碎片。
- ② 短视频：品牌/角色用 4 音 logo，结尾完整出现一次。
- ③ 游戏：角色主题在菜单/战斗/剧情三处用不同配器。

**教程 / 访谈**
- 《John Williams: NEA Art Works Podcast》— [链接](https://www.arts.gov/stories/podcast/john-williams)（类型：官方播客文字稿）。要点：① leitmotif 是歌剧传统；② 五音是 signal 不是 melody；③ 电影音乐是“伴奏”，只占观众 80% 注意力。
- 《John Williams 配器分析》— [未验证]（类型：总谱分析）。要点：① 铜管分声部；② 木管 doubling；③ 弦乐 ostinato。

**来源**：[NEA](https://www.arts.gov/stories/podcast/john-williams)、[PRX 文字稿](https://exchange.prx.org/pieces/66474/transcripts/155614)（未打开）。

---

### 3.3 Ennio Morricone

**一句话定位**：意大利西部片/电影配乐；用“音色=角色”、非乐器声音与沉默，重写电影音乐的语言。

**代表作**：A Fistful of Dollars（1964）、The Good, the Bad and the Ugly（1966）、Once Upon a Time in the West（1968）、The Mission（1986）、Cinema Paradiso（1988）。

**核心手法**
1. **每个角色一个音色**：Jill=扬琴/长笛/女声；Frank=扭曲吉他；Harmonica=口琴；音色一响，角色到场。
2. **先写音乐，再拍片**：Once Upon a Time in the West 的音乐先于拍摄完成；导演在片场放音乐给演员听。
3. **非乐器声音**：口哨、鞭子、电报机、水滴、风车；把现实声音从语境里抽出来，变成音乐素材。
4. **沉默是配器**：开头 2~3 分钟没有音乐，只有环境声；沉默建立现实感，音乐才有杀伤力。
5. **不协和**：二度/七度、铜管嘶吼、无解决的和声；用“刺耳”表达暴力。
6. **无词人声**（Edda Dell’Orso）：人声当乐器，不承载语义。

**反面清单**
- 不填满；他相信“缺席的声音”比在场的声音更有力。
- 不用漂亮的和声解决；西部不是宫廷。
- 不让音乐解释画面；音乐应该“刺”进画面。

**落到我们的产出**
- ① 代码配乐：先做 10 秒环境声（风/水/金属），再让音乐从环境里长出来。
- ② 短视频：西部/废土题材用口哨 + 失真吉他 + 鞭响，少用鼓。
- ③ 游戏：角色出场用固定音色，不要每次换。

**教程 / 访谈**
- 《Once upon a Time in the West — BFI Programme Notes》— [链接](https://bfidatadigipres.github.io/morricone/2021/08/08/once-upon-a-time-in-the-west/)（类型：BFI 节目册 + Frayling 访谈节选）。要点：① 角色主题先写；② Cage 的“沉默/孤立声音”；③ 现实声音脱离语境变成音乐。
- 《Morricone 谈电影音乐》— [未验证]（类型：Le Temps 访谈，链接 404）。要点：① 功能性；② 实验音乐背景；③ 与 Leone 协作。

**来源**：[BFI](https://bfidatadigipres.github.io/morricone/2021/08/08/once-upon-a-time-in-the-west/)、[Le Temps（404）](https://www.letemps.ch/culture/ennio-morricone-compositions-doivent-etre-fonctionnelles-fascinantes)。

---

## 4. J-pop / 动画歌曲的和声与结构

### 4.1 五条常用进行

以 C 大调为例。“级数”用罗马数字，便于移调。

| 名称 | 级数（C 大调） | 听感 | 常见位置 | 注意 |
|---|---|---|---|---|
| 王道進行 | IVM7–V7–iii7–vi（F–G–Em–Am） | 明亮→苦涩，悬而未决 | 副歌、主歌 | V7 用第三转位（G7/F）低音更顺；结尾可接 ii7–V7–I |
| 小室進行 | vi–IV–V–I（Am–F–G–C） | 疾走、上扬、90 年代感 | 副歌 | 从 vi 起，落 I；旋律多用 8 分驱动 |
| カノン進行 | I–V–vi–iii–IV–I–IV–V（C–G–Am–Em–F–C–F–G） | 循环、宏大、叙事 | 主歌/副歌/结尾 | 低音下行；可把 iii 换 III7 做副属 |
| 丸サ進行 | IVM7–III7–vi7–I7（F–E7–Am7–C7） | 都市、漂浮、爵士 | 副歌 | E7 是 V7/vi，C7 是 V7/IV；可加 Gm7–C7（Just the Two of Us 型） |
| ツーファイブ | ii7–V7–I（Dm7–G7–C） | 爵士、解决感 | 副歌前、桥段 | 可替换任何 V–I；加 tension（9/13） |

**补充**
- **IV–V–vi**（F–G–Am）是王道的简化版，动漫 OP 极常见。
- **I–V–vi–IV**（C–G–Am–F）是全球流行循环，J-pop 也大量用；它“永不结束”，适合循环副歌。
- **王道 + 丸サ混合**：前半 IV–V–iii–vi，后半 IV–III–vi–I；YOASOBI 的副歌常用这种“前半王道、后半丸サ”的结构。
- 统计上，王道進行在日本畅销曲里占比极高：据 Wikipedia 汇总，2023 年史上最畅销单曲前 20 中约 40% 含此进行，1989–2019 年年度冠军约 23% 含此进行。

**情绪对应（经验值，不是定律）**
- 大调、上行、V–I：胜利/希望；小调、下行、iv–i：悲伤/沉重。
- 借用和弦（如 IVm、bVI、bVII）：一瞬间“变暗”，适合副歌前的转折。
- 副属（V7/x）：把下一个和弦“临时变成主和弦”，适合 2 拍/1 小节的强调。
- 九度/十一度：都市、漂浮；过多会失去 J-pop 的“直球感”。

### 4.2 A 旋律–B 旋律–副歌的结构

水野良树（いきものがかり）的说法：J-pop 的基本是 A メロ、B メロ、サビ的三段式，90 年代定型；大サビ、頭サビ是派生。CM 只有 15 秒，所以“副歌必须是最有魅力的 15 秒”。

**典型结构（3~4 分钟）**
- Intro 4~8 小节
- A メロ（Verse）8~16 小节 ×2
- B メロ（Pre-chorus）8 小节
- サビ（Chorus）8~16 小节
- 间奏 4~8 小节
- A' → B' → サビ
- C メロ（Bridge）8 小节
- 大サビ/ラスサビ 8~16 小节（常升调）
- Outro 4~8 小节

**写法规则**
1. **副歌前 1~2 小节制造“缺口”**：撤鼓、降音量、留人声，或做一个上升的 riser；不要平铺进副歌。
2. **副歌第一句必须是最高音/最长音**：让听众一耳朵知道“到了”。
3. **B メロ 是“助走”**：和声可以更不稳定（IV–V、ii–V），旋律音区逐步抬高。
4. **A メロ 不要用副歌的动机**；副歌动机要留到副歌第一次出现。
5. **头サビ**：0:00~0:15 先给副歌，适合短视频/CM；但完整版仍要在 1 分钟后回到 A。

### 4.3 转调

**四种常用**
1. **半音上（+1）**：最后副歌最常见；情绪“再抬一格”。例：となりのトトロ 的第三次副歌从 F 升到 F#。
2. **全音上（+2）**：更“卡车司机”，适合摇滚/热血；旋律音域要留 2 度余量。
3. **平行调（C→Am）**：同主音大小调互换，瞬间变暗/变柔；适合桥段。
4. **中位调（C→E 或 C→Ab）**：色彩突变，电影/剧伴常用；J-pop 里多用于桥段。

**转调点技术**
- 在副歌前 1 小节，用新调的 V7（或 ii–V）做“预告”；例如 C→D 时，前 1 小节弹 A7。
- 硬切（直接 +1）也可以，但前面 1 拍要静音或只留鼓 fill，让耳朵“重启”。
- 转调后旋律不要原样重复；把最高音再抬 1~2 度，否则“升调”白升。
- 歌手音域：+1 后最高音不要超过可唱音域上限；录 demo 时先唱一遍。

**来源**：[Royal road progression（Wikipedia）](https://en.wikipedia.org/wiki/Royal_road_progression)、[丸サ進行解説（note）](https://note.com/luciferlove/n/ndf13c9f93bbd)、[島村楽器 曲構成](https://www.shimamura.co.jp/update/dtm-recording/2025/10/dl-161911/)、[J-WAVE 水野良樹](https://news.j-wave.co.jp/2018/10/104-j-pop.html)、[Flat J-pop 和弦](https://blog.flat.io/zh/jpop-dongman-hexian-jinxing/)。

---

## 5. 芯片音乐（chiptune）

### 5.1 硬件限制

NES 的 Ricoh 2A03（PAL 为 2A07）：
- **2 路方波（pulse）**：占空比 12.5% / 25% / 50% / 75%，其中 25% 与 75% 音色相同，实际 3 种音色；每路 4-bit 音量（0~15）。
- **1 路三角波**：用 4-bit 音量阶梯 0→15→0 合成；**没有独立音量控制**，不能做渐弱，只能靠音符长度/休止断句。
- **1 路噪声**：LFSR，16 种周期；做鼓、爆炸、风声。
- **1 路 DPCM**：1-bit delta 编码的短采样；可做鼓/人声，但占内存、抢 CPU。
- **无滤波器、无混响、无效果器**；各声道非线性混合，调整一个声道音量会改变其他声道的感知响度。
- NTSC CPU 1.79 MHz；音乐引擎通常每帧（60 Hz）更新一次。

### 5.2 限制如何反过来塑造作曲

1. **琶音冒充和弦**：一路方波每帧换一个音，3 音和弦约 20 次/秒，耳朵会把它们融合成一个和弦。1 帧/音=嗡嗡的“音色”，2~3 帧/音=可听的“扫弦”。现代 DAW 用 1/32 或更快的单音序列复刻。
2. **占空比=音色**：12.5% 薄、鼻音、适合主旋律；25% 圆润、经典 chip lead；50% 空心、木质感。每轨选定一个占空比，不要中途乱换。
3. **三角波只做低音**：没有音量控制，所以用“音符长度 + 休止”做 articulation；长音会显得呆，短音才有律动。
4. **噪声做鼓**：短噪声（1~3 帧）+ 快速音量衰减；底鼓用低周期噪声，军鼓用高周期，踩镲用极短脉冲。
5. **回声冒充空间**：把同一旋律延迟 1/8 或 1/16，放到另一路方波，音量逐次减半；2~3 次即可，多了会糊。
6. **快速音符冒充颤音**：在相邻两帧之间交替 ±10~30 音分，或利用硬件 sweep 做上/下滑音；比 LFO 更像芯片。
7. **16 级音量做包络**：拨弦=15→0 在 4~8 帧内完成；pad 不可能，所以芯片音乐几乎没有真正的“pad”。
8. **声道分配**：旋律 1、低音 1、琶音/和声 1、鼓 1；同时发声不超过 4 个，否则必然有一路被牺牲。

### 5.3 当代芯片音乐与工具

- **Anamanaguchi**：NES + 摇滚 band，把芯片音色放进流行/朋克编制。
- **Chipzel**：Super Hexagon、Dicey Dungeons；高密度琶音 + 舞曲节奏。
- **Disasterpeace**：FEZ；芯片音色 + 氛围/极简，证明芯片可以“高级”。
- **Jake Kaufman**：Shovel Knight；把 FC 音源写成完整的摇滚/金属编曲。
- **工具**：FamiTracker / 0CC-FamiTracker（NES）、Furnace（多芯片）、LSDj（Game Boy）、Piggy（Tracker）；现代可用 Magical 8bit Plug、ymVST、Serum 的 pulse 振荡器。

### 5.4 规则

- 先写 8~16 小节 loop，再分配 4 个声道；不要先写 8 轨再“压成芯片”。
- 主旋律音域 400~2000 Hz；低音 80~250 Hz；琶音 800~4000 Hz；鼓用噪声，不占音高声道。
- 每个声道同时只发一个音；和弦必须拆成琶音或分成两路。
- 循环点落在整小节；最后 1 拍留空，避免接缝。
- 现代“芯片风”可以加 1~2 个真实乐器（吉他/贝斯），但芯片声道仍保持 4 个的功能分工。

**来源**：[Ricoh 2A03（Wikipedia）](https://en.wikipedia.org/wiki/Ricoh_2A03)、[How to Recreate the Chiptune Sound](https://musicproductionwiki.com/articles/how-to-recreate-the-chiptune-sound)、[NESdev APU（403，未抓取）](https://www.nesdev.org/wiki/APU)。

---

## 6. 互动音乐与游戏音频

### 6.1 三种基本技术

**垂直分层（vertical layering）**
- 同一段音乐拆成 2~5 个 stem，长度、速度、调性完全一致，第 1 小节对齐。
- 用参数（战斗/血量/距离）控制 stem 音量；淡入淡出 0.5~2 秒，不要硬切。
- 核心是“鼓+贝斯”与“其他”：战斗进鼓，探索撤鼓；和声与旋律不变。
- 优点：无缝、可逆；缺点：变化幅度有限，长期听会疲劳。

**水平重排（horizontal re-sequencing）**
- 把音乐切成 4/8/16 小节的段落，按状态跳转；只在 bar/beat 上切换。
- 段落要有“入口/出口”标记；出口留 1~2 拍 tail，入口从下一小节第 1 拍开始。
- 适合“探索→战斗→Boss”这种结构性变化；切换太频繁会碎。

**Stinger**
- 1~3 秒的短音效/短乐句，叠在现有音乐上，不打断音乐。
- 用于“发现道具/进入房间/剧情转折”；对齐下一小节，不要卡在半拍。
- 不要每个事件都用 stinger；稀缺才有强调。

**循环点**
- 循环点落在整小节/整拍；文件头尾各留 5~20 ms 交叉淡化，防爆音。
- 尾音要“绕回”开头：最后一小节的和声/节奏必须能接回第 1 小节。
- 测试：连续循环 10 分钟，听不出接缝才算过。

### 6.2 FMOD / Wwise 的常见做法

**Wwise**
- Music Segment 里放音频轨；Music Playlist 组织段落；Transition 规则定义“从哪到哪、在什么时间点切”。
- 用 entry cue / exit cue 标记“可进入/可退出”的位置；同步到 beat/bar。
- Stinger 作为独立的 Music Segment，叠在当前音乐上。
- State/Switch 驱动分层与段落；避免每帧直接写音量。

**FMOD Studio**
- 一个 event 里放多轨；用 multi-instrument 或 parameter 控制层。
- Transition region + destination marker 做水平跳转；loop region 做循环。
- Stinger 用“叠加”而不是“替换”；注意 stinger 结束后回到原 loop 的相位。
- 参数（intensity、combat）做平滑，不要阶跃。

> 说明：Wwise/FMOD 官方文档页在本机抓取时被 CloudFront 403 或 JS 渲染为空，具体菜单名以你安装版本的文档为准；上面的机制是两家共同的通用模型，Hades 的实例见下。

### 6.3 案例：Hades 的运行时架构

据 teemo.dev 对 Supergiant 公开资料/补丁的汇总：
- 约 2.5 小时音乐、30 首曲目；每个 biome 只有 3~4 个 cue。
- 每个 cue 拆 stem：鼓+贝斯 / 其他；战斗进鼓，清房间撤鼓（垂直分层）。
- 每个 loop 边界随机决定吉他/贝斯是否出现：全奏、稀疏、近乎空白三种状态（半随机 gating）。
- 水平阶梯：intro（pad + 脉冲贝斯）→ 民谣编制 → Boss 摇滚段 → 结束 tag；同调同速，小节对齐。
- 乐器：bağlama、lavta、bouzouki + 摇滚 band + Casio SK1；民族色彩靠音色，不靠转调。

**可复用的数字**
- 每区域 3~4 cue；每 cue 2~4 stem；loop 8~16 小节；切换对齐小节；淡入 0.5~2 秒。
- 目标：用 30 分钟素材覆盖 2~3 小时流程；靠组合，不靠写更多。

### 6.4 UI 音效

**时长**
- 点击/轻触：30~150 ms。
- 确认/成功：150~400 ms；通知最长约 500 ms。
- 错误：100~300 ms，短而低，不要拖长。

**音高方向**
- 确认/成功：上行（两音上行，或根音→五度/八度）。
- 取消/返回：下行（与确认同一音色家族，方向相反）。
- 错误/无效：低音、短促、轻微失谐；不要用刺耳蜂鸣。
- 开关：on=上行 tick，off=下行 tick。
- 奖励/连击：上行，但要有上限（例如每级 +2 半音，最多 +12）。

**与 BGM 同调**
- UI 音取当前 BGM 和弦的根音/五度/九度；避免小二度、大七度与 BGM 冲突。
- 如果 BGM 会转调，UI 音用“无调性”的短脉冲/噪声，或实时取当前和弦根音。
- 同一产品用同一合成器 patch，只改音高/包络；这是“听起来像一个产品”的关键。

**混音**
- UI 音高通 120 Hz 以下；2~5 kHz 做适度衰减，避免刺耳。
- UI 音感知响度比 BGM 高 3~6 dB，但峰值不超过 -6 dBFS；不要用响度压过 BGM。
- 悬停音效要极短/极轻，或不做；连续操作要限流（80~120 ms 一次）。

**来源**：[UI Sounds（Cotorano 目录）](https://bgm.cotorano.com/blog/topic/ui-sounds/)、[How to Design UI and App Sounds](https://violetrecording.com/how-to-design-ui-sounds/)、[決定・キャンセル・無効操作のUI音](https://alofpaca.github.io/alien-alpaca-dev-notes/ui-sound-roles.html)、[Hades Audio Design](https://teemo.dev/game-design/hades/systems/audio-design/)。

---

## 7. 用代码写音乐

### 7.1 工具地图

| 工具 | 语言/形态 | 适合 | 关键机制 |
|---|---|---|---|
| Sonic Pi | Ruby DSL | 现场 coding、教学、快速原型 | `live_loop` 命名循环，改代码后下一拍生效；`sleep` 以拍为单位 |
| Strudel | JS（浏览器） | 快速 pattern、分享 | mini-notation（`s("bd sd [~ bd]")`）；`$:` 声明 live loop |
| TidalCycles | Haskell | 复杂节奏/算法 | Pattern 组合子；SuperDirt 发声；`fast/slow/euclid` |
| Tone.js | JS（Web Audio） | 网页互动音乐 | `Transport` 全局时钟；`Loop` 调度；回调收到 sample-accurate `time` |
| Python + mido | Python | 生成 MIDI、批处理 | `MidiFile`/`Message`；写 `.mid` 给 DAW |
| Python + pyo / numpy | Python | 合成/算法音频 | 采样级生成、DSP；适合 `score.py`/`synth.py` |
| SuperCollider / Csound / ChucK | 专用语言 | 声音设计/算法作曲 | 节点树/乐器定义/实时调度 |

**Tone.js 的硬规则**：不要用 `setTimeout` 调度音符；用回调参数 `time`，它是 AudioContext 的采样精确时间。JS 定时器会被 GC/主线程拖延，听感就是“鼓手喝多了”。

**Sonic Pi 的硬规则**：`live_loop` 的名字唯一；改代码后下一拍生效，所以循环体要写成“可热替换”的纯函数。

**Strudel/Tidal 的硬规则**：pattern 是“函数”，不是“序列”；用 `fast/slow/euclid/off` 组合，而不是手写 100 个音符。

### 7.2 让算法音乐“不像随机”的 12 条规则

1. **结构先于音符**：先定 8/16/32 小节地图（intro/A/B/副歌/outro），再填音符；不要从第一个音开始随机游走。
2. **和声骨架先行**：先定 2~4 个和弦、4~8 小节 loop；旋律音只从当前和弦的音阶/和弦音里选。
3. **动机 2~4 音、1 小节内**：重复 3 次；第 4 次改尾音/改方向/改调式。
4. **限制音高集合**：五声音阶或 7 音调式；不要 12 音全开。概率权重：主音/五度 30%，其他音 10~15%。
5. **节奏网格 16 分**：音符密度 30~50%；留 1/3 空拍；每 4 小节至少 1 个切分。
6. **人性化只做 20~30%**：力度 ±10~20（2~3 档），时间 ±5~15 ms；不要每个音符都随机。
7. **Swing 8 分 54~62%**：2:1（66.7%）是硬 swing；54~58% 是“轻微摇摆”，适合流行。
8. **声部独立**：每轨 1 个功能（bass/chord/melody/drums）；频段分离：bass 40~250 Hz、mid 250~2k、high 2k~10k。
9. **固定种子**：`seed=42` 写进文件；A/B 对比时只改一个参数。
10. **每 4/8 小节一个终止式**：V–I、IV–I 或 plagal；不要让 loop 永远不落地。
11. **每 8 小节加/减 1 层**：鼓→贝斯→和声→旋律；高潮前 2 小节撤低频。
12. **可唱性测试**：关掉伴奏，只听旋律，能否在 30 秒内哼出来；不能就重写动机。

### 7.3 代码结构建议

```
score.py
  ├─ theory.py      # 音阶、和弦、级数、转调
  ├─ motif.py       # 动机生成/变形（transpose, invert, retrograde, augment）
  ├─ form.py        # 段落地图（bar -> section）
  ├─ humanize.py    # 力度/时间/ swing
  ├─ render.py      # MIDI 或采样合成
  └─ mix.py         # 频段/响度/总线
```

- **数据与渲染分离**：先生成 `events = [(bar, beat, dur, pitch, vel, track)]`，再交给 MIDI 或 synth；方便单元测试。
- **每个随机函数都接受 `rng`**：不要用全局 `random`；测试时注入固定种子。
- **单元测试**：和弦进行是否按地图走、是否越界、是否每轨超过复调上限、循环点是否对齐。

**来源**：[Sonic Pi 教程 9](https://sonic-pi.net/tutorial-09.html)、[Tone.js README](https://raw.githubusercontent.com/Tonejs/Tone.js/dev/README.md)、[Strudel README](https://codeberg.org/uzu/strudel/raw/branch/main/README.md)、[TidalCycles 文档](https://tidalcycles.org/docs/)、[Mido 文档](https://mido.readthedocs.io/en/stable/)、[Swing time（Wikipedia）](https://en.wikipedia.org/wiki/Swing_(jazz_performance_style))。

---

## 8. 跨作曲家的共识与分歧

### 8.1 共识

1. **动机/主题先于和声**：Williams、Uematsu、Hisaishi、Shimomura、Toby Fox 都先有“可哼的东西”，再配和声。
2. **重复 3 次以上才叫动机**：一次是过客，两次是巧合，三次才是主题。
3. **8~16 小节是游戏/影像音乐的基本单位**：再长就难循环，再短就碎。
4. **留白比对位重要**：Kawai 的恐怖、Morricone 的沉默、Raine 的钢琴、Williams 的对白处理，都在“让出空间”。
5. **动态分层优于换歌**：Kondo、Korb、Wintory、Raine 都靠“加层/撤层”而不是“换曲”。
6. **低频/高频分工**：Zimmer、Sawano、Kawai 都把 40~80 Hz 与 2~10 kHz 分开处理，中频留给对白/旋律。

### 8.2 分歧与适用场景

| 分歧 | A 派 | B 派 | 什么时候用 A | 什么时候用 B |
|---|---|---|---|---|
| 旋律 vs 音色 | Uematsu、Williams、Hisaishi：旋律是主角 | Zimmer、Sawano、Korb：音色/节奏是主角 | 角色驱动、童话、英雄叙事 | 氛围、战斗、预告片、科幻 |
| 通谱 vs 循环 | Williams、Morricone：按画面通谱 | Kondo、Korb、chip：循环+重组 | 电影、过场、线性叙事 | 游戏、短视频、互动 |
| 功能和声 vs 调式 | J-pop、Shimomura：V–I、副属、转调 | Mitsuda、chip：调式/固定音型 | 歌曲、主题曲、情感高潮 | 世界音乐、复古、恐怖 |
| 满编 vs 稀疏 | Sawano、Zimmer：大编制/大动态 | Kawai、Raine：小编制/留白 | 大片、Boss、预告 | 恐怖、独立游戏、情绪片 |
| 真实语言 vs 造语 | 歌曲：歌词承载意义 | Kajiura、Raine：造语/无词 | 片头/片尾/角色歌 | BGM、合唱、氛围 |

**判断规则**：先问“观众需要记住什么”。需要记住角色→旋律/leitmotif；需要记住场景→音色/氛围；需要记住玩法→节奏/循环。

---

## 9. 可以直接写进 skills 的规则

1. 任何配乐先写一句“这场戏要观众感觉什么”，再选调式/配器/密度；这句话不进代码，进注释。
2. 主题 ≤ 8 个音，音域 ≤ 1 个八度；先哼唱测试，不能哼就重写。
3. 全片/全游戏 3~5 个动机；每个至少出现 6 次；每次出现必须变一样东西（调式/节奏/配器/方向）。
4. 动机变形四法：大调↔小调、节奏扩大/缩小、配器换、音程方向反转；不要靠“重新写旋律”变奏。
5. 循环曲写 8/16 小节；最后 1~2 拍留 tail；循环点落在整小节；连续听 10 分钟无接缝才算过。
6. 垂直分层 2~4 个 stem，同长、同调、同速；第 1 小节对齐；淡入淡出 0.5~2 秒。
7. 水平段落 4/8/16 小节；只在 bar/beat 切换；入口/出口各留 1~2 拍。
8. Stinger 1~3 秒，叠在音乐上，不打断；对齐下一小节；同一场景不要连用 2 个。
9. 对白段音乐比对白低 6~10 dB；200~500 Hz 降 2~4 dB；1~4 kHz 让给台词。
10. UI 点击 30~150 ms；确认上行、取消下行、错误低短；通知 ≤500 ms。
11. UI 音取 BGM 当前和弦的根/五度/九度；避免小二度/大七度；同一产品用同一 patch。
12. 芯片曲 ≤4 个同时发声；旋律 1、低音 1、琶音 1、鼓 1；主旋律 400~2000 Hz。
13. 芯片琶音 1 帧/音（60 Hz）做“音色”，2~3 帧/音做“扫弦”；占空比每轨固定。
14. 三角波只做低音；靠音符长度/休止断句，不做渐弱。
15. 噪声鼓 1~3 帧；底鼓低周期、军鼓高周期、踩镲极短；16 级音量衰减。
16. J-pop 副歌优先 王道（IV–V–iii–vi）/小室（vi–IV–V–I）/丸サ（IV–III–vi–I）；主歌可用 カノン/循环。
17. 最后副歌升调：+1 半音最稳，+2 更热血；前 1 小节给新调 V7；旋律最高音再抬 1~2 度。
18. 代码生成先写 8 小节和弦表，再生成旋律；旋律音只从当前和弦/音阶选。
19. 随机只用于 20~30% 参数；固定种子；每次 A/B 只改一个变量。
20. 人性化：力度 ±10~20、时间 ±5~15 ms；swing 8 分 54~62%；不要每个音符都随机。
21. 每 8 小节至少 1 个变化（加层/撤层/转位/过门）；每 4/8 小节一个终止式。
22. 混音目标：游戏音乐 -16 LUFS、短视频 -14 LUFS、峰值 -1 dBTP；音乐总线峰值 -3 dBFS。
23. 交付 stems：drums / bass / harmony / melody / FX 五轨；命名带 BPM 与调性。
24. 版权：不逐音转写受版权保护的旋律；只写级数、结构、节奏型、音色；引用最多一句 15 字。
25. 评审三步：关画面听 3 遍（记动机）、开画面听 1 遍（看是否盖对白）、循环 10 分钟（听接缝）。

---

## 10. 实际打开过的来源（按主题）

**游戏**
- [Engadget: GDC 07 Koji Kondo](https://www.engadget.com/2007-03-08-gdc-07-koji-kondo-and-the-art-of-interactive-music.html)
- [JuegosADN: Uematsu FF VII](https://juegosadn.es/final-fantasy-vii-su-legendario-compositor-explica-la-intencional-sobriedad-musical-en-comparacion-con-sus-trabajos-previos-no-128249/)
- [AUTOMATON: One-Winged Angel](https://automaton-media.com/en/news/final-fantasy-vii-devs-initially-disliked-one-winged-angel-reveals-composer-nobuo-uematsu/)
- [Square Enix: 下村陽子×Toby Fox](https://www.jp.square-enix.com/music/sem/page/lalost/interview/)
- [Famitsu: 下村×Toby 对谈公告](https://www.famitsu.com/news/202210/11278930.html)
- [Famitsu: UNDERTALE 1 周年](https://www.famitsu.com/news/201807/29161581.html)
- [Game Informer: Mitsuda](https://gameinformer.com/exclusive/2023/03/29/how-chrono-triggers-composer-yasunori-mitsuda-came-to-work-on-sea-of-stars)
- [KEXP: Lena Raine](https://www.kexp.org/read/2019/3/29/confronting-myself-lena-raine-soundtracking-celeste-and-her-new-album-oneknowing/)
- [USC: Austin Wintory](https://music.usc.edu/austin-wintory-details-artistic-process-behind-journey-score-in-new-video/)
- [teemo.dev: Hades audio](https://teemo.dev/game-design/hades/systems/audio-design/)
- [Laced: Hades soundtrack](https://www.lacedrecords.com/blogs/blog/how-rock-band-influenced-hades-soundtrack)

**动画/电影**
- [ニッポン放送/Infoseek: 久石譲](https://news.infoseek.co.jp/article/nipponhoso_481845/)
- [GQ Japan: 久石譲](https://www.gqjapan.jp/culture/bma/20181105/joe-hisaishi)
- [Rolling Stone Japan: 梶浦由記](https://rollingstonejapan.com/articles/detail/45353/4/1/1)
- [Anime Anime: 澤野弘之](https://s.animeanime.jp/article/2026/01/30/95620_2.html)
- [Mynavi: 菅野よう子](https://news.mynavi.jp/article/20100729-kannoyouko/2)
- [MACC: 川井憲次 後編](https://macc.bunka.go.jp/5382/)
- [MasterClass: Hans Zimmer](https://www.masterclass.com/classes/hans-zimmer-teaches-film-scoring)
- [TeachAB: Zimmer 课程目录](https://teachab.com/teaches-film-scoring-by-hans-zimmer---masterclass)
- [NEA: John Williams](https://www.arts.gov/stories/podcast/john-williams)
- [BFI: Morricone](https://bfidatadigipres.github.io/morricone/2021/08/08/once-upon-a-time-in-the-west/)

**和声/芯片/互动/代码**
- [Royal road progression](https://en.wikipedia.org/wiki/Royal_road_progression)
- [note: 丸サ進行](https://note.com/luciferlove/n/ndf13c9f93bbd)
- [島村楽器: 曲構成](https://www.shimamura.co.jp/update/dtm-recording/2025/10/dl-161911/)
- [J-WAVE: 水野良樹](https://news.j-wave.co.jp/2018/10/104-j-pop.html)
- [Flat: J-pop 和弦](https://blog.flat.io/zh/jpop-dongman-hexian-jinxing/)
- [Ricoh 2A03](https://en.wikipedia.org/wiki/Ricoh_2A03)
- [Chiptune 指南](https://musicproductionwiki.com/articles/how-to-recreate-the-chiptune-sound)
- [Cotorano: UI Sounds](https://bgm.cotorano.com/blog/topic/ui-sounds/)
- [Violet: UI 音设计](https://violetrecording.com/how-to-design-ui-sounds/)
- [Alien Alpaca: UI 音角色](https://alofpaca.github.io/alien-alpaca-dev-notes/ui-sound-roles.html)
- [Sonic Pi 教程](https://sonic-pi.net/tutorial-09.html)
- [Tone.js README](https://raw.githubusercontent.com/Tonejs/Tone.js/dev/README.md)
- [Strudel README](https://codeberg.org/uzu/strudel/raw/branch/main/README.md)
- [TidalCycles 文档](https://tidalcycles.org/docs/)
- [Mido 文档](https://mido.readthedocs.io/en/stable/)
- [Swing time](https://en.wikipedia.org/wiki/Swing_(jazz_performance_style))

**未能抓取、仅作背景参考的页面**（未用于具体事实断言）：Wwise 官方文档（CloudFront 403）、FMOD Studio 文档（JS 渲染为空）、NESdev APU（403）、Thesis Wwise 案例（403）、Spitfire Lena Raine 访谈（fetch failed）。
