# 派活单：0.6 文档与配置注释

类型：简单

## 背景
orch 0.6 加了三样东西：界面里一键安装各 AI 工具（环境自检 + 驾驶舱「尚未安装Agent」）、「自动按任务大小选模型」开关、亮色主题和星空背景设置。代码在别的单里做，这张单只更新文档和配置注释。

## 要做什么
1. `tasks/_TEMPLATE.md`：在「类型：」那一行下面加一行：
   `档位：标准   <!-- 轻 / 中 / 重。开了「自动按任务大小选模型」时由 Claude 填，判定规则见 skills/orch-conductor -->`
2. `agents.toml`：在 `[agents.codex]` 段末尾加注释掉的档位例子（不要改任何现有的非注释行）：
   ```
   # 开了「自动按任务大小选模型」时，按派活单的档位换推理强度。不写就用内置默认值。
   # [agents.codex.tiers]
   # light    = ["-c", "model_reasoning_effort=\"low\""]
   # standard = ["-c", "model_reasoning_effort=\"medium\""]
   # heavy    = ["-c", "model_reasoning_effort=\"high\""]
   ```
   在 `[agents.claude-review]` 段末尾加同样格式的注释例子，三档分别是 `["--model", "haiku", "--effort", "low"]`、`["--model", "sonnet", "--effort", "medium"]`、`["--model", "opus", "--effort", "high"]`。
3. `README.md`：加一节「0.6 新功能」，三小段，每段 2~4 句：
   - 一键安装：打开时自动检查 Node.js、Git、Claude、ChatGPT (Codex)、Gemini (agy)、DeepSeek (dsh)；没装的点「安装」自动跑脚本；DeepSeek Harness 没有一行安装命令，按钮会打开官方下载页；装完 Claude / Codex / agy 点「去登录」。
   - 自动按任务大小选模型：在「指挥台设置」里开关；开了以后 Claude 在派活单写档位（轻 / 中 / 重），orch 按档位换模型和推理强度；做不下来会自动升一档重派一次；档位映射可以在 `agents.toml` 的 `[agents.<名>.tiers]` 改。
   - 外观：暮色星穹（默认）和晨曦星穹（亮色）两套主题；代码星图背景可选动态 / 静态 / 关闭；系统开了「减弱动态效果」时自动用静态。
4. `LOCAL-SETUP.md`：在讲安装各工具的地方加一句「0.6 起可以直接在界面顶部的『环境自检』里点『安装』，不用自己敲命令」。

## 接口（必须严格遵守）
不涉及代码接口。文案用中文，句子短，不用「赋能」「一站式」这类空话。

## 设计规范
- 遵守 `D:/Agents/skills/design-copywriting`。

## 不要做
- 只改上面列的 4 个文件。不要改 `orch.py`、`dashboard.html`、`CLAUDE.md`、`skills/`。
- 不要改 `agents.toml` 里现有的任何非注释行。

## 验收标准
- [ ] `python -c "import tomllib; tomllib.load(open('agents.toml','rb')); print('ok')"` 输出 ok
- [ ] `git diff --stat` 只出现这 4 个文件

## 相关文件
- `tasks/_TEMPLATE.md`、`agents.toml`、`README.md`、`LOCAL-SETUP.md`
