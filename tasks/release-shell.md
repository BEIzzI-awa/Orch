# 派活单：0.4 分发版界面（品牌图标、乐团点名、首次上岗、托盘新图标）

类型：复杂

## 背景
orch 要打包发给别人用。别人第一次打开时可能一个 AI CLI 都没装，界面要能引导、能先「试音」体验。后端另一张单（release-core）正在同时做接口。

## 要做什么
按 `plans/2026-11-30-release-final.md` **§3** 实现，文案和交互细节见 `plans/20261130-0235-gemini.md` 的 **要点 2（复用 #4~#8、托盘四态表）** 和 **要点 3（第 3、5、6 步）**，成品文案原样用：
1. 顶栏 logo、favicon、欢迎页徽章（图片路径 `/assets/brand/icon-64.png`、`/assets/brand/icon-256.png`、`/favicon.ico`；现在还不存在，加载失败要平滑降级成只显示字标）
2. 欢迎页「打开示例项目（免配置试音）」→ `POST /api/projects/demo`
3. 体检条升级为「乐团点名」（数据来自已有的 `GET /api/doctor`）：三种提示文案、五行指引卡、复制命令按钮；**页面里不能出现任何 http(s) 链接**
4. 首次上岗卡（当前项目 0 条记录时）：「跑一次连通试音」→ `POST /api/selftest`、复制启动命令、打开项目目录、打开 agents.toml
5. `desktop.py`：托盘图标改为以 `assets/brand/tray-base.png` 为底合成四态角标（文件不存在时退回现在的画法）；新增 `tray_detail(workflow) -> str`；窗口图标 `WM_SETICON`（`assets/brand/orch.ico`，不存在就跳过）

## 接口（必须严格遵守）
- `POST /api/selftest` `{"project"?}` → `{"ok": true, "id": "<run id>"}`；试音任务的 agent 名是 `selftest`
- `POST /api/projects/demo` `{}` → 和 `/api/projects/switch` 一样的返回
- `GET /api/doctor` → 已有：`{"ok","git":{"ok","path"},"agents":[{"name","label","ok","cmd","missing","quota"}],"lanes"}`
- 所有 POST 带 `X-Orch: 1`、`X-Orch-Client`、JSON 请求体
- `desktop.tray_state()` 的返回值不变（有单测）

## 设计规范
- 遵守 `D:/Agents/skills/` 里的：design-ui、design-copywriting、design-motion；沿用看板现有玻璃 token 和字体；对照 `D:/Agents/skills/design/review-checklist.md`
- 最粗字重 500；动画只动 transform / opacity

## 不要做
- 不要改 `orch.py`、`tests/`、`build/`、`build.ps1`、`assets/`、`templates/`
- 不加外链；保留现有所有功能和元素 id（现有测试会查）
- 保留 `desktop.py` 里的 `self._shell`、`make_action`、`_take_over_web_dashboard`

## 验收标准
- [ ] `python -m unittest tests.test_glass_ui tests.test_dashboard tests.test_desktop_shell -v` 全部通过（沙箱跑不了就写进回执）
- [ ] 回执里列出：新增的元素 id、四态托盘角标怎么画的、图片缺失时的降级方式

## 相关文件
- `dashboard.html`、`desktop.py`
- `plans/2026-11-30-release-final.md` §3
- `plans/20261130-0235-gemini.md` 要点 2、要点 3
