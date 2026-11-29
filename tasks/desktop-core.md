# 派活单：桌面版后端（多项目服务、单实例探测、打包后的子进程）

类型：后端

## 背景
orch 要打包成 Windows 桌面应用（`orch.exe` 命令行 + `orch-desk.exe` 窗口）。桌面窗口和浏览器读同一个本地服务，所以服务要支持多项目切换、能被认出来（单实例）、打包后还能正确拉起 `_worker` 子进程。

## 要做什么
只改 `orch.py`，按 `plans/2026-11-29-desktop-final.md` 的 **§3（3.1 / 3.2 / 3.3）** 实现：
- `APP_VERSION`、`is_frozen`、`self_argv`、`app_dir`、`project_id`、`AppState`、`find_free_port`、`probe_orch`、`doctor_report`、`init_project`、`DashboardState`、`start_server`
- `make_handler` 改为接收 `DashboardState`（仍兼容直接传 `Ctx`），加上 §3.2 表里的全部接口；现有 `/api/runs` `/api/log` `/api/file` `/api/stop` 支持 `?project=`
- `spawn_bg`、`ensure_dashboard` 改用 `self_argv`；`cmd_init` 改成调用 `init_project`；`cmd_doctor` 改成打印 `doctor_report`（输出和现在一致）
- `orch --version`；`orch dashboard` 的新行为和 `--desktop` 参数（§3.3）。`--desktop` 只需 `import desktop; sys.exit(desktop.main(root=...))`，`desktop.py` 由别人写，现在不存在也没关系

## 接口（必须严格遵守）
见规范 §3.1 的函数签名和 §3.2 的接口表，**名字、参数、返回字段、状态码一个都不能改**——前端和桌面外壳正在按它并行开发。

## 设计规范
- 不涉及界面（纯后端）。报错文案用中文，语气照现有 `die()` 的写法。

## 不要做
- 不要改 `dashboard.html`、`desktop.py`、`tests/`（测试是验收标准，有疑问写进回执）
- `orch.py` 只能用标准库：**不许 import webview / pystray / PIL**
- 不要动分道和额度（`pick_agent` / `quota_*` / `execute` 的交接逻辑）
- 不要做打包（PyInstaller、安装包是另一张单）

## 验收标准
- [ ] `python -m unittest tests.test_desktop_core -v` 全部通过
- [ ] `python -m unittest discover tests` 里除了 `tests.test_desktop_shell`（别人的单）以外全部通过
- [ ] `python orch.py doctor`、`python orch.py status` 输出正常

## 相关文件
- `orch.py`：`make_handler`（约 1080 行起）、`cmd_dashboard`、`spawn_bg`、`ensure_dashboard`、`cmd_init`、`cmd_doctor`、`main`
- `tests/test_desktop_core.py`（验收测试，只读）
- `plans/2026-11-29-desktop-final.md` §3
