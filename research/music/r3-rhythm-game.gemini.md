# 调研 M3：音游作曲家 · Hard Dance（HDM）· J-core

---

## 一、音游作曲家

### 1. Camellia（かめりあ）

1. **一句话定位**：日本高密度电子乐与音游 Boss 曲代表人物，以在 REAPER 中手工编写超高速、多风格急转的“信息量爆炸型”曲目闻名。
2. **代表作**：
   - *Exit This Earth's Atmosphere*（2015，BPM 170）
   - *GHOST*（2016，BPM 220）
   - *Spin Eternally*（2021，BPM 222）
   - *PLANET//SHAPER*（专辑，2015）
3. **核心手法**：
   - **高速半速切换**：主速常设 170~222 BPM（Speedcore/Extratone 段落可达 300+ BPM），在 16 小节 Drop 中第 9 小节切入 Half-time Dubstep（体感 110 BPM）再拉回全速，制造巨大速度反差。
   - **多风格 8~16 小节高速拼接**：一首 2 分钟曲目内串联 Electro/Complextro、Hardcore、DnB、Chiptune、Jazz 过门，每 8 小节至少更换 1 组主节奏型或主音色。
   - **鼠标逐音符显微编排**：主力 DAW 为 REAPER，习惯用鼠标在 Piano Roll 精细编辑 1/16~1/32 碎拍、复合拍号（5/4、7/8）与阶梯式琶音，而非依赖键盘实录。
   - **采样器驱动鼓组**：鼓组常用 Vember Audio `shortcircuit` 等采样器以 MIDI 触发，便于在高速段精准控制每颗 Kick/Snare 的音高包络与截断时长。
   - **高密度 Supersaw + Chiptune 叠加**：以 Serum / MASSIVE / Sylenth1 构建 7~9 声部失谐 Supersaw 铺底，上方叠加方波/脉冲波 8-bit 高音琶音提升高频切割感。
   - **强瞬态与空拍落差**：Build-up 末 1~2 拍常做完全静音或单声道 Lo-fi 过滤，再以干脆的 Gabber Kick 或 Neuro Bass 瞬态轰入。
4. **反面清单**：
   - 避免连续 16 小节以上使用完全相同的鼓点 Loop 不做 Fill 或音色替换。
   - 避免把低频混响留在 150 Hz 以下导致 200+ BPM 段落发糊。
   - 避免缺乏中高频瞬态锚点的纯氛围长铺垫占用音游前 15 秒。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：每 4~8 小节用代码切换一次鼓组 Pattern（如 4/4 转 Half-time），在方波主旋律上叠加短 Decay（30~60 ms）的 16 分琶音层模拟其信息密度。
   - **② 短视频/宣传片 BGM**：截取 16 小节（约 18~22 秒）做“静默/Lo-fi 过渡 → 1 拍留白 → 高能 Drop”，适合快剪卡点。
   - **③ 游戏/音游音乐**：作为终局 Boss 曲模板，采用 190~220 BPM + 变拍/半速反转结构，确保每个风格转折点有 1~2 拍预提示音。
6. **教程 / 视频 / 课程**：
   - *BEAT seeker with KOMPLETE 13（kors k × かめりあ × Hommarju 对谈与 DAW 工程解析）* — https://www.soundhouse.co.jp/material/line-campaign/dtm-special/ （来源：Soundhouse 官方专题页）
     - 展示 KOMPLETE / MASSIVE X 在高速舞曲中的音色设计流程。
     - 对比三位创作者的 DAW 轨道整理与音压管理思路。
     - 说明如何在高音数下用 EQ/侧链保住主旋律穿透力。
   - *『EDPクリエイターズ・ブック』音ゲー・トラック・メイク術* — https://www.rittor-music.co.jp/product/detail/3116243008/ （来源：Rittor Music 出版物官方页）
     - 详解 REAPER 轻量工作流与 `shortcircuit` 采样器鼓组触发技巧。
     - 说明鼠标精修 MIDI 切分与超高速变速轨的建立方式。
     - 分享如何在音游限定 2 分钟内压缩起承转合。
   - *Camellia Official Megalovania Remix 10M Breakdown* — https://cametek.jp `[具体视频直链未验证]` （来源：作者官方频道公开企划简介）
     - 展示 Complextro/J-core 碎拍切片的轨道排列。
     - 演示高 BPM 段落中 Chiptune 与现代 Bass 的频段分工。
     - 拆解多层 Risers 与瞬态留白的 Drop 衔接方法。
7. **来源**：
   - https://cametek.jp
   - https://www.soundhouse.co.jp/material/line-campaign/dtm-special/
   - https://www.rittor-music.co.jp/product/detail/3116243008/
   - pia.jp / dtmboard.com / tunecore.co.jp 检索结果 `[具体内页 URL 未验证]`

---

### 2. t+pazolite

1. **一句话定位**：日本 Speedcore / Hardcore / Denpa 音游核心作曲家，C.H.S 主理人、HARDCORE TANO*C 主力，擅长以密集人声切片与高频转折制造停不下来的律动。
2. **代表作**：
   - *Oshama Scramble!*（2015，BPM 190）
   - *Calamity Fortune*（2013，BPM 200）
   - *Tempestissimo*（2020，BPM 231）
   - *Cheatreal*（2013，BPM 200）
3. **核心手法**：
   - **高速骨架（180~231+ BPM）与瞬间风格跳转**：使用 Steinberg Cubase，常在 4~8 小节内于 Happy Hardcore、Jazz/Swing、Chiptune、Speedcore 间急转，拒绝单一情绪铺陈。
   - **高频人声切片（Vocal Chops）作打击乐**：将短语音素材切成 1/8~1/16 音符，配合音高自动化（+5/+7/+12 半音）与 Glitch 重复，充当音游中极易辨识的点击锚点。
   - **重度失真 909 Kick 串联**：利用 Waveshaper / Bitcrusher / 削波器把 909 Kick 推成工业感强、衰减短（<150 ms）的冲击波，以适应 200+ BPM 下 16 分连续滚踢。
   - **高钩子密度防止听觉疲劳**：因音游玩家会反复挑战同一首曲子，每 8 小节必埋新记忆点（怪趣音效、突然的 Brass Stab、变拍停顿）。
   - **直觉式快速起稿**：较少依赖实录乐器，凭借舞曲与游戏音乐语感在 DAW 中 1 小时内先搭出全曲起承转合骨架，再填满微细节。
   - **反差式 Intro**：常先用可爱/戏谑或庄严管弦乐建立预期，16 小节后直接切入 200+ BPM 狂暴失真节拍。
4. **反面清单**：
   - 避免旋律线平淡、缺乏辨识度的纯氛围垫底。
   - 避免 200+ BPM 下使用拖尾超过 1 拍的肥大 Kick，以免低频撞车成糊状噪声。
   - 避免按部就班的传统流行 A-B-C 拖沓铺垫（前奏超过 16 小节）。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：用短包络（Decay 40~80 ms）共振峰滤波或音高跳变采样模拟 Vocal Chop，在 190~220 BPM 下按切分节奏插入，瞬间提亮听感。
   - **② 短视频/宣传片 BGM**：非常适合鬼畜、快节奏产品功能轰炸剪辑，每 4 小节换一种节奏纹理维持注意力。
   - **③ 游戏/音游音乐**：在狂暴段前加 1~2 拍戏谑采样提示音（如计数声/刹车声），能显著提升谱面读谱体验与演出记忆点。
6. **教程 / 视频 / 课程**：
   - *Oricon / 商业访谈：t+pazolite 制作哲学与 1 小时快速搭骨架法* — https://c-h-s.me `[具体访谈直链未验证]` （来源：Oricon 采访报道摘要）
     - 分享收到商业委托后如何不靠演奏乐器、纯靠 DAW 编排快速成曲。
     - 解析“就算写抒情钢琴曲也会不自觉做出坐立不安的展开”的个人辨识度法则。
     - 讨论高密度人声切片与音游重复可玩性的关系。
   - *HARDCORE TANO*C DTM LAB 制作讲座系列* — https://www.tano-c.net `[具体视频直链未验证]` （来源：厂牌官方企划）
     - 演示 Cubase 下高 BPM 鼓组切片与失真链搭建。
     - 讲解如何为 2 分钟音游曲安排多段风格突变而不显得散乱。
     - 讨论 Speedcore 混音中高频毛刺控制。
7. **来源**：
   - https://c-h-s.me
   - https://www.tano-c.net
   - oricon.co.jp / wikiwiki.jp / discogs.com 检索结果 `[具体内页 URL 未验证]`

---

### 3. xi

1. **一句话定位**：BMS 出身的“古典钢琴 × 高速 Hardcore/Artcore”宗师，以 190~222 BPM 下密集如练习曲的钢琴连奏定义了一代音游 Boss 曲美学。
2. **代表作**：
   - *FREEDOM DiVE↓*（2008，BPM 222.22）
   - *Ascension to Heaven*（2009，BPM 200）
   - *Halcyon*（2010，BPM 191）
   - *Glorious Crown*（2014，BPM 225.5）`[具体年份/BPM 仅核实部分]`
3. **核心手法**：
   - **超高速非整数/高位 BPM**：常采用 191、200、222.22 BPM（约 16 分音符达 14.8 次/秒），刻意突破传统舞曲 175 BPM 天花板。
   - **古典钢琴主导（Artcore/Happy Hardcore 骨架）**：大篇幅使用明亮、高动态的大钢琴音色演奏连续 16 分音阶跑动、分解和弦与巴洛克式对位，而非把钢琴仅当铺底和弦。
   - **王道小调/悲壮大调和声进行**：高频使用 VI–VII–i（小调上行）、IV–V–iii–vi（王道进行）及离调转调（升半音/升全音推大高潮），辅以弦乐与圣咏合唱（Choir）拉大史诗空间感。
   - **“高速清亮”分层混音**：在 200+ BPM 下，钢琴做 150~200 Hz 高通并轻度压缩（Attack 15~25 ms 保锤击瞬态），与紧致短促的 4/4 Kick + Offbeat Bass 严密避让。
   - **静谧 Breakdown 对比**：在长达 32 小节的高强度轰炸后，骤然抽离鼓组进入 8~16 小节纯钢琴独奏或弦乐缓拍段，再以密集军鼓滚奏炸回终极副歌。
   - **对谱面阶梯/交互的自然映射**：钢琴旋律以级进音阶、琶音折返与双手交替织体编写，天然对应音游中的楼梯、交互、纵连等高难手感。
4. **反面清单**：
   - 避免暗沉、浑浊、闷在中低频（250~500 Hz）的爵士/Lo-fi 钢琴音色。
   - 避免长时间无旋律的纯节奏噪点段（Anti-climax 在其作品中极少见）。
   - 避免缺乏声部层次的单薄单音旋律（必定辅以弦乐/合唱/副旋律对位）。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：在 190~220 BPM 下用高亮度钢琴/羽管键琴合成器写 16 分级进琶音（Velocities 85~115 动态起伏），配合短衰减 4/4 Kick 与 8 分反拍 Bass。
   - **② 短视频/宣传片 BGM**：中段 8 小节纯钢琴转全乐器齐奏的强反差，非常适合“从铺垫回忆切入热血终局”的预告片。
   - **③ 游戏/音游音乐**：作为“耐力物量型”高难曲蓝本，保持 16 小节高密连奏 + 8 小节钢琴恢复段的呼吸节律。
6. **教程 / 视频 / 课程**：
   - *FREEDOM DiVE↓ 官方/社区钢琴谱与结构分析* — https://musescore.com `[具体乐谱直链未验证]` （来源：社区乐谱解析与演奏改编）
     - 拆解 222.22 BPM 下左手八度跳进与右手 16 分音阶的织体分工。
     - 分析全曲多次转调与副歌再现的史诗结构。
     - 观察如何在极高速度下维持旋律歌唱性。
   - *BMS 时代 Artcore / High-BPM Piano Hardcore 制作解析* — https://mid2bms.net （来源：BMS 技术站与社区制作笔记）
     - 讲解 Cubase 环境下将高速钢琴音符切分为独立 Key Sound 的原则。
     - 分析高 BPM 钢琴与底鼓的频段避让与母带限幅禁忌。
     - 说明如何用弦乐长音托住高速钢琴的空隙。
7. **来源**：
   - https://mid2bms.net
   - apple.com / namu.wiki / getsongbpm.com / pumpitup.com.mx / musescore.com 检索结果 `[具体内页 URL 未验证]`

---

### 4. sakuzyo（削除）

1. **一句话定位**：横跨 BMS、商业音游与主机 RPG 配乐的 Artcore 与交响电子大师，以极致的织体精致度、管弦/金属/电音无缝融合及叙事氛围见长。
2. **代表作**：
   - *Kronos*（2013，BPM 185）
   - *Altale*（2014，BPM 180）
   - *Destr0yer*（2018，BPM 180）
   - *AXION*（2013，BPM 180）`[年份/BPM 部分未验证]`
3. **核心手法**：
   - **以 Studio One 为核心的精密器乐混搭**：主力 DAW 为 PreSonus Studio One（如 Studio One 5 Pro），深度混合写实原声/金属音源（XLN Addictive Keys、Prominy V-METAL）与精细电子碎拍。
   - **华尔兹/三拍与复拍子叙事**：善用 3/4、6/8 或在 4/4 中嵌入三连音摇曳律动（如 *Altale* 的童话忧郁感），打破音游曲清一色 4/4 直拍的套路。
   - **“甜美 → 崩坏”叙事反差**：常以透明清澈的钢琴/八音盒/弦乐构建童话或神圣感，随后用失真吉他、Glitch 碎裂、半音下坠和声将空间撕碎（如 *Destr0yer*）。
   - **高密度细碎打击乐（Breakbeats / IDM）**：在 175~185 BPM 区间，不依赖粗暴失真 4/4 大鼓，而是用精细切割的 Breakbeat、干脆小军鼓、细碎 Hi-hat 与打击乐滚奏制造悬浮疾走感。
   - **爵士与古典延展和弦**：大量采用 7th、9th、add9、挂留（sus4）与半音经过和弦，避免单一的三和弦直白感。
   - **声场纵深控制**：近场干脆钢琴/吉他 + 中远场湿润弦乐群 + 极宽立体声 Glitch 粒子，打造电影配乐级空间层次。
4. **反面清单**：
   - 避免单调粗暴、从头轰到尾的无脑失真大鼓。
   - 避免千篇一律的纯三和弦 EDM 罐头进行。
   - 避免无情绪铺垫的生硬高潮切换。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：在 6/8 或 180 BPM Breakbeat 框架下，给钢琴和弦加入 9 音/挂留音，并在声部边缘加入极短（10~30 ms）随机声像的 Glitch 点击音效。
   - **② 短视频/宣传片 BGM**：极适合黑童话、悬疑反转、精致二次元/独立游戏 PV，前 15 秒用八音盒/清澈钢琴，转折点切碎拍 + 失真低音。
   - **③ 游戏/音游音乐**：打造“高艺术性中高速技术曲”（175~185 BPM），通过三拍/切分/变速段落制造独特谱面阅读乐趣。
