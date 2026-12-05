# 派活单：orch 0.6 主界面翻新——符号星空、双主题、Exo 2、全交互动效、未安装驾驶舱、新设置

类型：复杂

## 背景
用户要把主界面从纯暗色玻璃风翻新成「唯美的、由代码符号构成的动态漂浮星空」，字体换成 Arcaea 那种几何科技风的拉丁字体，所有交互都要有动画过程。还要把安装和「自动选模型」开关做进界面。规范定稿在 `plans/2026-12-06-v06-spec.md`，**先完整读它**（§1 视觉、§2.2 前端、§3 前端、§5 文案）。色值表、动效时长表、全部文案在 `plans/20261205-2350-gemini.md` 的「方案要点 1、5、6」，规范说「原样采用」的就照抄那里的值。

## 要做什么
只改 `dashboard.html`（单文件，原生 HTML/CSS/JS，无构建）：
1. 双主题 `data-theme="twilight" | "lumen"`，全部颜色变量化；twilight 加地平线暖光；顶栏主题切换按钮（View Transitions 圆形扩散，带降级）。
2. `<canvas id="starfield" aria-hidden="true">` 符号星空：四层、星座按驾驶舱归属并随 agent working 变色、交付时流星、鼠标推开、离屏图集、30/20fps、隐藏即停、慢帧降级、三档设置、减弱动效静帧（规范 §1.2）。
3. 字体：`@font-face` 引入 `/assets/fonts/Exo2-Variable.woff2`（这个文件由另一张单放进仓库，路由由后端单提供），`unicode-range` 只覆盖拉丁；排版按规范 §1.3 重做。
4. 动效：B 的时长表覆盖所有工作层交互（按钮、页签/分段、展开收起、角色舞台折叠、弹窗、浮层、抽屉/指挥席、播报条换句、任务卡状态、开关、主题切换），外加 A 的玻璃碎片弹窗、切项目故障帧、交付流星 + 棱镜扫光。规则见规范 §1.4。
5. 「乐团点名」改「环境自检」：用 `GET/POST /api/install`，分组、版本号、安装 / 安装中… / 已就绪 / 去登录 / 打开下载页、全部安装、阶段 + 用时 + 最后 3 行输出、全就绪 3 秒后收起（规范 §2.2）。
6. 驾驶舱未安装态 `uninstalled / installing / install_failed`：霓虹三角形 SVG（class 含 `neon-tri`）、通电闪烁、文案、点击安装、成功碎星 + 立绘登场 + 报到台词、失败重试（规范 §2.2）。
7. 设置弹窗加「外观与性能」组（`name="theme"`、`name="starfield"`）和「自动按任务大小选模型」开关（`name="auto_model"`），走现有 `/api/settings`；看板卡片加档位徽章（class `tier-badge`，有 `tier_from` 时显示「轻 → 中」）。
8. 全部文案按 B §要点 6 替换。

## 接口（必须严格遵守）
- `GET /api/install` → `{"tools":[{id,label,group,ok,version,can_install,mode,depends_on,agents,install}], "installs":{kind:{state,stage,started,ended,exit_code,log_tail}}}`
- `POST /api/install {"tool": kind|"all"}`（带 `X-Orch: 1`）→ `{"ok", "mode":"script"|"page", "queue"?, "url"?}`
- `/api/doctor` 每个 agent 有 `install_kind`；`/api/settings` 多 `auto_model`(bool)、`theme`、`starfield`；`/api/runs` 的 run 可能带 `tier`、`tier_from`、`escalated_to`、`resolved_model`、`resolved_effort`。
- tier 取值 `light|standard|heavy`，显示为 `轻|中|重`。

## 设计规范
- 遵守 `D:/Agents/skills/` 里的：`design`（入口）、`design-showcase`（§5、§6.3、references/aesthetic-arcaea-mv.md）、`design-motion`、`design-ui`（工作层）、`design-copywriting`。
- 用户明确要求所有交互都有动画，所以偏离 `design-motion` 「高频操作 0ms」的那条，规范 §1.4 已说明，不用再写理由；其他偏离要在回执 notes 里写理由。
- 只借 Arcaea / MV 的原则，不用任何游戏素材、字体文件、Logo。

## 不要做
- 只改 `dashboard.html`（必要时可以改 `tests/test_dashboard.py`、`tests/test_glass_ui.py`、`tests/test_console_ui.py` 里因为文案或结构变化而过时的断言，改了要在回执里逐条列出）。
- 不要改 `orch.py`、`desktop.py`、`assets/`、`build/`。
- 不要删掉现有功能（指挥席、任务视图、账号与额度、历史、副屏、项目切换……全部保留，只换皮和加动效）。
- 不要引入任何外网资源或新的 JS 库。

## 验收标准
- [ ] `python -m unittest tests.test_v06_ui` 全部通过（字体文件那一项依赖另一张单，如果到时文件还没放进来可以先失败，回执里注明）
- [ ] 旧的界面测试仍通过：`python -m unittest tests.test_dashboard tests.test_glass_ui tests.test_console_ui tests.test_threads tests.test_accounts`
- [ ] 回执里写出：星空在 1920×1080 下实际的星数、帧率上限、你怎么验证隐藏时停帧的

## 相关文件
- `dashboard.html`（`<style>` 开头的变量约 10~35 行；驾驶舱 `.char-bay` 约 970 行；`doctor-bar` 约 924 行；设置弹窗约 1281 行；`apply()` 约 4720 行）
- `plans/2026-12-06-v06-spec.md`、`plans/20261205-2350-gemini.md`
- `tests/test_v06_ui.py`
