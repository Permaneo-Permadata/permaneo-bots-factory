<#
.SYNOPSIS
Bootstrap automatico da sandbox Permaneo Bots Factory v2.0 (N0).
#>
$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

Write-Host "[N0] Verificando Python e dependencias na sandbox..." -ForegroundColor Cyan
python --version
python -m pip install --quiet --upgrade pip
python -m pip install --quiet pyyaml jsonschema pytest ruff nbformat

Write-Host "[N0] Sincronizando diretorios de analistas (Plane/Jira)..." -ForegroundColor Cyan
python engine/sync_analysts_from_plane.py --mode auto | Out-Null

Write-Host "[N0] Sandbox pronta para execucao deterministica." -ForegroundColor Green