6. **教程 / 视频 / 课程**：
   - *电ファミニコゲーマー（Denfaminicogamer）开发阵访谈（CRYMELIGHT / 制作观）* — http://sakuzyo.com `[具体访谈直链未验证]` （来源：游戏媒体访谈检索摘要）
     - 谈论从音游独立曲转向游戏配乐时的创作思路变化。
     - 讨论如何用配器与织体服务暗黑奇幻世界观叙事。
     - 回顾从小学习钢琴与手写总谱对现代 DAW 编曲的影响。
   - *DTM 制作环境公开档案（Studio One + 写实乐器库配置）* — https://dtmboard.com `[具体内页直链未验证]` （来源：日本 DTM 器材数据库）
     - 列出 PreSonus Studio One 5 Pro、Focusrite Scarlett、ATH-M50x 监听链路。
     - 公开 Addictive Keys 与 Prominy V-METAL 等原声/重金属音源选型。
     - 反映其“真实乐器质感 × 电子精密剪辑”的混合制作路线。
7. **来源**：
   - http://sakuzyo.com
   - denfaminicogamer.jp / dtmboard.com / note.com / sonicwire.com / tunebat.com / songbpm.com 检索结果 `[具体内页 URL 未验证]`

---

### 5. Laur

1. **一句话定位**：HARDCORE TANO*C 新生代全能王牌，以 Ableton Live 打造“宏大交响/民族风前奏 × 极暴烈 Hardcore/Frenchcore/Speedcore 跌落”的现代 Boss 曲标杆。
2. **代表作**：
   - *Grievous Lady*（with Team Grimoire，2017，BPM 210）
   - *Sound Chimera*（2018，BPM 190）
   - *Viyella's Tears*（2019，BPM 218）
   - *DANGEROOOOUS JUNGLE*（2020）`[具体 BPM 未验证]`
3. **核心手法**：
   - **交响/民族 Cinematic Intro → 暴力 Drop**：先用管弦铜管、大合唱、民族打击乐/拨弦（16 小节）拉满史诗或异域张力，随后在 1 拍留白后切入 190~220 BPM 极度失真的 Hardcore/Frenchcore 轰炸。
   - **多类型 Kick 轮换轰炸**：同一首曲目中交替使用 Hardstyle Pitch Kick、Frenchcore Offbeat Kick、Piep/Raw Kick 与金属双踩鼓，每 4~8 小节切换鼓组质地。
   - **极限多段压缩与饱和（OTT / Decapitator / Saturn）**：在 Ableton Live 轨道链中大胆叠加 Xfer OTT、失真饱和与削波器，把管弦乐 Stem 与电子 Lead 压成极具侵略性的“音墙”。
   - **标志性高频打击乐（Skull Snare + 金属过门）**：高频使用干裂穿透力极强的电子军鼓（如 Skull Snare）搭配真实金属鼓 Fill，在 210+ BPM 下保持极强颗粒感。
   - **音高调制 Kick Tail 与 Psy-bass 穿插**：在 Drop 中段插入 16 分滚动 Psytrance Bassline 或音高滑移 Kick，打破单调四拍推进。
   - **高密音效与转场切片**：每 4 小节结尾加入反向鼓、激光音效、人声咆哮或急停，强力强化节奏段落边界。
4. **反面清单**：
   - 避免软绵绵、缺乏瞬态攻击力的松散底鼓。
   - 避免管弦部分与电子 Drop 频段割裂（管弦必须经重度压缩和低切融入高响度母带）。
   - 避免单一音色撑完整段 32 小节 Drop。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：先写 8 小节铜管/弦乐小调强力和弦，随后用硬削波正弦/三角波 Pitch Envelope 做 200 BPM Pitch Kick + 金属感高频白噪军鼓。
   - **② 短视频/宣传片 BGM**：非常适合动作游戏 Boss 演示、电竞高光集锦，电影感开场接暴力节拍的视觉冲击力极强。
   - **③ 游戏/音游音乐**：标准现代“大魔王曲”公式——190~220 BPM、交响史诗开头、多形态 Kick 变奏与 32 分短促滚奏点缀。
6. **教程 / 视频 / 课程**：
   - *Ableton Presents: In Session with Laur（官方采访与 Live 工程拆解）* — https://www.ableton.com/en/blog/in-session-with-laur-interview/ （来源：Ableton 官方博客与 YouTube 频道 https://www.youtube.com/@ableton）
     - 现场打开 *DANGEROOOOUS JUNGLE* 等音游曲的 Ableton Live 工程文件。
     - 讲解交响/民族 Stem 与极端 Hardcore 鼓组的混音平衡与总线处理。
     - 分享高密度音游曲的编排结构与自动化曲线设计。
   - *Laur Ultimate Hardcore Pack 示范与 DTM 短视频教程* — https://www.tano-c.net `[具体 YouTube 视频直链未验证]` （来源：作者官方采样包与 YouTube DTM 企划）
     - 拆解现代 J-core 中 Hard Kick、Pitch Kick、Effect Kick 与 Skull Snare 的分类与用法。
     - 展示 Xfer OTT 与多层失真在塑造现代高响度 Lead/鼓组时的极限参数思路。
     - 说明如何利用 Effect Kick 做 1~2 拍的 Drop 前炸裂转场。
7. **来源**：
   - https://www.ableton.com/en/blog/in-session-with-laur-interview/
   - https://www.youtube.com/@ableton
   - https://www.tano-c.net
   - namu.wiki / wikiwiki.jp 检索结果 `[具体内页 URL 未验证]`

---

### 6. Nhato

1. **一句话定位**：日本现代 Progressive Trance 与 Club EDM 标杆人物（Otographic Music 核心），以顶级的欧美俱乐部级混音清晰度与细腻情感旋律横跨俱乐部与音游界。
2. **代表作**：
   - *Miss You*（feat. Aoki Lapis，2013）
   - *Magic*（2014）
   - *Gekka*（2017）
   - *Fading Stars*（beatmania IIDX 收录，Trance 代表作）`[具体年份未验证]`
3. **核心手法**：
   - **黄金中高速舞曲区间（128~138 BPM，音游改版可至 140~170 BPM）**：不靠盲目堆速度取胜，而是依靠极精准的 16 分切分 Pluck、Rolling Bass 与律动呼吸感驱动听觉。
   - **Reveal Sound Spire 顶级音色设计**：在 Steinberg Cubase 中以 Spire 为核心构建高光泽度 Supersaw、紧致 Pluck 与厚实 Progressive Bass，强调每层音色的频率纯粹度。
   - **“清晨俱乐部”情感和声**：擅长大七/小九和弦与长跨度 8~16 小节情绪推演，制造忧郁与希望交织的 Trance 升华感（Euphoria）。
   - **外科手术级频段与空间管理**：Kick 干净利落、Sub 精准对齐相位，Lead 与 Pad 经精准高通（180~250 Hz）与大空间混响/Ping-pong 延迟推后，确保高响度下依然通透不刺耳。
   - **渐进式滤波自动化（Cutoff Automation）**：每 8~16 小节通过低通滤波器开启、混响湿干比变化与细微打击乐叠加完成丝滑过渡，拒绝突兀断层。
   - **为精准打击留出律动呼吸**：音游供曲中将 Trance 标志性的 16 分琶音与反拍 Hi-hat 做得颗粒分明，让玩家清晰捕捉切分与拍点。
4. **反面清单**：
   - 避免粗暴过载失真毁掉音色透明度与动态立体感。
   - 避免高频（3~6 kHz）堆砌无控失真导致刺耳听觉疲劳。
   - 避免前 30 秒就把所有音色全部堆满而丧失 Trance 的递进张力。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：在 132~138 BPM 下用带指数衰减包络的低通锯齿波写 16 分滚动 Bassline + 切分 Pluck，逐步拉高 Cutoff 即可做出高级科技感/现代感电子配乐。
   - **② 短视频/宣传片 BGM**：极适合科技发布、建筑/城市夜景、高端 UI 展示片，高级感远胜廉价 EDM。
   - **③ 游戏/音游音乐**：用作“中速技术律动曲”或“选曲/大厅 BGM”模板，重点在 16 分切分清晰度与和声情感张力。
6. **教程 / 视频 / 课程**：
   - *Nhato Native Instruments / TuneGate 制作环境访谈* — https://tunegate.me `[具体内页直链未验证]` （来源：TuneGate 音乐器材专访摘要）
     - 公开使用 Steinberg Cubase 的工作流及保留特定插件兼容性的原因。
     - 讲解 Trance 编曲中如何处理精细 MIDI 自动化与合成器分层。
     - 讨论俱乐部曲目与商业音游供曲在结构长度上的取舍。
   - *Nhato – Spire Essentials 音色包官方演示* — https://www.youtube.com `[具体视频直链未验证]` （来源：官方音色包试听与预设拆解）
     - 展示顶级 Trance Supersaw、Pluck、Bass 在 Spire 中的振荡器失谐与滤波包络设置。
     - 说明如何通过多预设叠加而非单一音色堆肥厚感。
     - 演示高光泽度高频空气感的塑造逻辑。
7. **来源**：
   - tunegate.me / sega.jp / 573.jp / awa.fm / apple.com 检索结果 `[具体内页 URL 未验证]`

---

### 7. LeaF

1. **一句话定位**：BMS 界最具鬼才气质的实验/叙事派作曲家，擅长以极端变速（Soflan）、拍号操控与“明暗精神撕裂”打造视听一体的心理冲击神作。
2. **代表作**：
   - *Doppelganger*（2013，BPM 140~280）
   - *Aleph-0*（2016，BPM 35~400，基准 250）
   - *MopeMope（もぺもぺ）*（2017，BPM 10~100）
   - *MARENOL*（2018，BPM 140）
3. **核心手法**：
   - **极端 BPM 曲线与概念化变速**：将 BPM 本身当作叙事语言（如 *Aleph-0* 在 35~400 BPM 剧烈跃迁象征数学无穷概念，*MopeMope* 从 100 BPM 骤降至 10 BPM 营造窒息感）。
   - **“甜美/秩序 → 恐怖/崩坏”反转结构**：前半段用规整童谣、清新钢琴或数学感电子织体建立安全感，中段通过音高微走音（Detune）、反向采样、不协和小二度/三全音（Tritone）与 Glitch 噪音彻底颠覆听感。
   - **Cakewalk (SONAR) 下的极端微剪辑**：以 Cakewalk/SONAR 精细编排海量音频切片、拍号突变、速度停止点（Stop）与 Breakcore 碎鼓。
   - **非自然声响与心理恐怖音色**：故意引入时钟滴答、走音八音盒、失真耳鸣高频、呼吸声与突发静默，构建强烈不安氛围。
   - **音画/谱面绝对绑定**：作曲阶段即与视觉创作者（如 Optie、Fiz）及谱面机制同步构思，确保每一个变速、停顿和噪音爆点都是视听与游玩的高潮。
   - **多拍号与多速叠置**：在收尾或狂乱段叠加不同节拍分组（如 3 对 4、5 拍切分），制造理智瓦解的错觉。
4. **反面清单**：
   - 避免“为了变速而变速”却与音乐叙事/情绪毫无关联的廉价噱头。
   - 避免全程保持舒适、可预测的大调四拍流行结构。
   - 避免过度美化光滑的商业流行母带处理（崩坏段需要保留粗粝刺痛感）。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：非常适合做“系统故障 / 心理恐怖 / 剧情反转”配乐：用代码对原本工整的 C 大调八音盒序列施加逐小节增加的随机微音高偏移（±15~60 cents）与 BPM 骤降 + Bitcrush。
   - **② 短视频/宣传片 BGM**：极适合悬疑/恐怖独立游戏 PV 或反转类短片，前 10 秒温馨、第 11 秒 Glitch 崩坏。
   - **③ 游戏/音游音乐**：做“机制演出曲/愚人节曲/剧情转折 Boss 曲”时的最高范本，但商业常规谱面需限制极端变速占比以防初见劝退。
6. **教程 / 视频 / 课程**：
   - *BOFU2016『Aleph-0』与 BOFU2017『MopeMope』BMS 制作分析笔记* — https://note.com `[具体文章直链未验证]` （来源：日本音游/BMS 深度专栏分析）
     - 拆解 *Aleph-0* 35~400 BPM 变速表与数学无穷主题的对应设计。
     - 分析 *MopeMope* 如何利用音高偏移、噪音与节奏坍塌实现听觉恐怖谷效应。
     - 回顾 LeaF × Optie 音画同步制作模式对同人圈的影响。
   - *BMS 变速（Soflan）与 Stop 机制设计指南* — https://mid2bms.net （来源：BMS 技术站文档）
     - 说明如何在 DAW 导出变速表并与 BMS 谱面精确对齐。
     - 分析极端变速下音频切片（音切り）的相位与接缝处理。
     - 讨论变速演出与玩家可读性的平衡边界。
7. **来源**：
   - https://mid2bms.net
   - note.com / atwiki.jp / wikiwiki.jp / namu.wiki / taiko.wiki 检索结果 `[具体内页 URL 未验证]`

---

### 8. Feryquitous

1. **一句话定位**：当代 Artcore 美学核心定义者，以架空语言世界观、庄严悲怆的古典弦乐钢琴与高密度电子碎拍构筑极具辨识度的暗黑奇幻史诗感。
2. **代表作**：
   - *Strahv*（feat. Sennzai，2015，BPM 96 / 体感 192）
   - *Quon*（2017，BPM 184）
   - *Dstorv*（2016/EP）`[具体年份/BPM 部分未验证]`
   - *Arcahv*（2020，BPM 191）
3. **核心手法**：
   - **高密碎拍（184~192 BPM 体感）与双倍/半倍拍张力**：常以 92~96 BPM 记谱配合 32 分细碎 DnB/Breakbeat 切分（或直接 184~192 BPM），既有高速疾走感又有庄严的慢和声呼吸。
   - **“器乐化”空灵女声与造语合唱**：常与 Sennzai 等歌手合作，用架空语、气声耳语、切片人声与多层和声将人声当作“最高贵的一轨管弦乐器”，而非普通流行主唱。
   - **古典复调钢琴与厚重弦乐群**：钢琴与小提琴/大提琴形成紧密对位与卡农式应答，和声偏爱小调自然/和声小调、拿坡里和弦（bII）、减七过渡与长延迟解决（Suspension）。
   - **微观粒子打击乐（Micro-Glitch）**：在恢宏管弦乐缝隙中塞入大量极干、极脆的 1/32 点击声、金属擦音、颗粒噪声与反向瞬态，制造“精致陶瓷与冰晶碎裂”般的独特质感。
   - **暗黑奇幻概念专辑思维**：单曲往往嵌入宏大架空叙事（如 *Saqriphrx*、*Irui*），曲式像交响诗一样强调主题动机（Leitmotif）在不同配器间的变形再现。
   - **宽广湿润的教堂级声场控制**：弦乐与人声使用长尾混响（Decay 2.5~4 s，严格 250 Hz 高通），而底层 Breakbeat 鼓组保持极致干燥贴耳，形成强烈的“远景神圣 × 近景锋利”对比。
4. **反面清单**：
   - 避免土嗨式的大俗套 EDM Big Room 合成器主音。
   - 避免平白直叙的日常口语歌词破坏架空神圣感。
   - 避免底鼓低频漫溢掩盖大提琴与低音弦乐的和声根音清晰度。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：小调钢琴慢速分解和弦 + 弦乐 Pad 长音（高通 220 Hz + 长混响）做远景，叠加 184~192 BPM 干燥的高频碎拍（1/16~1/32 轻力度脉冲与短噪音瞬态）做近景。
   - **② 短视频/宣传片 BGM**：暗黑奇幻、宗教美学、高格调剧情向游戏 PV 的顶级参考范式。
   - **③ 游戏/音游音乐**：适合“故事终章/神域 Boss 曲”，用复调切分和 32 分碎拍点缀提供极高技术含量的谱面素材。
