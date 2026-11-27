param(
    [Parameter(Mandatory=$true)]
    [string]$AnalystSlug
)
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
& (Join-Path $RepoRoot "automation\ps1\run_pipeline.ps1") -Analyst $AnalystSlug
