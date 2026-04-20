param(
    [Parameter(Mandatory=$true)]
    [string]$FilePath
)

$ErrorActionPreference = "Stop"

# Use explicit current directory because the user will likely dot source or execute locally.
$ScriptDir = $PSScriptRoot

$VenvPython = Join-Path $ScriptDir "venv_whisper\Scripts\python.exe"
$TranscribeScript = Join-Path $ScriptDir "transcribe.py"

if (-Not (Test-Path $VenvPython)) {
    Write-Host "Loi: Khong tim thay Python o vi tri: $VenvPython" -ForegroundColor Red
    Write-Host "Vui long dung PowerShell va dam bao ban dang o dung thu muc 'content-factory-main'."
    exit 1
}

if (-Not (Test-Path $FilePath)) {
    Write-Host "Loi: Khong tim thay file am thanh tai: $FilePath" -ForegroundColor Red
    exit 1
}

Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host "DANG KHOI DONG AI WHISPER DE PHIEN AM FILE" -ForegroundColor Cyan
Write-Host "=> $FilePath" -ForegroundColor Yellow
Write-Host "Vui long doi, qua trinh nay co the mat vai phut tuy vao do dai cua audio..." -ForegroundColor Cyan
Write-Host "=========================================================" -ForegroundColor Cyan

& $VenvPython $TranscribeScript $FilePath
