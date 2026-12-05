$ErrorActionPreference = 'Stop'
$utf8 = [Text.UTF8Encoding]::new($false)

function Get-OrchPython {
    if ($env:ORCH_PYTHON) {
        return (Get-Command -Name $env:ORCH_PYTHON -CommandType Application).Source
    }

    $defaultPython = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
    $launcher = Get-Command py.exe -CommandType Application -ErrorAction SilentlyContinue
    if ($launcher) {
        try {
            $executable = & $launcher.Source -3.13 -c 'import sys; print(sys.executable)' 2>$null
            if ($LASTEXITCODE -eq 0 -and $executable) {
                return $executable
            }
        } catch {
            Write-Verbose "py -3.13: $_"
        }
    }

    if (Test-Path -LiteralPath $defaultPython -PathType Leaf) {
        return $defaultPython
    }
    $pythonOnPath = Get-Command python.exe -CommandType Application -ErrorAction SilentlyContinue
    if ($pythonOnPath) {
        return $pythonOnPath.Source
    }
    throw '找不到 Python 3.13。请检查 py -3.13、PATH，或设置 ORCH_PYTHON。'
}

function Invoke-Checked([string]$Program, [string[]]$Arguments) {
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$Program $($Arguments -join ' ') 退出码为 $LASTEXITCODE。"
    }
}

