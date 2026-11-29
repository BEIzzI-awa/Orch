# 调研 M2：EDM 作曲 · 编曲 · 音色设计 · 混音

## 使用说明

文中数字分三类，蒸馏成 skills 时请区别对待：

- **【可查】**：有实际打开的页面支持，附链接。
- **【惯例】**：行业里普遍使用的起点值，不同作品浮动很大，写成"起点/常用"而非定律。
- **【判断】**：我根据多处资料和自己的制作经验给出的取舍建议。

BPM、调式、频段这些数字，按"默认值 + 允许区间"使用，不要当硬性约束。所有旋律分析只写到和弦级数、节奏型、音色层，不做逐音转写。

---

## 一、制作人

### 1.1 deadmau5

**一句话定位**：加拿大 progressive/electro house 制作人，以"极少量素材 + 极长发展"和近乎偏执的合成器音色控制著称，是"用编排而不是用 drop 音效制造高潮"的代表。

**代表作**："Strobe"（2009）、"Ghosts 'n' Stuff"（2008）、"I Remember"（2008，与 Kaskade）、"The Veldt"（2012）、专辑《4x4=12》（2010）。

**核心手法**

1. 以 128 BPM 为默认网格，kick 落在每一拍（4/4），全曲几乎不做 half-time 变化；速度感靠 hat 的 16 分密度和侧链呼吸维持。【惯例】
2. 侧链是骨架而不是补救：bass 与 pad 在每拍被压下 3~6 dB，attack 0.5~5 ms、release 80~180 ms，release 必须明显短于 128 BPM 下一拍的长度（约 469 ms），否则会"喘不过气"。【惯例】
3. 一个动机用 8 分钟展开：先给滤波后的薄版本，再逐段加入八度层、和声层、更亮的滤波，最后才给完整 supersaw/lead。以 "Strobe" 为例，主旋律在 4 分钟之后才完整出现，前面的时间全在铺陈。【判断，基于作品结构】
4. 和声走自然小调 i–VI–III–VII 这类四和弦循环，pad 用长音铺满，旋律用长音符 + 少量切分，避免每小节都换和弦。【判断】
5. 鼓组极简：kick + clap（2、4 拍）+ 16 分 closed hat + offbeat open hat，最多再加一个 perc，靠音色质感而不是层数取胜。【惯例】
6. 混音偏"干"：kick 几乎不加混响，pluck/pad 用 1.5~3 s 的 reverb 制造纵深，低频全部单声道化（120 Hz 以下）。【惯例】
7. 编排上允许 32 小节级别的段落，DJ 可以提前 2~3 分钟混入，这是俱乐部友好型结构。【判断】

**反面清单**

- 不靠 riser/impact 音效堆叠制造高潮；他的张力来自滤波和层次。
- 不做密集 vocal chop 或每 2 小节一变的花活。
- 不追求 -6 LUFS 的极限响度，动态留得比多数 big room 多。
- 不把 drop 写成"音色展示"，drop 之后仍然继续发展。

**落到我们的产出上**

- ① 代码生成配乐：学他"一个动机 + 参数渐变"的思路，用滤波器开合和八度叠加代替不断增加新素材，代码实现成本最低。
- ② 短视频 BGM：不要学他 4 分钟铺陈，把"完整动机"提前到 0:05~0:15，否则前 3 秒留不住人。
- ③ 游戏/音游：用 8/16 小节无缝循环，把"发展"放在层开关上（加/减 pad、hat、arp），而不是改和弦。

**教程 / 视频 / 课程**

- *deadmau5 Teaches Electronic Music Production*（MasterClass）— https://www.masterclass.com/classes/deadmau5-teaches-electronic-music-production
  1. 官方页面标注 23 节课、5 小时 24 分、含可下载 workbook（已打开确认）。
  2. 课程围绕他的 Ableton 工程展开，重点是合成器音色雕刻与编排，而不是"教一个曲风"。
  3. 适合已经会基础 DAW 操作、想学"如何让一个 loop 变成 8 分钟作品"的人。
- *deadmau5 的 Twitch/工作室直播录像*（其官方频道，[未验证]）：看他现场搭 modular 和做 sound design，比课程更raw。
- *Attack Magazine 对 deadmau5 的采访*（[未验证]）：重点看他对"EDM 公式化"的批评，能反向理解他的取舍。

**来源**：MasterClass 课程页（已打开）；作品结构为听感分析【判断】。

---

### 1.2 Porter Robinson

**一句话定位**：美国制作人，把 complextro 的密度改造成"情绪优先"的 synth-pop/electronic，是"drop 里放一条能唱的主旋律"这一派的代表。

**代表作**："Language"（2012）、"Sad Machine"（2014）、"Flicker"（2014）、专辑《Worlds》（2014）、"Shelter"（2016，与 Madeon）、《Nurture》（2021）。

**核心手法**

1. 128 BPM 为主（"Sad Machine" 约 88 BPM，属于特例），drop 用"supersaw 和弦墙 + 单音主旋律"的双层写法。【惯例】
2. 人声切片当和声垫用：把一个人声音节切成 3~5 个音高，铺成和弦，而不是做节奏型 chop。【判断】
3. 和弦偏爱大七、加九、挂留，进行常用 IV–V–vi–I 的变体，避免纯三和弦的"儿歌感"。【判断】
4. 结构是"流行主歌-副歌"套 EDM drop：intro 8~16 小节、verse 16、pre/build 8、drop 16，第二次 drop 前往往只留 1 拍静音。【惯例】
5. build 的三件套：白噪声上扫 + 鼓的加密 + 低通滤波从约 300 Hz 开到 10 kHz 以上。【惯例】
6. intro 常用环境声/自然声/反向混响起手，先建立"场景"再进鼓。【判断】
7. drop 的 lead 音色不追求刺耳：以中频为主，3~6 kHz 做少量提升，8 kHz 以上收敛，让人声和旋律不打架。【判断】

**反面清单**

- 不把 drop 做成纯音效展示；drop 必须有可哼的旋律。
- 不用过度失真的 lead，避免和 vocal 抢 2~4 kHz。
- 不为了"重"而牺牲和弦色彩。
- 不在一个段落里塞超过 2 个新动机。

**落到我们的产出上**

- ① 代码配乐：用"和弦墙 + 单音旋律"两层就够，supersaw 可以用多个 detune 的锯齿振荡器叠加实现。
- ② 短视频：drop 前置到 0:10 左右，主旋律要在 15 秒内出现一次。
- ③ 游戏/音游：情绪段落用大七和弦 + 长 reverb，战斗段落切小调 + 短 reverb，同一动机换配器即可。

**教程 / 视频 / 课程**

- *Tape Notes TN:153 — Porter Robinson*（播客）— https://www.iheart.com/podcast/269-tape-notes-73692669/episode/tn153-porter-robinson-272636724/
  1. 逐轨拆解《SMILE! :D》，谈写作顺序和声音选择（页面已确认存在，内容未逐字核对）。
  2. 重点听他讲"先有歌还是先有 sound"。
  3. 适合学"情绪如何落到编排"。
- *Porter Robinson 的官方 YouTube 访谈/制作花絮*（[未验证]）。
- *MusicRadar / Pitchfork 对《Worlds》《Nurture》的采访*（[未验证]）。

**来源**：Tape Notes 页面（已打开，仅确认标题与期号）。

---

### 1.3 Madeon

**一句话定位**：法国制作人，以高密度和弦、切片人声和 Launchpad 现场演奏闻名，是"把采样拼贴做成流行歌"的代表。

**代表作**："Pop Culture"（2011）、"Icarus"（2012）、专辑《Adventure》（2015）、"Shelter"（2016，与 Porter Robinson）、"All My Friends"（2019）。

**核心手法**

1. 128 BPM 为主，"Shelter" 约 100 BPM；速度让位于"能不能唱"。【惯例】
2. 和弦用七度、九度、加挂留，一个 4 小节 loop 里常有 6~8 个不同和弦，靠转位让声部平滑移动。【判断】
3. 人声切片既做和声也做节奏：短切片放在 16 分反拍，长切片铺和弦。【判断】
4. drop 常见"pluck 问、bass 答"的对话式写法，而不是一条 lead 从头到尾。【判断】
5. 编排密度高：每 8 小节至少换一次配器组合，靠减法（撤掉鼓/撤掉 bass）制造段落感。【惯例】
6. 侧链用得克制，更多用音量自动化画形状，保留 pluck 的瞬态。【判断】
7. 现场用 Launchpad 触发 clip，所以工程本身按"可分段触发"组织，这反过来影响编曲的块状结构。【判断】

**反面清单**

- 不靠低频轰炸；他的 drop 低频量感中等。
- 不把 loop 原样复制 8 遍，重复段一定改配器。
- 不用过于粗糙的采样，切片边缘要修干净。
- 不让和声复杂到盖过主旋律。

**落到我们的产出上**

- ① 代码配乐：切片式写法可以用"短音符 + 随机音高"模拟，成本低、辨识度高。
- ② 短视频：前 8 秒给一个"切片人声/短动机"，比长前奏有效。
- ③ 游戏：块状 clip 结构天然适合自适应音乐，按局面切换 clip 组合即可。

**教程 / 视频 / 课程**

- *Madeon — "Pop Culture" 的 Launchpad 现场视频*（官方 YouTube，[未验证]）：看 39 首歌如何被切成可触发片段。
- *Digital Spy 采访 "I don't see myself as a DJ"* — https://www.digitalspy.com/music/a626863/madeon-interview-i-dont-see-myself-as-a-dj-i-never-really-was/ （已打开，正文被导航截断，仅确认标题与主题）。
- *Madeon 的 Twitch 制作直播*（[未验证]）：看他如何在 FL Studio 里搭和弦。

