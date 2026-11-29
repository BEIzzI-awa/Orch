# 执行者视角检查：共享乐理与作曲 skills（初版）

Claude 把五路调研（`research/music/r1-theory-piano.gemini.md`、`r2-edm.deepseek.md`、`r3-rhythm-game.gemini.md`、`r4-score-anime.deepseek.md`、`r5-focus.deepseek.md`）蒸馏成了本机共享库里的 10 个 skill：
`D:/Agents/skills/music/`（入口 SKILL.md、review-checklist.md、masters.md）以及 `music-theory`、`music-composition`、`music-edm`、`music-bass`、`music-hard-dance`、`music-rhythm-game`、`music-mixing`、`music-game-audio`、`music-code` 九个文件夹里的 SKILL.md。
用户特别要求的重点：Drum & Bass、Hitech、Dubstep；MEGAREX（厂牌，lapix）、削除（= Sakuzyo）、Yuta Imai、BlackY。

请**只读**，不要修改任何文件。逐个文件读完后，输出 Markdown 验收意见：
1. **蒸馏丢掉的重要内容**：对照调研报告，列出必须补进 skills 的规则（最多 8 条，按重要性排序，写清放进哪个文件）。
2. **事实或数字错误**：乐理（音程、和弦级数、调式特征音）、BPM、频率、时值计算、作曲家资料，有没有和来源矛盾或你认为不准确的？逐条写「文件：原句 → 问题 → 建议」。重点核对四位重点对象的身份和作品信息。
3. **互相矛盾**：不同 skill 之间的数值或规则冲突（响度、sidechain、单声道频率、kick 长度、人性化参数等）。
4. **能不能执行**：哪些规则太虚，作曲的 agent 拿到不知道怎么做？给出改写。
5. **文案**：入口页「创作立场」那一句和四条要点，给 2~3 个更好的版本（保持短）。
6. 最后一行：`VERDICT: PASS` 或 `VERDICT: NEEDS_FIX`。

**补充**：你是平时负责写代码的执行者，以后会照这些 skill 用 Python（numpy 自写合成，类似 agent-workflow 项目里的 `demo/score.py` 和 `demo/synth.py`）或 Tone.js 生成音乐。请先读一下这两个现有文件，再特别从这个角度看第 4 点：
- 哪些规则可以直接变成代码里的常量、函数或测试断言，哪些还缺具体数值；
- 现有 `demo/score.py` / `demo/synth.py` 有哪些地方违反了这些 skill（列出 3~8 条，带文件和行号，只列出来，不要修改）；
- 附一份你建议的 `music_constants.py` 草稿（BPM 区间、鼓型 16 步数组、包络、频段、响度目标等），只写在输出里，不要创建文件。
