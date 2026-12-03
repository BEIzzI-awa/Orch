# 派活单：指挥席打包（pywinpty、xterm.js、冒烟测试、0.5.0）

类型：简单

## 背景
Claude 指挥席已经做好（`console.py`、`desktop.py`、`dashboard.html`），需要打进安装包。

## 要做什么
按 `plans/2026-12-03-claude-console-final.md` **§5**：
1. `VERSION` 改成 `0.5.0`
2. `build/orch.spec`：打包 `console.py`（两个 exe 都要能 import）、`assets/vendor/xterm/` 下的 5 个文件（含两份许可证）、pywinpty（用 PyInstaller 的 `collect_all("winpty")` 或等效方式带上原生二进制）
3. `build.ps1`：依赖检查加 `pywinpty`（导入名 `winpty`）；冒烟测试加两条：包内有 `_internal/assets/vendor/xterm/xterm.js`；`orch-desk.exe --console-selftest` 用 `Start-Process -Wait -PassThru` 跑，退出码 0
4. `build/installer.iss`：卸载时删除 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` 下的 `Orch` 值（存在才删）
5. `docs/QUICKSTART.md`：加一小节「指挥席」：打开 orch 会在左侧自动起 Claude；第一次用命令行 Claude 会先让你选主题、登录（这是 Claude Code 自己的一次性设置）；`` Ctrl+` `` 开关；「拆出副窗」；`⋯` → 指挥台设置

## 接口（必须严格遵守）
```
build.ps1 退出码 0 = 构建 + 冒烟（含 --console-selftest）+ 隐私扫描 + 安装包全部成功
dist/Orch-Setup-0.5.0-win64.exe、dist/Orch-Portable-0.5.0-win64.zip
```

## 设计规范
- 不涉及界面；QUICKSTART 文字遵守 `design-copywriting`

## 不要做
- 不要改 `orch.py`、`desktop.py`、`console.py`、`dashboard.html`、`tests/`
- 不要自动下载或安装任何东西
- 沙箱里跑不了 Python / PyInstaller / ISCC 的话，脚本写好，其余写进回执，由主控在本机跑

## 验收标准
- [ ] `powershell -ExecutionPolicy Bypass -File build.ps1` 退出码 0（由主控在本机跑）

## 相关文件
- `build/orch.spec`、`build.ps1`、`build/installer.iss`、`docs/QUICKSTART.md`、`VERSION`
