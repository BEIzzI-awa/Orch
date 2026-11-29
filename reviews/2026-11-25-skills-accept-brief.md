# 验收：共享设计 skills（初版）

Claude 把三路调研（`research/design/r1-graphic.gemini.md`、`r2-motion-anime.gemini.md`、`r3-digital-ui.deepseek.md`）蒸馏成了 `skills/` 目录：
入口 `skills/README.md`，以及 foundations / typography / ui-system / motion / film-and-anime / dataviz / copywriting 七个 SKILL.md、`review-checklist.md`、`masters.md`。

请**只读**，不要修改任何文件。逐个文件读完后，输出 Markdown 验收意见：

1. **蒸馏有没有丢掉重要的东西**：对照调研报告，列出你认为必须补进 skills 的规则（最多 8 条，按重要性排序，写清应该放进哪个文件）。
2. **事实或数字错误**：skills 里有没有和调研来源矛盾、或你认为不准确的数字/说法？逐条写「文件：原句 → 问题 → 建议」。
3. **互相矛盾**：不同 skill 之间有没有规则冲突（例如时长、字号、颜色）？
4. **能不能执行**：有没有哪条写得太虚，agent 拿到也不知道怎么做？给出改写。
5. **文案润色**：入口页的「审美立场」那几句，给 2~3 个更好的版本（保持短）。
6. 最后一行写结论：`VERDICT: PASS` 或 `VERDICT: NEEDS_FIX`。