6. **教程 / 视频 / 课程**：
   - *Mikiki 专题评论：日本 Artcore 流派的演进与 Feryquitous 美学解析* — https://mikiki.tokyo.jp `[具体文章直链未验证]` （来源：Tower Records 旗下音乐媒体 Mikiki）
     - 梳理 Artcore 从古典电子跨界到音游核心流派的演变脉络。
     - 分析 Feryquitous 在弦乐编排、节奏复杂度与造语世界观上的代表性特征。
     - 对比 onoken、sakuzyo、Feryquitous 等 Artcore 代表作家的手法差异。
   - *Artcore 制作核心技巧拆解（Breakbeat × Orchestral 混音方法论）* — https://www.youtube.com `[具体视频直链未验证]` （来源：DTM 社区 Artcore 教程综述）
     - 演示如何用高频微碎拍与干燥 DnB 鼓组切开厚重弦乐声墙。
     - 讲解小调挂留与半音经过和弦营造神圣悲怆感的和声模板。
     - 说明教堂混响高通滤波与侧链避让的具体参数。
7. **来源**：
   - mikiki.tokyo.jp / tunecore.co.jp / namu.wiki / songbpm.com / miraheze.org 检索结果 `[具体内页 URL 未验证]`

---

### 9. Silentroom

1. **一句话定位**：BMS 界空间电子与前卫 Artcore/Breakcore 天才（前马甲 polycube），以 FL Studio 打造冷冽赛博几何感与辽阔忧郁情绪并存的顶级架构曲。
2. **代表作**：
   - *Nhelv*（2017，BPM 174.59）
   - *Nulctrl*（2018）`[具体年份/BPM 部分未验证]`
   - *Aegleseeker*（vs. Frums，2021，BPM 234）
   - *Rainbow Frontier*（专辑，2019）
3. **核心手法**：
   - **FL Studio 精密节奏架构**：主力 DAW 为 FL Studio，善用精准切分、不规则休止、超细切片（Slicing）与重度低音设计构建极度现代的听觉结构。
   - **“冷峻单色 → 辽阔释放”空间戏剧**：从早期 polycube 时期暗黑压抑的单色 Techno/Speedcore 演化而来，擅长先用冷冽、机械、带有数字留白的前奏压低温度，随后在副歌骤然展开极具空间辽阔感的旋律。
   - **高速 Breakcore / Neurofunk 融合**：在 174.59 BPM（经典 DnB 区间）或 234 BPM（极速 Speedcore 区间）下，融合重型 Neuro Bass 滤波调制、锋利金属军鼓与密集 Amen Break 变体。
   - **非整数 BPM 与微小律动偏移**：如 *Nhelv* 采用 174.59 BPM 配合精密微切分，制造既机械又富有张力的独特呼吸。
   - **极度克制的留白与低频冲击**：擅长在狂暴碎拍间突然抽空所有中高频，仅留 1~2 拍的纯 Sub 轰鸣或极简正弦波回响，再以更猛烈的全频段炸回。
   - **高完成度长版重构意识**：2 分钟 BMS/音游版高度浓缩起承转合，专辑长版（如 *Rainbow Frontier* 中的 Remaster/Long 版）则完整展开氛围与 Progressive 结构。
4. **反面清单**：
   - 避免廉价、甜腻、过度喧闹的传统电波人声堆砌。
   - 避免无脑填满每一拍而失去“建筑几何感”与空间呼吸。
   - 避免低音音色单一死板（Bass 必须带有动态滤波与质感演变）。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：在 174~175 BPM DnB 框架下，用带带通滤波扫描（Bandpass Sweep）的 FM/锯齿波做冷冽低音，配合大量短促静音 Gap（1/8~1/4 拍）营造几何赛博空间感。
   - **② 短视频/宣传片 BGM**：单色极简设计、建筑/3D 动效展示、科幻解谜游戏的绝佳 BGM 参考。
   - **③ 游戏/音游音乐**：强调“节奏几何感”——用精确的休止符、切分低音与骤停营造令人拍案叫绝的节奏交互体验。
6. **教程 / 视频 / 课程**：
   - *Silentroom 官网作品集与创作笔记* — https://silentrm.net （来源：作者官方网站）
     - 查阅 *Nhelv*（174.59 BPM）等核心作品的官方发行背景与 Remix 衍生谱系。
     - 了解从 polycube 到 Silentroom 的风格演变脉络。
     - 参考其音游剪辑版与专辑长版的结构差异。
   - *Silentroom 创作历程与音乐风格深度解析* — https://www.youtube.com `[具体视频直链未验证]` （来源：音游社区创作者纪录片/解析视频）
     - 剖析 13 岁自学 BMS 到 BOFU2017 *Nhelv* 现象级爆发的成长路径。
     - 拆解 *Nhelv* 与 *Aegleseeker* 的速度结构与冷暖氛围对比手法。
     - 对比 FL Studio 在 Breakcore/Glitch 精密切片中的工作流优势。
7. **来源**：
   - https://silentrm.net
   - chipscompo.com / linkco.re / spotify.com / fandom.com 检索结果 `[具体内页 URL 未验证]`

---

### 10. DJ Noriken

1. **一句话定位**：日本现代 UK Hardcore 顶级制作人兼母带工程师，SKETCH UP! Recordings 主理人、HARDCORE TANO*C 核心成员，以极具冲击力的现代商业音压与多流派跨界（Trap/Dubstep × UK Hardcore）著称。
2. **代表作**：
   - *Enhancer (Lights in the Air)*（2017/2018）`[具体年份未验证]`
   - *3NCRYP7ED_H4Z3*（BPM 175）`[具体年份未验证]`
   - *Shinonome*（BPM 170~175）`[具体年份未验证]`
   - *#MAGiCVLGiRL_TRVP_B3VTZ*（Trap × UK Hardcore 代表）`[具体年份未验证]`
3. **核心手法**：
   - **PreSonus Studio One 工业化高速制作**：主力 DAW 为 Studio One，结合自身母带工程师经验，从编曲第一小时起就以商业发布级频谱平衡推进。
   - **复合 Supersaw 堆叠术**：同时叠加 Serum（现代波表锋利度）、Spire（Trance 穿透感）、reFX Nexus（经典 ROMpler 厚度）与 Sylenth1/Massive（中低频主体），再统一总线压缩粘合。
   - **强力侧链呼吸（Pumping）**：在 170~175 BPM 下对所有 Supersaw、Pad 与混响回传施加深度侧链，确保 4/4 重底鼓与 8 分反拍 Bass 的每一击都干净利落。
   - **UK Hardcore × Trap/Hip-hop 跨界**：擅长在 175 BPM 骨架中无缝切入 Half-time Trap（87.5 BPM 体感）、808 滑音与碎切 Vocal Chop，极大拓宽音游与舞池的可玩性。
   - **精准频段分层与 Waves 总线精修**：每个音色在源头即严格高通/挖槽（Lead 180~250 Hz 切干净），利用 Waves 等母带级工具把高频丝滑度与极高集成响度做到平衡。
   - **极速原型迭代**：通过“1 小时 DTM 挑战”磨练出先锁死 16 小节核心 Drop（Kick + Offbeat Bass + 主 Lead）再向两侧展开的高效结构法。
4. **反面清单**：
   - 避免单靠某一个合成器预设硬撑整个副歌高频厚度。
   - 避免未做高通的混响尾音与下一拍 175 BPM 底鼓打架。
   - 避免结构拖沓导致 2 分钟内未能完整展示高能主 Drop。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：172~175 BPM 下将主音分成 3 层（主锯齿波 + 高八度方波/正弦点缀 + 宽声像失谐铺底），全部绑定 1/4 拍快速鸭子包络（Ducking）避让底鼓。
   - **② 短视频/宣传片 BGM**：阳光热血、赛博潮流、运动/游戏高光剪辑的绝佳现代化舞曲范本。
   - **③ 游戏/音游音乐**：标准现代高可玩性 UK Hardcore 模板——清晰四拍重击、高记忆度旋律副歌、中段可插入 8 小节 Trap 变速换气区。
6. **教程 / 视频 / 课程**：
   - *SoundCreatorsLab. Vol.2（DJ Noriken 拆解『Enhancer (Lights in the Air)』工程）* — https://www.youtube.com `[具体视频直链未验证]` （来源：日本专业 DTM 讲座系列）
     - 完整公开商业 UK Hardcore 曲目的 Studio One 工程轨道结构。
     - 详细示范多层合成器（Serum/Spire/Nexus）叠音与总线 EQ 切割。
     - 传授现代 Hardcore 鼓组与 Offbeat Bass 的响度与相位校准。
   - *DJ Noriken「1小时 DTM 挑战」实录与复盘* — https://note.com `[具体文章直链未验证]` （来源：作者直播归档与社区笔记）
     - 演示如何在 60 分钟内从零搭建出完整 UK Hardcore Drop 原型。
     - 展示 Studio One 快捷键与高频模板化编排技巧。
     - 分享灵感卡壳时通过切片人声和 Trap 节奏破局的实操思路。
   - *HARDCORE TANO*C Blog 器材与插件访谈* — https://www.tano-c.net `[具体博客内页未验证]` （来源：TANO*C 官方博客归档）
     - 列出 Studio One + Serum/Spire/Nexus/Sylenth1/Waves 标准主力插件栈。
     - 分享身兼母带工程师对前级混音余量（Headroom）的要求。
     - 讨论现场 DJ 实用性与音游紧凑结构的兼顾。
7. **来源**：
   - https://www.tano-c.net
   - tanocblog.net / discogs.com / note.com / songbpm.com / tunebat.com 检索结果 `[具体内页 URL 未验证]`

---

### 11. Ryu☆

1. **一句话定位**：日本 Happy Hardcore 与 BEMANI 黄金时代最具代表性的旋律宗师，自称“声音设计师”，以极度洗脑的“点心般美味的音色”和极致爽快感定义了大众向音游神曲标准。
2. **代表作**：
   - *starmine*（2000，BPM 182）
   - *Second Heaven*（2007，BPM 149）
   - *Sakura Reflection*（2010，BPM 181）
   - *I'm so Happy*（2010，BPM 181）
3. **核心手法**：
   - **黄金爽快 BPM（178~185 BPM 主力，偶作 149 BPM Dance 曲）**：锁定在人耳最觉轻快疾走又不失旋律歌唱性的 180 BPM 上下。
   - **“声音设计师”用户第一原则**：受包豪斯设计教育影响，强调在“自己想做”与“玩家听完立刻记住副歌”之间寻找最大公约数（原话概念：“サウンドデザイナー”）。
   - **“お菓子的な音（点心般的音色）”美学**：在 Steinberg Cubase 中选用明亮、甜脆、色彩饱和度极高的钢琴、钟琴、明快 Supersaw 与清脆打击乐，杜绝阴暗泥泞质感。
   - **极简洗脑 4~8 小节主钩子**：主旋律常采用大调五声/自然大调音阶，节奏型高度对称重复（A-A'-B-A''），确保玩家仅听一遍就能哼出副歌。
   - **DJ Mix 式无缝狂欢推进**：受早年 *Dancemania* 舞曲合辑与 Roland MC-303 扒带经历影响，擅长在 2 分钟内穿插 Eurobeat、Trance、Gabber 经典桥段，始终维持高昂多巴胺。
   - **玩家视角的“爽点”预埋**：本身是资深音游玩家，在副歌切入前必留清晰呼喊采样（如 *Second Heaven* 式口号）或干脆的 4 连鼓点，直接转化为最具爽感的打击同步点。
4. **反面清单**：
   - 避免晦涩自嗨、听完三遍记不住一句旋律的曲调。
   - 避免过度阴暗压抑、低频发闷的工业噪音堆积。
   - 避免忽视演奏爽感、把节奏写得别扭难跟拍的强行复杂化。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：180 BPM 大调，用明亮高音钢琴 + 锯齿波 Lead 写 4 小节对称上行钩子，搭配标准 4/4 Kick + 8 分反拍清脆 Bass，瞬间做出高好感度元气曲。
   - **② 短视频/宣传片 BGM**：产品发布、节日庆典、游戏开服 PV 的万金油正向情绪引擎。
   - **③ 游戏/音游音乐**：作为“高人气招牌曲/中上级爽谱曲”模板——高记忆度旋律 + 明确呼喊/停顿爽点 + 零劝退门槛。
6. **教程 / 视频 / 课程**：
   - *Natalie 音乐专访：Ryu☆ 谈“声音设计师”哲学与洗脑旋律写法* — https://natalie.mu `[具体专访直链未验证]` （来源：日本音乐媒体 Natalie）
     - 阐述为何以“设计师”而非“自私的艺术家”立场创作商业与音游曲。
     - 解释如何打造“只要听过一次就能带回家的副歌记忆点”。
     - 分享从多风格舞曲中提取最悦耳要素的融合方法。
   - *Real Sound / TV Asahi Music 访谈：从 MC-303 扒带到 Cubase 制作* — https://realsound.jp `[具体专访直链未验证]` （来源：日本音乐媒体专访）
     - 讲述高中购入 Roland MC-303、去俱乐部听歌回家即刻耳扒复刻的自学法。
     - 剖析“お菓子的な音（点心般的音色）”的选色与明快混音观。
     - 回顾 2000 年以 *starmine* 公募出道并确立日本音游 Happy Hardcore 范式的历程。
7. **来源**：
   - tv-asahi-music.co.jp / natalie.mu / realsound.jp / pia.jp / 4gamer.net / djryu.jp / atwiki.jp 检索结果 `[具体内页 URL 未验证]`

---

### 12. dj TAKA（石川貴之）

1. **一句话定位**：BEMANI 与 beatmania IIDX 创世级灵魂制作人，以叙情 Trance 与巴洛克古典融合风格，奠定了“音游曲即乐器演奏模拟”的作曲与键音美学标准。
2. **代表作**：
   - *.59*（1999，BPM 123~135）
   - *V*（2001，BPM 150）
   - *AA*（2003，BPM 155）
   - *True Blue*（2013，BPM 164）
4. **核心手法**：
   - **“出音（开场前几秒）”定胜负原则**：在多篇访谈中极度强调曲目最初 2~4 秒的音色冲击与辨识度，必须瞬间抓住玩家耳朵。
   - **巴洛克/古典 × 叙情 Trance**：在 145~165 BPM 的 Trance 骨架上（如 *V*、*AA*、*Frozen Ray*），注入日本听众偏爱的哀愁小调旋律与古典赋格/琶音进行，而非纯欧美冷硬舞池 Trance。
   - **“演奏感（Simulation）”驱动编曲**：从 IIDX 1st style 起即深谙“按键即发声”的键音逻辑——将钢琴、主音合成器、贝斯、鼓点拆成线条极度清晰、互不粘连的独立乐句，让每次敲击都像真正在演奏乐器。
   - **Boss 曲的威严与克制**：创作旗舰 Boss 曲时追求“配得上玩家千辛万苦抵达终点的厚重质感”，用庄严和声与经典动机自引用（自我致敬旋律变奏）建立历史感，而非一味拼速度。
   - **经典动机的跨作品进化**：常把早期名曲的和声或旋律核心用新时代音色（Electro、DnB、现代 Trance）重构，制造系列粉丝极强的情怀共鸣。
   - **中高速清晰层次**：主速常落在 135~165 BPM，确保高速 16 分钢琴/合成器阶梯音符颗颗分明、毫无糊成一团的混沌感。
