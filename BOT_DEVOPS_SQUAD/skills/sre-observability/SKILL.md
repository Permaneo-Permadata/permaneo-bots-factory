---
name: sre-observability
description: Monitora SLOs, error budgets, alertas e conduz triagem e RCA de incidentes em produção.
---

# Skill: SRE Observability (`bot_obs_sre` / `sub-alert-router`)

## Quando usar
- Configurar alertas, revisar SLOs em `memories/infra_state_cache.json` ou diagnosticar degradação de latência/erro.

## Fluxo obrigatório
1. Consultar metas de SLO e error budget em `memories/infra_state_cache.json`.
2. Usar `gemini-3.8-flash` para correlação inicial de alertas e `gemini-4-hydrogen` para análise de causa raiz (RCA).
3. Registrar ações de mitigação e rollback rápido (< 2 min) antes de mudanças definitivas.
