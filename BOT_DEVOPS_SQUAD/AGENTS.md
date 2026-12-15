# AGENTS & SUBAGENTS — BOT_DEVOPS_SQUAD

## Arquitetura de Orquestração v3.0
- **Orquestrador:** `orchestrator-gemini-4-carbon` (`default_effort: medium`, `escalate_effort_to: high`, `max_context_slice_tokens: 900`).
- **Camada Determinística (`N0`):** `scripts/validate_iac_guardrails.py` (`local-python`) audita snippets IaC antes de qualquer chamada de modelo.
- **Workers:** `gemini-3.8-flash` (triagem, checklists CI, roteamento de alertas) e `gemini-4-hydrogen` (arquitetura Terraform, hardening, análise de incidentes).

## Bots e Subagents da Squad

| Bot | Subagent | Responsabilidade | Roteamento de Modelo |
|---|---|---|---|
| `bot_ci_cd` | `sub-ci-quality` | Pipelines GitHub Actions, cache de builds, Dockerfiles multi-stage e gates de lint/testes | `local-python` (N0) -> `gemini-3.8-flash` / `gemini-4-hydrogen` |
| `bot_infra` | `sub-terraform-iac` | Módulos Terraform, Cloud Run, Artifact Registry, VPC e estado remoto GCS | `local-python` (N0) -> `gemini-4-hydrogen` |
| `bot_sec_gov` | `sub-iam-least-priv` | Auditoria IAM, Workload Identity Federation (WIF), Secret Manager e POL-SEGREDOS | `local-python` (N0) -> `gemini-4-hydrogen` |
| `bot_obs_sre` | `sub-alert-router` | SLOs, error budgets, Cloud Monitoring, logs estruturados e resposta a incidentes | `local-python` (N0) -> `gemini-3.8-flash` (triagem) / `gemini-4-hydrogen` (RCA) |
