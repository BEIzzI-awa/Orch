# agent workflow 一键安装脚本（Windows）
# 用法：双击同一个文件夹里的「run-setup.bat」
# 所有输出都会记录到 setup-log.txt，方便 Claude 帮你检查。

$ErrorActionPreference = "Continue"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Here
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}
Start-Transcript -Path (Join-Path $Here "setup-log.txt") -Force | Out-Null

function Say($msg, $color = "Cyan") { Write-Host ""; Write-Host "==> $msg" -ForegroundColor $color }
function Ok($msg)   { Write-Host "  [OK] $msg" -ForegroundColor Green }
function Warn($msg) { Write-Host "  [!!] $msg" -ForegroundColor Yellow }
function Has($cmd)  { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
function Refresh-Path {
    $m = [Environment]::GetEnvironmentVariable("Path", "Machine")
    $u = [Environment]::GetEnvironmentVariable("Path", "User")
    $env:Path = "$m;$u"
}
function Ask($q) {
    $a = Read-Host "$q [Y/n]"
    return ($a -eq "" -or $a -match "^[Yy]")
}

Write-Host "agent workflow 安装脚本  (ง •̀_•́)ง" -ForegroundColor Magenta
Write-Host "项目文件夹：$Here"

# ---------- 0. winget ----------
Say "检查 winget（Windows 自带的软件安装器）"
$HasWinget = Has "winget"
if ($HasWinget) { Ok "winget 可用" } else { Warn "没有 winget：缺少的软件需要你手动去官网下载安装" }

function Install-IfMissing($name, $test, $wingetId, $url) {
    if (& $test) { Ok "$name 已安装"; return }
    if ($HasWinget) {
        Warn "$name 未安装，正在用 winget 安装……（可能会弹出管理员确认，点「是」）"
        winget install --id $wingetId -e --silent --accept-package-agreements --accept-source-agreements
        Refresh-Path
        if (& $test) { Ok "$name 安装完成" } else { Warn "$name 好像没装上，请手动安装：$url" }
    } else {
        Warn "$name 未安装，请手动安装：$url"
    }
}

# ---------- 1. 基础工具 ----------
Say "1/5 基础工具：Python 3.11+、Node.js、Git"

function Test-Python {
    foreach ($c in @("python", "py")) {
        if (Has $c) {
            $v = & $c --version 2>&1 | Out-String
            if ($v -match "Python 3\.(\d+)" -and [int]$Matches[1] -ge 11) { $script:PY = $c; return $true }
        }
    }
    return $false
}
Install-IfMissing "Python 3.11+" { Test-Python } "Python.Python.3.12" "https://www.python.org/downloads/ （安装时勾选 Add to PATH）"
Install-IfMissing "Node.js" { Has "node" } "OpenJS.NodeJS.LTS" "https://nodejs.org/"
Install-IfMissing "Git" { Has "git" } "Git.Git" "https://git-scm.com/download/win"

if (Test-Python) { Ok ("Python: " + (& $PY --version 2>&1)) }
if (Has "node") { Ok ("Node: " + (node --version)) }
if (Has "git")  { Ok (git --version) }

# ---------- 2. 三个 CLI ----------
Say "2/5 安装 / 更新 CLI：Claude Code、Gemini CLI、Codex CLI"
if (-not (Has "npm")) {
    Warn "找不到 npm（Node.js 没装好）。装好 Node.js 后，关掉这个窗口重新双击运行。"
} else {
    $pkgs = @(
        @{ cmd = "claude"; pkg = "@anthropic-ai/claude-code"; name = "Claude Code" },
        @{ cmd = "gemini"; pkg = "@google/gemini-cli";        name = "Gemini CLI" },
        @{ cmd = "codex";  pkg = "@openai/codex";             name = "Codex CLI" }
    )
    foreach ($p in $pkgs) {
        if (Has $p.cmd) {
            Ok "$($p.name) 已安装"
        } else {
            Warn "安装 $($p.name) ……"
            npm install -g $p.pkg
            Refresh-Path
            if (Has $p.cmd) { Ok "$($p.name) 安装完成" } else { Warn "$($p.name) 安装失败，看上面的报错" }
        }
    }
}

# ---------- 3. DeepSeek ----------
Say "3/5 让 Codex 使用 DeepSeek"
$CodexCfg = Join-Path $HOME ".codex\config.toml"
$HasDeepseek = (Test-Path $CodexCfg) -and ((Get-Content $CodexCfg -Raw -ErrorAction SilentlyContinue) -match "deepseek")
if ($HasDeepseek) {
    Ok "Codex 已经配置了 DeepSeek"
} elseif (Has "codex") {
    Write-Host "  接下来会运行 DeepSeek 官方的配置脚本（会先备份你原来的 Codex 配置）。"
    Write-Host "  它会让你选模型、输入 API Key（sk- 开头）。Key 只在这个窗口里输入，不要发给任何人。"
    if (Ask "  现在运行吗？") {
        try {
            Invoke-Expression (Invoke-RestMethod "https://cdn.deepseek.com/api-docs/codex-deepseek-setup-en.ps1")
        } catch { Warn "运行失败：$_" }
    } else {
        Warn "跳过了。以后可以手动运行：irm https://cdn.deepseek.com/api-docs/codex-deepseek-setup-en.ps1 | iex"
    }
} else {
    Warn "Codex 还没装好，先跳过这一步"
}

# ---------- 4. Gemini 登录 ----------
Say "4/5 Gemini 登录状态"
$GemCreds = Join-Path $HOME ".gemini\oauth_creds.json"
if (Test-Path $GemCreds) {
    Ok "Gemini 好像已经登录过了"
} else {
    Warn "Gemini 还没登录。安装结束后，在新的 PowerShell 窗口里运行  gemini  ，选 Login with Google。"
}

# ---------- 5. orch ----------
Say "5/5 初始化 orch"
if (-not (Test-Path (Join-Path $Here "orch.py"))) {
    Warn "这个文件夹里没有 orch.py"
} elseif (-not (Test-Python)) {
    Warn "Python 还没装好，跳过。装好后重新运行本脚本。"
} else {
    if (-not (Test-Path (Join-Path $Here ".git")) -and (Has "git")) {
        git init -q
        Ok "已创建 git 仓库"
    }
    & $PY orch.py init
    Write-Host ""
    & $PY orch.py doctor
}

Say "完成！(๑•̀ㅂ•́)و✧  回到 Claude 说一声「装好了」，它会读取 setup-log.txt 帮你检查。" "Magenta"
Stop-Transcript | Out-Null
