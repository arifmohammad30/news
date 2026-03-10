param(
    [switch]$InstallBrowser,
    [string]$VenvPath
)

$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

$defaultVenvRoot = Join-Path $env:LOCALAPPDATA "news-veracity-detector"
$venvDir = if ($VenvPath) { $VenvPath } else { Join-Path $defaultVenvRoot "backend-venv" }
$venvPython = Join-Path $venvDir "Scripts\python.exe"
$envFile = Join-Path $scriptDir ".env"
$envExampleFile = Join-Path $scriptDir ".env.example"
$datasetDir = Join-Path (Split-Path $scriptDir -Parent) "datasets"
$artifactsDir = Join-Path $scriptDir "model_artifacts"

function Invoke-Step {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Description,

        [Parameter(Mandatory = $true)]
        [scriptblock]$Action
    )

    Write-Host $Description
    & $Action
    if ($LASTEXITCODE -ne 0) {
        throw "$Description failed with exit code $LASTEXITCODE."
    }
}

if (-not (Test-Path $envFile)) {
    Write-Host ".env file not found in news/Backend." -ForegroundColor Yellow
    Write-Host "Copy .env.example to .env and add your API keys before starting the backend." -ForegroundColor Yellow
    if (Test-Path $envExampleFile) {
        Write-Host "Example file: $envExampleFile"
    }
    exit 1
}

if (-not (Test-Path $venvPython)) {
    New-Item -ItemType Directory -Force -Path $venvDir | Out-Null
    Write-Host "Creating virtual environment..."
    Invoke-Step "Creating virtual environment at $venvDir ..." { python -m venv $venvDir }
}

Invoke-Step "Upgrading pip..." { & $venvPython -m pip install --upgrade pip }
Invoke-Step "Installing backend dependencies..." { & $venvPython -m pip install -r requirements.txt }

if ((Test-Path (Join-Path $datasetDir "Fake.csv")) -and (-not (Test-Path (Join-Path $artifactsDir "fake_news_model.joblib")))) {
    Invoke-Step "Training baseline classifier from bundled dataset..." { & $venvPython .\train_classifier.py }
}

if ($InstallBrowser) {
    Invoke-Step "Installing Chromium for Crawl4AI/Playwright..." { & $venvPython -m playwright install chromium }
}

Write-Host "Starting backend at http://localhost:8000 ..."
& $venvPython -m uvicorn api:app --reload --host 0.0.0.0 --port 8000