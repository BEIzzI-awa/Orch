# 派活单：桌面外壳返工 1（按 Gemini 验收意见）

类型：前端

## 背景
desktop-shell 已交付，Gemini 验收给了 `VERDICT: FIX`，共 12 条。全部采纳。

## 要做什么
逐条修复 `reviews/2026-11-30-desktop-gemini.md` 「一、需要修复的问题」里的第 1~12 条，**成品文案原样照抄**那份文件里写好的。
「二、和原表不一致但改得更好的地方」里的 4 条是要**保留**的，不要改回去。

几条补充说明：
- 第 1 条：后端在 agents.toml 不存在时，`active_project.error` 是 `"找不到 agents.toml"`，`/api/runs` 返回 422 `{"error":"bad_config","detail":"找不到 agents.toml"}`。前端按这个判断走「目录失效」卡，不要去改后端。
- 第 4 条：只改 `Tray` 里初始化 `seen` 的时机，`notify_events` 的签名和行为不变（有单测）。
- 第 10 条：焦点环颜色用现有变量；`prefers-reduced-motion` 下也要能看见焦点环。

## 接口（必须严格遵守）
- 不改任何后端接口；`window.orchDesk`、`js_api` 的方法名不变。

## 设计规范
- 遵守 `D:/Agents/skills/` 里的：design-ui、design-copywriting、design-typography；对照 `D:/Agents/skills/design/review-checklist.md`

## 不要做
- 不要改 `orch.py`、`tests/`、`build/`、`build.ps1`（别人正在做打包）
- **主控在 `desktop.py` 里已经改过三处，必须保留**：
  1. `Api` 里对外壳的引用叫 `self._shell`（带下划线，pywebview 才不会去遍历它，否则会无限递归报错）
  2. 托盘「切换项目」的回调用 `make_action(p)` 工厂函数，回调最多 2 个参数（pystray 的硬性要求）
  3. `Shell._take_over_web_dashboard()`：启动时把网页版看板占着的端口接管过来
- 雷达条、拖放、开机自启仍然不做

## 验收标准
- [ ] `python -m unittest tests.test_desktop_shell tests.test_dashboard -v` 全部通过
- [ ] 回执 notes 里按 1~12 逐条写「已改 / 怎么改的」

## 相关文件
- `reviews/2026-11-30-desktop-gemini.md`（验收意见，逐条照做）
- `dashboard.html`、`desktop.py`
