# 看板加「账号与额度」面板

用到的 skill：`design-ui`（看板，站「收」）、`design-copywriting`。

说明：云端会话里没有 Gemini，所以没有并列方案。两个需要裁定的地方已经问过用户，结论记在下面。

## 要解决什么

orch 之前只知道各家命令行装没装（`doctor`）和 Codex 的额度（`quota`）。手里账号一多，
「哪个登录掉了」「DeepSeek 还剩多少钱」「这周谁干得最多」得分别去各家看。加一个面板集中看，并能一键发起登录。

## 用户裁定

- **API key 存哪**：只认环境变量。orch 不保存 key，页面上没有输入框。
- **登录按钮**：新开一个终端窗口，里面运行官方登录命令。

## 两条底线

1. 登录状态只通过各家官方的状态命令获取，不读它们的凭据文件，不碰密码和令牌。
2. key 只在服务端从环境变量读出来查余额；接口只返回「配没配」和末 4 位，缓存键用 key 的哈希。

## 各家能查到什么

| 成员 | 登录状态 | 账号 | 额度 | 登录命令 |
| --- | --- | --- | --- | --- |
| Claude | `claude auth status --json` | 邮箱（打码）、订阅类型 | 查不到 | `claude auth login` |
| ChatGPT / Codex | `codex login status` | 只知道是 ChatGPT 账号还是 API key | 5 小时、本周（orch 原有的快照） | `codex login` |
| Gemini / Antigravity | 没有状态命令，显示「查不到」 | 查不到 | 查不到 | `agy`（没登录时它自己会引导） |
| DeepSeek | 不是登录型，看 key | — | 余额接口 `GET /user/balance` | — |

`claude` 和 `claude-review` 用同一个登录，合并成一行。

## 接口

- `GET /api/accounts?project=…&fresh=1`：订阅账号、API key、近 7 天用量。登录状态缓存 60 秒，余额缓存 5 分钟，`fresh=1` 跳过缓存。
- `POST /api/accounts/login {kind}`：`kind` 只能是固定表里的 `claude` / `codex` / `agy`，命令来自表，不取请求里的任何内容。
  和其他写操作一样要带 `X-Orch: 1` 请求头，防别的网页跨站调用。

## 配置

`agents.toml` 可选的 `[providers.<名字>]`：`label`、`key_env`、`balance`（目前只支持 `"deepseek"`）。
不写这一节时默认只有 DeepSeek，读 `DEEPSEEK_API_KEY`。

## 界面

入口是成员栏上方那一行右侧的「账号与额度」按钮，打开一个对话框，三节：订阅账号、API key、这个项目近 7 天。
沿用现有的对话框样式和颜色变量，没有新动效。

## 已知不足

- Antigravity 的登录状态查不到；Claude、Gemini 没有额度数据。
- 用量是次数和时长，不是 token 或金额。
- 设了环境变量要重启看板才生效。
- Windows 上「弹出终端」和 `codex login status` 的真实输出没有在真机上验证过，测试用的是模拟输出。
- 登录命令按命令名在 PATH 里找；如果 `agents.toml` 里把命令写成了完整路径而 PATH 里没有，按钮会提示找不到命令。
