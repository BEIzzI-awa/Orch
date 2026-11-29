# orch 桌面版 · 定稿规范（已裁定：B + Claude 的三处修改）

依据：[options](2026-11-29-desktop-options.md)。B = [Gemini 方案](20261129-2342-gemini.md)，A = [Claude 方案](2026-11-29-desktop-claude.md)。
这份是派活单的依据，实现时以它为准；B 里写过的文案原样采用，本文只写和 B 不同的地方和接口细节。

用到的 skill：`design-ui`、`design-copywriting`、`design-motion`、`design-typography`；验收对照 `D:/Agents/skills/design/review-checklist.md`。

**第一批范围**：打包后 `_worker` 能用、单实例、窗口和托盘、欢迎页与原地初始化、多项目切换和浏览器锁定、`Ctrl+K`、三种通知、错误和空状态、安装包、图标。
**第二批（这次不做）**：雷达条、把文件夹拖进窗口、开机自启。

---

## 0. 文件分工（并行时互不碰）

| 文件 | 归谁 | 说明 |
|---|---|---|
| `orch.py` | desktop-core（后端） | 只用标准库。**不许 import webview / pystray / PIL** |
| `dashboard.html` | desktop-shell（前端） | 看板页面（已经从 orch.py 里拆出来，`orch.DASHBOARD_HTML` 仍然可用） |
| `desktop.py` | desktop-shell（前端） | 桌面外壳：pywebview 窗口 + pystray 托盘 |
| `build/`、`orch.spec`、`build.ps1`、安装脚本 | desktop-build（第三张单） | 等前两张交付后再派 |

## 1. 产物和入口（Claude 修改 2）
```
Orch/
├─ orch.exe        ← 命令行版（console）。Claude 和终端都用它。入口 = orch.main()
├─ orch-desk.exe   ← 桌面版（windowed，无黑框）。开始菜单/快捷方式指向它。入口 = desktop.main()
└─ _internal/      ← 共用运行时（PyInstaller onedir，多入口 MERGE）
```
- 源码运行：`python orch.py dashboard --desktop` 等价于 `orch-desk.exe`；`python desktop.py` 也行。
- CLI 启动时间目标：`orch.exe status` 中位数 ≤ 500 ms（Claude 修改 3）。

## 2. 窗口（Claude 修改 1）
- **系统原生标题栏**，用 `DwmSetWindowAttribute(hwnd, 20 /*DWMWA_USE_IMMERSIVE_DARK_MODE*/, 1)` 开深色；Win11 上再设 `DWMWA_CAPTION_COLOR (35)` 为 `#0D0F14`（失败就忽略）。不做无边框。
- 标题：`orch · {项目名}`；没有项目时 `orch`。
- 默认 1280×820，最小 960×640。位置、大小、是否最大化存进 state.json；启动时如果上次的位置不在任何显示器的工作区里，就居中放到主屏上。
- B 想放进标题栏的东西（项目胶囊、`:8765` 副屏胶囊、图钉）都放在**看板自己的顶栏**（`.topbar`）里，见 §5。

---

## 3. 后端接口（desktop-core）

