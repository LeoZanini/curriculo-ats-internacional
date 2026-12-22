# Instalador para Windows. Rode na pasta do repo:
#   powershell -ExecutionPolicy Bypass -File scripts\install.ps1
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

Write-Host "`n[1/3] Tectonic (compilador LaTeX)" -ForegroundColor Cyan
if (Get-Command tectonic -ErrorAction SilentlyContinue) {
    Write-Host "  Ja instalado: $(tectonic --version)"
} else {
    $dest = Join-Path $env:LOCALAPPDATA 'Programs\tectonic'
    New-Item -ItemType Directory -Force $dest | Out-Null
    $release = Invoke-RestMethod 'https://api.github.com/repos/tectonic-typesetting/tectonic/releases/latest'
    $asset = $release.assets | Where-Object { $_.name -like 'tectonic-*-x86_64-pc-windows-msvc.zip' } | Select-Object -First 1
    if (-not $asset) { throw "Nao achei o download do Tectonic. Baixe manualmente em https://github.com/tectonic-typesetting/tectonic/releases" }
    $zip = Join-Path $env:TEMP $asset.name
    Write-Host "  Baixando $($asset.name)..."
    Invoke-WebRequest $asset.browser_download_url -OutFile $zip
    Expand-Archive $zip -DestinationPath $dest -Force
    Remove-Item $zip
    $userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
    if ($userPath -notlike "*$dest*") {
        [Environment]::SetEnvironmentVariable('Path', "$userPath;$dest", 'User')
    }
    $env:Path += ";$dest"
    Write-Host "  Instalado em $dest : $(tectonic --version)"
}

Write-Host "`n[2/3] Python" -ForegroundColor Cyan
$python = $null
foreach ($cand in @('py', 'python', 'python3')) {
    if (Get-Command $cand -ErrorAction SilentlyContinue) {
        try { & $cand --version *> $null; if ($LASTEXITCODE -eq 0) { $python = $cand; break } } catch {}
    }
}
if (-not $python) {
    Write-Host "  Python nao encontrado. Instalando pelo winget..."
    winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
    Write-Host "`n  Python instalado. FECHE este terminal, abra outro e rode o instalador de novo." -ForegroundColor Yellow
    exit 0
}
Write-Host "  Usando: $(& $python --version)"

Write-Host "`n[3/3] Ambiente do checador ATS (.venv + pypdf)" -ForegroundColor Cyan
if (-not (Test-Path '.venv\Scripts\python.exe')) { & $python -m venv .venv }
& .venv\Scripts\python.exe -m pip install --quiet --upgrade pip
& .venv\Scripts\python.exe -m pip install --quiet -r requirements.txt
Write-Host "  pypdf instalado."

Write-Host "`nTudo pronto. Teste com:" -ForegroundColor Green
Write-Host "  powershell -ExecutionPolicy Bypass -File scripts\build.ps1 examples\example-resume.tex`n"
