# orch 桌面版 · 方案 A（Claude）

需求：把 orch 打包成成熟的 Windows exe。双击打开就是一个**本地窗口**里的看板，同时浏览器访问同一个地址也能看，两边实时一致；命令行用法（Claude 调度要用）和后台任务照常能用。

用到的 skill：`design-ui`、`design-copywriting`、`design-motion`（窗口和欢迎页）；验收对照 `D:/Agents/skills/design/review-checklist.md`。

---

## 1. 一句话路线
**一个进程，一个本地服务，两种外壳。**
桌面窗口和浏览器加载的是同一个 `http://127.0.0.1:8765`，数据来自同一个 HTTP 服务。所以两边天然一致，不需要同步逻辑；看板的 HTML 一行不用重写。

技术：**PyInstaller（onedir）+ pywebview（WebView2）+ pystray（托盘）**。

| 路线 | 体积 | 改动量 | 取舍 |
|---|---|---|---|
| **pywebview + PyInstaller（推荐）** | 约 30 MB | 小：Python 代码原样复用 | WebView2 本机已有（v158）；窗口能力够用但不如 Electron 花哨 |
| Electron | 约 150 MB | 中：要套一层 Node 壳，Python 还得另外打包 | 窗口能力最强，但两个运行时、体积大 |
| Tauri | 约 10 MB | 大：要 Rust 工具链，Python 做 sidecar | 最轻，但构建链最复杂 |
| Edge `--app=` 模式窗口 | 0 | 最小 | 不是真桌面应用：没有托盘、没有原生对话框，图标和任务栏归 Edge |

## 2. 产物结构
```
Orch/                       ← 便携版就是这个文件夹；安装版装到 %LOCALAPPDATA%\Programs\Orch
├─ Orch.exe                 ← 桌面版（无控制台窗口）：双击打开
├─ orch-cli.exe             ← 命令行版（有控制台）：orch-cli dispatch ... / _worker
└─ _internal/               ← 两个 exe 共用的运行时
```
- 为什么是两个 exe：Windows 上一个 exe 只能二选一，要么「有控制台」要么「没有」。桌面版要是带控制台，双击就会闪一个黑框；命令行版要是不带，输出就看不见。所以用 PyInstaller 的多入口，打成同一个文件夹，共用 `_internal`，不会多占一份体积。
- 名字不能叫 `orch.exe` + `Orch.exe`：Windows 文件名不分大小写，会冲突。
- **onedir，不用 onefile**：onefile 每次启动都要把自己解压到临时目录（1~3 秒）。后台任务每次都会起一个 `_worker` 子进程，这样太慢，还会留下一堆临时目录。
- 开发时 `python orch.py ...` 照样可用；CLAUDE.md 里的命令不用改。安装版把 `orch-cli` 加进 PATH，另外放一个 `orch.cmd` 转发到它，这样敲 `orch status` 也行。

## 3. 代码改动（`orch.py` 为主，新增 `desktop.py`）
1. **打包后的子进程**：`spawn_bg` 现在是 `[sys.executable, __file__, ...]`。打包后改成：
   - 当前是 `orch-cli.exe` → `[sys.executable, "--root", ..., "_worker", rid]`
   - 当前是 `Orch.exe` → 用同目录的 `orch-cli.exe`（仍然带 `CREATE_NO_WINDOW`）
   - 抽成纯函数 `worker_argv(frozen, exe, script, root, rid)`，可以单测。
2. **服务可复用**：把 `cmd_dashboard` 里起服务的部分抽成 `start_server(holder, port) -> (srv, url)`。`holder` 是一个可变的「当前项目」容器，切换项目时换掉里面的 `Ctx`，不用重启服务。
3. **新接口**
   - `GET /api/hello` → `{"app":"orch","version":..,"project":..,"root":..,"desktop":true|false}`：用来认出「这个端口上已经有 orch 在跑了」。
   - `GET /api/projects` / `POST /api/project?path=`（要带 `X-Orch` 头）：最近项目列表、切换项目。
   - 没有项目时 `/` 返回欢迎页。
4. **单实例**：启动时先请求 `/api/hello`。端口上已经有 orch 在跑，就只把那个窗口叫到前面（通过一个本地命名管道 / 二次 hello 请求），自己退出。`orch dashboard` 在命令行里运行时也一样：桌面版开着，就直接用浏览器打开同一个地址，不再起第二个服务。
5. **`desktop.py`**：pywebview 窗口 + pystray 托盘 + 设置文件 `%APPDATA%\Orch\settings.json`（最近项目、上次的项目、窗口位置和大小、端口）。
6. **只有桌面窗口里才有的能力**，通过 `js_api` 暴露：`pick_folder()`、`open_in_browser()`、`reveal(path)`、`copy_url()`。网页端判断 `window.pywebview` 是否存在：浏览器里看不到这些按钮，其他完全一样。
7. **构建**：`build.ps1` 一条命令完成以下几步：PyInstaller 用 spec 打两个入口 → 生成图标 → 冒烟测试（`orch-cli --version`、`orch-cli doctor`；后台启动 `Orch.exe --smoke`，它会请求 `/api/hello` 然后自己退出）→ 打成 zip。安装版可选，用 Inno Setup（开始菜单、加 PATH、卸载）。

## 4. 视觉和交互
总原则：**它首先是看板，外壳尽量隐身。**（design 立场「收」）