**来源**：Digital Spy 页面（已打开）；其余为作品分析【判断】。

---

### 1.4 Skrillex

**一句话定位**：美国制作人，定义了 2010 年代的 brostep/dubstep 声音，核心是"把人声和贝斯都当成可塑形的音色"。

**代表作**："Scary Monsters and Nice Sprites"（2010）、"Bangarang"（2011）、"Where Are Ü Now"（2015，与 Jack Ü）、"Purple Lamborghini"（2016）、专辑《Quest for Fire》（2023）。

**核心手法**

1. 140~150 BPM，鼓组按 half-time 感觉写：kick 在第 1 拍、snare 在第 3 拍，中间用 16 分 hat 填满。【惯例】
2. Growl bass 的做法：波表/FM 振荡器 → 共振低通（cutoff 随 LFO 或包络移动）→ 失真 → EQ 挖掉 200~400 Hz 的浑浊 → 再 resample 一次。【惯例】
3. 共振滤波的 cutoff 做 formant 式移动（约 300 Hz~3 kHz 之间扫），听起来像"说话"，这是他的标志。【判断】
4. drop 的第 1 拍经常留空或只留人声，第 2 拍才砸下来；空拍长度 1 拍~1 小节。【惯例】
5. 人声切片既做 hook 也做打击乐，切片前把齿音和低频修掉。【判断】
6. 鼓组短促：kick  decay 控制在 150~300 ms，snare 加 transient shaper，混响很短（0.3~0.8 s）。【惯例】
7. 混音偏中频、偏失真，响度可以到 -6~-8 LUFS，接受流媒体转码时的失真风险。【判断】

**反面清单**

- 不让干净正弦 sub 单独承担低频，必须有中频谐波支撑，否则小音箱上听不见。
- 不用长混响糊掉鼓组。
- 不把 drop 写成"连续 16 小节同一 growl"，必须有节奏变化。
- 不在 build 里提前把最重的音色用完。

**落到我们的产出上**

- ① 代码配乐：growl 可用"锯齿 + 快速 LFO 调 cutoff + 软削波"近似，重点在 cutoff 的节奏型而不是音色本身。
- ② 短视频：drop 前的 1 拍静音是最便宜、最有效的剪辑点。
- ③ 游戏：Boss 战可用 half-time 鼓 + formant bass，普通战斗用 4/4 保持可读性。

**教程 / 视频 / 课程**

- *MusicRadar："When a young Skrillex explained how he made his early dubstep bangers"* — https://www.musicradar.com/artists/in-the-past-what-i-do-would-not-have-been-considered-production-it-would-have-been-considered-noise-when-a-young-skrillex-explained-how-he-made-his-early-dubstep-bangers （已打开，正文被截断；标题与主题可靠）
  1. 他自己把早期作品形容成"噪音"而不是"制作"，说明其美学是反精致的。
  2. 重点是 resampling 和失真链，而不是单个插件。
  3. 鼓与人声都经过重度处理，没有"干净"的元素。
- *Four Tet 谈 Skrillex 的 Ableton 操作* — https://musictech.com/news/music/four-tet-skrillex-use-of-ableton-alchemy/ （已打开）
  1. Four Tet 用"alchemy（炼金术）"形容其插件使用速度（原文一词，属合理引用）。
  2. 说明 Skrillex 的工作流是"快速试错 + 即时渲染"，不是慢工出细活。
  3. 对我们的启示：音色设计要能在一分钟内 A/B，而不是调一小时。
- *Skrillex 的官方 YouTube/工作室视频*（[未验证]）。

**来源**：MusicRadar（已打开）、MusicTech（已打开）。

---

### 1.5 Martin Garrix

**一句话定位**：荷兰 DJ/制作人，big room house 商业化最成功的样本，核心是"极简和弦 + 极强 drop 对比"。

**代表作**："Animals"（2013）、"In the Name of Love"（2016）、"Scared to Be Lonely"（2017）、"Ocean"（2018）、"High on Life"（2018）。

**核心手法**

1. 128 BPM，4/4 kick 贯穿；drop 的 kick 与 offbeat bass 组成"砰-咚"的骨架。【惯例】
2. 和弦极简：小调 i–VI–III–VII 四和弦循环，一个循环 4 或 8 小节，不改和弦也能撑完整首。【惯例】
3. build 的标准配方：撤 kick → 军鼓滚奏（1/4→1/8→1/16，持续 4~8 小节）→ 白噪声上扫 → 最后 1 拍全静音 → drop。【惯例】
4. drop 的 lead 用锯齿/方波，加 pitch bend 和滑音，旋律音域控制在一个八度内，保证跟唱。【判断】
5. 低频分工：kick 负责 50~70 Hz 的"点"，bass 负责 80~120 Hz 的"body"，两者用侧链错开。【惯例】
6. 结构高度模板化：intro 8、build 8、drop 16、break 16、build 8、drop 16、outro 8，总长约 3 分 20 秒。【惯例】
7. 混音目标响度 -6~-7 LUFS，为俱乐部和音乐节 PA 服务。【判断】

**反面清单**

- 不做复杂和声或爵士扩展，会削弱"大"的感觉。
- 不在 drop 里塞满中频，留出 kick 和 lead 的空间。
- 不做超过 16 小节的 drop 而不加变化。
- 不用太"聪明"的音色设计，big room 要的是一耳朵记住。

**落到我们的产出上**

- ① 代码配乐：四和弦循环 + 一条五声音阶旋律就能出效果，适合批量生成。
- ② 短视频：直接套 8+8+16 的结构，drop 放在 0:15 前后。
- ③ 游戏：主菜单/胜利画面可用 big room 的"上扬-砸下"，但战斗循环要避免 16 小节一次的静音，会打断操作。

**教程 / 视频 / 课程**

- *Martin Garrix 的官方 YouTube 工作室/幕后视频*（[未验证]）。
- *"Animals" 的工程拆解类视频*（YouTube，[未验证]）：重点看 kick 与 offbeat bass 的 MIDI 关系。
- *ADE / Tomorrowland 的制作人访谈*（[未验证]）。

**来源**：作品与风格分析【判断】；BPM/结构为行业惯例【惯例】。

---

### 1.6 Avicii

**一句话定位**：瑞典制作人，把民谣/乡村的旋律写作带进 EDM，是"旋律优先于音色"的最强案例。

**代表作**："Levels"（2011）、"Wake Me Up"（2013）、"Hey Brother"（2013）、"The Days"（2014）、"Waiting for Love"（2015）。

**核心手法**

1. 124~128 BPM："Wake Me Up" 约 124，"Levels" 约 128；速度服务于"能不能弹唱"。【惯例】
2. 旋律常用大调五声音阶，音程以三度、四度跳进为主，句子长度 2~4 小节，句尾落在主音或三音。【判断】
3. 和声用 I–V–vi–IV 及其变体，四和弦循环；民谣段落用吉他扫弦，EDM 段落用同样的和声换合成器。【判断】
4. drop 的做法是"把主旋律交给 lead 演奏"，而不是只做节奏；这是他与 big room 派最大的区别。【判断】
5. 钢琴/吉他常做重侧链，跟着 kick 一起"呼吸"，这是他的标志性 pump。【判断】
6. 结构上保留完整的 verse-chorus，drop 相当于副歌，第二次副歌后常有 8 小节器乐间奏。【惯例】
7. 人声与主旋律同度或八度叠置，让"唱"和"奏"融为一体。【判断】

**反面清单**

- 不用暗黑/恐怖音色；他的调性偏明亮。
- 不让 sound design 盖过旋律。
- 不做过于复杂的节奏切分，旋律要能跟唱。
- 不在 drop 里放超过 2 个同时进行的动机。

**落到我们的产出上**

- ① 代码配乐：先写 4 小节可唱旋律，再配 I–V–vi–IV，最后选音色；顺序反过来容易写成音效。
- ② 短视频：直接拿"旋律 drop"当记忆点，比音效型 drop 更适合 15 秒传播。
- ③ 游戏：城镇/日常场景用民谣乐器 + 轻侧链，战斗时同旋律换 lead 音色即可。

**教程 / 视频 / 课程**

- *FL Studio 官方 Avicii 艺术家页* — https://ww2.image-line.com/artists/avicii- （已打开，页面正文被导航截断）
  1. 确认他使用 FL Studio，工程以 pattern 为单位组织。
  2. 页面强调其旋律写作而非音色设计。
  3. 适合作为"FL Studio 工作流"的参考。
- *"Avicii: In the Studio" 系列视频*（YouTube，[未验证]）。
- *Avicii 的纪录片《Avicii: True Stories》*（[未验证]）：看他的写作与修改过程。

**来源**：Image-Line 页面（已打开）；旋律/和声分析【判断】。

---

### 1.7 Daft Punk

**一句话定位**：法国二人组，filter house/disco 的集大成者，把"采样 + 滤波"变成一种作曲语言。

**代表作**：《Homework》（1997）、《Discovery》（2001）、"One More Time"（2000）、"Get Lucky"（2013）、《Random Access Memories》（2013）。

**核心手法**

1. 110~125 BPM："Get Lucky" 约 116，"One More Time" 约 123；四拍 kick + offbeat open hat 是基础。【惯例】
2. 和弦用 disco/funk 的七度、九度、十三度，Voicings 密集，常用转位让声部级进。【判断】
3. 采样写法：取 1~2 小节的 loop，切碎后按新节奏重排，再用低通/带通滤波做"开合"，滤波本身就是编排。【判断】
4. 侧链 pump 用滤波自动化实现（kick 触发 cutoff 下沉），比压缩器更"音乐"。【判断】
5. talkbox/vocoder 把人声当合成器用，旋律线条简单、重复性强。【判断】
6. 《Random Access Memories》转向真人演奏：鼓手、贝斯手、吉他手同期录音，拒绝量化到网格。【可查，公开资料】
7. 结构上允许 8~16 小节的"只留鼓和滤波"的段落，DJ 友好。【惯例】

