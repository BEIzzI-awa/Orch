# 派活单：指挥席返工 1（按 Gemini 验收意见）

类型：复杂

## 背景
指挥席已交付，Gemini 验收 `VERDICT: FIX`，共 12 条，全部采纳。

## 要做什么
逐条修复 `reviews/2026-12-03-console-gemini.md` 第 1~12 条，成品文案原样照抄；「核对通过与优于原方案之处」里的内容保留不动。
主要改 `dashboard.html`；第 3 条（副窗置顶状态被覆写）和第 5 条（副窗标题缺项目名）需要改 `desktop.py`。

## 接口（必须严格遵守）
- 不改 `js_api` 方法名和返回结构、不改后端接口、不改元素 id

## 设计规范
- 遵守 `D:/Agents/skills/` 里的 design-ui、design-motion、design-copywriting；对照 `D:/Agents/skills/design/review-checklist.md`

## 不要做
- 不要改 `orch.py`、`console.py`、`tests/`、`build/`、`build.ps1`
- 绝不给 claude 加权限相关参数；不新增 HTTP 写终端接口
- 保留 `desktop.py` 里的 `self._shell`、`make_action`、`_take_over_web_dashboard`

## 验收标准
- [ ] `python -m unittest tests.test_console tests.test_console_api tests.test_console_ui tests.test_glass_ui tests.test_dashboard tests.test_desktop_shell -v` 全部通过（沙箱跑不了就写进回执）
- [ ] 回执 notes 按 1~12 逐条写「已改 / 怎么改的」

## 相关文件
- `reviews/2026-12-03-console-gemini.md`
- `dashboard.html`、`desktop.py`
