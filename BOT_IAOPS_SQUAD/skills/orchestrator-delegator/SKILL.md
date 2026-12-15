---
name: orchestrator-delegator
description: Estrutura delegação para subagents respeitando context slicing (<= 900 tokens) e escalonamento controlado.
---

# Skill: Orchestrator Delegator (`bot_agent_eng` / `sub-prompt-architect`)

## Quando usar
- Decompor épicos em slices menores que 900 tokens para subagents e definir roteamento de modelos.

## Fluxo obrigatório
1. Manter instruções fixas no início do prompt (Prefix Anchoring).
2. Validar cada slice com `scripts/audit_token_budget.py` (`N0`).
3. Usar `gemini-4-hydrogen` por padrão; escalar `sub-prompt-architect` para `orchestrator-gemini-4-neon` apenas em arquitetura de meta-prompts críticos.