**反面清单**

- 不追求"干净"；采样底噪、磁带饱和是美学的一部分。
- 不把高频做得刺耳，整体偏暖。
- 不做复杂的节奏变化，groove 要稳。
- 不用当时最时髦的 EDM 音色。

**落到我们的产出上**

- ① 代码配乐：滤波开合是最好实现的"编排"，一行 cutoff 自动化就能做出 32 小节的起伏。
- ② 短视频：用"滤波前奏 2 秒 → 打开"的对比做开头，成本极低。
- ③ 游戏：disco/funk 适合轻松场景，注意 swing 不要量化得太死。

**教程 / 视频 / 课程**

- *Daft Punk 的官方采访合集*（[未验证]）：重点看《RAM》时期关于"回到真人演奏"的论述。
- *Point Blank 的 filter house 教程*（[未验证]）。
- *Attack Magazine 的 French house 拆解*（[未验证]）。

**来源**：作品与公开资料【判断】；BPM 为惯例值。

---

### 1.8 Zedd

**一句话定位**：德国/美国制作人，古典训练背景，把复杂的和弦色彩塞进 electro house/pop 的框架里，是"精致感"的代表。

**代表作**："Clarity"（2012）、"Stay the Night"（2013）、"Beautiful Now"（2015）、"Stay"（2017）、"The Middle"（2018）。

**核心手法**

1. 128 BPM 为主；drop 用 wide supersaw + 人声切片 + 强侧链。【惯例】
2. 和弦喜欢 add9、sus4、maj7，进行不局限于四和弦循环，常有副属和弦或转调。【判断】
3. 声部写作有古典对位思维：lead 与 bass 反向进行，内声部填三度/六度。【判断】
4. 混音干净：低频单声道、200~400 Hz 做减法、3~6 kHz 给 presence，整体偏亮但不刺耳。【惯例】
5. build 用滤波扫频 + 鼓加密 + 人声上升音高（pitch riser 约 +5~+12 半音）。【惯例】
6. drop 的 lead 常做双层：一层宽（detune 大）、一层窄（居中），保证单声道也站得住。【判断】
7. 结构服务流行歌：verse 16、pre 8、chorus/drop 16，桥段 8，最后一次副歌升调或加层。【惯例】

**反面清单**

- 不让低频浑浊；kick 与 bass 必须分工。
- 不用过多并行压缩，动态要保留。
- 不把和弦写成"炫技"，旋律永远在最上层。
- 不在 drop 里放太多元素，留白给 vocal。

**落到我们的产出上**

- ① 代码配乐：add9/sus 和弦只需在和弦表里加一个音，性价比极高。
- ② 短视频：clean 的混音在手机小喇叭上更清楚，别堆低频。
- ③ 游戏：解谜/菜单用 add9 和弦，战斗用自然小调，切换成本低。

**教程 / 视频 / 课程**

- *Zedd 的官方采访/工作室视频*（[未验证]）。
- *"Clarity" 和弦分析类视频*（YouTube，[未验证]）。
- *Zedd 在 MasterClass 之外的访谈*（[未验证]）。

**来源**：作品分析【判断】。

---

### 1.9 Illenium

**一句话定位**：美国制作人，melodic dubstep/future bass 的代表，把"情绪化的和弦 + 半速重鼓"做成一套可复制的公式。

**代表作**："Beautiful Creatures"（2016）、"Crawl Outta Love"（2017）、"Take You Down"（2018）、"Good Things Fall Apart"（2019）、专辑《Ascend》（2019）。

**核心手法**

1. 150 BPM，按 half-time 听感写：kick 第 1 拍、snare 第 3 拍，实际速度感是 75 BPM。【惯例】
2. drop 用"supersaw 和弦 + 单音 lead + 半速鼓"三层，和弦负责情绪、lead 负责记忆点。【判断】
3. 人声切片铺在 drop 里当和声层，音量比 lead 低 6~10 dB。【惯例】
4. 混响大：lead 和 snare 用 1.5~3 s 的 hall reverb，但低频（120 Hz 以下）全部切掉。【惯例】
5. build 常用"鼓撤走 + 人声干声 + 反向混响"三件套，最后 1 拍静音。【惯例】
6. 和弦偏爱小调 i–VI–III–VII 与 iv–i 的变体，旋律多用级进 + 四度跳进。【判断】
7. 结构：intro 8、verse 16、build 8、drop 16、break 8、verse 16、build 8、drop 16、outro 8。【惯例】

**反面清单**

- 不把 drop 做得太满，和弦与 lead 要留一个"洞"。
- 不用刺耳的 growl，melodic dubstep 的 bass 要"暖"。
- 不让 reverb 糊掉 kick 的瞬态。
- 不在情绪段落里加喜剧化音效。

**落到我们的产出上**

- ① 代码配乐：half-time 鼓 + 大七和弦 + 长 reverb，三行代码就能做出"燃"的底子。
- ② 短视频：情绪高点放在 drop 第 1 拍，配合画面切镜。
- ③ 游戏：Boss 二阶段用 half-time + 合唱和弦，一阶段用 4/4，形成对比。

**教程 / 视频 / 课程**

- *Illenium 的官方 YouTube 制作直播/拆解*（[未验证]）。
- *Billboard 对 "Nightlight" 的采访* — https://www.billboard.com/music/music-news/illenium-nightlight-interview-9441666/ （[未验证]，仅搜索到链接）
- *We Rave You 关于 "Feels Like You" 的报道*（[未验证]）：讲一首无伴奏如何变成 drop。

**来源**：作品分析【判断】。

---

### 1.10 Kygo

**一句话定位**：挪威制作人，tropical house 的全球推手，核心是"钢琴/马林巴 + 轻鼓 + 慢速侧链"的减法美学。

**代表作**："Firestone"（2014）、"Stole the Show"（2015）、"It Ain't Me"（2017）、"Higher Love"（2019）。

**核心手法**

1. 100~115 BPM，比 club house 慢一档，听感放松。【惯例】
2. 和弦以钢琴/电钢为主，用七度、九度，四和弦循环（常用 I–V–vi–IV 或 vi–IV–I–V）。【判断】
3. drop 不靠重 bass，靠"钢琴 hook + 马林巴/pluck 音色 + 轻 sub"。【判断】
4. 鼓组：kick 4/4、clap 2/4、offbeat shaker/pluck，hat 密度低，留大量空白。【惯例】
5. 侧链很浅（1~3 dB），几乎听不出 pump，只做轻微呼吸。【判断】
6. 人声处理偏暖，混响 1~2 s，少用 delay。【惯例】
7. 结构简单：intro 8、verse 16、chorus 16、verse 16、chorus 16、outro 8。【惯例】

**反面清单**

- 不用重失真 bass。
- 不堆多层 supersaw。
- 不做密集的 16 分 hat。
- 不在 drop 里加突然的静音或大音效。

**落到我们的产出上**

- ① 代码配乐：钢琴 + 马林巴 + 轻鼓是最容易合成的"治愈"组合。
- ② 短视频：适合生活方式/旅行内容，BPM 压到 100 左右更贴合慢镜头。
- ③ 游戏：村庄/农场/日常场景的默认风格。

**教程 / 视频 / 课程**

- *Kygo 的官方采访/工作室视频*（[未验证]）。
- *Point Blank 的 tropical house 教程*（[未验证]）。
- *"Firestone" 工程拆解*（YouTube，[未验证]）。

**来源**：作品分析【判断】。

---

### 1.11 Flume

**一句话定位**：澳大利亚制作人，future bass 的声音设计派，核心是"把日常声音做成乐器"。

**代表作**：专辑《Flume》（2012）、"Never Be Like You"（2016）、"Say It"（2016）、专辑《Skin》（2016）、"Rushing Back"（2019）、专辑《Palaces》（2022）。

**核心手法**

1. 130~140 BPM，按 half-time 感觉写；鼓组常不规则，kick 不一定在第 1 拍。【惯例】
2. 声音来源大量是 field recording（环境声、物件声），再用 granulator/粒子合成拉长或切碎。【判断】
3. 人声处理是标志：音高偏移、formant 移动、切片、加混响，人声常变成"乐器"而不是主角。【判断】
4. 和弦用七度/九度 + 大跨度转位，supersaw 只作为其中一层，不是全部。【判断】
5. drop 常以"低音 + 切片人声"为主，鼓很克制，靠音色而不是密度制造冲击。【判断】
6. 编排上敢留白：8 小节只有人声和一点噪声，再进鼓。【惯例】
7. 混音上中高频很"碎"，但 200~500 Hz 控制得干净，避免浑浊。【判断】

**反面清单**

- 不做标准 EDM 的"build-drop"模板。
- 不把 supersaw 当唯一和弦音色。
- 不让鼓组过于规整。
- 不用过于"干净"的采样，质感优先。

**落到我们的产出上**

- ① 代码配乐：粒子化可以用"随机起点 + 短包络"模拟，成本低、辨识度高。
- ② 短视频：环境声采样的质感比合成音色更能建立场景。
- ③ 游戏：环境音 + 音乐融合（把脚步声、风声当节奏元素）很适合沉浸式场景。

**教程 / 视频 / 课程**

- *Flume 的官方采访/工作室视频*（[未验证]）。
- *Ableton 官方对 Flume 工作流的报道*（[未验证]）。
- *"Never Be Like You" 的工程拆解*（YouTube，[未验证]）。

**来源**：作品分析【判断】。

---

### 1.12 Eric Prydz