4. **反面清单**：
   - 避免把所有声部压成无法区分单音的混沌噪音墙（丧失“演奏感”）。
   - 避免开头 8 小节平淡无奇、缺乏标志性“出音”抓手。
   - 避免为了堆砌难度而写出违背乐器演奏逻辑与音乐美感的乱拍。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：严格重视前 2 秒的标志性主音/动机切入；150~164 BPM 下用干燥清晰的合成器/钢琴声部写古典式琶音，确保每个音符起音清晰可拆。
   - **② 短视频/宣传片 BGM**：前 3 秒“黄金钩子出音”法则直接通用于所有短视频留存率优化。
   - **③ 游戏/音游音乐**：若游戏具备“按键触发键音（Key Sound）”或强演奏感反馈，必须按 dj TAKA 范式将旋律/琶音/低音分轨写清，避免过度依赖不可切分的长滑音 Pad。
6. **教程 / 视频 / 课程**：
   - *4Gamer 深度长访谈：dj TAKA 谈 BEMANI 作曲史、Boss 曲责任感与 Trance 美学* — https://www.4gamer.net `[具体访谈直链未验证]` （来源：4Gamer 官方专访）
     - 详述创作旗舰 Boss 曲时的品质红线与心理博弈。
     - 分享将古典巴洛克乐理融入俱乐部 Trance 的旋律构思。
     - 探讨 20 年来随着玩家水平提升，音游曲编曲密度与曲风的演进。
   - *beatnation / 官方原声带特设访谈：关于“出音”与键音演奏感* — https://www.konami.com `[具体特设页直链未验证]` （来源：官方原声带专栏与 TV Asahi Music 对谈摘要）
     - 强调前数秒音色质感如何决定曲目在选曲列表中的命运。
     - 解析音乐结构与键位操作同步的“乐器模拟”设计思想。
     - 谈论自身过去名曲动机的再构筑（Reboot）策略。
7. **来源**：
   - 4gamer.net / futuregroove.jp / tv-asahi-music.co.jp / 573.jp / atwiki.jp / namu.wiki 检索结果 `[具体内页 URL 未验证]`

---

### 13. kors k（斎藤広祐）

1. **一句话定位**：日本俱乐部与音游界“混音工艺与音压美学”标杆，以极致整洁的 DAW 工程管理、精准微调的反拍贝斯律动与极具杀伤力的空间/压缩链横跨 Happy Hardcore、Dubstep 与 EDM。
2. **代表作**：
   - *Clione*（2000，BPM 147）
   - *SigSig*（2005，BPM 179）
   - *FIRE FIRE*（StripE 名义，2007，BPM 176）
   - *smooooch・∀・*（2008，BPM 177）
3. **核心手法**：
   - **“8 分反拍贝斯精切 + 前ノリ（微提前）”秘技**：在 Happy Hardcore（175~180 BPM）中，严格把 Offbeat Bass 按 8 分音符切干净，杜绝低频与 Kick 重叠；要增加冲劲时，把反拍 Bass 整体微提前几毫秒（前ノリ），瞬间拉满向前冲刺的 Groove。
   - **Insert 混响 + 后置压缩/饱和提音压**：打破传统 Send 混响做法，常直接在主音轨上 Insert 混响，紧接着串联压缩器与饱和器，把残响和干声一起压起、推厚，获得极强现代音压与包裹感。
   - **Xfer LFOTool 立体空间编舞**：高频使用 LFOTool 做精准侧链避让，同时给 16 分闭镲（Closed Hat）和琶音施加 Auto-pan 或随机 LFO，让高速高频声场产生三维流动感。
   - **A 型强迫症级轨道与色块管理**：DAW 内严格按功能分区命名、分色、编组，确保在复杂高速项目中零漏切低频、零总线失控。
   - **Waves + NI KOMPLETE 黄金工作链**：以 Waves 全家桶打牢混音与母带基本盘，用 MASSIVE X 等波表合成器制造强侵略性 Lead/Bass。
   - **高弹跳感人声/可爱风反差（如 *smooooch・∀・*）**：即使做极度可爱的电波/Candy Rave 曲，底层的 Kick/Bass 相位、侧链和音压依然维持顶级欧美俱乐部硬标准。
4. **反面清单**：
   - 避免反拍 Bass 尾音拖到下一拍 Kick 里造成低频相位打架。
   - 避免轨道命名混乱、盲目堆插件导致高频失控和混音返工。
   - 避免只把混响当“空间装饰”而不控制其动态与低频泥泞。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：在合成器渲染脚本中，实现“Kick 触发瞬间将 Bass 振幅硬归零”的严格切片，并将反拍 Bass 起始时间微提前 3~8 ms，同时对 16 分 Hi-hat 施加周期性 Pan 摆动。
   - **② 短视频/宣传片 BGM**：极高的音压与紧绷向前的冲劲，非常适合快节奏潮玩、手游宣发与电音卡点广告。
   - **③ 游戏/音游音乐**：作为“高音压、高弹性、零低频浑浊”的混音质检标准。
6. **教程 / 视频 / 课程**：
   - *『EDPクリエイターズ・ブック』音ゲー・トラック・メイク術（kors k 编）* — https://www.rittor-music.co.jp/product/detail/3116243008/ （来源：Rittor Music 出版物官方页）
     - 逐步骤拆解 Happy Hardcore 鼓组编排与“8 分切底 + 前ノリ”贝斯实操。
     - 展示其极度工整的 DAW 分色编组工程截图。
     - 讲解从单轨处理到总线的现代音压构建法。
   - *BEAT seeker with KOMPLETE 13（kors k × かめりあ × Hommarju）* — https://www.soundhouse.co.jp/material/line-campaign/dtm-special/ （来源：Soundhouse 官方企划）
     - 实机展示 DAW 工程与 MASSIVE X 音色设计细节。
     - 示范如何让凶猛的合成器音色保持清晰边界。
     - 分享商业音游与俱乐部单曲的制作切入点差异。
   - *ASCII.jp / Waves Japan kors k 专访：空间系与 LFOTool 进阶技巧* — https://ascii.jp `[具体专访直链未验证]` （来源：ASCII.jp / Waves Japan 器材访谈）
     - 详解 Insert 混响后接压缩/饱和推音压的独门技法。
     - 讲解 LFOTool 在侧链和 16 分 Hi-hat/琶音自动声像中的运用。
     - 分享 Waves 插件在高速舞曲动态控制中的常用组合。
7. **来源**：
   - https://www.rittor-music.co.jp/product/detail/3116243008/
   - https://www.soundhouse.co.jp/material/line-campaign/dtm-special/
   - ascii.jp / wavesjapan.jp / korsk.jp / namu.wiki 检索结果 `[具体内页 URL 未验证]`

---

### 14. cosMo@暴走P

1. **一句话定位**：将“超越人类极限的 240+ BPM 超高速歌唱/钢琴”与悲壮戏剧性完美结合的 Vocaloid 与音游双料传奇，“暴走系”高速 Boss 曲鼻祖。
2. **代表作**：
   - *初音ミクの消失*（2008，BPM 240）
   - *For UltraPlayers*（2013，BPM 201）`[具体年份/BPM 部分未验证]`
   - *エンドマークに希望と涙を添えて*（2015，BPM 257）`[具体年份/BPM 部分未验证]`
   - *ラクガキスト*（2012）`[具体年份未验证]`
3. **核心手法**：
   - **突破生理极限的高速（200~260 BPM）**：以“人类绝对唱不出/弹不出”为出发点，在 Piano Roll 密铺 1/16 连打音符，制造如机关枪般的压迫感与戏剧张力。
   - **“前段音色定乾坤”原则**：高度重视混音前的音源筛选与编曲避让，避免靠后期疯狂修 EQ 补救；在带人声曲目中坚持“主唱绝对优先”，为高速吐字在中高频（1.5~4 kHz）主动让出声道。
   - **极精细的音符力度与开口度控制**：调校高速电子人声或钢琴时，精细编辑每个音节的 Velocity、开口度（Opening）与音符间隙，消除连读黏连，保证 240 BPM 下字字/音音清晰锐利。
   - **超技巧摇滚/DnB 钢琴融合**：把 Guitar Rig 等吉他箱头模拟失真、高速双踩/DnB 碎鼓与密集古典风华彩钢琴结合，形成极具叙事感的“戏剧性高速交响摇滚”。
   - **长篇歌剧式情绪弧线**：即便在 2 分钟音游剪辑中，也保留“高速狂奔 → 骤然失重/悲情独白 → 终极加速冲刺”的强烈戏剧反转。
   - **音阶/琶音视觉化铺陈**：高难段常使用极具规律性的上下行高速音阶与跳音，既体现机械暴走感，又给音游谱师留下极具挑战的交互/楼梯素材。
4. **反面清单**：
   - 避免在 240 BPM 下把伴奏铺满中频，导致高速主旋律/主唱被完全淹没。
   - 避免用过长延音踏板（Sustain）让高速钢琴糊成浑浊和声团。
   - 避免只追求“快”而放弃旋律的悲壮/记忆点与故事起承转合。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：在 220~250 BPM 下生成高速主音序列时，强制将音符占空比（Gate/Staccato）压缩到 55%~75%，并给伴奏轨在中频 1.5~3.5 kHz 挖出 -3 dB 凹槽，保证高速连奏粒粒分明。
   - **② 短视频/宣传片 BGM**：适合信息密度极高的“极限挑战 / 倒计时暴走 / 燃向高潮”剪辑。
   - **③ 游戏/音游音乐**：作为“超高速终局冲刺曲”范式，务必在 32 小节极限连打后安排 4~8 小节悲情缓释段防玩家手部崩盘。
6. **教程 / 视频 / 课程**：
   - *SONICWIRE 官方访谈：cosMo@暴走P 谈“前段音色制作”与高速混音优先级* — https://sonicwire.com `[具体专访直链未验证]` （来源：SONICWIRE 创作者专访）
     - 分享如何在编曲阶段就用音色选择解决后期混音冲突。
     - 公开 Guitar Rig 与各类鼓组/节奏音源在重型高速曲中的搭配方式。
     - 强调高速主唱/主旋律绝不被伴奏吞没的频谱让位原则。
   - *Rittor Music 专访：高速人声调校（Velocity/Opening）与音游曲创作* — https://www.rittor-music.co.jp `[具体访谈直链未验证]` （来源：Rittor Music 访谈摘要）
     - 揭秘 *初音ミクの消失* 等超高速作品在 Piano Roll 上的音节间距微调技巧。
     - 讨论从初音ミク到 *For UltraPlayers* 等纯音游 Boss 曲的编曲共通点。
     - 解析如何通过节奏密度的极限反差表达故事结局感。
7. **来源**：
   - sonicwire.com / rittor-music.co.jp / livedoor.com / ticketjam.jp / iboibo.net 检索结果 `[具体内页 URL 未验证]`

---

### 15. REDALiCE（补充顶级）

1. **一句话定位**：日本最大 Hardcore 厂牌 HARDCORE TANO*C 创始人（2003），将 J-POP/ACG 旋律美学与 UK Hardcore/Gabber 重拍完美融合的 J-core 一代宗师。
2. **代表作**：
   - *ALiVE*（2011）`[具体年份/BPM 未验证]`
   - *Crimson Phoenix*（2013）`[具体年份/BPM 未验证]`
   - *Knight Rider*（with USAO，2018）`[具体年份/BPM 未验证]`
   - *Saikyo Stronger*（REDALiCE vs USAO，2020，BPM 205）
3. **核心手法**：
   - **“把 5~6 首歌的能量浓缩进 2 分钟”**：在 TANO*C DTM LAB 中明确提出音游曲核心法则——砍掉舞池冗长铺垫，让每 8 小节都塞满新创意与爆发力。
   - **Cubase + “三神器”高效配器**：长期使用 Steinberg Cubase，结合 J-core 经典的“三神器”（reFX Nexus + NI Massive + LennarDigital Sylenth1）辅以 Serum 与 Phalanx 鼓采样器，兼顾高速产出与音色饱和度。
   - **J-POP/ACG 人声主导的 Vocal Hardcore**：以抓耳的日系副歌和声（IV–V–iii–vi、IV–V–vi）和钢琴/清澈人声开场，随后无缝炸入 175~205 BPM 的强力四拍 Hardcore Drop。
   - **直白凶猛的舞池底层**：底鼓冲击与 Offbeat Bass 毫不手软，确保作品既能在音游机台听得清，也能在千人电音现场炸翻地板。
   - **前沿工具快速吸收**：近年积极将 AI 歌唱合成（如 ACE Studio）融入 Demo 与制作流程，保持极高迭代速度。
   - **联名/VS 曲目极化张力**：擅长与 USAO、t+pazolite 等厂牌成员做“vs”合作曲，通过两位作者标志性段落的 8~16 小节高速交替制造双倍戏剧张力。
4. **反面清单**：
   - 避免把 6 分钟俱乐部加长版直接原样照搬到 2 分钟音游曲中导致前戏过长。
   - 避免音色过于实验晦涩而丧失 J-core 标志性的爽朗上头感。
   - 避免忽视人声与主旋律在副歌中的绝对主角地位。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：按“8 小节情绪钢琴引入 → 8 小节加速军鼓 Build-up → 16 小节 180 BPM 全频段大副歌”的浓缩模板组织代码音轨，杜绝多余空转。
   - **② 短视频/宣传片 BGM**：高燃二次元手游 PV、联动活动宣传片的黄金结构模板。
   - **③ 游戏/音游音乐**：完美示范如何在一首 2 分钟曲目里保持“高商业传唱度 + 顶级爆发力”。
6. **教程 / 视频 / 课程**：
   - *HARDCORE TANO*C 官方 DTM LAB（REDALiCE 音游曲制作与编排讲解）* — https://www.tano-c.net `[具体 YouTube 直链未验证]` （来源：厂牌官方教学节目）
     - 阐述“将 5~6 首歌的点子浓缩进 1 首音游曲”的高密度构成观。
     - 实机展示 Cubase 中如何快速搭出 UK Hardcore / J-core 草稿。
     - 分享人声处理小技巧与副歌爆发力提升方法。
   - *REDALiCE 官网与 TANO*C Blog 插件清单揭秘* — https://redalice.net （来源：个人官网与厂牌技术博客）
     - 公开 Cubase + Nexus / Massive / Sylenth1 / Serum / Phalanx 的实战配置。
     - 介绍不同软合成器在钢琴、Pad、Pluck、主 Lead 间的分工逻辑。
     - 分享多年运营 HARDCORE TANO*C 与商业音游供曲的经验。
7. **来源**：
   - https://redalice.net
   - https://www.tano-c.net
   - tanocblog.net / wikiwiki.jp / spotify.com 检索结果 `[具体内页 URL 未验证]`

---

### 16. USAO（补充顶级）

1. **一句话定位**：HARDCORE TANO*C 顶梁柱，日本最早深耕重型 Frenchcore/Hardstyle 的先锋之一，以 FL Studio 打造的“极致重低音 Kick × Brostep/Dubstep 暴烈跨界”称霸各大音游高难榜。
2. **代表作**：
   - *Cyaegha*（2018，BPM 200）`[具体年份/BPM 部分未验证]`
   - *Climax*（2019，BPM 190）
   - *Saikyo Stronger*（with REDALiCE，2020，BPM 205）
   - *Big Daddy*（2017）`[具体年份未验证]`
