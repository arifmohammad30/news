$ErrorActionPreference = "Stop"

$scriptPath = Join-Path $PSScriptRoot "news\Backend\start_backend.ps1"

if (-not (Test-Path $scriptPath)) {
    throw "Backend startup script not found at $scriptPath"
}

& $scriptPath @args
exit $LASTEXITCODE