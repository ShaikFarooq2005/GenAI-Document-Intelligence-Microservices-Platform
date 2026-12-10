# DocuMind - one-command stop
# Usage (from C:\documind):  .\stop-demo.ps1
# Does NOT use -v, so stored data is kept.

Set-Location $PSScriptRoot
Write-Host "Stopping DocuMind..." -ForegroundColor Yellow
docker compose down
Write-Host "Stopped." -ForegroundColor Green
