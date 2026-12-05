# 测试每个 agent 能不能被 orch 正常调用
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Here
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}
$env:PYTHONIOENCODING = "utf-8"
Start-Transcript -Path (Join-Path $Here "test-log.txt") -Force | Out-Null
function Run($argsList) { & python orch.py @argsList 2>&1 | ForEach-Object { Write-Host $_ } }

Write-Host "==> doctor" -ForegroundColor Cyan
Run @("doctor")

$tests = @(
  @{ agent = "codex"; prompt = "Reply exactly with: CODEX_OK" }
  @{ agent = "gemini"; prompt = "Reply exactly with: GEMINI_OK" }
  @{ agent = "deepseek"; prompt = "Reply exactly with: DSH_OK" }
  @{ agent = "claude-review"; prompt = "Reply exactly with: REVIEW_OK" }
  @{ agent = "claude"; prompt = "Reply exactly with: CLAUDE_OK" }
)
$ids = @()
foreach ($t in $tests) {
  Write-Host ""
  Write-Host "==> 启动测试：$($t.agent)" -ForegroundColor Cyan
  $out = & python orch.py run $t.agent $t.prompt --bg --title "连通测试 $($t.agent)" 2>&1 | Out-String
  Write-Host $out
  if ($out -match "id=(\S+)") { $ids += $Matches[1] }
}
Write-Host ""
Write-Host "==> 等待结果（最多 150 秒，卡住的会被自动停止）" -ForegroundColor Cyan
Run (@("wait") + $ids + @("--timeout", "150"))
foreach ($id in $ids) { Run @("stop", $id) }
Write-Host ""
Run @("status")
Write-Host ""
Write-Host "==> 测试结束，回到 Claude 说一声就好 (๑•̀ㅂ•́)و✧" -ForegroundColor Magenta
Stop-Transcript | Out-Null
