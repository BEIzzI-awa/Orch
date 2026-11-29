# 调研 M2：EDM 作曲 · 编曲 · 音色设计 · 混音

请调研顶级 EDM 制作人的作曲方法和公开教程：

**制作人**（每人：标志性手法 + 能找到的官方教程/大师课/访谈）
- deadmau5（MasterClass）、Porter Robinson、Madeon、Skrillex、Martin Garrix、Avicii（旋律与和声）、Daft Punk、Zedd、Illenium、Kygo、Flume、Eric Prydz，以及你认为同样顶级、教学资料丰富的人

**曲风速查**（每种：BPM 范围、典型调式/和声、鼓型、结构、标志音色、低音设计）
- House / Deep House / Progressive House、Future Bass、Dubstep / Riddim、Drum & Bass、Trance、Electro House / Big Room、Synthwave、Lo-fi、Future Funk / Kawaii Future Bass

**编曲结构**
- Intro / Build-up / Drop / Breakdown / Outro 的典型小节数（以 8 小节为单位）、DJ 友好结构、能量曲线
- Build-up 的工具箱（上扫、军鼓滚奏加速、滤波器开合、音高上升、drop 前的静音）
- drop 的「主旋律 vs 主低音」两种写法

**音色设计与混音**（要具体数值）
- 超锯齿 supersaw（声部数、失谐量）、reese bass、pluck、pad；sidechain 的 attack/release 设置；kick 与 bass 的频段分工（Hz）
- 混音频段分配表、立体声宽度（低频单声道到多少 Hz）、母带目标响度（流媒体 -14 LUFS、俱乐部更响的取舍）、True Peak 上限

**教学资源**（找最受推崇的，总结要点）
- Ableton Learning Music / Learning Synths、Point Blank、Seed to Stage、In The Mix、Busy Works Beats、Andrew Huang、Mr. Bill、ADSR 等

---
## 统一要求（四路调研都一样）

**用途**：你的调研结果会被总指挥 Claude 蒸馏成一套「乐理与作曲 skills」，放在本机共享库 `D:/Agents/skills/`，以后 Claude / Gemini / DeepSeek 写曲子、做配乐和音效、用代码生成音乐（例如项目里 `demo/score.py`、`demo/synth.py` 那种全合成芯片配乐）、评审音乐时都会读它。所以要的是**能落地的判断标准和具体做法**，不是百科介绍。

**必须真的上网查**：官方网站、作者本人的课程/文章/访谈、演讲和教程视频页面（YouTube、MasterClass、Ableton、Point Blank 等）、权威乐理教材（Open Music Theory 等）、可靠的采访。
如果你没有联网能力，**第一行直接写「无法联网」**，然后停止，不要凭记忆编。

**每位作曲家 / 每种风格 / 每个主题，按这个结构写**：
1. **一句话定位**（谁、哪个领域、为什么算顶级）
2. **代表作**（3~5 首/张，带年份；只写名字，不贴音频）
3. **核心手法**：5~8 条，每条写成**可执行的规则**，能给数字就给数字（BPM、调式、和弦级数、小节数、频段 Hz、响度 LUFS、音符时值、力度等）。例：「drop 前 8 小节用白噪声上扫 + 军鼓加速滚奏，最后 1 拍完全静音」，而不是「制造张力」。
4. **反面清单**：这位作曲家/这种风格会明确避免的做法（3~5 条）
5. **落到我们的产出上**：对 ① 用代码生成的配乐和音效 ② 短视频/宣传片 BGM ③ 游戏/音游音乐，各一两句具体建议
6. **教程 / 视频 / 课程**：2~4 个，给标题 + 链接 + 3 条要点（看不了视频就根据官方简介、文字稿或可靠笔记写，并注明来源类型）
7. **来源**：列出你**实际打开过**的 URL；没打开过但有印象的标注「[未验证]」

**版权**：
- 不要贴任何歌词。
- 不要用音符/简谱/MIDI 逐音转写任何受版权保护作品的旋律或段落；分析时只写和弦级数、结构、节奏型、音色思路这类抽象描述。
- 每位作曲家最多引用一句原话（15 字/词以内），其余用自己的话概括。

**最后加两节**：
- 「跨作曲家的共识与分歧」：哪些手法大家都同意，哪些互相矛盾，矛盾时各自适用什么场景。
- 「可以直接写进 skills 的规则」：15~25 条判定句或操作步骤，带数字。

**输出**：只输出最终的 Markdown 正文，不要寒暄。中文写作，专有名词保留原文。宁可精炼准确，不要灌水。**不要修改仓库里任何文件。**
