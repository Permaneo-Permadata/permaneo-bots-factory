<#
.SYNOPSIS
Executa todas as rotinas deterministicas N0 e emite o decision_packet.json para o agente decidir.
#>
param(
    [string]$Analyst = "global"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $RepoRoot

Write-Host "[N0] Executando Pipeline Deterministico Permaneo v2.0 (Analista: $Analyst)..." -ForegroundColor Cyan
$outFile = if ($Analyst -eq "global") {
    "engine/decision_packet.json"
} else {
    "analysts/$Analyst/decision_packet.json"
}

python engine/stage_runner.py --analyst $Analyst --out $outFile
$exitCode = $LASTEXITCODE

if ($exitCode -eq 0) {
    Write-Host "[N0] PASSOU - decision_packet.json gerado em $outFile. Agente pode PROSSEGUIR." -ForegroundColor Green
} else {
    Write-Host "[N0] FALHA DETECTADA - Consulte $outFile para decisao de CORRIGIR/ESCALAR." -ForegroundColor Yellow
}

exit $exitCode