### 3.1 纯函数 / 类（`orch.py`）
```python
APP_VERSION = "0.3.0"

def is_frozen() -> bool                          # getattr(sys, "frozen", False)
def self_argv(*args: str, frozen: bool | None = None, exe: str | None = None,
              script: str | None = None) -> list[str]
    # 返回「调用 orch CLI 本身」的命令行，用于 spawn_bg（_worker）和 ensure_dashboard。
    # 源码：[sys.executable, <orch.py 绝对路径>, *args]
    # 打包、当前就是 orch.exe：[exe, *args]
    # 打包、当前是 orch-desk.exe（或任何名字不是 orch.exe 的）：[<exe 同目录>/orch.exe, *args]
    # 参数默认取 is_frozen() / sys.executable / __file__，测试时显式传。

def app_dir() -> Path
    # 顺序：环境变量 ORCH_APP_DIR → 打包且 exe 同目录有 orch.portable 文件时用 <exe 目录>/.orch-app
    #       → %LOCALAPPDATA%/orch（非 Windows：~/.local/share/orch）。会自动创建。

def project_id(path: str | Path) -> str
    # sha1(os.path.normcase(str(Path(path).resolve()))).hexdigest()[:10]

class AppState:                                 # 读写 app_dir()/state.json，字段见 B §3.3
    def __init__(self, path: Path | None = None)   # 默认 app_dir()/"state.json"；文件坏了就当空的
    data: dict
    def save(self) -> None                      # 原子写：先写 .tmp 再 replace
    def touch_project(self, path) -> dict       # 加到最近列表最前面、更新 last_opened；最多保留 10 个（pinned 的不挤掉）
    def remove_project(self, path_or_id) -> bool
    def recent(self) -> list[dict]              # pinned 在前，其余按 last_opened 倒序；每项带 id、name、path、valid（agents.toml 在不在）

def find_free_port(start: int, span: int = 20) -> int    # 从 start 开始找第一个能 bind 127.0.0.1 的端口；都占了就 raise OSError
def probe_orch(port: int, timeout: float = 0.5) -> dict | None
    # GET http://127.0.0.1:{port}/api/runtime，返回 JSON 且 app == "orch" 才返回 dict，否则 None

def doctor_report(ctx: Ctx) -> dict
    # {"ok": bool, "git": {"ok": bool, "path": str|None},
    #  "agents": [{"name","label","ok","cmd","missing": str|None,"quota": str|None}],
    #  "lanes": {...}}
    # cmd_doctor 改成打印它（输出内容和现在一样）。

def init_project(root: Path) -> list[str]
    # 从 cmd_init 抽出来：返回新建/追加了哪些东西（["agents.toml", "tasks/_TEMPLATE.md", "CLAUDE.md", ".gitignore"] 的子集）。
    # 打包运行时，写进 CLAUDE.md 的命令用 `orch ...` 而不是 `python orch.py ...`。

class DashboardState:
    def __init__(self, ctx: Ctx | None, *, mode: str = "web", port: int = 0,
                 app: AppState | None = None)
    ctx: Ctx | None                # 当前项目（None = 还没选项目）
    mode: str                      # "desktop" | "web"
    port: int
    app: AppState
    hooks: dict                    # desktop.py 填：{"focus": f(path|None, run_id|None), "mode": f(dict)->dict}；web 模式为空
    def switch(self, path) -> dict          # 见 /api/projects/switch
    def ctx_for(self, project_id: str | None) -> Ctx | None   # None → 当前项目；否则在最近列表里按 id 找
    def note_client(self, client_id: str)   # 记录网页副屏心跳
    def web_clients(self) -> int            # 最近 5 秒内来过、且 id 不是 "desktop" 的客户端数

def make_handler(state_or_ctx)     # 兼容：传 Ctx 就包成 DashboardState(ctx)（现有测试这么用）
def start_server(state: DashboardState, port: int, strict: bool = False) -> tuple[ThreadingHTTPServer, int]
    # strict=True：端口被占就 raise OSError；False：用 find_free_port(port) 顺延。会把实际端口写回 state.port。
```

### 3.2 HTTP 接口
全部只监听 `127.0.0.1`。**所有 POST 必须带 `X-Orch: 1`，否则 403**；POST 的参数用 JSON 请求体。
前端每个请求带 `X-Orch-Client: <id>`（桌面窗口里固定是 `desktop`，浏览器每个标签页一个随机 id），后端用它算 `web_clients`。

| 方法 路径 | 参数 | 返回 |
|---|---|---|
| `GET /api/runtime` | — | `{"app":"orch","version","mode","port","url","active_project":{id,name,path,valid,error}\|null,"web_clients":int,"window":{"pinned":bool}}` |
| `GET /api/runs` | `?project=<id>` 可选 | 现有结构不变，再加 `"project_id"`、`"project_path"`。没有当前项目 → **409** `{"error":"no_project"}`；id 不认识 → **404** |
| `GET /api/log` `GET /api/file` `POST /api/stop` | 现有参数 + `?project=<id>` 可选 | 不变；`/api/file` 的白名单按**那个项目**的根目录算，不能跨项目 |
| `GET /api/projects` | — | `{"active_id": str\|null, "items": [{id,name,path,valid,pinned,active_runs,last_opened}]}`；`active_runs` = 该项目 `.orch/runs` 里 queued/running 的条数 |
| `POST /api/projects/switch` | `{"path"}` 或 `{"id"}` | 成功 `{"ok":true,"project":{...}}`；目录里没有 agents.toml → `{"ok":false,"needs_init":true,"path"}`；目录不存在 → `{"ok":false,"error":"not_found"}` |
| `POST /api/projects/init` | `{"path"}` | `{"ok":true,"created":[...],"project":{...}}` 并切换过去 |
| `POST /api/projects/remove` | `{"id"}` | `{"ok":true}`（只删记录，不碰磁盘） |
| `POST /api/projects/pin` | `{"id","pinned":bool}` | `{"ok":true}` |
| `GET /api/doctor` | `?project=<id>` 可选 | `doctor_report(ctx)` |
| `POST /api/window/focus` | `{"path"?, "run_id"?}` | 桌面模式调 `hooks["focus"]` → `{"ok":true}`；web 模式 → **409** `{"ok":false,"error":"no_desktop"}` |
| `POST /api/window/mode` | `{"pinned"?: bool}` | 桌面模式 `hooks["mode"]` 的返回值；web 模式 409 |
| `GET /` | — | 始终返回 `dashboard_html()`（没有项目时由页面自己显示欢迎页） |

