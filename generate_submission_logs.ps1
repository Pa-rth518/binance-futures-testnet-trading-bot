param(
    [string]$Symbol = "BTCUSDT",
    [double]$Quantity = 0.001,
    [double]$LimitPrice = 55000
)

$ErrorActionPreference = "Stop"

if (-not $env:API_KEY -or -not $env:API_SECRET) {
    throw "Missing API credentials. Set API_KEY and API_SECRET before running."
}

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    throw "Virtual environment not found at .\.venv. Create it first: python -m venv .venv"
}

if (-not (Test-Path ".\logs")) {
    New-Item -ItemType Directory -Path ".\logs" | Out-Null
}

Write-Host "Placing MARKET order and capturing output..."
$marketLogPath = ".\logs\market_order_output.log"
& .\.venv\Scripts\python.exe .\cli.py --symbol $Symbol --side BUY --type MARKET --quantity $Quantity `
    *> $marketLogPath
$marketExitCode = $LASTEXITCODE
Get-Content $marketLogPath
if ($marketExitCode -ne 0) {
    throw "MARKET order command failed with exit code $marketExitCode."
}

Write-Host "Placing LIMIT order and capturing output..."
$limitLogPath = ".\logs\limit_order_output.log"
& .\.venv\Scripts\python.exe .\cli.py --symbol $Symbol --side SELL --type LIMIT --quantity $Quantity --price $LimitPrice `
    *> $limitLogPath
$limitExitCode = $LASTEXITCODE
Get-Content $limitLogPath
if ($limitExitCode -ne 0) {
    throw "LIMIT order command failed with exit code $limitExitCode."
}

Write-Host "Done. Submission evidence files:"
Write-Host " - logs\market_order_output.log"
Write-Host " - logs\limit_order_output.log"
Write-Host " - logs\bot.log"
