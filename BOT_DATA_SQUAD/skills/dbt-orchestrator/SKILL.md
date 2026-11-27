---
name: dbt-orchestrator
description: Modela, compila, roda e testa modelos dbt na arquitetura BigQuery da Permaneo.
---

# dbt Orchestrator — Data Squad

Gerencia o ciclo de desenvolvimento em `dbt_project`:
- Geração de modelos staging (`stg_`), intermediate (`int_`) e marts (`dim_`, `fct_`).
- Aplicação de documentação e testes de unicidade em `schema.yml`.
- Execução de `dbt build --select` e inspeção de dependências.
