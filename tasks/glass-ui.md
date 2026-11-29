# 派活单：玻璃看板 + 四位角色舱 + 清空历史界面（前端）

类型：前端

## 背景
把看板改成「四位角色站两侧、中间一块玻璃指挥台」：左上 Claude、左下 Gemini、右上 ChatGPT、右下 DeepSeek；谁在工作，谁的光就透进玻璃。字体改成简洁细长。后端另一张单（history-clear）正在同时做接口。

## 要做什么
改 `dashboard.html` 和 `desktop.py`，按 `plans/2026-11-30-avatars-final.md` **§4** 实现。§4 以 Gemini 方案为底，细节去读 `plans/20261130-0101-gemini.md` 的这几节（只读这几节就行）：
- 要点 1（玻璃四层、1px 切面反光、表面掠光、陀螺仪、性能降级、reduced-motion 降级）
- 要点 2（字体栈和字号 × 字重表）
- 要点 3.3（呼吸、眨眼方案 A、双缓冲切换、台词气泡和 16 句台词）
- 要点 5 第 4 条（清空历史的文案）
- 要点 6（断点表、`Alt+C`）

定稿里改过的以定稿为准，最要紧的几条：
- 角色状态**直接用** `/api/runs` 返回的 `characters` 字段（结构见定稿 §3.1），前端不自己推导
- 失败切换**不横抖**；清空历史放在顶栏 `⋯` 菜单里，不直接放按钮
- 全页最粗字重 500（测试会查 600/700）
- 立绘地址 `/assets/characters/<claude|chatgpt|gemini|deepseek>/<idle|working|done|failed>.webp`；图片现在还没生成，404 时显示角色色剪影 + 名字首字母，不能出现裂图
- `desktop.py` 只改一处：`DEFAULT_W, DEFAULT_H = 1440, 880`

## 接口（必须严格遵守）
- `/api/runs` 新增 `characters`：`{"claude"|"chatgpt"|"gemini"|"deepseek": {"state","agent","run_id","title","since","detail"}}`
- `GET /api/history/count?project=` → `{"finished","active"}`
- `POST /api/history/clear` `{"project"?}` → `{"ok","archived","kept","batch"}`
- `POST /api/history/restore` `{"batch","project"?}` → `{"ok","restored"}`
- POST 都带 `X-Orch: 1`、`X-Orch-Client`、JSON 请求体；浏览器锁定项目时带 `project`

## 设计规范
- 遵守 `D:/Agents/skills/` 里的：design-film（§8 AVG 立绘）、design-ui、design-motion、design-typography、design-copywriting；对照 `D:/Agents/skills/design/review-checklist.md`
- 动画只动 transform / opacity；`backdrop-filter` 不做动画；同时开 `backdrop-filter` 的元素 ≤ 10 个，卡片不嵌套模糊
- 偏离规范的地方在回执 notes 里写理由

## 不要做
- 不要改 `orch.py`、`tests/`、`build/`、`assets/`
- 不加任何外链
- 保留现有功能：项目胶囊 / Ctrl+K、副屏胶囊、图钉、跟随与锁定、欢迎页、初始化卡、关闭偏好、退出确认、体检条、抽屉（现有测试 `tests.test_dashboard`、`tests.test_desktop_shell` 会查）
- **保留** `desktop.py` 里的 `self._shell`、`make_action`、`_take_over_web_dashboard`（之前修过的 bug）

## 验收标准
- [ ] `python -m unittest tests.test_glass_ui tests.test_dashboard tests.test_desktop_shell -v` 全部通过
- [ ] 回执里写清：断点各档的布局、性能降级怎么触发、哪些地方偏离了 Gemini 方案

## 相关文件
- `dashboard.html`、`desktop.py`
- `plans/2026-11-30-avatars-final.md` §4
- `plans/20261130-0101-gemini.md` 要点 1、2、3.3、5、6
- `tests/test_glass_ui.py`（验收测试，只读）
