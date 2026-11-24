@echo off
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -NoExit -Command "irm https://antigravity.google/cli/install.ps1 | iex; $agy = Join-Path $env:LOCALAPPDATA 'agy\bin\agy.exe'; if (Test-Path $agy) { Write-Host ''; Write-Host '==> Antigravity CLI installed. Starting agy for sign-in...' -ForegroundColor Magenta; & $agy } else { Write-Host 'Install finished. Open a NEW PowerShell window and run: agy' -ForegroundColor Yellow }"