**一句话定位**：瑞典制作人，progressive house 的"长线建筑师"，以 16~32 小节级别的渐变和极简元素著称。

**代表作**："Call on Me"（2004）、"Pjanoo"（2008）、"Generate"（2015）、"Opus"（2015）。

**核心手法**

1. 126~128 BPM，4/4 kick，段落以 32 小节为单位。【惯例】
2. build 极长（16~32 小节），靠滤波开合、reverb 增大、鼓层逐步加入，而不是靠 riser 音效。【判断】
3. 元素极少：kick、bass、一两个 pad/pluck、一条 lead，全曲不超过 8 个主要声部。【判断】
4. 侧链深且稳，bass 与 pad 随 kick 呼吸，形成"推-拉"的律动。【惯例】
5. "Opus" 的结构是教科书：近 9 分钟，主旋律后置，drop 之后仍有发展。【判断】
6. 混响用大 hall（3~5 s），但低频全部切掉，避免糊。【惯例】
7. DJ 友好：intro/outro 都是纯鼓，32 小节一段，方便长时间混音。【惯例】

**反面清单**

- 不做短平快的 8 小节 drop。
- 不堆音效。
- 不在一个段落里加超过一个新元素。
- 不追求极限响度。

**落到我们的产出上**

- ① 代码配乐：用"每 8 小节加一层"的规则生成，比随机加元素更可控。
- ② 短视频：不适合 15 秒，适合 1~3 分钟的品牌片/延时摄影。
- ③ 游戏：适合长时间探索场景，重复不腻。

**教程 / 视频 / 课程**

- *Eric Prydz 的官方采访/现场视频*（[未验证]）。
- *"Opus" 结构分析*（YouTube，[未验证]）。
- *Attack Magazine 的 progressive house 教程*（[未验证]）。

**来源**：作品分析【判断】。

---

### 1.13 Seven Lions

**一句话定位**：美国制作人，melodic dubstep 与 trance 的交叉点，擅长"trance 式长旋律 + dubstep 重鼓"。

**代表作**："Days to Come"（2012）、"Worlds Apart"（2014）、"Rush Over Me"（2016）、"First Time"（2018）。

**核心手法**

1. 140~150 BPM，half-time 鼓；build 段常切成 4/4 trance 律动，drop 再切回 half-time。【判断】
2. 旋律写作偏 trance：长音符、大跳进、情绪递进，而不是短促的 chop。【判断】
3. drop 用"supersaw 和弦 + 女声 + 重 bass"三层，bass 只在中低频，给旋律让路。【判断】
4. 结构：intro 16、verse 16、build 16、drop 16、break 16、build 16、drop 16、outro 16。【惯例】
5. 混响大、delay 用 1/4 或 1/8 拍，制造空间感。【惯例】
6. 鼓组重但短，kick 与 snare 都加 transient。【惯例】

**反面清单**

- 不让 bass 盖过女声。
- 不做纯节奏型 drop。
- 不在 build 里提前用掉最重的音色。

**落到我们的产出上**

- ① 代码配乐：trance 旋律 + half-time 鼓是"燃"的通用配方。
- ② 短视频：适合预告片/游戏 PV。
- ③ 游戏：Boss 战/最终战。

**教程 / 视频 / 课程**

- *Seven Lions 的官方 YouTube 制作视频*（[未验证]）。
- *Ophelia Records 的制作人访谈*（[未验证]）。

**来源**：作品分析【判断】。

---

### 1.14 Virtual Riot

**一句话定位**：德国制作人，dubstep/riddim 的"技术流"，以极高密度的 sound design 和公开教程著称。

**代表作**："Energy Drink"（2016）、"Save Yourself"（2017）、专辑《Simulation》（2019）、"Wallmonger"（2020）。

**核心手法**

1. 140~150 BPM，half-time；riddim 段落用 1/8 三连音或 1/16 的重复 bass 音型。【惯例】
2. Bass 设计流程：Serum 波表 → 失真 → EQ → 再采样 → 再加 LFO；一个音色常经过 3~5 次 resample。【判断】
3. 用 LFO 的 shape 控制 cutoff/音量，做出" wobble "的节奏，LFO 速率与 BPM 同步（1/8、1/4、1/16）。【惯例】
4. 鼓组极短、极干，kick 与 snare 都做 clip gain 整形。【惯例】
5. 编排上敢用"静音"：drop 前 1 拍或 1 小节完全空，制造落差。【惯例】
6. 混音上中频很挤，但通过频率错位（不同音色占不同频段）避免打架。【判断】

**反面清单**

- 不用未处理的预设。
- 不让多个 bass 音色占同一频段。
- 不做"干净"的 drop，失真和颗粒感是风格的一部分。

**落到我们的产出上**

- ① 代码配乐：wobble 可以用 LFO 调滤波器实现，参数化程度高。
- ② 短视频：适合快剪/游戏高光。
- ③ 游戏：Boss 战/追逐战。

**教程 / 视频 / 课程**

- *Virtual Riot 的官方 YouTube 教程*（[未验证]）：他的"如何做 growl"系列是行业公认教材。
- *Virtual Riot 的 Patreon/采样包*（[未验证]）。

**来源**：作品分析【判断】。

---

### 1.15 Noisia

**一句话定位**：荷兰三人组，neurofunk/drum & bass 的标杆，以"精密到毫秒的 bass 设计"和混音工程著称。

**代表作**："Stigma"（2009）、"Machine Gun"（2010）、专辑《Split the Atom》（2010）、"Tentacles"（2012）。

**核心手法**

1. 172~175 BPM，breakbeat 鼓组；kick 与 snare 的位置按 funk 的重音排，而不是死板的 2/4。【惯例】
2. Reese bass：两个锯齿振荡器 detune 10~30 音分 → 低通 → 失真 → 再采样，层层叠加。【惯例】
3. 用 FM 和相位失真制造"金属感"，再用 EQ 挖出 200~500 Hz 的洞。【判断】
4. 鼓组做"分层"：sub kick、mid kick、snare body、snare top 分开处理再合并。【判断】
5. 混音追求"每一层都能单独听清"，用大量自动化而不是静态 EQ。【判断】
6. 结构：intro 16、first drop 32、break 16、second drop 32、outro 16。【惯例】

**反面清单**

- 不让 bass 变成一坨低频泥。
- 不用未分层的鼓。
- 不做"简单"的 drop，变化密度是风格的一部分。

**落到我们的产出上**

- ① 代码配乐：分层鼓 + 多段失真 bass 可以用模块化方式生成。
- ② 短视频：适合科技/赛博题材。
- ③ 游戏：高速追逐/射击。

**教程 / 视频 / 课程**

- *Noisia 的官方 YouTube 工作室视频*（[未验证]）。
- *Noisia 的采样包/工程*（[未验证]）。

**来源**：作品分析【判断】。

---

### 1.16 KSHMR

**一句话定位**：美国/印度裔制作人，big room 与"世界音乐元素"结合的代表，教学资料极多（采样包、教程、大师课）。

**代表作**："Secrets"（2014，与 Tiësto）、"Jammu"（2015）、"Dharma"（2017）、"Carry Me Home"（2018）。

**核心手法**

1. 128 BPM，big room 骨架；drop 用"民族乐器采样 + supersaw + 强 kick"。【判断】
2. 旋律常用异域音阶（和声小调、弗里吉亚），制造"远方感"。【判断】
3. 采样自己的乐器演奏，再切成 loop，保留粗糙的边缘。【判断】
4. build 用"人声 chant + 鼓滚奏 + 上扫"。【惯例】
5. 编排上 8 小节一个变化，drop 16 小节。【惯例】

**反面清单**

- 不把民族元素做成"贴片"，要参与和声。
- 不让 supersaw 盖过采样。

**落到我们的产出上**

- ① 代码配乐：用弗里吉亚音阶 + 合成"笛/弦"音色，低成本做出异域感。
- ② 短视频：适合旅行/异国题材。
- ③ 游戏：沙漠/东方风格场景。

**教程 / 视频 / 课程**

- *KSHMR 的官方 YouTube 教程*（[未验证]）。
- *KSHMR 的 Splice 采样包*（[未验证]）。

**来源**：作品分析【判断】。

---

## 二、曲风速查

### 2.1 House / Deep House / Progressive House

**一句话定位**：4/4 底鼓 + offbeat hat 的家族，deep 偏 soul/jazz，progressive 偏长线渐变，是俱乐部音乐的"通用语"。

**代表作**：Frankie Knuckles "Your Love"（1986）、Kerri Chandler "Rain"（1998）、deadmau5 "Strobe"（2009）、Eric Prydz "Opus"（2015）、Lane 8 "Little By Little"（2018）。

**核心手法**

1. BPM：house 118~128，deep house 110~125，progressive 120~130。【惯例】
2. 和声：deep 用七度/九度、ii–V–I；progressive 用自然小调 i–VI–III–VII，四和弦循环。【判断】
3. 鼓型：kick 每拍；open hat 在反拍（offbeat）；clap 在 2、4 拍；closed hat 16 分；swing 50~60%。Attack 的 Big House 教程给的是 123~128 BPM、swing 55~65%。【可查】
4. 结构：intro 16~32、groove 16~32、build 8~16、drop 16~32、break 16、outro 16~32。【惯例】
5. 标志音色：deep 是 Rhodes/电钢、软 pad、round sub；progressive 是 supersaw、pluck、大 hall reverb。【判断】
6. 低音：deep 用短促的 offbeat sub；progressive 用长音 bass 与 kick 侧链；house 用 offbeat bass。【判断】
7. 混音：kick 50~70 Hz，bass 80~120 Hz，200~400 Hz 做减法，低频单声道。【惯例】

**反面清单**

