# Run VARTA's official MCA OGD company-master lookup on this Windows PC.
# The API key is prompted securely and is never saved to disk or printed.
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Importer = Join-Path $RepoRoot "tools/import_ogd_company_master.py"
$Python = Get-Command py -ErrorAction SilentlyContinue
if ($Python) {
    $PythonCommand = "py"
    $PythonArgs = @("-3")
} else {
    $Python = Get-Command python -ErrorAction SilentlyContinue
    if (-not $Python) {
        throw "Python 3 is not installed. Install it from https://www.python.org/downloads/ and reopen PowerShell."
    }
    $PythonCommand = "python"
    $PythonArgs = @()
}

$SecureKey = Read-Host "Paste your data.gov.in API key (input is hidden)" -AsSecureString
$Pointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($SecureKey)
try {
    $env:DATA_GOV_IN_API_KEY = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($Pointer)
    Push-Location $RepoRoot
    try {
        & $PythonCommand @PythonArgs $Importer --timeout 45 --retries 6 --delay 0.75
        $ExitCode = $LASTEXITCODE
    } finally {
        Pop-Location
        Remove-Item Env:DATA_GOV_IN_API_KEY -ErrorAction SilentlyContinue
    }
} finally {
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($Pointer)
    $SecureKey.Dispose()
}

$OutputFile = Join-Path $RepoRoot "data/forgotten-shareholders/ogd-company-master-candidates.csv"
if (Test-Path $OutputFile) {
    Write-Host ""
    Write-Host "Checkpoint/output file: $OutputFile"
    Write-Host "Review API-unavailable rows separately; they are not negative company matches."
}
if ($ExitCode -ne 0) {
    Write-Warning "The import completed with API failures. Checkpoint rows were saved; do not treat failed lookups as no-match results."
    exit $ExitCode
}

Write-Host "MCA OGD candidate lookup completed. All returned rows still require manual identity verification."
