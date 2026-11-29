# 需求：orch 二次元风格图标 + 打包成能直接发给别人用的工具

## 用户原话
1. 设计一个二次元风格的 orch 桌面图标，并在各处复用。
2. 装 Inno Setup 生成安装包，并把整个 orch 项目整合成可以直接打包发给别人、别人打开就能直接使用的工具。

## 现状（请先看）
- 打包：PyInstaller onedir，`orch.exe`（命令行）+ `orch-desk.exe`（pywebview 窗口 + pystray 托盘），`build.ps1` 一条命令构建 + 冒烟测试 + 便携 zip；`build/installer.iss`（用户级安装、加 PATH、开始菜单、可选文件夹右键菜单、WebView2 检查）已经写好但还没真正编译过；图标现在是 `build/gen_icon.py` 用代码画的几何图标（一个点发散三条线）。
- 看板：四位 AI 角色立绘在 `assets/characters/<claude|chatgpt|gemini|deepseek>/<idle|working|done|failed>.webp`（参考设定图在 `assets/characters/ref/`，**请打开看**：橙发 Claude、白发龙娘 ChatGPT、蓝紫猫娘 Gemini、深蓝鲸鱼女仆 DeepSeek）。托盘图标现在由 `desktop.py` 的 `make_tray_image` 画四种状态（空闲/忙/等你拍板/出错）。
- 「发给别人」的已知缺口（Claude 已查到）：
  - `orch init` 写给新项目的默认 `agents.toml`（`orch.py` 里的 `DEFAULT_AGENTS_TOML`）过时：分道是旧的前端/后端，颜色旧，DeepSeek 用了 Codex 已删除的 `--full-auto`，codex 写死了 `-m gpt-6.2-sol`。`CLAUDE_SECTION`（写进新项目 CLAUDE.md 的工作流说明）也过时。
  - 别人机器上没有共享设计 skills 库 `D:/Agents/skills`。
  - 别人可能没装、没登录 claude / codex / agy / dsh 中的某几个；现在分道只看额度，不看「装没装」，派给没装的 agent 会直接失败。
  - 未签名的 exe 会被 SmartScreen 拦一下。

## 请你重点给出
1. **图标设计**：二次元风格、和四位角色是一个世界观；要在 16px（托盘、任务栏小图标）到 256px（桌面、安装包）都认得出。给 2~3 个方向（每个说清构图、配色、为什么在小尺寸也成立），推荐一个；附给 GPT 生图用的英文 prompt（透明背景、方形、主体居中、留安全边距）。说明大小尺寸是否用不同的画法。
2. **复用清单**：图标要出现在哪些地方（exe、安装包、开始菜单、窗口标题栏/任务栏、托盘四种状态、看板顶栏 logo、网页 favicon、欢迎页……），托盘的四种状态怎么在二次元图标上表现。
3. **「别人打开就能用」的完整体验**：从下载安装包 → 安装 → 第一次打开 → 选项目 → 缺 CLI 时怎么引导 → 第一次派活，每一步的界面和文案（中文成品）。哪些东西应该打进安装包（skills 库？示例项目？使用说明？），哪些不该（个人数据、日志）。
4. 安装包的细节：安装向导的页面和文案、要不要多语言、卸载时清不清用户数据、版本号。
5. 风险和验收标准（能自动化的写成可测条目）。
