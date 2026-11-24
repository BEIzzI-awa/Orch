# 派活单：示范短片配乐 + 音效（全合成）

## 背景
用户已经裁定：示范短片的配乐用 Gemini 方案的**方向 B「爵士 × 芯片音乐」**。设计依据有两份，**必须都读完**：
1. `plans/20261125-0122-gemini.md`：主体方案（要点 1 的方向 B，以及要点 2–6）；
2. `plans/2026-11-25-audio-final.md`：定稿规范，写的是修改和补充（调性换算、关键事件时间表、接口），**冲突时以它为准**。

## 要做什么
- 按 final.md §4 新增 `demo/synth.py`、`demo/score.py`、`demo/audio_build.py`，并更新 `demo/.gitignore`。
- **自己运行 `python demo/audio_build.py`**，生成全部产物。这一步只需要 Python 和 ffmpeg，不需要浏览器，你的沙箱里能跑。
- 连续跑两次，确认四条分轨的 SHA-256 完全一样（确定性），把两次的哈希写进回执。
- 跑 `python -m unittest tests.test_audio -v`，全部要通过。

## 接口（必须严格遵守）
见 final.md §3（关键事件 id 和时间）和 §4（函数、命令行、产物路径和格式）。

## 不要做
- **不能下载任何东西**：不能下载音频、音色库（SoundFont）、采样包，也不能用 pip 装任何包。只能用 Python 标准库，加上 `promo/node_modules` 里已经有的 ffmpeg-static。
- **不能改动 `demo/out/orch-demo.mp4`**（无声原版），只能把它当输入读。
- 不要改 `demo/index.html`、`tests/`、`plans/`、`orch.py`，不要 git commit。
- 不要启动浏览器。

## 验收标准
- [ ] `python -m unittest tests.test_audio -v` 全部通过。
- [ ] `python -m unittest discover -s tests` 全部通过（看板 18 个 + 示范短片 10 个也不能被破坏）。
- [ ] 回执里写上：合成用了多少秒、两次运行四条分轨的 SHA-256、实测的 LUFS 和真峰值、打字期间 BGM 平均被压低了多少 dB。
- [ ] 主控随后会看波形图和频谱图，Gemini 审听感设计，用户戴耳机做最终判断。

## 相关文件
- `plans/20261125-0122-gemini.md`、`plans/2026-11-25-audio-final.md`
- `demo/index.html`（只读，用来解析 SCENE_META）
- `tests/test_audio.py`