function Invoke-SmokeTest([string]$Bundle, [string]$Version) {
    $cli = Join-Path $Bundle 'orch.exe'
    $desktop = Join-Path $Bundle 'orch-desk.exe'
    foreach ($file in @($cli, $desktop, (Join-Path $Bundle '_internal\dashboard.html'))) {
        if (-not (Test-Path -LiteralPath $file -PathType Leaf)) {
            throw "打包产物缺少 $file"
        }
    }
    $xterm = Join-Path $Bundle '_internal\assets\vendor\xterm\xterm.js'
    if (-not (Test-Path -LiteralPath $xterm -PathType Leaf)) {
        throw "打包产物缺少 $xterm"
    }
    Write-Host '通过  包内包含 xterm.js'
    $exoFont = Join-Path $Bundle '_internal\assets\fonts\Exo2-Variable.woff2'
    if (-not (Test-Path -LiteralPath $exoFont -PathType Leaf)) {
        throw "打包产物缺少 $exoFont"
    }
    Write-Host '通过  包内包含 Exo 2 字体'
    foreach ($exe in @($cli, $desktop)) {
        $metadata = [Diagnostics.FileVersionInfo]::GetVersionInfo($exe)
        if ($metadata.ProductName -cne 'Orch' -or $metadata.FileVersion -cne $Version) {
            throw "Windows 文件版本应为 Orch $Version，发现 $($metadata.ProductName) $($metadata.FileVersion)：$exe"
        }
    }
    $bundledVersion = (Get-Content -LiteralPath (Join-Path $Bundle '_internal\VERSION') -Raw -Encoding UTF8).Trim()
    if ($bundledVersion -cne $Version) {
        throw "包内 VERSION 为 $bundledVersion，应为 $Version。"
    }
    # 四位角色 × 四种状态的立绘
    foreach ($character in @('claude', 'gemini', 'chatgpt', 'deepseek')) {
        foreach ($state in @('idle', 'working', 'done', 'failed')) {
            $sprite = Join-Path $Bundle "_internal\assets\characters\$character\$state.webp"
            if (-not (Test-Path -LiteralPath $sprite -PathType Leaf)) {
                throw "打包产物缺少立绘 $sprite"
            }
        }
    }
    Write-Host '通过  16 张立绘都在包里'

    $tempRoot = (Resolve-Path -LiteralPath $env:TEMP).ProviderPath
    $smokeDir = Join-Path $tempRoot ("Orch-Build-" + [Guid]::NewGuid().ToString('N'))
    $previousAppDir = $env:ORCH_APP_DIR
    $previousNoDashboard = $env:ORCH_NO_DASHBOARD
    $previousPythonEncoding = $env:PYTHONIOENCODING
    $previousConsoleEncoding = [Console]::OutputEncoding
    New-Item -Path $smokeDir -ItemType Directory | Out-Null
    try {
        $env:ORCH_APP_DIR = Join-Path $smokeDir 'app'
        $env:ORCH_NO_DASHBOARD = '1'
        $env:PYTHONIOENCODING = 'utf-8'
        [Console]::OutputEncoding = $utf8

        $reportedVersion = (Invoke-Checked $cli @('--version')) -join [Environment]::NewLine
        if ($reportedVersion -cne "orch $version") {
            throw "版本输出应为 orch $Version，发现 $reportedVersion。"
        }
        Write-Host "通过  orch.exe --version ($reportedVersion)"

        Invoke-Checked $cli @('--root', $smokeDir, 'init') | Out-Host
        $claude = Get-Content -LiteralPath (Join-Path $smokeDir 'CLAUDE.md') -Raw -Encoding UTF8
        if ($claude -notmatch '\borch (plan|wait|dispatch)\b' -or $claude -match 'python\s+orch\.py') {
            throw '打包版 init 生成的 CLAUDE.md 没有使用 orch 命令。'
        }
        Write-Host '通过  orch.exe init 和 CLAUDE.md'

        $tomlPath = Join-Path $smokeDir 'agents.toml'
        $toml = Get-Content -LiteralPath $tomlPath -Raw -Encoding UTF8
        foreach ($marker in @('gpt-6.2-sol', '--full-auto')) {
            if ($toml.Contains($marker)) {
                throw "打包版 init 生成的 agents.toml 含有 $marker。请修复 release-core 的默认配置。"
            }
        }
        Write-Host '通过  init 生成的 agents.toml 未预设模型或 --full-auto'

        $agentConfig = @'
[agents.echoer]
cmd = ["cmd", "/c", "echo ok"]
'@
        $newline = [Environment]::NewLine
        [IO.File]::AppendAllText($tomlPath, "$newline$agentConfig$newline", $utf8)
        $runOutput = (Invoke-Checked $cli @('--root', $smokeDir, 'run', 'echoer', '--bg', 'x')) -join $newline
        Write-Host $runOutput
        if ($runOutput -notmatch '\bid=([0-9]{4}-[0-9]{6}-[0-9a-f]{3})\b') {
            throw '后台任务输出没有可用的运行 ID。'
        }
        $runId = $Matches[1]
        Invoke-Checked $cli @('--root', $smokeDir, 'wait', $runId, '--timeout', '45') | Out-Host
        $log = Get-Content -LiteralPath (Join-Path $smokeDir "logs\$runId-echoer.log") -Encoding UTF8
        if ($log -cnotcontains 'ok') {
            throw '后台任务日志没有独立的 ok 输出行。'
        }
        Write-Host "通过  后台任务 $runId、wait 和日志"

        $process = Start-Process -FilePath $desktop -WorkingDirectory $smokeDir -WindowStyle Hidden -Wait -PassThru -ArgumentList @(
            '--smoke', '--root', ('"{0}"' -f $smokeDir)
        )
        try {
            if ($process.ExitCode -ne 0) {
                throw "orch-desk.exe --smoke 退出码为 $($process.ExitCode)。"
            }
        } finally {
            $process.Dispose()
        }
        Write-Host '通过  orch-desk.exe --smoke'

        $process = Start-Process -FilePath $desktop -WorkingDirectory $smokeDir -WindowStyle Hidden -Wait -PassThru -ArgumentList '--console-selftest'
        try {
            if ($process.ExitCode -ne 0) {
                throw "orch-desk.exe --console-selftest 退出码为 $($process.ExitCode)。"
            }
        } finally {
            $process.Dispose()
        }
        Write-Host '通过  orch-desk.exe --console-selftest'

        $samples = for ($i = 0; $i -lt 5; $i++) {
            $timer = [Diagnostics.Stopwatch]::StartNew()
            Invoke-Checked $cli @('--version') | Out-Null
            $timer.Stop()
            $timer.Elapsed.TotalMilliseconds
        }
        $median = ($samples | Sort-Object)[2]
        Write-Host ('启动时间中位数（5 次） {0:F1} ms' -f $median)
        if ($median -gt 500) {
            Write-Warning '启动时间中位数超过 500 ms。'
        }
    } catch {
        $workerErrors = Join-Path $smokeDir '.orch\worker-errors.log'
        if (Test-Path -LiteralPath $workerErrors -PathType Leaf) {
            Get-Content -LiteralPath $workerErrors -Encoding UTF8 | Out-Host
        }
        throw
    } finally {
        $env:ORCH_APP_DIR = $previousAppDir
        $env:ORCH_NO_DASHBOARD = $previousNoDashboard
        $env:PYTHONIOENCODING = $previousPythonEncoding
        [Console]::OutputEncoding = $previousConsoleEncoding

        $created = Get-Item -LiteralPath $smokeDir -Force -ErrorAction SilentlyContinue
        if ($created -and $created.FullName -eq $smokeDir -and $created.PSIsContainer -and
            -not ($created.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
            Remove-Item -LiteralPath $created.FullName -Recurse -Force
        }
    }
}

function Find-Iscc {
    $compiler = Get-Command ISCC.exe -CommandType Application -ErrorAction SilentlyContinue
    if ($compiler) {
        return $compiler.Source
    }
    $candidates = @()
    $programFilesX86 = [Environment]::GetEnvironmentVariable('ProgramFiles(x86)')
    if ($programFilesX86) {
        $candidates += Join-Path $programFilesX86 'Inno Setup 6\ISCC.exe'
    }
    if ($env:LOCALAPPDATA) {
        $candidates += Join-Path $env:LOCALAPPDATA 'Programs\Inno Setup 6\ISCC.exe'
    }
    foreach ($candidate in $candidates) {
        if (Test-Path -LiteralPath $candidate -PathType Leaf) {
            return $candidate
        }
    }
}

Push-Location -LiteralPath $PSScriptRoot
try {
    foreach ($inputFile in @('VERSION', 'templates/demo-project/agents.toml',
                             'templates/demo-project/README.md', 'templates/demo-project/tasks/hello-orch.md')) {
        if (-not (Test-Path -LiteralPath $inputFile -PathType Leaf)) {
            throw "缺少 release-core 交付文件 $inputFile。请先完成 release-core。"
        }
    }
    $version = (Get-Content -LiteralPath 'VERSION' -Raw -Encoding UTF8).Trim()
    if ($version -notmatch '^[0-9]{1,5}\.[0-9]{1,5}\.[0-9]{1,5}$' -or
        ($version.Split('.') | Where-Object { [int]$_ -gt 65535 })) {
        throw 'VERSION 应为 major.minor.patch，三段分别使用 0 至 65535 的整数。'
    }
    $iscc = Find-Iscc
    if (-not $iscc) {
        throw '找不到 Inno Setup 的 ISCC.exe。请检查 PATH 或本机 Inno Setup 6 安装位置。'
    }

    $python = Get-OrchPython
    Write-Host "使用 Python $python"
    $checkPython = @'
import os, sys, sysconfig
if sysconfig.get_platform() != 'win-amd64':
    raise SystemExit('Windows x64 Python is required')
if not os.environ.get('ORCH_PYTHON') and sys.version_info[:2] != (3, 13):
    raise SystemExit('Python 3.13 is required by default')
'@
    Invoke-Checked $python @('-c', $checkPython)

    $checkDeps = @'
from importlib.util import find_spec
dependencies = {
    'pyinstaller': 'PyInstaller',
    'pywebview': 'webview',
    'pystray': 'pystray',
    'Pillow': 'PIL',
    'pywinpty': 'winpty',
}
print(' '.join(package for package, module in dependencies.items() if find_spec(module) is None))
'@
    $missing = Invoke-Checked $python @('-c', $checkDeps)
    if ($missing) {
        throw "缺少构建依赖。请运行 python -m pip install $missing"
    }
    Write-Host '通过  构建依赖检查'

    Invoke-Checked $python @('build/gen_icon.py')
    Invoke-Checked $python @('-m', 'PyInstaller', '--noconfirm', '--clean', 'build/orch.spec')
    $dist = Join-Path $PSScriptRoot 'dist'
    $bundle = Join-Path $dist 'Orch'
    # 项目目录可能被 Codex 沙箱标成 Low 完整性级别，打出来的 exe 会继承它，
    # 启动后只能写 Low 标记的目录（%TEMP%、项目外都写不了）。把产物重设为 Medium。
    & icacls $bundle /setintegritylevel '(OI)(CI)M' /T /C /Q | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "重设 $bundle 的完整性级别失败" }
    Invoke-SmokeTest $bundle $version
    Invoke-Checked $python @('build/check_privacy.py', $bundle)

    $portableZip = Join-Path $dist "Orch-Portable-$version-win64.zip"
    $pendingZip = "$portableZip.$([Guid]::NewGuid().ToString('N')).tmp"
    try {
        Invoke-Checked $python @('-m', 'zipfile', '-c', $pendingZip, $bundle)
        Move-Item -LiteralPath $pendingZip -Destination $portableZip -Force
    } finally {
        if (Test-Path -LiteralPath $pendingZip -PathType Leaf) {
            Remove-Item -LiteralPath $pendingZip -Force
        }
    }
    Write-Host "已生成 $portableZip"

    Invoke-Checked $iscc @("/DAppVersion=$version", 'build/installer.iss')
    $installer = Join-Path $dist "Orch-Setup-$version-win64.exe"
    if (-not (Test-Path -LiteralPath $installer -PathType Leaf)) {
        throw "ISCC 没有生成 $installer"
    }
    # 同上：安装包和 zip 也在项目目录里生成，会继承 Low 完整性级别，本机直接运行安装包会写不了 %TEMP%
    foreach ($artifact in @($installer, $portableZip)) {
        & icacls $artifact /setintegritylevel M /C /Q | Out-Null
        if ($LASTEXITCODE -ne 0) { throw "重设 $artifact 的完整性级别失败" }
    }
    Write-Host "已生成 $installer"
} catch {
    Write-Error $_ -ErrorAction Continue
    exit 1
} finally {
    Pop-Location
}
exit 0
