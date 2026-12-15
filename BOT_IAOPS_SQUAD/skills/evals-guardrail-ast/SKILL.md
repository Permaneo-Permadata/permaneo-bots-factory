---
name: evals-guardrail-ast
description: Executa validações AST e suítes de evals para garantir qualidade, segurança e zero regressão em código e prompts.
---

# Skill: Evals & AST Guardrail (`bot_evals_qa` / `sub-ast-evals`)

## Quando usar
- Homologar scripts Python, novos prompts, skills e alterações em `bot.yaml`.

## Fluxo obrigatório
1. Rodar checagem sintática/AST (`N0`) em todo código Python antes de testes de modelo.
2. Verificar aderência aos thresholds de `auxiliary/prompt_cache_rules.yaml` (`min_accuracy_score: 0.92`, `max_hallucination_rate: 0.02`).
3. Bloquear promoção se houver regressão frente a `memories/evals_baseline.json`.
