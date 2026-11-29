# 派活单：桌面外壳和看板页面（窗口、托盘、欢迎页、项目切换）

类型：前端

## 背景
orch 要变成 Windows 桌面应用：双击打开原生窗口里的看板，浏览器访问同一个地址也能看，两边实时一致。后端接口另一张单（desktop-core）正在同时实现，你按接口约定写前端，不用等它。

## 要做什么
按 `plans/2026-11-29-desktop-final.md` 的 **§2、§4、§5** 实现：
1. 新建 `desktop.py`：pywebview 窗口（原生深色标题栏）+ pystray 托盘 + 单实例 + 关窗口行为 + 三种通知 + `js_api`，以及 §4 里列的四个纯函数（`clamp_geometry`、`tray_state`、`notify_events`、`make_tray_image`）和 `main(--smoke)`。
2. 改 `dashboard.html`：项目胶囊和 `Ctrl+K` 项目面板、副屏胶囊和浮层、图钉、跟随与锁定、欢迎页、初始化确认卡、关闭偏好弹窗、退出确认、环境体检条、各种错误和空状态、`window.orchDesk`。
- 界面文案**原样**用 `plans/20261129-2342-gemini.md` §2.3 的表（只读那一节就行），定稿规范里改过的以定稿为准。
- 交互细节参考同一份文件的要点 4~11（其中雷达条、拖放、开机自启这次不做）。

## 接口（必须严格遵守）
- 后端接口：定稿规范 §3.2 的表（路径、参数、返回字段、状态码）。所有 POST 带 `X-Orch: 1` 和 JSON 请求体；每个请求带 `X-Orch-Client`（桌面里是 `desktop`，浏览器每个标签页一个随机 id，存 sessionStorage）。
- 后端 Python 侧要用的：`orch.DashboardState`、`orch.start_server`、`orch.AppState`、`orch.app_dir`、`orch.compute_workflow`、`orch.Ctx`（签名见规范 §3.1）。desktop-core 还没交付前，`--smoke` 测试可能因为这些不存在而失败——这种情况在回执里写明即可，**不要自己去 orch.py 里实现它们**。
- 桌面外壳入口和纯函数：规范 §4 的签名。

## 设计规范
- 遵守 `D:/Agents/skills/` 里的：design-ui、design-copywriting、design-motion、design-typography；颜色、间距、圆角用 `dashboard.html` 现有 CSS 变量，新加的取 `D:/Agents/skills/design/tokens.css` 的阶梯（13/16/20px，圆角 6/8px）
- 看板现有的样子不要改：新东西是加上去，不是重画。`.topbar` 高度保持 56px
- 浮层 200ms ease-out，命令面板 0ms；`prefers-reduced-motion` 时全关
- 偏离规范的地方要在回执 notes 里写理由

## 不要做
- 不要改 `orch.py`（后端是 desktop-core 的单，正在同时改）
- 不要改 `tests/`
- 不要加任何外链（字体、CDN 都不行；现有测试会查 `https?://`）
- 雷达条、拖拽文件夹、开机自启：第二批，这次不做

## 验收标准
- [ ] `python -m unittest tests.test_desktop_shell -v` 里 `DashboardHtmlTest`、`DesktopPureTest` 全部通过；`SmokeTest` 若因 desktop-core 未交付而失败，回执里说明
- [ ] `python -m unittest tests.test_dashboard -v` 仍全部通过（看板原有结构不能坏）
- [ ] `python -c "import desktop"` 不开窗口、立即返回

## 相关文件
- `dashboard.html`（看板页面，约 1180 行：顶栏在 `<header class="topbar">`，轮询在 `async function poll()`）
- `desktop.py`（新建）
- `plans/2026-11-29-desktop-final.md` §2、§4、§5
- `plans/20261129-2342-gemini.md` §2.2、§2.3
- `tests/test_desktop_shell.py`（验收测试，只读）