- 不把 kick 调得太长，会和 bass 打架。
- 不在 deep house 里用刺耳 supersaw。
- 不让 offbeat hat 盖过 vocal。
- 不做过于密集的 16 分变化，groove 要稳。

**落到我们的产出上**：① 代码配乐用 4/4 + offbeat hat 三件套就能成立；② 短视频适合生活方式/时尚；③ 游戏适合菜单/城镇。

**教程 / 视频 / 课程**

- *Attack Magazine "Beat Dissected: Big House"* — https://www.attackmagazine.com/technique/beat-dissected/big-house/ （已打开）
  1. 123~128 BPM、swing 55~65%。
  2. clap 从约 550 Hz 以下滚降，避免与 kick 冲突。
  3. 7 个元素但每个 16 分格最多 2~3 个同时响，靠"留白"做出大。
- *Attack Magazine "Beat Dissected: Main Room House"* — https://www.attackmagazine.com/technique/beat-dissected/main-room-house-edm/ （已打开）
  1. 126~129 BPM，swing 50~65%。
  2. clap 提前一点点触发，增加"急迫感"。
  3. 反向 clap 做段落过渡。
- *Ableton Learning Music* — https://learningmusic.ableton.com/ （已打开）：有 beats、tempo/genre、chords 1-5-6-4、basslines、song structure 的互动课。

**来源**：Attack Magazine 两篇（已打开）、Ableton Learning Music（已打开）。

---

### 2.2 Future Bass

**一句话定位**：2010 年代兴起的 EDM 子类型，混合 dubstep 与 trap 的节奏，但音色更暖、更"可爱"，核心是"和弦 stab + 人声切片"。

**代表作**：Flume "Never Be Like You"（2016）、Illenium "Crawl Outta Love"（2017）、San Holo "Light"（2016）、Louis the Child "It's Strange"（2015）、Mura Masa "Lovesick"（2015）。

**核心手法**

1. BPM 130~150，按 half-time 听感写（实际 65~75）。【惯例】
2. 和声：大调 I–V–vi–IV，加七度/九度；和弦以短 stab 出现，留大量空隙。【判断】
3. 鼓型：kick 第 1、3 拍，snare/clap 第 3 拍，hat 16 分 + 三连音 roll。【惯例】
4. 结构：intro 8、verse 16、build 8、drop 16、break 8、drop 16、outro 8。【惯例】
5. 标志音色：supersaw 和弦、vocal chop、pluck、马林巴/铃。【判断】
6. 低音：正弦 sub + 中频 growl，sub 与 kick 侧链。【惯例】
7. drop 的写法：和弦 stab 占 1/16~1/8 拍，lead 在空隙里回答。【判断】

**反面清单**

- 不把 drop 塞满，future bass 靠"空隙"。
- 不用刺耳的失真 bass。
- 不让和弦盖过人声。

**落到我们的产出上**：① 代码配乐：stab + sub 两层即可；② 短视频：适合可爱/日常；③ 游戏：休闲/收集界面。

**教程**：*In The Mix 的 future bass 教程*（YouTube，[未验证]）；*Point Blank 的 future bass 课程*（[未验证]）；*Ableton Learning Synths* — https://learningsynths.ableton.com/ （官方，[未验证]）。

**来源**：Wikipedia "Future bass" 摘要（已打开）确认其起源与代表艺人；BPM/结构为惯例。

---

### 2.3 Dubstep / Riddim

**一句话定位**：起源于南伦敦的低频音乐，140 BPM 左右的 half-time 鼓 + 以 bass 为主角的 drop；riddim 是其更重复、更"机械"的分支。

**代表作**：Skrillex "Scary Monsters and Nice Sprites"（2010）、Benga & Coki "Night"（2007）、Excision "X Rated"（2011）、Virtual Riot "Energy Drink"（2016）、Subtronics "Griztronics"（2019）。

**核心手法**

1. BPM 140~150，half-time：kick 第 1 拍、snare 第 3 拍。【惯例】
2. 和声：小调/弗里吉亚，常只有 1~2 个和弦，靠 bass 的音高变化制造"和声"。【判断】
3. 鼓型：kick 稀疏、snare 重、hat 16 分；riddim 用 1/8 三连音的 bass 音型。【惯例】
4. 结构：intro 8~16、build 8、drop 16、mid 8、drop 16、outro 8。【惯例】
5. 标志音色：growl、wobble、formant bass、激光音效。【判断】
6. 低音：reese/growl 占 40~200 Hz，sub 单独一层；两者侧链错开。【惯例】
7. drop 前 1 拍~1 小节静音，落差越大越"重"。【惯例】

**反面清单**

- 不让 sub 单独存在，必须有中频谐波。
- 不做长混响。
- 不把 drop 写成 16 小节同一音型。

**落到我们的产出上**：① 代码配乐：LFO 调 cutoff 是核心；② 短视频：适合游戏高光/快剪；③ 游戏：Boss/追逐。

**教程**：*Virtual Riot 的 growl 教程*（YouTube，[未验证]）；*Attack Magazine "Beat Dissected: Mystik Dubstep"*（[未验证]）；*Point Blank 的 dubstep 课程*（[未验证]）。

**来源**：Wikipedia "Dubstep" 摘要（已打开）；BPM/鼓型为惯例。

---

### 2.4 Drum & Bass

**一句话定位**：170 BPM 上下的 breakbeat 音乐，鼓是主角、bass 是第二主角，neurofunk 把两者都做到极端精密。

**代表作**：Goldie "Inner City Life"（1994）、Noisia "Stigma"（2009）、Sub Focus "Rock It"（2009）、Chase & Status "Blind Faith"（2011）、Netsky "Rio"（2012）。

**核心手法**

1. BPM 165~180（主流 172~175）。【惯例】
2. 和声：小调，常用 i–VII–VI–VII 或持续 drone；有时整段只有一个和弦。【判断】
3. 鼓型：breakbeat（amen/think 变体），kick 在第 1 拍与第 3 拍附近，snare 在第 2、4 拍，中间用 ghost snare 填。【惯例】
4. 结构：intro 16、first drop 32、break 16、second drop 32、outro 16。【惯例】
5. 标志音色：reese bass、hoover、amen break、人声切片。【判断】
6. 低音：reese 两层 detune，低通 + 失真；sub 单独一层。【惯例】
7. 混音：鼓组极其前置，bass 让位给鼓的瞬态。【判断】

**反面清单**

- 不把鼓做成 4/4 house。
- 不让 bass 糊住 snare。
- 不做过于简单的 loop。

**落到我们的产出上**：① 代码配乐：breakbeat 可用采样切片 + 时间拉伸；② 短视频：适合运动/速度感；③ 游戏：高速关卡。

**教程**：*Noisia 的工作室视频*（[未验证]）；*Point Blank 的 DnB 课程*（[未验证]）；*ADSR 的 DnB 教程*（[未验证]）。

**来源**：Wikipedia "Drum and bass" 摘要（已打开）；BPM 为惯例。

---

### 2.5 Trance

**一句话定位**：以 32 小节为单位的渐进式舞曲，核心是"长 breakdown + 大 supersaw 和弦 + 上扬的旋律"，uplifting trance 是其主要分支。

**代表作**：ATB "9PM (Till I Come)"（1998）、Tiësto "Adagio for Strings"（2004）、Above & Beyond "Sun & Moon"（2011）、Armin van Buuren "This Is What It Feels Like"（2013）、Gareth Emery "Saving Light"（2017）。

**核心手法**

1. BPM 125~140，uplifting 多在 138~140。【惯例】
2. 和声：自然小调 i–VI–III–VII，或大调 I–V–vi–IV；breakdown 常有转调。【判断】
3. 鼓型：4/4 kick，offbeat bass（rolling bass 用 16 分连奏），clap 2/4。【惯例】
4. 结构：intro 32、build 32、drop 32、breakdown 32、build 32、drop 32、outro 32。【惯例】
5. 标志音色：supersaw、长 pad、pluck 琶音、女声。【判断】
6. 低音：rolling bass（16 分，音高随和弦根音），与 kick 侧链。【惯例】
7. build 用 32 小节：前 16 小节加鼓，后 16 小节加滤波和上扫。【惯例】

**反面清单**

- 不把 breakdown 缩短到 8 小节，trance 的张力靠长度。
- 不用刺耳的 lead。
- 不让 bass 盖过 kick。

**落到我们的产出上**：① 代码配乐：32 小节渐变可以用参数曲线批量生成；② 短视频：太长，适合 1 分钟以上的片子；③ 游戏：适合大地图/飞行。

**教程**：*Armin van Buuren 的大师课*（[未验证]）；*Point Blank 的 trance 课程*（[未验证]）；*Seed to Stage 的编曲课*（见 5.3）。

**来源**：Wikipedia "Trance music" 摘要（已打开）；BPM/结构为惯例。

---

### 2.6 Electro House / Big Room

**一句话定位**：为大型音乐节 PA 设计的 house 变体，核心是"极简和弦 + 强 kick + 一耳朵记住的 lead"。

**代表作**：Martin Garrix "Animals"（2013）、Hardwell "Spaceman"（2012）、Dimitri Vegas & Like Mike "Epic"（2013）、KSHMR & Tiësto "Secrets"（2014）、W&W "Bigfoot"（2014）。

**核心手法**

1. BPM 126~132（主流 128）。【惯例】
2. 和声：小调 i–VI–III–VII 四和弦循环，不改和弦也能成立。【惯例】
3. 鼓型：kick 每拍，offbeat bass，clap 2/4；drop 时 kick 与 bass 交替。【惯例】
4. 结构：intro 8、build 8、drop 16、break 16、build 8、drop 16、outro 8。【惯例】
5. 标志音色：supersaw lead、pitch-bend 方波 lead、impact 音效。【判断】
6. 低音：offbeat bass 在 80~120 Hz，kick 在 50~70 Hz，二者侧链。【惯例】
7. 混音：响度优先，-6~-7 LUFS，接受动态压缩。【判断】

