# Compila o curriculo e roda a checagem ATS.
#   powershell -ExecutionPolicy Bypass -File scripts\build.ps1            (usa resume.tex)
#   powershell -ExecutionPolicy Bypass -File scripts\build.ps1 outro.tex
param([string]$File = 'resume.tex')
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root
if (-not (Test-Path $File)) { Write-Host "Nao achei $File" -ForegroundColor Red; exit 2 }

Write-Host "Compilando $File..." -ForegroundColor Cyan
tectonic $File
if ($LASTEXITCODE -ne 0) {
    Write-Host "`nERRO DE COMPILACAO. Copie as mensagens acima e cole na IA pedindo para corrigir o .tex." -ForegroundColor Red
    exit 1
}

$py = if (Test-Path '.venv\Scripts\python.exe') { '.venv\Scripts\python.exe' } else { 'python' }
& $py scripts\check_ats.py ($File -replace '\.tex$', '.pdf') $File
exit $LASTEXITCODE
