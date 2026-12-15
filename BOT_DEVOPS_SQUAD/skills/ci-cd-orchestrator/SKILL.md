---
name: ci-cd-orchestrator
description: Orquestra pipelines CI/CD, builds Docker multi-stage e quality gates determinísticos antes de deploy.
---

# Skill: CI/CD Orchestrator (`bot_ci_cd` / `sub-ci-quality`)

## Quando usar
- Criar ou otimizar workflows de CI/CD, Dockerfiles e esteiras de build/testes.

## Fluxo obrigatório
1. Executar verificações determinísticas (`ruff`, testes unitários, `validate_iac_guardrails.py`) em `local-python` (`N0`).
2. Garantir builds Docker multi-stage sem tag `:latest` e com usuário não-root.
3. Usar `gemini-3.8-flash` para triagem de logs de build e `gemini-4-hydrogen` para refatoração complexa de esteiras.