3. **核心手法**：
   - **FL Studio 重型 Kick 炼金术**：主力 DAW 为 FL Studio，对 Kick 音色极度偏执，常结合 Xfer Serum、Native Instruments Supercharger GT 与自带限幅/失真链打磨出极具弹力与压迫感的重型 Kick。
   - **Frenchcore（190~205 BPM）× Brostep/Dubstep 无缝切换**：在 190~200 BPM 高速四拍 Frenchcore Drop 后，骤然拉入半速（95~100 BPM 体感）撕裂感极强的 Brostep Growl Bass Drop，把欧系 Hardcore 与美系 Bass Music 融为一体。
   - **高弹跳感 Offbeat Bass 与节奏呼应**：Frenchcore 段落地鼓与反拍低音咬合极其紧致，配合短促人声口号（One-shot Vocal）制造让人忍不住点头的物理律动。
   - **高张力精简编曲（Less is More 的重型美学）**：Drop 中不盲目堆砌 20 条花哨旋律，而是给重型 Kick、撕裂 Bass 与极简强力主音留出巨大动态空间，换来恐怖的声压冲击。
   - **Euphoric Frenchcore 史诗反转**：后期作品常在暴力 Drop 间夹入极具感染力的弦乐/钢琴/明亮主音 Euphoric 段，兼顾凶悍与感动。
   - **精准的打击停顿（Fake Drop / Breath）**：善用 1~2 拍的突然断音接一声短促 Bass 咆哮或口号，制造极强的音游卡点爽感。
4. **反面清单**：
   - 避免在凶猛的 Growl Bass / Frenchcore Kick 旁边塞进过多廉价高频杂音抢占动态。
   - 避免低频缺乏弹性、被限幅器压死成没有瞬态的扁平噪音。
   - 避免半速 Brostep 与全速 Frenchcore 切换时缺乏鼓组过门铺垫。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：在 190~200 BPM 曲中，用“全速 4/4 重 Kick + 反拍 Sub”与“半速 1/2 拍重拍 Snare + FM 调制锯齿波 Growl”交替编排，极大丰富听觉维度。
   - **② 短视频/宣传片 BGM**：动作/机甲/赛博格斗剪辑的终极核弹 BGM 模板。
   - **③ 游戏/音游音乐**：极其适合需要强烈重低音反馈和节奏变速反差的高级/Boss 曲。
6. **教程 / 视频 / 课程**：
   - *USAO FL Studio Kick 制作与插件链公开片段* — https://www.tano-c.net `[具体 YouTube 直链未验证]` （来源：作者社交媒体/YouTube 公开制作画面汇总）
     - 展示 FL Studio 环境下重型 Hardcore/Frenchcore Kick 的分层与波形塑形。
     - 演示 Serum 与 NI Supercharger GT 在增加低频饱和度与压缩冲击力上的作用。
     - 讲解如何保留 Kick 敲击感的同时维持极高响度。
   - *HARDCORE TANO*C 访谈与作品解析：从硬派 Frenchcore 到 Brostep 融合* — https://www.tano-c.net （来源：TANO*C 官方档案与 TuneCore 艺人志）
     - 回顾 2006 年加入 TANO*C 以来在日本开拓 Hardstyle/Frenchcore 的历程。
     - 分析如何把欧美 Bass Music 音色设计逻辑移植到 190~205 BPM 音游曲中。
     - 总结重型舞曲在商业音游中的结构精简技巧。
7. **来源**：
   - https://www.tano-c.net
   - tunecore.co.jp / atwiki.jp / chunirec.net / wikiwiki.jp 检索结果 `[具体内页 URL 未验证]`

---

## 二、Hard Dance Music（HDM）六大子风格

### 1. Hardstyle（Euphoric / 现代主流 Hardstyle）

1. **一句话定位**：起源于荷兰、以 150 BPM 左右标志性“音高失真底鼓（Pitched Distorted Kick）”与宏大史诗旋律定义全球大型电音节的核心硬派舞曲风格（代表：Headhunterz、Brennan Heart、Sub Zero Project）。
2. **代表作**：
   - Headhunterz – *The Power of the Mind*（2007，BPM 150）
   - Brennan Heart & Wildstylez – *Lose My Mind*（2012，BPM 150）
   - Headhunterz – *Destiny*（2017，BPM 150）
   - Sub Zero Project & D-Block & S-te-Fan – *Darkest Hour (The Clock)*（2019，BPM 150~152）
3. **核心手法**：
   - **标准 BPM 锁定 150 BPM（现代区间 150~155 BPM）**：兼具重锤厚重感与大型现场跳跃律动。
   - **分层 Kick 设计（Punch/Tok + Tail + Pitch）**：
     - **Punch（Tok）**：独立轨道，占据 1~5 kHz 敲击瞬态，经急速下坠音高包络（10~20 ms）与硬削波保证穿透力。
     - **Tail（失真尾音）**：以 909/合成正弦波经多级失真（Decapitator / Trash / Waveshaper）+ 中频雕琢（EQ 挖掉 200~400 Hz 浑浊、突出中频咬合）制成；Sub 根音（40~80 Hz）**必须严格调音至曲目调式根音**并随和弦根音走 Pitch 变化。
   - **Reverse Bass 驱动前奏**：将干净或轻失真底鼓尾音反转，放在 8 分反拍（1 **&** 2 **&** 3 **&** 4 **&**）并强侧链避让正拍 Kick，形成极具吸入感的推进波浪。
   - **经典三段式结构（Mid-Intro → Melodic Breakdown → Climax / Anti-Climax）**：
     - **Intro / Mid-Intro（16~32 小节）**：反向贝斯或重鼓律动 + 电影化人声铺陈。
     - **Breakdown（16~32 小节）**：抽离底鼓，引入弦乐/钢琴/主唱与宏大主旋律；后接 8~16 小节 Snare Roll（1/4 → 1/8 → 1/16 → 1/32）与白噪上扫。
     - **Anti-Climax vs. Climax（各 16~32 小节）**：Anti-Climax 撤掉旋律只留凶猛 Kick 变奏与 Screech（Sub Zero Project 拿手）；Climax 全面释放多层宽广 Supersaw 宏大旋律与调音 Kick Tail（Headhunterz/Brennan Heart 招牌）。
   - **史诗小调/扬升和声**：高频采用 `i – VI – III – VII`、`VI – VII – i – i` 等史诗级进行，旋律跨越 1.5~2 个八度，极具大合唱感染力。
   - **强侧链与立体声控制**：所有 Lead/Pad 对 Kick 做 6~10 dB 深度侧链（Attack 0.1~2 ms）；300 Hz 以下严格单声道，高频 Supersaw 与大型 Hall 混响（高通 250 Hz+）极致拉开声场。
4. **反面清单**：
   - 避免 Kick Tail 音高与主和弦根音差半音（必然引发灾难性相位冲突与低频浑浊）。
   - 避免在 Punch 与 Tail 衔接处不做相位对齐导致底鼓发空。
   - 避免让长尾混响未做侧链直接糊在下一拍 Punch 上。
   - 避免单靠一个失真插件暴力推大而不做“失真 → EQ → 失真”迭代塑形。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：将 Kick 拆为两个独立合成函数——`tok`（高频短促正弦扫频 1500 Hz → 150 Hz，20 ms）+ `tail`（基频 50~70 Hz 经 `tanh`/硬削波 + 带通共振滤波，严格按和弦根音定频），两者无缝拼接即得正宗 Hardstyle Kick。
   - **② 短视频/宣传片 BGM**：150 BPM 的 Climax 极其适合史诗级产品揭晓、电竞总决赛开场与热血高燃混剪。
   - **③ 游戏/音游音乐**：Anti-Climax 适合做节奏型重拍读谱段，Climax 适合做高潮连打/长押爆发段，对比极强。
6. **教程 / 视频 / 课程**：
   - *Sub Zero Project Masterclass（Harderclass 官方大师课）* — https://harderclass.com/programs/sub-zero-project-masterclass （来源：Harderclass 官方课程页）
     - 拆解现代 Psy-Hardstyle 与电影化 Kick（Punch + Tail 调音）的完整工程链。
     - 演示如何通过 Anti-Climax 打破听众预期制造现场爆点。
     - 讲解史诗级 Breakdown 编配与高响度母带削波策略。
   - *Headhunterz Studio Sessions / Hardstyle 制作剖析* — https://harderclass.com `[具体 YouTube 直链未验证]` （来源：官方教学平台与社区整理）
     - 讲解如何写出极具情感共鸣的 Euphoric Hardstyle 旋律与和声。
     - 演示如何将多轨失谐 Supersaw 与温暖有弹性的 Kick Tail 融为一体。
     - 拆解 Reverse Bass 与 Mid-Intro 能量递进。
7. **来源**：
   - https://harderclass.com/programs/sub-zero-project-masterclass
   - https://harderclass.com
   - soundhouse.co.jp / tracksensei.com / headhunterz.com / discogs.com 检索结果 `[具体内页 URL 未验证]`

---

### 2. Rawstyle（含 Xtra Raw）

1. **一句话定位**：Hardstyle 的暗黑极端化分支，以 150~160 BPM 下极其凶残的多形态底鼓（Gated Kick / Zaag Kick）、金属尖啸（Screech）与密集假 Drop/Kick Roll 主导当代硬派舞池。
2. **代表作**：
   - Sub Zero Project – *The Project*（2017，BPM 150）
   - Sub Zero Project – *Trip to Mars (Astronauts)*（2021，BPM 150~155）
   - Rebelion / Aversion 现代 Xtra Raw 代表作系列（2022~2024，BPM 155~160）`[具体单曲年份未验证]`
3. **核心手法**：
   - **提速至 150~160 BPM**：较传统 Euphoric 更急促凶狠，并频繁使用三连音/16 分 Kick Roll 制造压迫感。
   - **多形态 Kick 轮换（每 4~8 小节必换 Kick）**：
     - **Gated Kick**：将重度削波/折叠失真的 909 类底鼓接在 Noise Gate（快 Attack、短 Hold、陡 Release）之后，强行截断残响尾音，制造工业泵感“嘶-咔”律动。
     - **Zaag Kick（锯齿链锯底鼓）**：用 Serum 堆叠多声部失谐锯齿/方波 + FM + 音高弯折（Pitch Monster 等），串联多级失真 → 硬削波 → Bitcrush → 包络低通，产生如电锯撕裂中高频的连续轰鸣底鼓。
     - **Raw Punch + Laser Tail**：极硬高频 Tok 搭配剧烈音高滑坠的激光感尾音。
   - **Neuro 式金属尖啸（Screeches）**：在 Serum/Vital 中用失谐锯齿或金属波表，**先重度失真（如 Saturn/Wavefolder）再接高共振带通/低通滤波**，用快速 LFO/包络扫出人声元音感咆哮，随后再重采样（Resample）切片倒放；混响必须严切低频。
   - **Fake Drop 与 Kick Switch-up 结构**：极度强调反转戏耍——Build-up 满载后突然静默 1~2 拍，先放 2 拍假底鼓，随即轰出完全不同音色的重型 Zaag/Gated Kick。
   - **极简暗黑和声**：以小二度（Phrygian 弗里吉亚调式：i – bII）和单音暗黑无人机（Drone）为主，旋律大幅让位于音色暴力与节奏欺骗。
4. **反面清单**：
   - 避免整首 32 小节 Drop 只用同一颗毫无变化的 Kick（会被视为过时）。
   - 避免在 Zaag Kick 与 Screeches 共存时不做动态 EQ 抑制 2~4 kHz（极易炸耳）。
   - 避免甜蜜阳光的大调和弦与柔软弦乐破坏暗黑工业压迫感。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：可用代码合成 Gated Kick（失真鼓声 + 硬包络门控截断）与 Phrygian 小二度尖啸（先硬削波锯齿波再过带通滤波扫频），非常适合做反派/机械 Boss 音效与战歌。
   - **② 短视频/宣传片 BGM**：Fake Drop 的 1 拍留白接重击极其适合格斗/射击游戏“爆头/处决/大招定格”卡点。
   - **③ 游戏/音游音乐**：作为“强节奏欺骗与重拍切换型”中高速曲目，每 8 小节换一次鼓型直接对应谱面手感切换。
6. **教程 / 视频 / 课程**：
   - *Hardcultr / On Point Samples Rawstyle Kick & Screech 制作指南* — https://harderclass.com `[具体站外文章直链未验证]` （来源：Hardstyle/Rawstyle 专业制作博客检索摘要）
     - 分步演示 Gated Kick（失真后置 Gate）与 Zaag Kick（Serum 失谐锯齿 + 多级削波）的调制链路。
     - 拆解“先失真后滤波”的 Neuro Screech 经典路由。
     - 提供 16~32 小节 Rawstyle Drop 中每 8 小节切换 Kick 形态的编排蓝图。
   - *Sub Zero Project Masterclass（Raw/Psy Kick 专项）* — https://harderclass.com/programs/sub-zero-project-masterclass （来源：Harderclass 官方课程）
     - 示范电影感暗黑前奏如何过渡到极硬 Raw Kick Anti-Climax。
     - 讲解多段削波与 -3~-6 dB 预留余量（Headroom）防止母带崩成白噪的要点。
     - 剖析 Rawstyle 与主旋律并存时的频段让位。
7. **来源**：
   - https://harderclass.com/programs/sub-zero-project-masterclass
   - hardcultr.com / onpointsamples.com / soundhouse.co.jp 检索结果 `[具体内页 URL 未验证]`

---

### 3. Hardcore / Gabber（Mainstream Hardcore）

1. **一句话定位**：起源于 1990 年代鹿特丹的硬核电音始祖，以 160~185 BPM 持续轰鸣的迭代失真 TR-909 底鼓与暗黑工业氛围著称（代表：Angerfist、Neophyte、Mad Dog）。
2. **代表作**：
   - Angerfist – *Criminally Insane*（2006，BPM 172）
   - Angerfist – *Knock Knock*（2014，BPM 180）
   - Angerfist – *Solid Stigma*（2019，BPM 180~185）
3. **核心手法**：
   - **主流 BPM 区间 165~185 BPM**（经典 172~180 BPM，Uptempo 分支推至 200+ BPM）。
   - **迭代式 909 Kick 炼成法（Distortion → EQ → Distortion → EQ）**：
     - 源头为调过音的 Roland TR-909 Kick（或 D16 Nepheton 等仿真），保留尖锐 Tok 与长衰减尾音。
     - **Stage 1**：高通切掉 20~30 Hz 极低泥泞，进 Wavefolder/Diode 硬削波（如 Misstortion / MWaveFolder / KClip）把正弦尾音推成富含泛音的方波质感。
     - **Stage 2**：用窄 Q 值 EQ 在 **600 Hz ~ 2.5 kHz 狠狠拉起鼻音/咆哮共振峰**（Angerfist 标志性中频尖啸），再送入吉他箱头模拟（Guitar Rig）或磁带饱和软化刺耳毛刺并粘合。
     - **Stage 3（分频护 Sub）**：将 100 Hz 以下单独拆分保持纯净单声道正弦 Sub 尾音，仅对 100 Hz 以上施加极端失真，杜绝互调失真毁掉胸口撞击感。
     - **Stage 4**：进 Soft Clipper + Brickwall Limiter，波形呈致密“香肠状”但仍留可见瞬态尖峰；全局 **100% 单声道兼容检验**。
   - **短混响反转垫底技巧**：将失真 Tail 进极短 Room 混响导出并反转，低切后贴在下一颗 Kick 前做金属吸附质感。
   - **恐怖/动作片人声采样 + 工业暗黑和声**：大量使用电影念白、低沉小调弦乐、Hoover 合成器与简单直白的 4~8 小节反复洗脑暗黑主音。
   - **直拍与碎拍交替**：全速 4/4 Gabber 轰炸与 Broken-beat（破拍/反拍重击）及密集 16 分 Snare/Kick Fill 交替保持凶猛张力。