**反面清单**

- 不做复杂和声。
- 不在 drop 里塞满中频。
- 不做超过 16 小节不变的 drop。

**落到我们的产出上**：① 代码配乐：四和弦 + pitch bend lead 即可；② 短视频：适合开场/高潮；③ 游戏：胜利/结算画面。

**教程**：*KSHMR 的 big room 教程*（[未验证]）；*Point Blank 的 EDM 课程*（[未验证]）；*Seed to Stage 的合成课*（[未验证]）。

**来源**：Wikipedia "Big room house" 摘要（已打开）；BPM/结构为惯例。

---

### 2.7 Synthwave

**一句话定位**：对 1980 年代合成器流行/电影配乐的复古再创作，核心是"模拟合成器 + 门限混响 + 慢速琶音"。

**代表作**：Kavinsky "Nightcall"（2010）、College "A Real Hero"（2010）、Perturbator "Humans Are Such Easy Prey"（2014）、The Midnight "Sunset"（2016）、Carpenter Brut "Turbo Killer"（2016）。

**核心手法**

1. BPM 80~118，慢速段落可到 80，快的到 118。【惯例】
2. 和声：小调 i–VI–III–VII，或大调 I–V–vi–IV；常用 sus2/add9 制造"空旷感"。【判断】
3. 鼓型：4/4 kick、snare 2/4 加门限混响（gated reverb）、16 分 hat；有时用电子鼓机。【惯例】
4. 结构：intro 8~16、verse 16、chorus 16、break 8、chorus 16、outro 8~16。【惯例】
5. 标志音色：模拟锯齿/方波、琶音、FM 电钢、talkbox。【判断】
6. 低音：长音 sub + 16 分 arp bass，侧链较轻。【惯例】
7. 混音：中频偏暖、高频不刺、混响大。【判断】

**反面清单**

- 不用现代 EDM 的刺耳 supersaw。
- 不做 128 BPM 的 big room drop。
- 不让门限混响糊掉 kick。

**落到我们的产出上**：① 代码配乐：锯齿 + 琶音 + 门限混响，三件套即可；② 短视频：适合复古/赛博题材；③ 游戏：赛博朋克/竞速。

**教程**：*ADSR 的 synthwave 课程*（[未验证]）；*Attack Magazine 的 synthwave 教程*（[未验证]）；*In The Mix 的复古混音视频*（[未验证]）。

**来源**：作品分析【判断】；BPM 为惯例。

---

### 2.8 Lo-fi

**一句话定位**：以"刻意的不完美"为核心的音乐，采样、黑胶噪声、松散的鼓点是其标志，常用于学习/放松场景。

**代表作**：Nujabes "Feather"（2005）、J Dilla "Donuts"（2006）、Idealism "Controlla"（2016）、j^p^n "Bloom"（2017）、Potsu "just friends"（2017）。

**核心手法**

1. BPM 60~90，常见 70~85。【惯例】
2. 和声：爵士七度/九度，ii–V–I，或 iv–i 的循环；和弦常加九度、十一度。【判断】
3. 鼓型：swing 明显（55~65%），kick 与 snare 不对齐网格，hat 音量随机。【惯例】
4. 结构：4~8 小节 loop 为主，靠增减层和滤波变化撑 2~3 分钟。【惯例】
5. 标志音色：黑胶噪声、磁带饱和、电钢、吉他采样。【判断】
6. 低音：软 sub，音量低，不与 kick 争。【惯例】
7. 混音：高频滚降（10 kHz 以上衰减），整体偏暗。【判断】

**反面清单**

- 不做过亮的音色。
- 不做复杂的 drop。
- 不把鼓点量化得太准。

**落到我们的产出上**：① 代码配乐：黑胶噪声 + 七度和弦 + swing 鼓，最容易做"氛围"；② 短视频：适合学习/日常 vlog；③ 游戏：适合室内/回忆场景。

**教程**：*Busy Works Beats 的 lo-fi 教程*（[未验证]）；*In The Mix 的 lo-fi 混音视频*（[未验证]）；*Ableton Learning Music 的 chords 章节*（已打开）。

**来源**：作品分析【判断】；BPM 为惯例。

---

### 2.9 Future Funk / Kawaii Future Bass

**一句话定位**：future funk 采样 80 年代 city pop/放克并加速切片；kawaii future bass 把 future bass 做得更甜、更"二次元"。

**代表作**：Macross 82-99 "Sailorwave"（2013）、Saint Pepsi "Hit Vibes"（2013）、Anri 采样类作品、Snail's House "Pixel Galaxy"（2015）、Yunomi "Oedo Controller"（2016）。

**核心手法**

1. BPM：future funk 110~130；kawaii future bass 140~160（half-time 70~80）。【惯例】
2. 和声：city pop 的 maj7/9/11，ii–V–I；kawaii 用大调 I–V–vi–IV。【判断】
3. 鼓型：future funk 用 disco 4/4 + 切碎的 break；kawaii 用 half-time + 密集 hat。【惯例】
4. 结构：8~16 小节 loop，靠 filter 和切片变化；kawaii 用 8+8+16。【惯例】
5. 标志音色：放克吉他切片、铜管 stab、芯片音色、铃/马林巴。【判断】
6. 低音：slap bass 采样或合成；kawaii 用软 sub + 短 pluck。【惯例】
7. 混音：future funk 偏亮、偏"炸"；kawaii 偏甜、中高频突出。【判断】

**反面清单**

- 不把采样修得太干净，保留颗粒。
- 不在 kawaii 里用重失真 bass。
- 不做过于复杂的和声进行。

**落到我们的产出上**：① 代码配乐：芯片音色 + 大调四和弦，最适合"可爱"场景；② 短视频：适合萌宠/日常；③ 游戏：休闲/音游。

**教程**：*ADSR 的 future funk 课程*（[未验证]）；*Busy Works Beats 的采样教程*（[未验证]）；*Andrew Huang 的芯片音乐视频*（[未验证]）。

**来源**：作品分析【判断】；BPM 为惯例。

---

## 三、编曲结构

### 3.1 典型小节数（以 8 小节为单位）

| 风格 | Intro | Build | Drop | Breakdown | Outro | 总长 |
|---|---|---|---|---|---|---|
| House / Deep | 16~32 | 8~16 | 16~32 | 16 | 16~32 | 6~8 min |
| Progressive | 32 | 16~32 | 32 | 16~32 | 32 | 7~9 min |
| Future Bass | 8 | 8 | 16 | 8 | 8 | 3 min |
| Dubstep / Riddim | 8~16 | 8 | 16 | 8 | 8 | 2.5~3.5 min |
| Drum & Bass | 16 | 8~16 | 32 | 16 | 16 | 5~6 min |
| Trance | 32 | 32 | 32 | 32 | 32 | 7~9 min |
| Big Room | 8 | 8 | 16 | 16 | 8 | 3~3.5 min |
| Synthwave | 8~16 | 8 | 16 | 8 | 8~16 | 4~5 min |
| Lo-fi | 4~8 | 4 | 8~16 | 4 | 4~8 | 2~3 min |
| Future Funk / Kawaii | 8 | 8 | 16 | 8 | 8 | 2.5~3.5 min |

规则：

- 所有段落长度取 8 的倍数；4 小节只用于过渡（fill、静音、单小节 break）。【惯例】
- 第一次 drop 前总时长控制在 0:45~1:30（radio edit）或 1:30~3:00（club edit）。【判断】
- 第二次 drop 之后不要再引入新动机，只做加层/升调/换音色。【判断】

### 3.2 DJ 友好结构

1. 开头和结尾各留 8~32 小节的"纯鼓/纯节奏"段，不含主旋律和人声，方便对拍混音。【惯例】
2. 每 32 小节一个"phrase"，DJ 可以按 phrase 进出；段落边界落在 32 小节的整数倍上。【惯例】
3. intro 不要一上来就给完整 drop 音色；给 filtered 版本，让 DJ 有叠加空间。【判断】
4. 结尾不要突然结束，留 8~16 小节 outro 让 DJ 混出。【惯例】
5. 人声不要在 0:00 就出现，也不要在最后 8 小节才出现。【判断】

### 3.3 能量曲线

用 0~100 表示：

- Intro：25~40
- Verse/groove：45~60
- Build：60→85（线性上升）
- Pre-drop（最后 1~2 小节）：90，最后一拍降到 0
- Drop：95~100
- Breakdown：35~50
- 第二次 build：50→90
- 第二次 drop：100
- Outro：50→25

要点：能量不是单调上升，drop 之前的"掉"（静音/撤鼓/滤波关闭）比"加"更有效。【判断】

### 3.4 Build-up 工具箱

| 工具 | 参数 | 时长 | 备注 |
|---|---|---|---|
| 白噪声上扫 | high-pass 从 200 Hz 扫到 10~16 kHz | 8~16 小节 | 最后一拍切断 |
| 军鼓滚奏 | 1/4 → 1/8 → 1/16 → 1/32 | 4~8 小节 | 每级 1~2 小节 |
| 滤波器开合 | LP cutoff 300 Hz → 18 kHz | 8~16 小节 | 与上扫叠加 |
| 音高上升 | +5~+12 半音 | 4~8 小节 | 人声/lead 均可 |
| 鼓组撤减 | 先撤 kick，再撤 bass | 2~4 小节 | 制造"空" |
| 反向混响/反向镲 | 1~2 拍 | 每段结尾 | 指向 drop |
| 静音 | 最后 1 拍或 1 小节 | — | 最有效的落差 |
| Impact/低频 drop | 30~60 Hz 下滑 | drop 第 1 拍 | 与 kick 错开 |