`agents.toml` 解析失败时：`/api/runtime` 的 `active_project.error` 写 `"第 N 行：<原因>"`，`valid=false`；`/api/runs` 返回 **422** `{"error":"bad_config","detail":...}`。

### 3.3 CLI 行为变化
- `spawn_bg`、`ensure_dashboard` 改用 `self_argv(...)`。
- `ensure_dashboard`：端口上已经是 orch（`probe_orch`）就直接用它，并 `AppState().touch_project(ctx.root)`，让这个项目出现在桌面版的最近列表里（**不**自动切换）。
- `orch dashboard`：端口上已经有 orch → 打印 `看板已经在运行：{url}`，没加 `--no-open` 就用浏览器打开，退出码 0；否则照旧起服务（web 模式，strict 端口）。新增 `--desktop`：`import desktop; desktop.main(root=...)`。
- `orch --version` 打印 `orch {APP_VERSION}`。
- 当前目录找不到 agents.toml 时 `orch dashboard` 不再报错退出，改为用 `AppState` 里的 `active_project`；也没有就以「无项目」启动（页面显示欢迎页）。

---

## 4. 桌面外壳（desktop-shell · `desktop.py`）
```python
def main(root: str | None = None, argv: list[str] | None = None) -> int
    # 参数：--root <目录>；--smoke：起服务、等 /api/runtime 通了就退出 0（给打包冒烟测试用，不开窗口、不建托盘、不抢单实例锁）
    # import desktop 本身不能有副作用（不开窗口、不起服务）；webview / pystray 在 main() 里才导入

# 下面这些是纯函数，测试直接调用：
def clamp_geometry(geom: dict, work_areas: list[tuple[int, int, int, int]]) -> dict
    # geom = {"x","y","w","h"}；work_areas = [(left, top, right, bottom), ...]，第一个是主屏
    # w/h 不小于 960/640；窗口左上角不在任何工作区里 → 在主屏居中
def tray_state(workflow: dict) -> str
    # "busy"（active_count>0）> "error"（stage=error）> "decision"（waiting_decision / approved / changes_requested）> "idle"
def notify_events(runs: list[dict], seen: set, project: str) -> list[tuple[str, str]]
    # 返回 [(标题, 正文)]，只有三种：plan done / review 有 verdict / failed 或 lost（已经 handed_to 交接的不算）。
    # 标题照 B §2.3 的文案；把通知过的 run id 加进 seen，下次不再返回
def make_tray_image(state: str, color: str) -> "PIL.Image.Image"   # 64×64，RGBA
```
1. **单实例**：`CreateMutexW(None, False, "Local\\OrchDesktopV1")`，`GetLastError()==183` 说明已有实例 → 读 `app_dir()/instance.json` 里的端口，`POST /api/window/focus`（带 `path` = 传进来的 root），退出 0。自己是第一个实例就写 `instance.json`：`{"pid","port"}`，退出时删掉。
2. **项目**：`root` 参数 → 当前目录（有 agents.toml 时）→ `state.json` 的 `active_project` → 无项目。
3. **服务**：`DashboardState(mode="desktop")`，`start_server(state, preferred_port)`（顺延）；顺延了就在页面顶栏提示（文案见 B）。
4. **窗口**：`webview.create_window(..., url, js_api=Api(), min_size=(960,640), background_color="#0D0F14")`；`webview.start(gui="edgechromium")`。WebView2 起不来 → 用浏览器打开看板 + 只跑托盘（文案：「需要 Microsoft Edge WebView2 才能显示窗口。已在浏览器里打开看板。」）。
5. **关窗口**：`window.events.closing` 里按 `close_behavior`：`tray` → 隐藏窗口、返回 False；`quit` → 退出；`ask` → 返回 False 并 `evaluate_js("orchDesk.askClose()")`，由页面弹 B 的关闭偏好弹窗，页面再调 `api.close_choice(choice, remember)`。
6. **托盘**（pystray 跑在子线程，pywebview 占主线程）：菜单照 B，去掉「切换雷达条」「开机静默启动」（第二批），剩 4 项：`打开指挥台`（默认项）/ `在浏览器打开 (:{port})` / `切换项目 ▸`（最近 5 个，✓ 当前）/ `退出 orch`。图标四态照 B 要点 10，用 PIL 画；每 2 秒按当前项目的 `compute_workflow` 结果更新。
7. **通知**：用 `pystray.Icon.notify(text, title)`；只发 B 的三种（方案就位 / 审查结论 / 失败或额度全用完），窗口在前台时不发。同一个 run 只通知一次。点通知跳抽屉这次不做（pystray 不支持点击回调）。
8. **退出时还有任务在跑**：页面确认（文案：「还有 {n} 个任务在跑。退出 orch 不会停止它们，它们会照常跑完并写回执。」 按钮：`退出` / `取消`）。
9. `Api`（`js_api`，页面里是 `window.pywebview.api.*`）：
   `pick_folder() -> str|None`、`open_in_browser()`、`copy_url() -> str`、`reveal(path)`、`open_file(path)`（用系统默认程序打开，比如 agents.toml）、`close_choice(choice: "tray"|"quit", remember: bool)`、`quit()`、`toggle_pin() -> bool`。

