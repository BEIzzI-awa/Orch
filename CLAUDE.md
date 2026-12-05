<!-- orch:start -->
## 多 agent 工作流（用 orch 调度）

分工：
- **Claude（总指挥）**：搭大框架，负责审美和设计，定接口和验收标准，最后验收。
- **Gemini（副指挥）**：提供设计灵感、润色文案，独立出一份并列方案；参与验收。
- **ChatGPT / Codex（执行·优先）**：gpt-6.2-sol，用用户的 ChatGPT 账号额度，**所有派活都优先给它**。
- **Codex 额度不够时的分工**：Claude 负责大方向决定和复杂逻辑的编程（自己做，不派活）；Gemini 和 DeepSeek 负责上网查询调研（并行各做一份）；DeepSeek 负责重复性、逻辑简单的代码。
- **用户（裁定）**：在 Claude 和 Gemini 的两份方案里拍板。

其他 agent 都通过 `python orch.py ...` 调用（在项目根目录执行）。
用户会在网页看板（`python orch.py dashboard`）上实时看每个 agent 在做什么。

### 流程
1. 用户说出需求 → Claude 读代码（装了 Nowledge Mem 的话，先按下面「记忆」一节查一遍以前的决定），写大框架方案（架构 + 视觉/交互设计）到 `plans/<日期>-claude.md`。
2. 同时运行 `python orch.py plan "<需求的完整描述>" --bg`，让 Gemini 独立出并列方案（侧重设计灵感和文案），
   再用 `python orch.py wait <id>` 等结果（输出在 `plans/` 里）。
3. 把两份整理成 `plans/<日期>-options.md`：方案 A（Claude）和方案 B（Gemini）并排对比，
   列出关键差异和各自的取舍，可以附 Claude 的推荐。然后**停下来，等用户裁定**（不要自己合并）。
4. 裁定后，Claude 写定设计规范、接口和验收标准（能自动化的先写成会失败的测试），
   照 `tasks/_TEMPLATE.md` 写派活单 `tasks/<名字>.md`，开头写明 `类型：复杂`、`类型：简单` 或 `类型：调研`。
   写方案、派活单、验收前先读内置 skill `skills/orch-conductor/SKILL.md`（拆单、派活单写法、并行、验收返工、记账）。开了「自动按任务大小选模型」时，派活单还要写 `档位：轻 / 中 / 重` 和一句理由（判定规则见 `orch-conductor/references/tiers.md`）。
5. `python orch.py dispatch tasks/<名字>.md --bg`，再 `python orch.py wait <id>`。按 `agents.toml` 的 `[settings.lanes]` 分道：
   三种类型都是 Codex 优先；Codex 额度用完（派活前探测到，或运行中报额度错误）时：简单 → 自动交给 DeepSeek；调研 → 自动交给 Gemini 和 DeepSeek 并行（结果在 `research/<单名>-<agent>.md`，回执 `receipts/<单名>.<agent>.json`，由 Claude 对照合并）；复杂 → `dispatch` 退出码 4 / `wait` 显示「交还主控」，**Claude 直接在自己的会话里做**。`wait` 会跟到接手的任务。
   前后端可以同时各派一张并行干（会同时跑两个 Codex，额度用得更快），但两边要改不同的文件。`python orch.py quota` 看额度。
6. 验收（两人一起）：
   - Claude：读 `receipts/<名字>.json` 和 `git diff`，跑测试，截图看视觉效果。
   - Gemini：`python orch.py run gemini -f <验收说明> --out reviews/<日期>-<名字>-gemini.md --task tasks/<名字>.md --title "验收：交互和文案"`（`--task` 让看板把这次验收归到那张派活单名下）。
   - 有问题就补充派活单，重新 dispatch（照样按类型分道）。
7. 通过后开 PR，运行 `python orch.py review` 做代码审查（默认由 Claude Opus 5 只读审查，每个分支最多 2 轮），处理意见后合并。

### 共享设计规范
- skills 放在本机共享库 `D:/Agents/skills/`（各 agent 都已链接，说明见库里的 `README.md`）。设计入口：`D:/Agents/skills/design/SKILL.md`（审美立场、场景路由、索引）。做界面、视觉、动效、视频、图表、文案前，三方都先读它；作曲、配乐、音效、代码生成音乐先读 `D:/Agents/skills/music/SKILL.md`。
- Claude 写方案、派活单时注明用哪几个 skill；验收时对照 `D:/Agents/skills/design/review-checklist.md`，Gemini 的验收说明也附上这份清单。
- `agents.toml` 里的 `skills_index` 让 orch 在 plan/dispatch/run 时自动提醒 agent 去读（`run --no-skills` 可关）。
- 规范要改由 Claude 改（直接改 D 盘库里的文件），并在 `design/SKILL.md` 末尾记一行变更；新增或改名 skill 后运行 `powershell -ExecutionPolicy Bypass -File D:\Agents\link-skills.ps1`。

### 记忆（Nowledge Mem，只有总指挥读写）
本机装了 Nowledge Mem 才做这一节。`nmem status` 连不上、也没有它的 MCP 工具时直接跳过，不要因此停下流程。
- **开工前查**：写方案前，用项目名和需求里的关键词搜以前的决定和踩过的坑（MCP 的 `memory_search`，或 `nmem --json m search "<关键词>"`）。
  用得上的写进方案的「背景」，并注明来自记忆。
- **派活单里带背景**：其他成员不读写记忆。执行者需要知道的旧决定、约定和坑，由 Claude 摘成几句写进派活单。
  只摘和这张单有关的，不整段照搬；记忆里的私人信息不进派活单、方案或 prompt。
- **定下来就存**：用户裁定方案后、验收通过后，各存一条（MCP 的 `memory_add`，或 `nmem m add "<内容>" --title "<标题>" -l <项目名> -l orch`）：
  定了什么、为什么、放弃了什么、踩了什么坑。一条只说一件事。谁跑了几分钟这类流水不存，看板上有。
- 记忆可能过时。和代码现状对不上时以代码为准，并把那条记忆改正。

### 规则
- 长任务一律加 `--bg`，然后用 `wait`（单次最多等 9 分钟，没结束就再 wait 一次）。
- DeepSeek 或 Codex 不可用（`orch doctor` 报 ✗）时，先告诉用户，经同意才改派给别人。额度不够引起的 Codex → DeepSeek 自动交接不用问。
- 不要把 API key、密码写进派活单、方案或 prompt。
- 省 DeepSeek token：一张派活单只交一件成块的东西（如一章），别串好几件；同一批并发不超过 3 个；范例给片段或要点，别让它整读长文件。orch 已自动附加省 token 规矩，并用 `dsh-headless.patch.yml` 提早压缩上下文。
- `python orch.py status` 看所有任务；`python orch.py logs <id>` 看某个 agent 的完整输出。
<!-- orch:end -->