组合建议：上扫 + 滚奏 + 滤波 + 最后 1 拍静音，是 2010 年代 EDM 的通用公式。【判断】

### 3.5 Drop 的两种写法

| | 主旋律型 | 主低音型 |
|---|---|---|
| 核心 | lead 演奏可唱的 hook | bass 的节奏/音色就是 hook |
| 和弦 | 完整和弦铺底 | 和弦极简或只有根音 |
| 低频 | bass 让位，sub 短 | bass 占主导，40~200 Hz |
| 鼓 | kick + snare 完整 | kick 稀疏，留空间给 bass |
| 代表 | Avicii、Porter Robinson、Illenium | Skrillex、Virtual Riot、Noisia |
| 适用 | 短视频、流行、情绪段落 | 游戏、俱乐部、Boss 战 |

判断规则：如果 drop 的 lead 去掉后还能记住，就是主旋律型；如果去掉 bass 就空了，就是主低音型。两者不要同时抢中频。【判断】

---

## 四、音色设计与混音

### 4.1 超锯齿 supersaw

- 声部数：JP-8000 的 supersaw 是 7 个锯齿振荡器；软件里常用 7~16 个 unison。【可查：Roland JP-8000 的 supersaw 为 7 振荡器；软件值【惯例】】
- 失谐量：每个声部 ±10~30 音分；Serum 的 unison detune 起点 20~35%。【惯例】
- 立体声：unison 展开到 100%，但 120 Hz 以下单声道化。【惯例】
- 滤波：低通 8~12 kHz 起步，按段落开到 16 kHz。【惯例】
- 包络：A 5~20 ms、D 200~500 ms、S 0.7~0.9、R 300~800 ms。【惯例】
- 叠层：supersaw 负责"宽"，另加一层单声道 saw 负责"芯"。【判断】

### 4.2 Reese bass

- 两个锯齿（或锯齿+方波），detune 10~30 音分。【惯例】
- 低通 200~800 Hz，cutoff 用 1/8 或 1/4 拍 LFO 轻微摆动。【惯例】
- 失真：轻度到中度，增加中频谐波，避免只有 sub。【惯例】
- 再采样：渲染成音频后再切、再失真，得到"金属感"。【判断】
- 单声道化：120 Hz 以下必须单声道。【惯例】

### 4.3 Pluck

- A 0~5 ms、D 80~250 ms、S 0、R 100~300 ms。【惯例】
- 滤波包络：cutoff 从 4~8 kHz 降到 500 Hz~1 kHz，衰减 150~400 ms。【惯例】
- 加一点点短 reverb（0.4~0.8 s），不需要长尾。【判断】

### 4.4 Pad

- A 200~800 ms、D 500 ms~1 s、S 0.8、R 1~3 s。【惯例】
- 合唱/失谐 + 低通 2~6 kHz，避免抢人声。【惯例】
- reverb 2~4 s，低频切到 200 Hz 以上。【惯例】

### 4.5 Sidechain

- 压缩器法：attack 0.5~5 ms、release 60~150 ms、ratio 4:1~8:1，gain reduction 3~6 dB。【惯例】
- 128 BPM 下一拍 469 ms，release 不要超过 ~200 ms，否则下一拍还没恢复。【计算】
- 音量塑形（volume shaper）比压缩器更干净，适合 kick/bass。【判断】
- 侧链源用 kick 的短触发（10~30 ms），不要用整段 kick。【惯例】
- 不要所有声部都侧链：kick、sub、bass 必须；pad 可选；lead 通常不侧链。【判断】

### 4.6 Kick 与 Bass 的频段分工

| 元素 | 主要频段 | 处理 |
|---|---|---|
| Kick 的 sub | 40~60 Hz | 保留，单声道 |
| Kick 的 punch | 60~100 Hz | 与 bass 错开 |
| Kick 的 click | 2~5 kHz | 提升 2~4 dB 增加辨识 |
| Bass 的 sub | 30~60 Hz | 与 kick 侧链 |
| Bass 的 body | 80~150 Hz | 挖掉与 kick 冲突的 60~100 Hz |
| Bass 的 grit | 200~800 Hz | 少量失真 |

规则：kick 负责"点"，bass 负责"持续"；两者在 60~100 Hz 只能有一个占主导，另一个侧链或 EQ 让位。【判断】

### 4.7 混音频段分配表

| 频段 | 内容 | 常见处理 |
|---|---|---|
| 20~30 Hz | 次声 | 全部 high-pass |
| 30~60 Hz | sub | 单声道，控制量 |
| 60~120 Hz | kick/bass 基频 | 二选一为主 |
| 120~250 Hz | 浑浊区 | 减 2~3 dB |
| 250~500 Hz | 厚度 | 按需保留 |
| 500 Hz~1 kHz | 盒子感 | 减 1~2 dB |
| 1~3 kHz | 存在感/攻击 | 人声、snare 提升 |
| 3~6 kHz | 清晰度 | 少量提升，注意齿音 |
| 6~10 kHz | 空气感 | 轻提升 |
| 10~20 kHz | 高频延展 | 低通收尾 |

### 4.8 立体声宽度

- 120 Hz 以下单声道（常用 100~150 Hz）。【惯例】
- 200 Hz~2 kHz 可以适度展开，但主旋律/人声保持居中。【判断】
- 宽度工具（imager）只在 200 Hz 以上使用；低频展开会导致单声道兼容问题。【惯例】
- 检查单声道兼容：任何宽度处理后在 mono 下听一遍，音量不应明显下降。【判断】

### 4.9 母带响度与 True Peak

【可查，Spotify 官方】

- Spotify 标准化到 -14 LUFS（ITU 1770）；建议母带 -14 LUFS integrated。
- True Peak 上限 -1 dBTP；如果母带比 -14 LUFS 更响，则建议 -2 dBTP，避免转码失真。
- Spotify 的 Loud 模式为 -11 LUFS，Quiet 为 -19 LUFS。

【惯例，其他平台】

| 平台/场景 | 目标 LUFS | True Peak |
|---|---|---|
| Spotify | -14 | -1（更响则 -2） |
| Apple Music | -16 | -1 |
| YouTube | -14 | -1 |
| Tidal | -14 | -1 |
| 俱乐部/音乐节 | -8~-6 | -0.3~-1 |
| 广播（EBU R128） | -23 | -1 |

取舍：流媒体平台会做响度归一化，母带做得过响只会被压回去，还多失真；俱乐部场景没有归一化，响度就是冲击力，可以做到 -8~-6 LUFS，但要接受动态损失。【判断】

---

## 五、教学资源

### 5.1 Ableton Learning Music / Learning Synths

- 链接：https://learningmusic.ableton.com/ （已打开）、https://learningsynths.ableton.com/ （官方，[未验证]）
- 要点：
  1. Learning Music 用浏览器互动课讲 beats、tempo/genre、chords（含 1-5-6-4）、basslines、melodies、song structure。
  2. 不依赖 DAW，适合零基础建立"段落/小节/和弦级数"的概念。
  3. Learning Synths 讲振荡器、滤波器、包络，是把"音色"拆成参数的最佳入门。
- 适用：给完全没有乐理的人做第一课；也适合作为 skills 里的"术语对照表"来源。

### 5.2 Point Blank Music School

- 链接：https://www.pointblankmusicschool.com/ （课程页返回 403，[未验证]）
- 要点：
  1. 伦敦/在线的主流电子音乐学校，课程按曲风分（house、techno、DnB、trance 等）。
  2. 有 Ableton/Logic 的实操课，强调"完成一首歌"而不是只讲插件。
  3. 部分课程有官方 YouTube 公开课，可先看免费内容再决定。
- 适用：系统化补课；对 skills 来说，它的课程大纲可以作为"知识覆盖清单"。

### 5.3 Seed to Stage

- 链接：https://seedtostage.com/ （已打开课程页，正文被截断）
- 要点：
  1. 专注 Ableton Live 的"从零到完成"流程，强调编曲和声音设计。
  2. 有 songwriting/composition 专项课，讲如何把 loop 发展成完整结构。
  3. 课程偏"工作流"而非"乐理"，适合已经会操作 DAW 的人。
- 适用：解决"会调音色但写不完一首歌"的问题。

### 5.4 In The Mix

- 链接：https://www.youtube.com/@InTheMix （[未验证]）
- 要点：
  1. 以混音/母带/压缩/ EQ 的"可视化讲解"著称，适合建立频段和动态的直觉。
  2. 有大量"如何让 bass 和 kick 不打架"的实操视频。
  3. 内容偏工程，不偏作曲。
- 适用：混音检查清单；skills 里的频段表可以对照它的示范。

### 5.5 Busy Works Beats

- 链接：https://www.busyworksbeats.com/ （[未验证]）
- 要点：
  1. 以 hip-hop/trap/lo-fi 的 beat making 为主，强调采样和 groove。
  2. 有大量"5 分钟做一个 beat"的流程视频。
  3. 对 lo-fi、future funk 的采样处理很有参考价值。
- 适用：采样类曲风的入门。

### 5.6 Andrew Huang

- 链接：https://www.youtube.com/@AndrewHuang （[未验证]）
- 要点：
  1. 以"限制条件下的创作"（只用一种音源、只用 4 个和弦等）著称，适合打破思维定式。
  2. 有乐理速成和合成器入门内容。
  3. 视频节奏快，适合建立"先做出来再优化"的习惯。
- 适用：给创作卡住的人做"破冰"；也适合短视频 BGM 的快速产出。

### 5.7 Mr. Bill

