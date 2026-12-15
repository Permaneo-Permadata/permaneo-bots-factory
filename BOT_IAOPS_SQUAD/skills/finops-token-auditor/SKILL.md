---
name: finops-token-auditor
description: Audita orçamento de tokens, taxa de cache hit e autonomia N0 antes de liberar fluxos para produção.
---

# Skill: FinOps Token Auditor (`bot_finops_routing` / `sub-token-auditor`)

## Quando usar
- Revisar consumo de tokens, latência e aderência às regras de `auxiliary/prompt_cache_rules.yaml`.

## Fluxo obrigatório
1. Executar `scripts/audit_token_budget.py` (`local-python`) para medir `estimated_tokens` e `cache_optimized`.
2. Comparar métricas observadas com `memories/evals_baseline.json`.
3. Recomendar offload para `N0` (`local-python`) ou `gemini-3.8-flash` sempre que tarefas forem determinísticas ou operacionais.