### 4.1 窗口
- 标题栏：系统原生标题栏，用 DWM 打开深色模式，和看板的 `--bg #0D0F14` 接得上，不自己画标题栏（自己画就得自己处理拖动、贴靠、最大化）。标题写 `orch · agent-workflow`，跟着项目名变。
- 默认 1440×900，最小 1100×700（看板的断点是 1099，再小就会切到窄布局）。记住上次的位置和大小。
- **关窗口 = 收进托盘**，服务不停，浏览器那边照样能看。第一次收进托盘时弹一次系统通知说明（只弹一次）。真正退出走托盘菜单。
- 看板顶栏左侧的项目名变成可以点的下拉：最近项目 · 打开其他文件夹… · 在浏览器中打开 · 复制看板地址。浏览器里只显示项目名，不能点。

### 4.2 托盘菜单
```
打开指挥台
在浏览器中打开
───────────
切换项目            ▸  agent-workflow ✓ / 其他最近项目 / 打开其他文件夹…
有 2 个任务在跑      （灰色，只读）
───────────
退出 orch
```
有任务在跑时托盘图标右下角加一个小圆点（用强调色）；任务结束发一条系统通知：`✓ DeepSeek 交付了「登录接口」`。**通知只在窗口不在前台时发**，免得打扰。

### 4.3 欢迎页（没有项目时）
同一套深色 token，居中一块，不放插图：
```
orch
多 agent 指挥台

[ 打开项目文件夹 ]          ← 唯一的主按钮
最近
  agent-workflow    C:\Users\…\agent-workflow    2 小时前
  ……

选的文件夹里还没有 agents.toml？我们会问你要不要在那里初始化。
```
### 4.4 文案（成品）
| 场景 | 文案 |
|---|---|
| 选了没有 agents.toml 的文件夹 | 「这个文件夹还不是 orch 项目。要在这里初始化吗？会新建 agents.toml、tasks/ 和 CLAUDE.md 里的说明。」 按钮：`初始化` / `换一个` |
| 端口被占用（不是 orch） | 「8765 端口被别的程序占用了。已改用 8766。」（自动顺延，不弹窗，只在顶栏地址上体现） |
| WebView2 缺失 | 「需要 Microsoft Edge WebView2 才能显示窗口。已在浏览器里打开看板。」+ 下载链接 |
| 首次收进托盘 | 「orch 还在后台运行，浏览器里的看板也照常能看。从托盘图标可以重新打开或退出。」 |
| 退出时还有任务在跑 | 「还有 2 个任务在跑。退出 orch 不会停止它们，它们会照常跑完并写回执。」 按钮：`退出` / `取消` |

最后一条很关键：后台任务是独立的 `_worker` 进程，退出桌面版**不会**杀掉它们。文案要说实话。

### 4.5 动效
只有两处：窗口内切换项目时看板淡入（150ms），托盘圆点出现/消失。其余沿用看板现有的。

### 4.6 图标和名字
- 名字：**orch**（不另起名，和命令一致）。窗口里副标题用「指挥台」。
- 图标：深底圆角方块，上面是三条从一点发散的线（总指挥 → 三个执行者），用 Claude 的橙色 `#E07A55` 画中心点，线是浅灰。16px 时只剩中心点和三条线，仍然认得出来。用代码生成 SVG，再转成多尺寸 `.ico`。

## 5. 分工（按新的分道）
| 派活单 | 类型 | 给谁 | 内容 |
|---|---|---|---|
| `desktop-core` | 后端 | Codex → DeepSeek | `worker_argv`、`start_server`/holder、`/api/hello` `/api/projects` `/api/project`、单实例、settings.json、对应单测 |
| `desktop-shell` | 前端 | DeepSeek | `desktop.py` 窗口 + 托盘 + js_api、欢迎页、顶栏项目下拉、仅桌面可见的按钮 |
| `desktop-build` | 后端 | Codex → DeepSeek | `orch.spec`、`build.ps1`、图标生成、冒烟测试、zip；Inno Setup 脚本 |

前两张可以并行（两边改不同的文件：core 只改 `orch.py` 后端部分；shell 改 `desktop.py` 和 `DASHBOARD_HTML`）。第三张等前两张交付后再派。

## 6. 验收标准
自动化：
- [ ] `worker_argv` 三种情况（源码 / orch-cli.exe / Orch.exe）的单测
- [ ] `/api/hello`、项目切换、没有项目时返回欢迎页的接口测试
- [ ] `build.ps1` 跑完：`dist\Orch\orch-cli.exe doctor` 退出码 0；`Orch.exe --smoke` 能起服务并通过 hello 检查
- [ ] 用打包版 `orch-cli dispatch` 派一个假任务，`wait` 能等到回执（证明打包后的 `_worker` 能用）
- [ ] 现有 29 个测试全部通过

人工（Claude 截图 + Gemini 审文案）：
- [ ] 双击 `Orch.exe` 不闪黑框；窗口和浏览器同时开着，在命令行派一个任务，两边同时出现
- [ ] 关窗口后浏览器还能看；托盘菜单里每一项都能用；退出时有任务在跑会给出提示
- [ ] 欢迎页 → 选文件夹 → 初始化 → 进入看板，整条路能走通
- [ ] 对照 review-checklist：深色标题栏和看板接缝处没有色差，焦点可见，文案不撒谎

## 7. 风险
- **杀毒误报**：PyInstaller 打的 exe 偶尔会被 Defender 误报。不签名的话只能靠 onedir（误报比 onefile 少）；以后要分发给别人再考虑代码签名。
- **PATH 里的 agent CLI**：打包后照样用 `shutil.which` 找 `codex`、`dsh`、`agy`，从开始菜单启动时用的是用户的 PATH，没有问题；但如果 PATH 是在终端会话里临时改的，那里的东西桌面版看不到。`doctor` 页会把这个问题报出来。
- pystray 和 pywebview 都想占用主线程：pywebview 占主线程，托盘放到子线程里跑（pystray 在 Windows 上支持这样用）。
