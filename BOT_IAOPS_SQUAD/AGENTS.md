# AGENTS & SUBAGENTS — BOT_IAOPS_SQUAD

## Arquitetura de Orquestração v3.0
- **Orquestrador:** `orchestrator-gemini-4-carbon` (`default_effort: high`, `escalate_effort_to: extra`, `max_context_slice_tokens: 900`).
- **Camada Determinística (`N0`):** `scripts/audit_token_budget.py` (`local-python`) valida orçamento de tokens e prefix caching antes da execução.
- **Workers & Escalonamento:** `gemini-3.8-flash` e `gemini-4-hydrogen` executam a operação padrão; `sub-prompt-architect` pode escalar para `orchestrator-gemini-4-neon` em design de meta-prompts críticos.

## Bots e Subagents da Squad

| Bot | Subagent | Responsabilidade | Roteamento de Modelo |
|---|---|---|---|
| `bot_agent_eng` | `sub-prompt-architect` | Engenharia de agentes, Meta-Prompt v2.0, máquinas de estado e skills | `gemini-4-hydrogen` (escala a `orchestrator-gemini-4-neon` quando necessário) |
| `bot_finops_routing` | `sub-token-auditor` | Auditoria de `max_context_slice_tokens <= 900`, Prefix Anchoring e roteamento N0..N5 | `local-python` (N0) -> `gemini-3.8-flash` |
| `bot_evals_qa` | `sub-ast-evals` | Suíte de evals, regressão de prompts, validação AST e anti-alucinação | `local-python` (N0) -> `gemini-4-hydrogen` |
| `bot_itsm_docs` | `sub-runbook-sync` | Runbooks ITSM, lineage de decisões, documentação técnica e sync | `local-python` (N0) -> `gemini-3.8-flash` |
