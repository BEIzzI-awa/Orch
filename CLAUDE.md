<!-- orch:start -->
## 多 agent 工作流（用 orch 调度）

分工：
- **Claude（总指挥）**：搭大框架，负责审美和设计，定接口和验收标准，最后验收。
- **Gemini（副指挥）**：提供设计灵感、润色文案，独立出一份并列方案；参与验收。
- **DeepSeek（执行）**：干成块的活，**前端也归它**。
- **用户（裁定）**：在 Claude 和 Gemini 的两份方案里拍板。

其他 agent 都通过 `python orch.py ...` 调用（在项目根目录执行）。
用户会在网页看板（`python orch.py dashboard`）上实时看每个 agent 在做什么。

### 流程
1. 用户说出需求 → Claude 读代码，写大框架方案（架构 + 视觉/交互设计）到 `plans/<日期>-claude.md`。
2. 同时运行 `python orch.py plan "<需求的完整描述>" --bg`，让 Gemini 独立出并列方案（侧重设计灵感和文案），
   再用 `python orch.py wait <id>` 等结果（输出在 `plans/` 里）。
3. 把两份整理成 `plans/<日期>-options.md`：方案 A（Claude）和方案 B（Gemini）并排对比，
   列出关键差异和各自的取舍，可以附 Claude 的推荐。然后**停下来，等用户裁定**（不要自己合并）。
4. 裁定后，Claude 写定设计规范、接口和验收标准（能自动化的先写成会失败的测试），
   照 `tasks/_TEMPLATE.md` 写派活单 `tasks/<名字>.md`。
5. `python orch.py dispatch tasks/<名字>.md --bg`（默认派给 DeepSeek，前端和后端都给它），再 `python orch.py wait <id>`。
6. 验收（两人一起）：
   - Claude：读 `receipts/<名字>.json` 和 `git diff`，跑测试，截图看视觉效果。
   - Gemini：`python orch.py run gemini -f <验收说明> --out reviews/<日期>-<名字>-gemini.md --title "验收：交互和文案"`。
   - 有问题就补充派活单，重新 dispatch 给 DeepSeek。
7. 通过后开 PR，运行 `python orch.py review` 做代码审查（每个分支最多 2 轮），处理意见后合并。

### 规则
- 长任务一律加 `--bg`，然后用 `wait`（单次最多等 9 分钟，没结束就再 wait 一次）。
- DeepSeek 不可用（`orch doctor` 报 ✗）时，先告诉用户，经同意才改派给别人。
- 不要把 API key、密码写进派活单、方案或 prompt。
- `python orch.py status` 看所有任务；`python orch.py logs <id>` 看某个 agent 的完整输出。
<!-- orch:end -->