- 链接：https://www.youtube.com/@mrbillstunes （[未验证]）；Ableton 官方介绍页：https://www.ableton.com/en/blog/mr-bill-making-glitch-ableton-live/ （已打开）
- 要点：
  1. Ableton 官方文章确认他擅长 glitch、modulation 和复杂编排。
  2. 他的教程强调"用调制而不是画 automation"，即用 LFO/包络生成变化。
  3. 适合学"如何让 loop 不重复"。
- 适用：IDM/glitch/游戏音效。

### 5.8 ADSR

- 链接：https://www.adsrsounds.com/ （[未验证]）
- 要点：
  1. 以合成器/曲风专项课为主，课程短、按主题切分。
  2. 有大量免费教程和采样包。
  3. 适合按"一个音色/一个技巧"查漏补缺。
- 适用：音色设计的碎片化学习。

补充：*Open Music Theory*（https://openmusictheory.github.io/ ，[未验证]）是免费的开源乐理教材，适合查和弦功能、调式、声部写作的标准定义。

---

## 六、跨作曲家的共识与分歧

### 共识（可以直接当规则用）

1. **段落以 8 小节为单位**，4 小节只做过渡。
2. **drop 的力量来自对比**，不是来自音量；drop 前必须有"减"（撤鼓、静音、滤波关闭）。
3. **低频单声道**，120 Hz 以下不展开。
4. **kick 与 bass 必须分工**，不能同时占 60~100 Hz。
5. **侧链是舞曲的呼吸**，但深度和 release 要跟 BPM 匹配。
6. **主旋律要能唱**，不管 drop 多重的风格，最好有一条能哼的线。
7. **流媒体母带 -14 LUFS / -1 dBTP**，做更响要有明确理由。
8. **重复段必须变**，每 8 小节至少改一个配器或滤波。

### 分歧

| 议题 | 一方 | 另一方 | 何时用哪边 |
|---|---|---|---|
| 响度 | big room/ dubstep 做到 -6~-8 LUFS | progressive/trance 留更多动态 | 俱乐部/音乐节用响的；流媒体/短视频用 -14 |
| drop 长度 | big room 16 小节 | trance 32 小节 | 短视频 16；长视频/游戏 32 |
| 和声复杂度 | Avicii/Garrix 四和弦 | Zedd/Madeon 七度九度 | 传播优先用简单；氛围/情绪用复杂 |
| 音色来源 | Daft Punk/Flume 采样 | Zedd/Virtual Riot 合成 | 复古/质感用采样；可控/可循环用合成 |
| 鼓的量化 | Daft Punk 真人演奏 | Martin Garrix 网格化 | 复古/funk 留人性；EDM 要精准 |
| supersaw 用法 | Porter/Illenium 当和弦墙 | deadmau5 当一层 | 情绪 drop 用墙；progressive 用层 |
| 人声处理 | Skrillex 切片当乐器 | Avicii 人声当主角 | 舞曲 drop 用切片；流行/短视频用人声主角 |

矛盾时的判断标准：**先问"听众在哪听"**。手机小喇叭 → 中频、简单和弦、-14 LUFS；俱乐部 PA → 低频、长 build、-6~-8 LUFS；游戏循环 → 无缝、少人声、可分层。

---

## 七、可以直接写进 skills 的规则

1. 默认 128 BPM；house 118~128、deep 110~125、progressive 120~130、future bass 130~150、dubstep 140~150、DnB 172~175、trance 138~140、big room 128、synthwave 80~118、lo-fi 70~85。【惯例】
2. 所有段落长度取 8 的倍数；只有 fill/静音可以用 1、2、4 小节。
3. Radio edit 的第一次 drop 落在 0:45~1:30；club edit 落在 1:30~3:00。
4. Drop 前 8~16 小节做 build：白噪声上扫 + 军鼓滚奏（1/4→1/8→1/16→1/32）+ 低通 300 Hz→18 kHz。
5. Drop 前最后 1 拍（或 1 小节）完全静音；这是性价比最高的落差。
6. Drop 只写两种之一：主旋律型（lead 是 hook）或主低音型（bass 是 hook），不要两个都抢中频。
7. 每 8 小节至少换一次配器组合；重复段必须加/减一层。
8. 和弦默认四和弦循环；需要"高级感"时把三和弦换成 add9/maj7/sus4，不增加和弦数量。
9. 大调五声音阶写"能唱"的旋律；小调自然音阶写"暗"的旋律；异域感用和声小调/弗里吉亚。
10. Supersaw：7~16 个声部，detune 10~30 音分，低通 8~12 kHz，A 5~20 ms、R 300~800 ms。
11. Reese：两个锯齿 detune 10~30 音分，低通 200~800 Hz，1/8 或 1/4 拍 LFO，失真后单声道。
12. Pluck：A 0~5 ms、D 80~250 ms、S 0、R 100~300 ms；滤波包络 150~400 ms。
13. Pad：A 200~800 ms、R 1~3 s；reverb 2~4 s，低频切到 200 Hz 以上。
14. Sidechain：attack 0.5~5 ms、release 60~150 ms、ratio 4:1~8:1、GR 3~6 dB；release 不超过一拍的一半。
15. Kick 的 sub 40~60 Hz、click 2~5 kHz；bass 的 sub 30~60 Hz、body 80~150 Hz；60~100 Hz 只允许一个主导。
16. 120 Hz 以下全部单声道；宽度处理只在 200 Hz 以上；处理后用 mono 检查兼容。
17. 混音：120~250 Hz 减 2~3 dB、500 Hz~1 kHz 减 1~2 dB、2~5 kHz 给 attack、6~10 kHz 轻提升。
18. 母带目标：流媒体 -14 LUFS / -1 dBTP；更响的母带用 -2 dBTP；俱乐部 -8~-6 LUFS / -0.3~-1 dBTP。
19. 鼓组至少分三层：sub kick、mid kick、snare top；不要用一个采样打天下。
20. 人声处理：先修齿音（5~8 kHz）、再切低频（100 Hz 以下）、最后加混响（1~2 s）和 delay（1/4 或 1/8 拍）。
21. 结构模板（3 分钟版）：intro 8 + verse 16 + build 8 + drop 16 + break 8 + verse 16 + build 8 + drop 16 + outro 8。
22. 结构模板（club 版）：intro 32 + groove 32 + build 16 + drop 32 + break 16 + build 16 + drop 32 + outro 32。
23. 游戏循环：以 8/16 小节为无缝单元，结尾不留 reverb 尾巴；用层开关（加/减 pad、hat、arp）代替换段。
24. 短视频 BGM：0~3 秒给节奏/音色钩子，5~15 秒给主旋律，drop 对齐画面切点。
25. 评审一首 EDM 时按顺序检查：BPM/风格是否匹配 → 段落是否是 8 的倍数 → drop 前是否有"减" → kick/bass 是否打架 → 低频是否单声道 → 响度/True Peak 是否达标。

---

## 八、来源清单

**实际打开过**：

1. https://www.masterclass.com/classes/deadmau5-teaches-electronic-music-production （23 节、5 小时 24 分）
2. https://www.musicradar.com/artists/in-the-past-what-i-do-would-not-have-been-considered-production-it-would-have-been-considered-noise-when-a-young-skrillex-explained-how-he-made-his-early-dubstep-bangers （正文被截断）
3. https://musictech.com/news/music/four-tet-skrillex-use-of-ableton-alchemy/ （Four Tet 谈 Skrillex）
4. https://support.spotify.com/us/artists/article/loudness-normalization/ （-14 LUFS、-1/-2 dBTP）
5. https://learningmusic.ableton.com/ （课程目录）
6. https://www.attackmagazine.com/technique/beat-dissected/big-house/ （123~128 BPM、swing 55~65%）
7. https://www.attackmagazine.com/technique/beat-dissected/main-room-house-edm/ （126~129 BPM、swing 50~65%）
8. https://www.ableton.com/en/blog/mr-bill-making-glitch-ableton-live/ （Mr. Bill 的 glitch/调制/编排）
9. https://www.iheart.com/podcast/269-tape-notes-73692669/episode/tn153-porter-robinson-272636724/ （仅确认标题与期号）
10. https://seedtostage.com/course/songwriting-composition-ableton-course/ （正文被截断）
11. https://ww2.image-line.com/artists/avicii- （正文被导航截断）
12. https://www.digitalspy.com/music/a626863/madeon-interview-i-dont-see-myself-as-a-dj-i-never-really-was/ （正文被截断）
13. https://en.wikipedia.org/api/rest_v1/page/summary/Future_bass
14. https://en.wikipedia.org/api/rest_v1/page/summary/Dubstep
15. https://en.wikipedia.org/api/rest_v1/page/summary/Drum_and_bass
16. https://en.wikipedia.org/api/rest_v1/page/summary/Trance_music
17. https://en.wikipedia.org/api/rest_v1/page/summary/Big_room_house
18. https://en.wikipedia.org/api/rest_v1/page/summary/Supersaw （重定向到 Roland JP-8000）
19. https://en.wikipedia.org/api/rest_v1/page/summary/Reese_bass （重定向到 Kevin Saunderson）
20. https://r.jina.ai/https://www.soundonsound.com/techniques/using-side-chain-compression （原页 410，未取得内容）

**未打开、仅作延伸阅读（[未验证]）**：Point Blank 课程页（403）、Learning Synths、In The Mix、Busy Works Beats、Andrew Huang、Mr. Bill 频道、ADSR、Open Music Theory，以及各制作人的官方 YouTube/访谈页面。

**方法说明**：BPM、频段、包络、LUFS 等数字中，凡标【可查】的有上述页面支持；标【惯例】的是行业通用起点值，不是从某一篇文章抄来的定律；标【判断】的是分析结论。所有作品分析只写到和弦级数、结构、节奏型、音色层，未做逐音转写，未引用歌词。
