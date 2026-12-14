<#
.SYNOPSIS
    Configura a skill global permaneo-bots-orchestrator e gera as Regras Globais
    personalizadas para qualquer analista ou engenheiro do time Permaneo.

.EXAMPLE
    .\automation\ps1\install_team_setup.ps1
    .\automation\ps1\install_team_setup.ps1 -AnalystSlug "guilherme.pandur"
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $false)]
    [string]$AnalystSlug = ""
)

$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$UserSkillsRoot = Join-Path $env:USERPROFILE ".gemini\config\skills"
$TargetSkillDir = Join-Path $UserSkillsRoot "permaneo-bots-orchestrator"
$TargetSkillFile = Join-Path $TargetSkillDir "SKILL.md"

$TemplateSkillFile = Join-Path $RepoRoot "global_instructions\skills\permaneo-bots-orchestrator\SKILL.md"
$TemplateRulesFile = Join-Path $RepoRoot "global_instructions\USER_RULES_TEMPLATE.md"
$GeneratedRulesFile = Join-Path $RepoRoot "global_instructions\MY_USER_RULES.md"

if (-not (Test-Path $TemplateSkillFile)) {
    throw "Template de skill nao encontrado em: $TemplateSkillFile"
}
if (-not (Test-Path $TemplateRulesFile)) {
    throw "Template de regras nao encontrado em: $TemplateRulesFile"
}

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  PERMANEO BOTS FACTORY - ONBOARDING DE TIME (ANTIGRAVITY)  " -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Repositorio detectado: $RepoRoot"

# 1. Instalar skill global permaneo-bots-orchestrator
if (-not (Test-Path $TargetSkillDir)) {
    New-Item -ItemType Directory -Path $TargetSkillDir -Force | Out-Null
}

$SkillContent = Get-Content -Path $TemplateSkillFile -Raw -Encoding UTF8
$SkillContent = $SkillContent.Replace("{{BOTS_REPO_PATH}}", $RepoRoot)
Set-Content -Path $TargetSkillFile -Value $SkillContent -Encoding UTF8
Write-Host "[OK] Skill global instalada em: $TargetSkillFile" -ForegroundColor Green

# 2. Gerar arquivo MY_USER_RULES.md personalizado (ignorado pelo git)
$RulesContent = Get-Content -Path $TemplateRulesFile -Raw -Encoding UTF8
$RulesContent = $RulesContent.Replace("{{BOTS_REPO_PATH}}", $RepoRoot)
$RulesContent = $RulesContent.Replace("{{USER_SKILLS_PATH}}", $UserSkillsRoot)
Set-Content -Path $GeneratedRulesFile -Value $RulesContent -Encoding UTF8
Write-Host "[OK] Regras Globais geradas em: $GeneratedRulesFile" -ForegroundColor Green

# 3. Validar pasta do analista (se informado)
if ($AnalystSlug -ne "") {
    $AnalystDir = Join-Path $RepoRoot "analysts\$AnalystSlug"
    if (Test-Path $AnalystDir) {
        Write-Host "[OK] Pasta do analista encontrada: $AnalystDir" -ForegroundColor Green
    } else {
        Write-Host "[AVISO] Pasta 'analysts\$AnalystSlug' ainda nao existe. Crie a partir de 'analysts\_template'." -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "PROXIMOS PASSOS:" -ForegroundColor Yellow
Write-Host "1. Abra '$GeneratedRulesFile', copie o conteudo e cole nas Global Rules (GEMINI.md / User Rules) do Antigravity."
Write-Host "2. (Opcional) Sincronize suas demandas:"
Write-Host "   python engine/sync_analysts_from_plane.py --analyst <seu_slug>"
Write-Host "3. Valide o ambiente local:"
Write-Host "   pytest tests/"
Write-Host "============================================================" -ForegroundColor Cyan
