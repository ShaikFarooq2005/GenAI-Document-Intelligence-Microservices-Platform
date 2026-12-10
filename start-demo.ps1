# DocuMind - one-command start
# Usage (from C:\documind):  .\start-demo.ps1
# NOTE: deliberately does NOT use --build, so packages are never reinstalled.

$ErrorActionPreference = "Continue"
Set-Location $PSScriptRoot

Write-Host ""
Write-Host "=== DocuMind demo start ===" -ForegroundColor Cyan

# 1. Docker Desktop must be running
docker info *> $null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Docker is not running. Open Docker Desktop, wait until it says 'running', then run this script again." -ForegroundColor Red
    exit 1
}

# 2. Start all services (no --build)
Write-Host "Starting containers..." -ForegroundColor Yellow
docker compose up -d
if ($LASTEXITCODE -ne 0) {
    Write-Host "docker compose up failed. Check the error above." -ForegroundColor Red
    exit 1
}

# 3. Wait for the gateway to answer /health (up to ~90 seconds)
Write-Host "Waiting for the gateway to be ready..." -ForegroundColor Yellow
$ready = $false
for ($i = 1; $i -le 30; $i++) {
    try {
        $h = Invoke-RestMethod -Uri "http://localhost:8000/health" -TimeoutSec 3
        if ($h.status -eq "ok") { $ready = $true; break }
    } catch { }
    Start-Sleep -Seconds 3
}

# 4. Report
Write-Host ""
docker compose ps
Write-Host ""

if ($ready) {
    Write-Host "Gateway health: OK" -ForegroundColor Green
} else {
    Write-Host "Gateway did not respond. Run:  docker compose logs --tail 40 gateway" -ForegroundColor Red
}

$expected = @(docker compose config --services).Count
$running  = @(docker compose ps --services --status running).Count
if ($running -lt $expected) {
    Write-Host "Only $running of $expected services are running. Run:  docker compose ps -a" -ForegroundColor Red
} else {
    Write-Host "All $expected services running." -ForegroundColor Green
}

Write-Host ""
Write-Host "Frontend : http://localhost:3000"
Write-Host "API docs : http://localhost:8000/docs"
Write-Host ""
Write-Host "Reminder: after a restart, upload your document again and wait ~30 seconds before asking questions." -ForegroundColor Yellow

if ($ready) { Start-Process "http://localhost:3000" }
