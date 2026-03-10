$ErrorActionPreference = "Stop"

$scriptPath = Join-Path $PSScriptRoot "news\Fronted\start_frontend.ps1"

if (-not (Test-Path $scriptPath)) {
    throw "Frontend startup script not found at $scriptPath"
}

& $scriptPath @args
exit $LASTEXITCODE