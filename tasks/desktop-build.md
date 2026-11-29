# 派活单：桌面版打包（PyInstaller、图标、冒烟测试、安装包）

类型：后端

## 背景
桌面版的代码已经验收：`orch.py`（命令行 + 本地服务）、`desktop.py`（窗口 + 托盘）、`dashboard.html`（页面）。现在把它们打成 Windows 程序：一个文件夹里两个 exe 共用一份运行时，外加便携 zip 和用户级安装包。

## 要做什么
1. `build/gen_icon.py`：用 Pillow 画图标，输出 `build/orch.ico`（16/24/32/48/64/128/256）。
   图形（`plans/20261129-2342-gemini.md` 要点 13）：`#121620` 圆角方块、1px `#323A4A` 边；左边一个 `#E8E6E1` 实心圆点，向右伸出三条线（上 45°、中 0°、下 45°），末端三个圆点依次是 `#E07A55`、`#6E9BFF`、`#3FC8B4`。16px 时只保留点和线，不要细边框。
2. `build/orch.spec`（PyInstaller，**onedir**，两个入口用同一个 COLLECT）：
   - `orch.exe`：入口 `orch.py`，**console=True**
   - `orch-desk.exe`：入口 `desktop.py`，**console=False**
   - 两个都用 `build/orch.ico`；`datas` 带上 `dashboard.html`（放在包的根目录，`orch.resource_path("dashboard.html")` 会去 `sys._MEIPASS` 找）
   - `hiddenimports`：pywebview 的 Windows 后端（`webview.platforms.edgechromium`、`webview.platforms.winforms`、`clr_loader`、`pythonnet` 相关）、`pystray._win32`；`orch.exe` 也要能 `import desktop`（`orch dashboard --desktop` 会用到）
   - 输出到 `dist/Orch/`
3. `build.ps1`（项目根目录，一条命令跑完；任何一步失败就停下并非 0 退出）：
   1. 检查依赖（pyinstaller / pywebview / pystray / Pillow），缺了就提示 `python -m pip install ...` 后退出，**不要自动装**
   2. `python build/gen_icon.py`
   3. `pyinstaller --noconfirm --clean build/orch.spec`
   4. 冒烟测试（在 `%TEMP%` 下新建临时项目，用环境变量 `ORCH_APP_DIR` 指向临时目录，不碰真实的 `%LOCALAPPDATA%\orch`；设 `ORCH_NO_DASHBOARD=1`，别在测试时拉起看板）：
      - `dist\Orch\orch.exe --version` 输出 `orch 0.3.0`
      - `dist\Orch\orch.exe --root <tmp> init` 成功，生成的 CLAUDE.md 里是 `orch ` 而不是 `python orch.py`
      - **打包后的后台任务**：临时项目的 agents.toml 加一个 agent `cmd = ["cmd", "/c", "echo ok"]`，`orch.exe --root <tmp> run echoer --bg "x"` → `orch.exe --root <tmp> wait <id>` 退出码 0 → 日志里有 `ok`
      - `orch-desk.exe --smoke --root <tmp>`：用 `Start-Process -Wait -PassThru` 拿退出码，必须是 0
      - 启动速度：`orch.exe --version` 跑 5 次取中位数，打印出来；> 500 ms 只警告，不算失败
   5. 打包 `dist/Orch-Portable-0.3.0-win64.zip`（内容是 `Orch/` 文件夹）
   6. 能找到 Inno Setup 的 `ISCC.exe`（PATH 里，或 `${env:ProgramFiles(x86)}\Inno Setup 6\`、`$env:LOCALAPPDATA\Programs\Inno Setup 6\`）就编译安装包，找不到就打印「没装 Inno Setup，跳过安装包」并**正常结束**
4. `build/installer.iss`（Inno Setup 6）：
   - `PrivilegesRequired=lowest`，装到 `{localappdata}\Programs\Orch`，不弹 UAC
   - 把安装目录加进**用户级** PATH（`HKCU\Environment\Path`，已经有了就不重复加；卸载时去掉）
   - 开始菜单快捷方式 `Orch` → `orch-desk.exe`；可选桌面快捷方式
   - 可选任务「添加文件夹右键菜单」：`HKCU\Software\Classes\Directory\Background\shell\OrchDesk`（命令 `"{app}\orch-desk.exe" --root "%V"`）和 `Directory\shell\OrchDesk`（`--root "%1"`），菜单文字「在 Orch 中打开指挥台」，图标用 exe；卸载时删掉
   - 安装时检查 WebView2（注册表 `{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}`，HKLM 和 HKCU 都看），没有就提示去微软官网装（只提示，不自动下载）
   - 输出 `dist/Orch-Setup-0.3.0-win64.exe`
5. `.gitignore` 加上 `build/*.ico`、`build/__pycache__/`、`dist/`、PyInstaller 的 `build/orch/` 工作目录。

## 接口（必须严格遵守）
```
dist/Orch/orch.exe        console 入口 = orch.main()
dist/Orch/orch-desk.exe   windowed 入口 = desktop.main()
dist/Orch/_internal/      共用运行时（含 dashboard.html）
build.ps1                 退出码 0 = 构建和冒烟测试全过
```

## 设计规范
- 图标遵守 `D:/Agents/skills/design/` 的 design-ui（颜色取自上面，不要渐变、发光）。其他是纯构建脚本，不涉及界面。

## 不要做
- 不要改 `orch.py`、`desktop.py`、`dashboard.html`、`tests/`。打包时发现它们有问题（比如打包后找不到资源），把现象和建议改法写进回执，由主控来改
- 不要用 onefile
- 不要自动下载或安装任何东西（pip 包、Inno Setup、WebView2）
- 冒烟测试不能写真实的 `%LOCALAPPDATA%\orch`

## 关于沙箱
上一轮你在沙箱里用不了本机的 Python 3.13（`C:\Users\zhang\AppData\Local\Programs\Python\Python313`，pyinstaller / pywebview / pystray 都装在这里）。
`build.ps1` 要固定用这个解释器（可以用环境变量 `ORCH_PYTHON` 覆盖，没设就先找 `py -3.13`，再找 PATH 里的 `python`）。
**如果沙箱里跑不了完整构建，就把脚本写好、能跑的部分跑一下（比如 `gen_icon.py`），在回执里写清楚哪些没跑，由主控在本机跑。** 不要为了在沙箱里跑通而换用别的 Python。

## 验收标准
- [ ] `powershell -ExecutionPolicy Bypass -File build.ps1` 退出码 0，打印各项冒烟测试结果和启动时间中位数
- [ ] `dist/Orch/` 里有 `orch.exe`、`orch-desk.exe`、`_internal/`；`dist/Orch-Portable-0.3.0-win64.zip` 存在
- [ ] `python -m unittest discover tests` 仍然全部通过

## 相关文件
- `orch.py`：`resource_path`、`self_argv`、`main`（只读）
- `desktop.py`：`main`（只读，支持 `--smoke`、`--root`）
- `plans/2026-11-29-desktop-final.md` §1
