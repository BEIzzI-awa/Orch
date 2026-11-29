# 派活单：0.4 分发版打包（图标生成、skills 随包、安装包、隐私扫描、快速上手）

类型：复杂

## 背景
orch 要做成可以直接发给别人的安装包。图标原图和安装向导侧图已经定稿（`assets/brand/icon-master.png`、`assets/brand/wizard.png`），Inno Setup 6.7.3 已装在本机 `%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe`，简体中文语言文件在 `build/langs/ChineseSimplified.isl`。后端和界面另有两张单在同时做。

## 要做什么
按 `plans/2026-11-30-release-final.md` **§4** 实现，安装向导文案见 `plans/20261130-0235-gemini.md` **要点 4**、快速上手的附言见 **要点 3 第 1 步**：
1. **`skills/`（入库）**：从 `D:/Agents/skills` 拷 README + design 系列 8 个 skill，**清掉所有本机路径和本机项目引用**（`C:\Users\…`、`D:/Agents`、`OneDrive`、agent-workflow 里的具体文件名），README 改成只列这 8 个。不带 music、academic-slides、self-study-textbook。
2. **`build/gen_icon.py`**：大尺寸从 `icon-master.png` 缩放（LANCZOS + 轻微锐化）；**16/24/32 用代码重画**同构图的简化版（深色圆角底 + 金边可省 + 45° 金白指挥棒 + 「O」弧光 + 四个色点 `#E07A55 #C9C3F0 #9B7BFF #3E6FDB`，8× 超采样再缩小，16px 时主体占满 14×14）。输出清单见规范 §4。
   - 向导侧图：`wizard.png` 等比缩到目标宽度，上下用它顶边 / 底边的颜色渐变补齐到 164×314（另出 328×628），**不裁掉角色**。
3. **`build/orch.spec`**：datas 加 `VERSION`、`assets/brand/`（不要 `raw/`、`prompts/`）、`skills/`、`templates/demo-project/`、`dsh-headless.patch.yml`、`docs/QUICKSTART.md`；两个 exe 写版本信息。`VERSION`、`templates/` 由 release-core 单新建，打包时不存在要给出清楚的报错。
4. **`build/installer.iss`**：中文（默认）+ 英文，侧图 / 小图，任务页、WebView2 提示、完成页、卸载询问，**中英两套 `[CustomMessages]`**；版本从 `/DAppVersion` 传入；输出 `dist/Orch-Setup-<版本>-win64.exe`。
5. **`docs/QUICKSTART.md`**：一页中文上手指南。
6. **`build.ps1`**：版本读 `VERSION`；冒烟测试加两条（版本号、init 出来的配置干净）；**隐私扫描**（规范 §4 最后一条）；最后编安装包（ISCC 不存在时报错，因为这次必须出安装包）。

## 接口（必须严格遵守）
```
build.ps1 退出码 0 = 构建 + 冒烟 + 隐私扫描 + 安装包全部成功
dist/Orch/                         orch.exe、orch-desk.exe、_internal/（含 assets/brand、skills、templates、VERSION、docs）
dist/Orch-Portable-<版本>-win64.zip
dist/Orch-Setup-<版本>-win64.exe
assets/brand/orch.ico、icon-16/32/64/256.png、tray-base.png   （界面和后端会用这几个文件名）
```

## 设计规范
- 图标小尺寸遵守 `design-ui`（对比度、不靠细节）；安装向导文案遵守 `design-copywriting`。

## 不要做
- 不要改 `orch.py`、`dashboard.html`、`desktop.py`、`tests/`、`templates/`
- 不要自动下载或安装任何东西
- 隐私扫描不能为了通过而跳过文件；扫出来的问题写进回执，说明是哪个文件、怎么修
- 沙箱里跑不了 Python 和 PyInstaller 的话，脚本写好、能跑的跑，其余写进回执由主控在本机跑

## 验收标准
- [ ] `powershell -ExecutionPolicy Bypass -File build.ps1` 退出码 0（由主控在本机跑）
- [ ] `skills/` 里搜不到 `C:\Users`、`D:/Agents`、`D:\Agents`、`OneDrive`
- [ ] 回执里附上 16/32/64/256 四个尺寸图标的说明，以及隐私扫描查了哪些字符串

## 相关文件
- `plans/2026-11-30-release-final.md` §4、`plans/20261130-0235-gemini.md` 要点 3、4
- 现有的 `build/gen_icon.py`、`build/orch.spec`、`build/installer.iss`、`build.ps1`
