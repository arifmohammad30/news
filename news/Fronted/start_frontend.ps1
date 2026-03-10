$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

$envFile = Join-Path $scriptDir ".env"

if (-not (Test-Path $envFile)) {
    Write-Host ".env file not found in news/Fronted." -ForegroundColor Yellow
    Write-Host "Copy .env.example to .env before starting the frontend." -ForegroundColor Yellow
    exit 1
}

if (-not (Test-Path (Join-Path $scriptDir "node_modules"))) {
    Write-Host "Installing frontend dependencies..."
    npm install
}

Write-Host "Starting frontend at http://localhost:5173 ..."
npm run dev