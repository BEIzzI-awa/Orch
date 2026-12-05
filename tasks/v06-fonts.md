# 派活单：打包 Exo 2 字体

类型：简单

## 背景
orch 0.6 的界面要用 Exo 2 字体（SIL OFL 1.1 开源字体），离线可用，所以要把字体文件放进仓库并打进安装包。

## 要做什么
1. 下载 Google Fonts 官方仓库里的 Exo 2 可变字体和授权文件：
   - `https://github.com/google/fonts/raw/main/ofl/exo2/Exo2%5Bwght%5D.ttf`
   - `https://github.com/google/fonts/raw/main/ofl/exo2/OFL.txt`
   下载到系统临时目录，不要放进仓库。
2. 用 fontTools（本机已装 4.68）把 ttf 子集化成 woff2，只保留拉丁字符和常用符号：
   `pyftsubset <ttf> --unicodes="U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD" --flavor=woff2 --layout-features="*" --output-file=assets/fonts/Exo2-Variable.woff2`
   （如果缺 brotli，先 `python -m pip install brotli`。）
3. 把 `OFL.txt` 复制到 `assets/fonts/OFL.txt`。
4. `build/orch.spec`：在 `datas` 里加上 `assets/fonts` 下的 `.woff2` 和 `.txt`，打进包内 `assets/fonts`（照 xterm 那几行的写法）。
5. `build.ps1` 的 `Invoke-SmokeTest`：照「包内包含 xterm.js」那段，加一段检查 `_internal\assets\fonts\Exo2-Variable.woff2` 存在，通过时输出 `通过  包内包含 Exo 2 字体`。

## 接口（必须严格遵守）
```
assets/fonts/Exo2-Variable.woff2   可变字重（wght 100–900 保留），woff2，目标 < 80KB
assets/fonts/OFL.txt
```

## 设计规范
- 不涉及。

## 不要做
- 只改 `assets/fonts/`、`build/orch.spec`、`build.ps1`。不要碰 `orch.py`、`dashboard.html`。
- 不要下载上面两个地址以外的任何文件。

## 验收标准
- [ ] `python -c "from fontTools.ttLib import TTFont; f=TTFont('assets/fonts/Exo2-Variable.woff2'); print(f.flavor, 'fvar' in f, f['name'].getDebugName(1))"` 输出 `woff2 True Exo 2`
- [ ] 文件大小 < 80KB（回执里写实际大小）
- [ ] `python -m unittest tests.test_release` 仍通过

## 相关文件
- `build/orch.spec`（`datas` 约 61~80 行）
- `build.ps1`（`Invoke-SmokeTest` 约 39 行）
