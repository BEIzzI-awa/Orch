# 派活单：二次元 orch 使用示范短片（画面代码 + 渲染脚本）

## 背景
用户已经裁定了示范短片的方案。设计依据有两份，**必须都完整读完**：
1. `plans/20261125-0023-gemini.md`：主体方案，用其中的「方向 A：战术视觉小说」，包括人设、全部台词、分镜、字体和演出手法；
2. `plans/2026-11-25-final.md`：定稿规范，写的是对上面那份的修改和补充，**两份冲突时以它为准**（新增 S0、时间轴整体往后挪 3 秒、颜色、特效节制、SVG 漫符、文案修正、接口）。

素材在 `demo/assets/`：`claude.jpg`、`gemini.jpg`、`deepseek.jpg`（三张都是 1298×1838），以及 `dashboard.png`（1440×900，真实的看板截图）。

## 要做什么
- `demo/index.html`：整片的单页实现（CSS/JS 内联），严格按两份规范来。
- `demo/render.mjs`：支持三种用法：
  - 默认：渲染整片，输出 mp4 和 9 张关键帧；
  - `--stills`：只导出关键帧；
  - `--check`：打印 JSON 体检报告。
  - 依赖先找 `demo/node_modules`，找不到就退回 `../promo/node_modules`。
- `demo/.gitignore`。
- 照着 `promo/index.html` 和 `promo/render.mjs` 的做法写（`renderAt` 纯函数，puppeteer-core 逐帧截图，ffmpeg-static 编码）。

## 接口（必须严格遵守）
见 `plans/2026-11-25-final.md` §8。要点：
```
window.DURATION = 57
window.renderAt(t) -> { sceneIndex, activeSpeaker }
window.STILLS = [2.6, 6.5, 13.0, 19.8, 26.5, 32.5, 40.5, 48.8, 55.0]
window.SCENE_META = [...]
```

## 不要做
- **不要尝试启动浏览器或运行 `node render.mjs`**：你所在的沙箱起不了 Chrome / Edge（之前的回执里记录过）。渲染由主控在本机跑。你只需要用 `node --check demo/render.mjs` 检查语法，并把 index.html 里内嵌的 JS 抽出来，同样过一遍 `node --check`。
- 不要修改 `demo/assets/` 里的图片，不要改 `tests/`、`plans/`、`orch.py`、`promo/`。
- 不要改写台词和文案，修正只按 final.md §7 来；觉得有问题的写进回执的 notes。
- 不要用 emoji，不要用 CSS transition / animation / @keyframes、requestAnimationFrame、setTimeout、setInterval、Math.random。需要伪随机（比如星屑）就用以 index 为种子的确定性公式。
- 不要联网，不要 git commit。

## 验收标准
- [ ] `python -m unittest tests.test_demo -v` 全部通过（主控已写好，目前是失败状态）。
- [ ] `python -m unittest discover -s tests` 全部通过（看板的 18 个用例不能被破坏）。
- [ ] `node --check` 语法检查通过。
- [ ] 主控随后会在本机跑 `--check` 和 `--stills`，看 9 张关键帧，再渲染整片；Gemini 会验收台词和节奏。

## 相关文件
- `plans/20261125-0023-gemini.md`、`plans/2026-11-25-final.md`
- `promo/index.html`、`promo/render.mjs`（参考实现）
- `demo/assets/*`
- `tests/test_demo.py`