4. **反面清单**：
   - 避免把立体声加宽效果加在 120 Hz 以下的 Gabber Kick 上（俱乐部音响直接相位抵消变空）。
   - 避免单靠一个失真插件拉满增益而不加中频共振 EQ 塑形（只会得到平板廉价的破音）。
   - 避免过多花哨的高频和弦音色与 Gabber Kick 标志性的 600 Hz~2.5 kHz 失真中频抢地盘。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：严格按“分频双轨”写代码——低频轨输出纯净单声道 50 Hz 音高包络正弦波，中高频轨（>100 Hz）串联 `biquad peaking EQ (800~1800 Hz, +10 dB)` → `hard clip/tanh` → `soft clip`，即可用纯代码复刻专业级 Gabber Kick。
   - **② 短视频/宣传片 BGM**：适合极限运动、暗黑赛博朋克、恐怖逃杀类高肾上腺素短片。
   - **③ 游戏/音游音乐**：作为“暴力直拍耐力段”的核心底鼓语言，适合与音游高密度纵连/双押重拍配合。
6. **教程 / 视频 / 课程**：
   - *Angerfist Masterclass（经典 Hardcore 制作与 909 Kick 解析）* — https://www.youtube.com `[具体视频直链未验证]` （来源：Angerfist 官方/社区公开大师课记录）
     - 演示从原始 909 Kick 通过多级 EQ 与失真迭代塑造成招牌咆哮底鼓的全流程。
     - 讲解暗黑 Hardcore 和弦进行与 Hoover/金属主音的编排方法。
     - 分享 175~180 BPM 下保持强劲低频冲击力的单声道兼容与限幅原则。
   - *Harderclass Neophyte / Mad Dog 课程系列* — https://harderclass.com （来源：Harderclass 官方平台）
     - 传授经典鹿特丹 Gabber 到现代 Mainstream Hardcore 的分频失真技法。
     - 解析电影人声采样、工业噪点与 Break 段的张力营造。
     - 展示如何做到 -5~-7 LUFS 俱乐部高响度同时不损失敲击感。
7. **来源**：
   - https://harderclass.com
   - onpointsamples.com / renoise.com / teknovault.com / hardcultr.com 检索结果 `[具体内页 URL 未验证]`

---

### 4. Frenchcore（现代旋律派 / Euphoric Frenchcore）

1. **一句话定位**：由法国硬核演变、经荷兰领军人物（Dr. Peacock、Sefa）革新为“200 BPM 狂暴失真底鼓 × 弹跳反拍低音 × 华丽古典/民谣交响旋律”的高燃硬核分支。
2. **代表作**：
   - Dr. Peacock – *Trip to Bangladesh*（2018，BPM 200）
   - Dr. Peacock & Sefa – *This Life Is Lost*（2018，BPM 200）
   - Sefa – *In De Hemel*（2018，BPM 200）
   - Sefa – *Isolde*（2023，BPM 200）
3. **核心手法**：
   - **黄金标准 200 BPM**（范围 195~215 BPM），赋予乐曲极强的狂欢疾走冲力。
   - **Frenchcore 专属 Kick + 弹跳 Offbeat Bass 组合**：
     - **Kick**：将紧致高频 Punch（1~3 kHz 敲击）与急速扫频至根音（30~50 Hz）的正弦 Sub Tail 结合，经多级串联失真（软削波饱和 → BazzMurda/CamelCrusher 硬失真 → 切掉 200~400 Hz 泥泞）并**精确调音至曲目调式根音**。
     - **Offbeat Bass（灵魂弹跳感）**：稳稳落在反拍（1 **&** 2 **&** 3 **&** 4 **&**），多用经过低通滤波、短 Decay/零 Sustain 的锯齿/方波混合音色，对 Kick 施加极重侧链压缩，制造区别于 Gabber 的强力“咚-嘣-咚-嘣”弹跳步态。
   - **古典/民谣原声乐器大融合**：在 Breakdown 阶段常退回半速（100 BPM 体感），大量使用真实大钢琴（Keyscape/Pianoteq）、拨奏/连奏小提琴弦乐、古典吉他、手风琴（Accordion）甚至各国民族乐器构建优雅情绪，再经军鼓加速直接拉回 200 BPM 狂暴 Drop。
   - **古典五度圈与小调和声**：高频运用五度圈进行（如 `Am – Dm – G – C – F – Bdim – E – Am`）或和声小调（`i – VI – III – V7`），使旋律天然带有巴洛克/浪漫派宏大气质。
   - **高八度旋律穿透 Drop**：进入 200 BPM Drop 后剥离繁复中低频管弦铺垫，让重型 Kick + Offbeat Bass 占据中低频，高八度明亮 Lead 奏响古典主题形成绝妙对比。
4. **反面清单**：
   - 避免丢失 8 分反拍低音的弹跳呼吸（若 Kick 尾音拉满整拍吞掉反拍，就会退化成普通 Uptempo/Gabber）。
   - 避免在 200 BPM Drop 中原封不动保留浑厚的低音大提琴/大鼓管弦铺底与 Frenchcore 低频打架。
   - 避免旋律缺乏古典动机展开、流于单调的 2 小节循环。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：200 BPM，小调五度圈进行；Breakdown 用清澈钢琴/拨弦半速演奏，Drop 切换“短促调音失真 Kick（正拍）+ 低通短包络弹跳 Bass（反拍）+ 高八度方波/锯齿主音”。
   - **② 短视频/宣传片 BGM**：优雅古典瞬间切入 200 BPM 狂欢的极致反差，是“高格调鬼才混剪/战损燃向 PV”的必杀技。
   - **③ 游戏/音游音乐**：200 BPM 的清晰正反拍弹跳对音游交互与双押极为友好（如 USAO、Laur 的诸多音游神曲均深度吸收此技法）。
6. **教程 / 视频 / 课程**：
   - *Sefa Masterclass 2.0（Harderclass 官方课程）* — https://harderclass.com/programs/sefa_masterclass_2 （来源：Harderclass 官方课程页）
     - 完整展示从古典钢琴即兴写作主题到转入 DAW 编曲的流程。
     - 拆解代表作级的 200 BPM 宏大结构、情绪起伏与管弦搭配。
     - 讲解高密度 Frenchcore 混音与底鼓/反拍低音的精确平衡。
   - *Dr. Peacock Masterclass 2.0（Harderclass 官方课程）* — https://harderclass.com/programs/dr_peacock_masterclass_2 （来源：Harderclass 官方课程页）
     - 从零手把手制作现代 Frenchcore Kick 与弹跳 Offbeat Bass。
     - 示范使用 Kontakt、Omnisphere 编配古典与异域民谣旋律。
     - 详解 200 BPM 轨道整理、能量递进与商业化打磨思路。
7. **来源**：
   - https://harderclass.com/programs/sefa_masterclass_2
   - https://harderclass.com/programs/dr_peacock_masterclass_2
   - frenchcoreworldwide.store / edmhousenetwork.com 检索结果 `[具体内页 URL 未验证]`

---

### 5. Happy Hardcore / UK Hardcore

1. **一句话定位**：发源于 90 年代英国 Rave 文化、以 170~175 BPM 明亮亢奋旋律、巨大 Supersaw 音墙与弹性反拍贝斯构成现代高能正能量硬核舞曲（代表：Darren Styles、Stonebank、Technikore）。
2. **代表作**：
   - Stonebank – *Stronger*（feat. EMEL，2015，BPM 170~175）
   - Stonebank – *All Night*（2016，BPM 170~175）
   - Technikore & JTS – *Worlds Collide*（2016，BPM 170~175）
   - Technikore – *Meet Her At The Love Parade*（2020，BPM 170~175）
3. **核心手法**：
   - **精准 BPM 170~175 BPM**：比 Hardstyle 轻快疾走，比 Frenchcore 留出更多空间给流行人声与丰满和弦。
   - **短促高弹性 Kick（不拖泥带水）**：175 BPM 下每拍仅约 343 ms，Kick 必须收短（总长常在 160~220 ms），由紧致高频/中频 Punch（100~200 Hz 胸口撞击 + 高频点击）与调音电子 Sub 合成，轻度软削波/磁带饱和粘合后压入限幅器。
   - **Acid 咬合感 Offbeat Bass**：落在 8 分反拍（1 **&** 2 **&** 3 **&** 4 **&**），以锯齿波 + 低八度方波/Sub 组合过 24 dB 低通滤波，**给每颗反拍音符加尖锐衰减滤波包络**，形成咬牙弹跳的推进力；在 Kick 基频处（如 60 Hz）微挖槽、100~200 Hz 轻提颗粒感，并辅以快速侧链。
   - **宽广多声部 Supersaw 音墙**：单振荡器 7~9 声部大失谐锯齿波 + 低八度子振荡器 + 白噪空气层，叠加高八度亮 Pluck 勾勒主旋律；300 Hz 以下严格单声道，高频铺开大型高通 Hall 混响与立体声 Ping-pong 延迟。
   - **情绪张弛结构**：经典俱乐部版 4:30~6:00（Intro 16~32 → Build-up 16~32 → Climax 1 32~64 → 抽鼓钢琴/人声 Breakdown 32~64 → Build-up 2 → Climax 2 → Outro）；音游化时压缩为一半小节数。
   - **昂扬大调与扬升小调和声**：高频采用 `I – V – vi – IV`、`vi – IV – I – V` 等极易上口的 Hands-up/Trance 进行，配合高音女声或清澈钢琴分解和弦。
4. **反面清单**：
   - 避免在 175 BPM 下使用长达 300+ ms 的重拖尾 Hardstyle Kick（直接撞碎反拍 Bass）。
   - 避免 Supersaw 中低频（<300 Hz）带立体声扩展导致混音发虚。
   - 避免主旋律节奏过于细碎拗口、失去大合唱级爽快感。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：172~175 BPM，Kick 长度严控 ≤180 ms，反拍 Bass 加快速低通衰减包络（Decay 80~120 ms），主音用 5~7 路微失谐锯齿波叠加，是代码合成电子爽曲最稳妥的配方。
   - **② 短视频/宣传片 BGM**：活力满满、接受度极高，适合游戏活动宣传、二次元混剪与元气开箱/转场。
   - **③ 游戏/音游音乐**：Ryu☆、kors k、DJ Noriken、REDALiCE 等大量经典音游曲的直接基因库，手感轻快顺畅、老少皆宜。
6. **教程 / 视频 / 课程**：
   - *UK Hardcore Production Breakdown（170~175 BPM Kick / Offbeat Bass / Supersaw 全流程）* — https://www.youtube.com `[具体视频直链未验证]` （来源：YouTube 英文 Hardcore 制作教程汇总）
     - 拆解 175 BPM 下短促 Kick 与 Offbeat Bass 的时值切割与 EQ 互补（60 Hz vs. 100~200 Hz）。
     - 演示 Serum/Spire/Sylenth1 堆叠 7~9 声部 Supersaw 音墙与 300 Hz 单声道法则。
     - 讲解 Build-up 军鼓加速与双 Climax 结构编排。
   - *SoundCreatorsLab. Vol.2（DJ Noriken 现代 UK Hardcore 工程拆解）* — https://www.tano-c.net `[具体视频直链未验证]` （来源：日本专业 DTM 教学企划）
     - 展示日式精细审美对英式 UK Hardcore 音色与侧链的本土化升级。
     - 解析如何在高能 Supersaw 中给主唱和主钢琴切出空间。
     - 分享母带级高响度与瞬态保护平衡点。
7. **来源**：
   - https://www.tano-c.net
   - reddit.com / youtube.com / spotify.com 检索结果 `[具体内页 URL 未验证]`

---

### 6. J-core（日式硬核 · 音游与同人圈）

1. **一句话定位**：将欧美 Gabber、UK Hardcore、Speedcore 与日本动漫/游戏/电波/同人文化深度嫁接的本土硬核总称，以超高旋律信息密度、频繁风格突变与“为音游而生”的紧凑结构独步全球。
2. **代表作**：
   - *HARDCORE SYNDROME* 系列合辑（HARDCORE TANO*C，2007 至今）
   - REDALiCE vs USAO – *Saikyo Stronger*（2020，BPM 205）
   - Camellia – *Exit This Earth's Atmosphere*（2015，BPM 170）
   - t+pazolite – *Oshama Scramble!*（2015，BPM 190）
3. **核心手法**：
   - **极宽高速 BPM 带（170~220+ BPM，Speedcore 支流达 300+ BPM）**：天然追求比欧洲同类更快的疾走感与每小节更高音符密度。
   - **超密旋律与和声复杂度（区别于欧系极简）**：拒绝欧系硬核长达 32 小节的纯极简鼓点循环，而是高频采用日系王道进行（IV–V–iii–vi）、离调转调、高速钢琴/Chiptune 琶音与复杂对位副旋律。
   - **亚文化采样与高音可爱化**：大量融入动漫/视觉小说人声切片、Vocaloid、8-bit 游戏音效、电波喊麦与升调萌系人声（Kawaii Aesthetics），与暴烈失真 Kick 形成标志性“反差萌”。
   - **压缩型“音游尺”爆发结构**：单曲精华高度浓缩在 1:45~2:20 内（每 8~16 小节必换一次编曲形态或子流派），Drop 间穿插 4~8 小节急停、变拍或爵士/交响过门。
   - **高清晰度现代 Kick 设计**：吸收 Hardstyle Pitch Kick、UK Hardcore 短弹性 Kick 与 Frenchcore 反拍低音，但整体更注重**中高频瞬态利落**，确保在海量合成器与钢琴密集演奏下依然能被玩家听清每颗拍点。
   - **同人厂牌协同迭代**：以 HARDCORE TANO*C、Diverse System 等厂牌合辑为试验田，通过 M3/Comiket 半年一次的高频发行不断内卷出新音色（如将 Brostep、Artcore、Psytrance 迅速吞并进 Hardcore 骨架）。
4. **反面清单**：
   - 避免长达 1 分钟的单调 Dj-friendly 极简纯鼓前奏（同人与音游听众会直接切歌）。
   - 避免忽视旋律钩子与记忆点、只做纯低频工业循环。
   - 避免单薄低配的混音（当代一线 J-core 音压已与欧美一线电音节同级，常达 -6~-8 LUFS）。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：将 Chiptune 脉冲波琶音（极契合代码生成）直接嫁接到 180~200 BPM 的失真 Kick + 反拍 Bass 上，每 8 小节转一次和弦或切入一次 1 拍停顿，就是最地道的 J-core 骨架。
   - **② 短视频/宣传片 BGM**：二次元、独立游戏、快节奏动画混剪的天选之声，单位时间信息密度最高。
   - **③ 游戏/音游音乐**：几乎天然为音游机台与移动端节奏游戏定制，自带“2 分钟高能起伏 + 清晰点击音锚点”。