## 5. 看板页面（desktop-shell · `dashboard.html`）
- 启动先 `GET /api/runtime`，决定显示什么；之后每次 poll 带 `?project=` 只在「锁定」时加。
- 顶栏左侧：`orch` `指挥台` + **项目胶囊**（替代现在只读的 `#proj`，id 仍叫 `proj`）。点击或 `Ctrl+K` 打开项目面板（B 要点 9：0ms 出现、Esc 关闭并归还焦点、搜索、`▶ n` 活跃徽标、`+ 打开其他目录…`（只有桌面里有）、`清理失效路径`）。
- 顶栏右侧加 **副屏胶囊**：桌面里显示 `:{port}`（有浏览器连着时 `:{port} · {n}` + 绿点），点开浮层：`在浏览器打开`、`复制地址`；浏览器里换成 `桌面主机在线 · 唤回窗口`（只有 mode=desktop 时显示；点了调 `/api/window/focus`）。再加一个图钉按钮（只在桌面里）。
- **浏览器跟随与锁定**：浏览器默认跟随当前项目；项目变了显示 `已随桌面切换至「{project}」` + `锁定原项目`（3 秒淡出）；锁定后 URL 变成 `/?project=<id>`，刷新页面也保持。
- **欢迎页**（`active_project` 为 null）：照 B 要点 8，但不做拖放区（第二批）。浏览器里没有「选择项目目录」按钮时，改为显示最近项目列表 + 说明「在桌面版里可以打开新目录」。
- **初始化确认卡**、**目录失效**、**配置报错**、**环境体检条**、**空项目**、**断连**：文案全部照 B §2.3。断连文案改为：`已与 orch 指挥台断开连接，正在重连…`（去掉「终端里的 dashboard」）。
- 不加任何外链（现有测试会查）；颜色、字号、圆角走现有 CSS 变量和 `tokens.css` 阶梯；只有命令面板和浮层有动效（浮层 200ms ease-out，命令面板 0ms），`prefers-reduced-motion` 时全部关掉。
- 给桌面外壳留的入口：`window.orchDesk = { askClose(), askQuit(n) }`。

## 6. 验收标准
自动化（desktop-core）：`python -m unittest tests.test_desktop_core -v`（Claude 已写好，现在会失败），外加现有全部测试。
自动化（desktop-shell）：`python -m unittest tests.test_desktop_shell -v`（Claude 已写好）+ `python desktop.py --smoke` 退出码 0。
人工（Claude 截图 + Gemini 审文案）：B §5.3 去掉雷达条和拖拽两条。
