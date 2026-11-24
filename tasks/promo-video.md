# 派活单：orch 介绍短片（前端画面 + 渲染编码）

## 背景
给 orch 这个项目做一支 ~34 秒的介绍短片。视觉和分镜已经由主控定好，你只负责把它做成画面并编译成视频。

## 要做什么
- 先完整读 `plans/2026-11-24-promo-storyboard.md`，这是唯一的设计依据（颜色、字体、文案、时间轴都以它为准）
- 在 `promo/` 目录下实现：
  - `promo/index.html`：整片的单页实现（内联 CSS/JS 即可），暴露 `window.renderAt(t)`
  - `promo/render.mjs`：用 Node 驱动本机 Chrome 无头逐帧截图并编码 mp4
  - `promo/package.json`：依赖只允许 `puppeteer-core` 和 `ffmpeg-static`（本机没有装 ffmpeg，也不要全局安装任何东西）
  - `promo/.gitignore`：忽略 `node_modules/`、`frames/`、`out/*.mp4`
- 浏览器路径用 `C:\Program Files\Google\Chrome\Application\chrome.exe`
- 在 `promo/` 里运行 `npm install` 和 `node render.mjs`，真的把视频渲染出来

## 接口（必须严格遵守）
```
index.html:   window.renderAt(t: number /* 秒 */) => void   // 同步、纯函数式，可任意顺序调用
              window.DURATION = 34                          // 秒
render.mjs:   node render.mjs            -> promo/out/orch-promo.mp4
              node render.mjs --stills   -> 只导出关键帧（不出视频）
关键帧:       promo/out/stills/s1.png … s7.png，分别取 t = 2.5, 6.5, 12.0, 19.5, 26.5, 30.5, 32.5
视频编码:     H.264, yuv420p, 1920x1080, 30fps, -crf 18, +faststart
```
`node render.mjs`（不带参数）也要顺带导出上面 7 张关键帧。

## 不要做
- 不要改 `promo/` 以外的任何文件（orch.py、agents.toml、CLAUDE.md、plans/ 都不要动）
- 不要改写、增删分镜里的文案；不要换配色和字体
- 不要用 CSS transition/animation、requestAnimationFrame、setTimeout 驱动画面
- 不要联网加载字体或图片资源
- 不要 git commit

## 验收标准
- [ ] `promo/out/orch-promo.mp4` 存在，ffprobe 显示 1920x1080、30fps、时长 33.5~34.5 秒、h264
- [ ] `promo/out/stills/s1.png` ~ `s7.png` 都存在，每张都和分镜对应那一幕一致，没有文字溢出、重叠、乱码（中文不能显示成方框）
- [ ] 连续两次 `renderAt(12.0)` 截出来的图完全一样（确定性）

## 相关文件
- `plans/2026-11-24-promo-storyboard.md`（设计依据）