6. **教程 / 视频 / 课程**：
   - *HARDCORE TANO*C 官方频道与 DTM LAB 系列* — https://www.tano-c.net （来源：J-core 核心厂牌官方站）
     - 集结 REDALiCE、t+pazolite、USAO、DJ Noriken、Laur 等一线大牛的实战制作观。
     - 系统呈现 J-core 融合 UK Hardcore、Speedcore、Frenchcore、Artcore 的制作方法。
     - 提供官方采样包与预设作为行业声音标杆。
   - *SONAA 专题解析：J-core 的音乐基因、同人生态与音游共生关系* — https://sonaa.ca `[具体文章直链未验证]` （来源：电子音乐深度评论站）
     - 对比欧系 Gabber 极简主义与日式 J-core 超密旋律美学的结构差异。
     - 梳理 Comiket/M3 同人合辑与商业音游双向输血的产业闭环。
     - 总结 FL Studio / Cubase + Sylenth1 / Serum 在 J-core 中的核心地位。
7. **来源**：
   - https://www.tano-c.net
   - https://diverse.jp
   - sonaa.ca / wikipedia.org 检索结果 `[具体内页 URL 未验证]`

---

## 三、「为谱面而作曲」

1. **一句话定位**：音游曲不是普通听觉作品，而是“用音频写就的交互式关卡设计”——作曲阶段必须同步逆推玩家体力、读谱节奏与谱师采音空间。
2. **代表作（典型范例）**：
   - dj TAKA – *V*（2001，键音演奏感教科书）
   - Ryu☆ – *starmine*（2000，2 分钟爽快起承转合模板）
   - xi – *FREEDOM DiVE↓*（2008，耐力物量与钢琴恢复段平衡）
   - LeaF – *Aleph-0*（2016，叙事型极端变速 Soflan 范例）
3. **核心手法**：
   - **严格控制游戏版曲长（1:30 ~ 2:30，黄金区间 1:50 ~ 2:10）**：兼顾街机翻台率与玩家高度专注的生理极限；在 2 分钟内压缩完成“Intro（4~8 小节）→ A/B 段（16~24 小节）→ 副歌/Drop 1（16 小节）→ Break 休息/变奏（8~16 小节）→ 终极高潮/大副歌（16~32 小节）→ 干脆 Outro（2~4 小节）”。
   - **开头预留空拍/引导拍（Lead-in & Count-in）**：曲目 0:00 后切忌第 1 毫秒立刻爆发极难连打；常规留出 **0.5~2 秒静默或 2~4 小节清晰拍点引导（如 Hi-hat 计数、单音钢琴、过滤底鼓）**，让玩家大脑锁定 BPM 与判定偏移。
   - **节奏密度曲线与“体力恢复区（Break）”设计**：高难曲不可从头到尾 100% 满负荷轰炸，必须遵循“波浪递增”密度曲线——A/B 段控在 40%~60% 密度，Drop 1 推至 80%，中段刻意安排 **8~16 小节抽鼓或长音（Long Note）恢复区** 让手指/手臂回血，最终 16~32 小节拉至 100% 终极爆发。
   - **清晰可打击的发音瞬态（Transient Clarity）**：凡打算给谱师采音（映射为音符）的声部，起音（Attack）必须控制在 **< 10 ms**；切忌用慢启（Attack > 40 ms）的 Pad 或糊掉的滑音充当主采音轨。
   - **用切分、三连音与复合拍给谱师留创作空间**：适度在 4/4 直拍中穿插 **3 连音、6 连音、附点切分（3+3+2）、16 分短促滚奏与 1~2 拍突然休止**，这些“声部里的钩子”能直接激发谱师写出令人拍案叫绝的交互、纵连与换手段落。
   - **审慎使用变速（Soflan）与停顿**：变速必须服务于音乐情绪转折（如 Breakdown 降半速、终段加速冲刺），且在变速前 1~2 拍最好有明显听觉预警（反向音效、军鼓减速、滤波骤闭），避免毫无征兆的“初见杀”。
   - **作曲家访谈中的核心共识**：
     - **dj TAKA**：强调按乐器发声逻辑分轨写清，让玩家敲击时拥有“模拟演奏真实乐器”的同步快感。
     - **Ryu☆**：以自身音游玩家直觉出发，刻意在副歌前埋设口号与明确切点，确保“敲起来爽”。
     - **REDALiCE / t+pazolite**：主张压缩冗长前戏、高密度埋设转折与清晰的瞬态停顿，让谱师（譜面作成者）一眼就能找到最爽的采音落点。
4. **反面清单**：
   - 避免直接把 5 分钟俱乐部 Extended Mix 粗暴淡出截断成 2 分钟（缺乏高潮收束与结尾定格感）。
   - 避免连续超过 32 小节（约 40 秒以上）无任何喘息间隙的全速满密轰炸（导致玩家纯体力崩溃、谱面丧失起伏美感）。
   - 避免整首曲子节奏像节拍器一样从头到尾只有单调 4 分/8 分平铺，让谱师无音可采、只能强行胡乱塞音符。
   - 避免无铺垫的频繁乱速（如每 2 小节随机跳 BPM）破坏音乐整体性与游玩公平感。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：在音序脚本（如 `score.py`）里显式维护每小节的 `density` 曲线数组（如 `[0.3, 0.5, 0.8, 0.35, 1.0]`），并给所有主打击/主旋律合成器强制设定 `attack <= 0.005 s`，开头固定插入 1~2 小节清晰引导拍。
   - **② 短视频/宣传片 BGM**：直接复用“2 分钟浓缩结构”与“强瞬态卡点 + 1 拍留白”原则，剪辑师对拍效率翻倍。
   - **③ 游戏/音游音乐**：交付音频时同步输出精准 BPM 变速表、拍号表与各乐器分轨（至少分出 Drums / Bass / Lead / Piano），是与谱师高效协作的行业黄金规范。
6. **教程 / 视频 / 课程**：
   - *音游曲制作论：2 分钟尺、密度缓急、恢复区与 Soflan 设计* — https://note.com `[具体文章直链未验证]` （来源：日本音游作曲家与谱师技术专栏）
     - 量化解析 1:50~2:10 黄金时长内各段落小节分配。
     - 论证“休息区/长押恢复带”对高难谱面口碑的决定性影响。
     - 总结区分“神演出变速”与“粪谱初见杀”的音乐逻辑线。
   - *Mid2BMS 制作指南：从 DAW 作曲到键音（Key Sound）拆分的思维转换* — https://mid2bms.net （来源：BMS 官方技术站）
     - 讲解如何决定哪些音符归玩家敲击（Key Sound）、哪些归背景伴奏（BGM）。
     - 说明为什么音游曲必须在单轨阶段就把清晰度和响度做足。
     - 提供导出精准时间轴与无爆音切片的技术步骤。
7. **来源**：
   - https://mid2bms.net
   - note.com / saredo-otogame.com / 4gamer.net / pia.jp / oricon.co.jp 检索结果 `[具体内页 URL 未验证]`

---

## 四、同人和音游圈的制作文化

1. **一句话定位**：以 BMS 竞赛（BOF 系列）、M3/Comiket 实体同人展与 HARDCORE TANO*C / Diverse System 等独立厂牌为引擎，跑通了“零门槛自学 → 公开打分迭代 → 晋升顶级商业音游作曲家”的全球最硬核电子音乐人才培养闭环。
2. **代表作（标志性平台与企划）**：
   - *THE BMS OF FIGHTERS（BOF / BOFU / G2R / BOFXV 等）*（2004 至今，年度最大 BMS 竞赛）
   - *HARDCORE TANO*C*（2003 创立，日本 Hardcore 标杆厂牌）
   - *Diverse System*（2000 创立，代表企划 *AD:HOUSE*、*AD:TRANCE*、*AD:PIANO* 等）
   - *M3（音系・メディアミックス同人即売会）*（春秋两季，同人音乐最大实体展）
3. **核心手法（生态与制作范式）**：
   - **主流 DAW 分布**：
     - **Steinberg Cubase**：日本音游/BMS/同人圈绝对主流（t+pazolite、xi、Nhato、Ryu☆、REDALiCE 等），MIDI 精细编辑强且与 Mid2BMS 工具链磨合最深。
     - **FL Studio**：Bass Music、Breakcore、Hardcore 新锐主力（Silentroom、USAO、大量海外 HDM 制作人），Piano Roll 极速编排与切片极强。
     - **PreSonus Studio One**：近年日本专业音游作者与混音师快速普及（sakuzyo、DJ Noriken），工作流快、内置母带页面高效。
     - **Ableton Live / REAPER / Cakewalk**：精准特色派（Laur 用 Ableton Live、Camellia 十年如一日用轻量高定制 REAPER、LeaF 用 Cakewalk/SONAR）。
   - **行业核心插件“标配栈”**：
     - **合成器**：Xfer Serum、Reveal Sound Spire、reFX Nexus、LennarDigital Sylenth1、NI MASSIVE / KOMPLETE、Vital（免费替代）。
     - **混音/动态/特效**：FabFilter Pro-Q / Saturn、Xfer OTT、Xfer LFOTool、Waves 全家桶、Soundtoys Decapitator、Guitar Rig、NI Supercharger GT。
     - **原声/管弦**：XLN Addictive Keys、Keyscape/Pianoteq、Kontakt 管弦库、Prominy 吉他。
   - **BMS“音切り（音频切片）”带来的魔鬼基本功训练**：
     - 制作 BMS 需用 `Mid2BMS` 等工具将曲目切为数百个独立按键 WAV 并在 `iBMSC` 中亲自写谱。
     - **致命限制反逼出神级混音**：因独立键音在游戏中实时叠加播放，作者**不能依赖母带总线（Master Bus）暴力挂 Limiter 糊弄响度**，否则切开后音量失衡或爆音；迫使新人必须在单轨阶段就把每颗 Kick、Snare、钢琴音的动态、频段和音压做到极致。
   - **BOF 竞技场新人晋升路线**：
     - 1）耳扒喜爱的音游名曲结构与音色；
     - 2）制作 2 分钟短曲参加小型 BMS 活动练手；
     - 3）组队配齐作曲 + 谱师 + BGA 视觉作者（如 LeaF × Optie、Silentroom × Shun Yamaguchi）冲击年度 BOF 榜单，接受全网玩家的公开打分与毒舌点评（Impression）；
     - 4）单曲出圈（如 *FREEDOM DiVE↓*、*Aleph-0*、*Nhelv*）后迅速获邀进入 Arcaea、CHUNITHM、maimai、BEMANI 等一线商业音游及同人厂牌合辑。
   - **公开直播、拆工程与采样包共享文化**：顶级作者通过 HARDCORE TANO*C 的 DTM LAB、“1 小时 DTM 挑战”、SoundCreatorsLab、Ableton 官方直播及发行专属采样包/预设包（如 Laur Hardcore Pack、Nhato Spire Essentials）持续拉高全行业下限。
4. **反面清单**：
   - 避免闭门造车只做半成品 Demo、从不参加公开征稿或比赛接受真实听众与谱师反馈。
   - 避免只靠往 Master Bus 死堆 Maximizer 救场而忽视单轨音色质量。
   - 避免单打独斗忽视视觉/标题/概念包装（在同人圈与 BOF 中，综合演出概念决定传播上限）。
5. **落到我们的产出上**：
   - **① 代码生成配乐/音效**：吸收 BMS“单轨独立过硬”的铁律——在代码合成器（`synth.py`）中保证每个声部（鼓、贝斯、主音、和弦）独立归一化且无削波失真、频段互不侵占，最后总线仅需极轻限幅即可清晰响亮。
   - **② 短视频/宣传片 BGM**：学习 M3/BOF 生态的“音画同步”思路——音乐转折点与画面剪辑点从脚本第一天就按同一张时间轴（Bar/Beat）对齐。
   - **③ 游戏/音游音乐**：建立标准模板库（Kick/Snare/Riser/FX/Supersaw 预设 + 2 分钟结构工程模板），能像“1 小时 DTM 挑战”一样快速产出高完成度原型再精细雕琢。
6. **教程 / 视频 / 课程**：
   - *Mid2BMS 官方网站与 BMS 制作全流程技术文档* — https://mid2bms.net （来源：BMS 工具官方站）
     - 完整教授从 DAW 编曲、防母带过载混音到自动音切り导出的全套规范。
     - 解释为何单轨音压管理是 BMS 作曲家的核心内功。
     - 提供与 Cubase/FL Studio/REAPER 对接的实用技巧。
   - *『EDPクリエイターズ・ブック』（Rittor Music 音游创作者全书）* — https://www.rittor-music.co.jp/product/detail/3116243008/ （来源：Rittor Music 官方出版页）
     - 深度专访 Ryu☆、kors k、かめりあ等一线创作者的 DAW 画面与插件细节。
     - 拆解音游赛道专属的混音、鼓组与编曲范式。
     - 是了解日本商业与同人音游制作文化的权威纸质圣经。
   - *Diverse System & HARDCORE TANO*C 官方目录与合辑企划* — https://diverse.jp / https://www.tano-c.net （来源：两大代表同人厂牌官网）
     - 观摩 *AD:* 系列（按风格细分）与 *HARDCORE SYNDROME* 的工业化企划标准。
     - 追踪日本同人圈最新子风格（Artcore、Euphoric Frenchcore、Xtra Raw 等）风向。
     - 获取官方认证的音色包、工程包与讲座信息。
7. **来源**：
   - https://mid2bms.net
   - https://www.rittor-music.co.jp/product/detail/3116243008/
   - https://www.tano-c.net
   - https://diverse.jp
   - miwo-tsukushi.com / note.com / sonicwire.com 检索结果 `[具体内页 URL 未验证]`

---

## 五、音游 / 高 BPM 作曲硬规则

### 1. BPM 区间与体感映射
- **128 ~ 140 BPM**：Progressive Trance / Electro House / 中速技术律动曲（Nhato、早期 IIDX 舞曲）；靠 16 分切分与 Groove 取胜。
- **148 ~ 160 BPM**：Hardstyle（150 黄金点）/ Rawstyle（150~160）/ 古典 Trance（dj TAKA *V* 150、*AA* 155）；重锤底鼓与史诗旋律的黄金平衡区。
- **170 ~ 185 BPM**：UK Hardcore / Happy Hardcore（170~175）、Gabber（172~180）、DnB/Artcore（174~185，如 *Nhelv* 174.59、*Altale* 180、*starmine* 182）；音游最主流、高爽感与高可读性兼得的黄金核心带。
- **190 ~ 235 BPM**：Frenchcore（200 黄金点）、高难 J-core / Artcore / Boss 曲（*Halcyon* 191、*Ascension to Heaven* 200、*Grievous Lady* 210、*GHOST* 220、*FREEDOM DiVE↓* 222.22、*Tempestissimo* 231、*Aegleseeker* 234）；需严格缩短底鼓与音符占空比。
- **240+ BPM**：Speedcore / 暴走系极限曲（*初音ミクの消失* 240、*Aleph-0* 250 基准、*Doppelganger* 280）；通常仅作高潮冲刺或配合半速段（Half-time）交替使用。

