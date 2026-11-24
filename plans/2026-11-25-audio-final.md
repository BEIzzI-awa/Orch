# 示范短片配乐 + 音效 · 定稿规范（已裁定：Gemini 方案 · 方向 B 爵士 × 芯片音乐）

**主体依据**：[20261125-0122-gemini.md](20261125-0122-gemini.md)
- 曲风：要点 1 的**方向 B「星象馆 × 霓虹街机」**；
- 角色音色、专属旋律、打字音：要点 2；
- 逐镜头的音乐段落和音效：要点 3；
- 合成架构：要点 4；
- 混音：要点 5；
- 集成方式：要点 6。

本文只写修改和补充，冲突时以本文为准。

## 1. 已裁定的选项
- 曲风：**方向 B**，150 BPM，4/4 拍，16 分音符带轻微摇摆（56:44），F 大调；S6 转到 D 旋律小调；S7 冲刺后在 Fmaj9 上收尾。
- 打字音：**开**（`sfx_voice` 轨保留，`--no-voice-blips` 参数也要支持）。
- 输出：**另存为新文件** `demo/out/orch-demo-bgm.mp4`。**`demo/out/orch-demo.mp4`（无声版）不能改动。**

## 2. 方向 B 用到要点 2–6 时要做的换算
Gemini 要点 2 和要点 3 是按方向 A（D 大调）写的，用到方向 B 时这样换：
- **调性**：要点 2 里每个角色的专属旋律、要点 3 里的确认和弦和胜利号角，**整体从 D 大调移到 F 大调**（所有音高上移小三度）。S6 审讯段改用方向 B 的和声 `Dm | C#dim7 | Dm/C | G7/B | A7alt`。
- **结尾的凯旋升调**：方向 B 没有这一段。S8 用 `C13 → Fmaj9` 收尾，不升调。
- **节拍网格**：150 BPM 时一拍是 0.4 秒，从 t = 0 开始算。场景切换点不一定落在拍子上，这没关系：
  - **关键时刻的重音以画面事件的时间为准，不对齐网格**。这些时刻（见 §3）的重音或刺音必须准确落在事件时间上，误差不超过 10 ms；
  - S6 那一段 0.25 秒的急停（hit-stop）从 38.20 秒开始。
- 角色音色（电钢琴、八音盒、马林巴）和打字音的设计**照用要点 2**，只是移到 F 大调。

## 3. 关键事件时间（以 `demo/index.html` 为准，必须对齐）
| id | 时间 (s) | 事件 |
|---|---|---|
| `op_claude` | 0.00 | S0 Claude 卡登场 |
| `op_gemini` | 0.80 | S0 Gemini 卡登场 |
| `op_deepseek` | 1.60 | S0 DeepSeek 卡登场 |
| `op_title` | 2.40 | 标题压下 |
| `menu_dim` | 15.55 | S3 画面压暗，鼓组撤掉 |
| `lock` | 18.10 | 裁定锁定（确认和弦，鼓组重新进来） |
| `dispatch_beam` | 23.00 | 派活光束 |
| `eye_cut` | 38.20 | 异色瞳横幅特写和震屏（急停从这里开始） |
| `fix_stamp` | 38.45 | VERDICT: FIX 印章 |
| `tests_pass` | 46.80 | 18/18 绿字爆发 |
| `commit` | 51.50 | git commit 的 ✓ 出现 |

`score.cues()` 返回的音效列表里必须包含上面这些 id，每个时间误差 ≤ 0.01 秒。其他音效按 Gemini 要点 3 的表来。

## 4. 文件和接口
```
demo/synth.py         合成引擎（只用标准库）
demo/score.py         score.dialogue_lines() -> [{who, start, end, text}]   从 demo/index.html 只读解析 SCENE_META
                      score.duck_windows()   -> [(start, end)]              每句台词对应一个窗口，start 和台词 start 误差 ≤ 0.02s
                      score.cues()           -> [{id, t, ...}]              音效事件表，必须包含 §3 的全部 id
demo/audio_build.py   python demo/audio_build.py [--no-voice-blips] [--no-mux]
  产出：demo/out/audio/bgm.wav, sfx_ui.wav, sfx_voice.wav, duck_key.wav    48000Hz、立体声、16bit、57.00±0.05s
        demo/out/audio/bgm_ducked.wav     BGM 经过侧链压缩之后、混音之前的版本（给测试比对压低了多少用）
        demo/out/orch-demo-audio.m4a      AAC 192k、48kHz、立体声
        demo/out/orch-demo-bgm.mp4        视频流从 orch-demo.mp4 直接复制（-c:v copy），加上上面这条音轨
  ffmpeg：先找 demo/node_modules/ffmpeg-static，找不到再找 promo/node_modules/ffmpeg-static
demo/.gitignore       追加 out/audio/、out/*.m4a、out/*.wav
```
- 确定性：不能调用全局 `random.*`。每个音效用 `random.Random(zlib.crc32(event_id))` 这样的独立种子。连续跑两次，四条分轨的 SHA-256 必须完全一样。
- 混音：按 Gemini 要点 5 的两遍 loudnorm 加 sidechaincompress（侧链由 `duck_key` 驱动），`amix` 必须写 `normalize=0`。
- 响度：-14 LUFS（允许 -15.5 到 -13.0），真峰值 ≤ -1.5 dBTP。片尾 56.25 秒开始淡出。

## 5. 验收
- `python -m unittest tests.test_audio -v`（主控已经写好）。**要先跑一次 `python demo/audio_build.py`**，测试检查的是它生成的文件。
- 主控看波形图和频谱图，核对关键事件的波峰；Gemini 审听感设计；**用户戴耳机做最终判断**。