### 2. 标准音游曲（1:50 ~ 2:15）各段小节数蓝图
以 **180 BPM（4/4 拍，1 小节 = 1.333 秒，90 小节 ≈ 2 分 00 秒）** 为基准模板：
- **Lead-in / 引导空拍**：0.5~1.5 秒静默或 2~4 小节清晰拍点引入（约 3~5 秒）。
- **Intro（主题建立）**：8 ~ 16 小节（约 11~21 秒）——前 2~4 秒必须给出标志性“出音”动机。
- **Verse / Build-up 1（铺垫与升压）**：16 小节（前 8 小节中低密度旋律/律动，后 8 小节军鼓 1/4→1/8→1/16→1/32 加速 + 滤波上扫，末 1~2 拍留白或短口号）。
- **Drop / Chorus 1（第一高潮）**：16 ~ 24 小节（每 8 小节必有一次鼓型或副旋律升级）。
- **Breakdown / Rest（休息与戏剧转折）**：8 ~ 16 小节（抽离底鼓，留钢琴/弦乐/人声/长音，让玩家回血，可在此引入变拍或半速反差）。
- **Build-up 2（二次极限升压）**：8 小节（比首次更紧迫，末 1 拍骤停）。
- **Final Drop / Climax（终极爆发）**：16 ~ 24 小节（可升半音或全音转调，拉满全曲最高音符密度）。
- **Outro（干脆收尾）**：2 ~ 4 小节（强力终结和弦或短尾残响，杜绝拖沓淡出）。

### 3. 节奏密度曲线（Energy & Density Curve）
- **禁止平直线**：理想曲线呈 **双峰递升型（M 型偏右高）**：Intro（30%）→ A/B 段（50%）→ Drop 1（80%）→ Breakdown 休息区（20%~35%）→ 终极高潮（100%）→ Outro（骤降收束）。
- **8 小节防疲劳铁律**：任意高强度段落，**每 8 小节必须发生至少 1 项显著变化**（切换 Kick 形态、切入 Half-time、加入 16 分碎拍/副旋律、高八度翻倍或 1 拍停顿）。
- **生理极限阈值**：200 BPM 以上连续 16 分音符（≥13.3 音/秒）单段持续不宜超过 **8~16 小节**，否则必须穿插 2~4 小节长音、八分重拍或停顿喘息。

### 4. 音色辨识度（Timbre Separation）
- **攻击时间分层**：凡供玩家敲击的主导音色（Kick、Snare、主钢琴、Pluck、Vocal Chop），起音时间（Attack）必须 **< 10 ms**；背景 Pad/弦乐铺底 Attack 放缓至 **30~120 ms**，自然退居二线。
- **高频角色互斥**：同一时刻的高频主舞台（2~8 kHz）最多允许 **1 个绝对主角 + 1 个节奏应答副角**（如主钢琴 + 16 分闭镲）；切忌 Supersaw、电吉他、高速人声、Screech 四个主音同时在中高频对轰。
- **高速占空比收缩**：BPM > 190 时，旋律连奏（如钢琴/合成器 16 分跑动）需降低混响湿比、关闭过长延音踏板，将音符门限（Gate）收缩至 **55%~75%**，保住每颗音符的颗粒边界。

### 5. 高速混音要点（高 BPM 下 Kick 与 Bass 不打架）
- **① 时域错峰（第一优先）**：
  - 170~205 BPM 的 UK Hardcore / J-core / Frenchcore 优先使用 **正拍 Kick + 8 分反拍 Offbeat Bass**，并在 DAW 中将 Kick 长度严控在 **≤ 1/8 拍长（如 180 BPM 下 ≤ 165 ms）**，同时把 Bass 按 8 分音符硬切干净（kors k 法则），从根源消灭重叠。
  - 若使用“Kick 即 Bass”模式（Hardstyle / Gabber），不再叠加独立 Sub Bass，而是直接将 Kick Tail 的 40~80 Hz 严格调音至曲目和弦根音。
- **② 强力快释放侧链（Sidechain）**：
  - 非鼓乐器（Bass、Supersaw、Pad、**以及混响/延迟回传轨**）对 Kick 施加 **6~10 dB** 压低；Attack **0.1~2 ms**，Release 严格随 BPM 缩放（180~200 BPM 下控制在 **40~90 ms**，确保下一拍 Kick 到来前瞬间回弹，绝不发粘）。
- **③ 频域刀割与单声道纪律**：
  - 所有非 Kick/Bass 乐器一律施加陡峭高通滤波（**150~250 Hz 起切**）；全曲低频 20~30 Hz 以下切净清除无效次声波。
  - **120 Hz（保守 150~300 Hz）以下 100% 单声道**，并定期切 Mono 监听检查低频相位抵消。
  - 极度失真底鼓采用**分频处理**：100 Hz 以下保留干净单声道正弦 Sub，100 Hz 以上才进多级失真与中频共振 EQ（600 Hz~2.5 kHz）。
  - 刺耳区（**2~4 kHz**）使用动态 EQ 自动压减 **2~4 dB**，避免静态大挖槽导致音色发瘪；重失真插件务必开启 2×~8× 过采样（Oversampling）防高频混叠。
- **④ 预留余量与分级削波响度管理**：
  - 混音阶段将 Kick 峰值控在 **-9 dB ~ -6 dB**，总轨留出 **-3 ~ -6 dB Headroom**。
  - 母带采用**“总线轻软削波（Soft Clipper）→ 多段压缩独立控 20~120 Hz 低频 → 真峰值限幅器（True Peak Ceiling -0.3 ~ -1.0 dB）”**分级提响度，而非靠单限幅器硬砸。
  - 响度目标：商业流媒体/游戏统一基准 **-8 ~ -10 LUFS**（游戏内动态统一）；俱乐部/同人高能硬核发行可达 **-5 ~ -7 LUFS**。

---

## 六、跨作曲家的共识与分歧

### 高度共识（几乎所有流派与作曲家共同遵守）
1. **2 分钟浓缩叙事**：商业音游与同人竞演几乎一致锚定 **1:50 ~ 2:20**，前 2~4 秒“出音”抓耳、每 8 小节推进变化、中段设 Break 呼吸区。
2. **底鼓与低音零冲突**：无论 Hardstyle 的“Kick 即 Sub”还是 UK Hardcore/J-core/Frenchcore 的“正拍短 Kick + 反拍切净 Bass”，低频调音、120 Hz 以下单声道、侧链连混响一起压都是死规矩。
3. **瞬态优先于宏大氛围**：高速段里能清晰被耳朵定位的击打瞬态（<10 ms）远比厚重绵长的氛围铺垫更重要。
4. **单轨硬实力胜过母带魔术**：从 BMS 的“音切り”限制到 kors k、cosMo@暴走P、DJ Noriken 的访谈，全员强调前段选音与单轨整理到位，不指望总线 Limiter 起死回生。

### 核心分歧与适用场景
| 分歧维度 | 路线 A（代表） | 路线 B（代表） | 各自适用场景 |
| :--- | :--- | :--- | :--- |
| **旋律密度 vs. 音色暴力** | **超密旋律/古典复调派**（xi、Feryquitous、sakuzyo、Ryu☆、cosMo）：副歌以密集钢琴/弦乐/高传唱钩子为绝对主角。 | **音色极简/重鼓暴力派**（Rawstyle、Gabber、USAO 部分 Drop、Sub Zero Project Anti-Climax）：Drop 撤掉旋律，全力秀多形态 Kick 与 Screech/Growl。 | 路线 A 适合**大众向主打曲、剧情终章曲、强记忆点宣传片**；路线 B 适合**硬核夜店、反派/机械 Boss 战、短视频炸裂卡点**。 |
| **恒定 BPM vs. 极端变速（Soflan）** | **稳态疾走派**（Ryu☆、Nhato、DJ Noriken、dj TAKA 常规曲）：锁死恒定 BPM，靠切分与配器变化推动张力。 | **叙事变速派**（LeaF、Camellia、t+pazolite）：用剧烈 BPM 跳变、半速切换与骤停制造心理冲击。 | 恒定 BPM 适合**竞技公平性优先的常规音游曲、跑步/动作循环 BGM**；极端变速适合**剧情反转 Boss 曲、概念艺术作品、悬疑 PV**。 |
| **“乐器演奏感” vs. “音墙融合感”** | **清澈分轨演奏派**（dj TAKA、Nhato、sakuzyo）：各乐器线条清澈、动态通透，像多声部真实合奏。 | **极限压缩音墙派**（Laur、kors k Insert 混响压法、Rawstyle）：重度 OTT、饱和与削波把全频段压成极具压迫感的整体音墙。 | 演奏派适合**带 Key Sound 键音机制的音游、高级感科技/奇幻配乐**；音墙派适合**喧闹街机厅穿透、电音节大音响与极限高燃短片**。 |
| **Kick 结构范式** | **单一体 Pitch Kick**（Hardstyle / Gabber）：Kick Tail 兼任 Sub Bass，全拍连续轰鸣。 | **分体短 Kick + 反拍 Bass**（UK Hardcore / Frenchcore / Happy Hardcore）：Kick 收短，靠 8 分反拍 Bass 产生弹跳感。 | Pitch Kick 适合 **150~180 BPM 重锤史诗/工业压迫感**；分体反拍适合 **170~205 BPM 轻快疾走、高弹跳感与强交互律动**。 |

---

## 七、可以直接写进 skills 的规则

1. **音游曲标准时长锁在 `1:50 ~ 2:15`**：以 180 BPM 为例控制在 `84 ~ 96` 小节内，严禁照搬 4~6 分钟俱乐部加长版直接淡出截断。
2. **开场必须预留引导拍与“黄金出音”**：`0:00` 后留 `0.5 ~ 1.5 s` 静默或 `2 ~ 4` 小节清晰拍点定速；前 `4` 秒内必须出现全曲最具辨识度的音色或核心动机。
3. **强制采用双峰递增密度曲线**：全曲音符密度按 `Intro 30% → Verse 50% → Drop 1 80% → Breakdown 25% → Final Drop 100%` 编排；任意高难曲中段必须包含 `8 ~ 16` 小节抽鼓或长音休息区。
4. **8 小节变化硬规**：任何高能段落每 `8` 小节至少触发 `1` 次结构变动（切换 Kick 形态、切入 Half-time、新增副旋律、八度翻倍或 `1 ~ 2` 拍休止），禁止 `16` 小节完全复制粘贴。
5. **Drop 前标准升压模板**：Drop 前 `8` 小节执行军鼓加速滚奏（`1/4 → 1/8 → 1/16 → 1/32`）+ 滤波/白噪上扫，进入 Drop 前最后 `1 ~ 2` 拍强制全轨静音（或仅留单声道短口号/特效音）。
6. **主采音轨起音时间 `< 10 ms`**：所有打算作为节奏打击锚点的乐器（Kick、Snare、主钢琴、Pluck、Vocal Chop）Attack 设在 `0 ~ 8 ms`；背景 Pad/弦乐 Attack 设在 `30 ~ 120 ms` 自动让位。
7. **高速连奏占空比收缩**：当 `BPM >= 190` 时，连续 16 分音符主旋律（如钢琴/芯片琶音）的音符门限（Gate）压缩至 `55% ~ 75%`，并关闭长延音踏板，防止高速糊成一团。
8. **高速生理极限阈值**：`BPM >= 200` 下的不间断 16 分音符连打（`>= 13.3` 音/秒）单次持续不超过 `8 ~ 16` 小节，之后必须插入 `2 ~ 4` 小节八分重拍或长音缓冲。
9. **HDM 子风格精准 BPM 锚点**：Hardstyle 锁 `150 ~ 155 BPM`；Rawstyle 锁 `150 ~ 160 BPM`；UK/Happy Hardcore 锁 `170 ~ 175 BPM`；Gabber 锁 `172 ~ 185 BPM`；Artcore/DnB 锁 `174 ~ 192 BPM`；Frenchcore 锁 `200 BPM`；Boss/Speedcore 锁 `200 ~ 240+ BPM`。
10. **“分体反拍”高 BPM 避让铁律（170 ~ 205 BPM）**：使用正拍 Kick + 8 分反拍 Offbeat Bass 时，Kick 总时长严控在 `<= 1/8 拍`（180 BPM 下 `<= 165 ms`），Bass 按 8 分音符硬切零拖尾，需要更强冲劲时可将反拍 Bass 微提前 `3 ~ 8 ms`。
11. **“合体调音”失真底鼓合成公式（Hardstyle / Gabber）**：拆分为高频 `Punch`（`1 ~ 5 kHz`，10~20 ms 音高骤降）+ 单声道 `Sub Tail`（`40 ~ 80 Hz`，**必须精确调音至当前和弦根音**）；`100 Hz` 以上经 `EQ 提升 600 Hz ~ 2.5 kHz 共振 → 失真/削波` 迭代塑形，`100 Hz` 以下保持纯净正弦免受互调失真。
12. **低频单声道与高通切除死线**：全曲 `120 Hz`（保险值 `150 Hz`，Supersaw 建议 `300 Hz`）以下强制 `100%` 单声道；所有非 Kick/Bass 轨施加陡峭高通 `150 ~ 250 Hz`；主总线 `20 ~ 30 Hz` 以下切除无效次声波。
13. **高速强侧链参数标准**：对 Bass、Lead、Pad 及**所有混响/延迟回传轨**施加 `6 ~ 10 dB` 踢鼓触发侧链；Attack `0.1 ~ 2 ms`，Release 随速度收紧至 `40 ~ 90 ms`（180~200 BPM）。
14. **刺耳频段动态管控**：对失真 Lead、Supersaw 与 Screech 在 `2 ~ 4 kHz` 挂载动态 EQ 自动压减 `2 ~ 4 dB`；所有重度失真插件强制开启 `2× ~ 8×` 过采样抑制高频数字混叠。
15. **宽广 Supersaw 堆叠标准**：至少叠加 `2 ~ 3` 层互补合成器（如宽失谐 `7 ~ 9` 声部锯齿主体 + 低八度单声道方波厚度 + 高八度短衰减 Pluck/方波瞬态），严禁靠单预设死推增益。
16. **神经/金属尖啸（Screech）路由规则**：原始失谐锯齿/金属波表**必须先过重度失真，再进高共振带通/低通滤波**并挂快速 LFO/包络扫频；后置混响必须切掉 `300 Hz` 以下低频。
17. **主唱/高速主旋律优先让位**：在 200+ BPM 密词或高速独奏段，给竞争伴奏轨在 `1.5 ~ 3.5 kHz` 主动做 `-3 dB` 让位凹槽，杜绝靠拉爆主唱推子硬顶。
18. **变速（Soflan）可读性红线**：仅在明确情绪/段落切换点（如 Breakdown 降半速、终章冲刺加速）使用 BPM 变化，且变速前 `1 ~ 2` 拍必须给出清晰听觉预警（反向音效、骤停或鼓组减速）。
19. **单轨独立过关原则（BMS 遗产）**：代码合成或 DAW 混音中，先确保单轨无削波、Kick 峰值控在 `-9 ~ -6 dB`、总线留 `-3 ~ -6 dB` 余量；严禁依靠总轨单一 Limiter 硬压超过 `6 dB` 来凑响度。
20. **分级母带响度与安全天花板**：采用 `总线轻 Soft Clipper → 多段压缩控 20 ~ 120 Hz → True Peak Limiter（天花板 -0.3 ~ -1.0 dBTP）` 链条；流媒体/游戏通用成品目标 `-8 ~ -10 LUFS`，俱乐部/硬核极致版可达 `-5 ~ -7 LUFS`。
