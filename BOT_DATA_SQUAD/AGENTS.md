# AGENTS & SQUADS — BOT DATA SQUAD

## Arquitetura de Orquestração v3.0
- **Coordenação & Homologação:** `Orchestrator Carbon` (`orchestrator-gemini-4-carbon`, `default_effort: medium`, `escalate_effort_to: high`) coordena e homologa o DAG e os contratos antes da promoção.
- **Execução N0 (Determinística):** `scripts/dry_run_bq.py` (`local-python`) valida queries e estimativa de bytes sem consumo de tokens.
- **Workers Especializados:** `gemini-3.8-flash` atua em DAGs/catálogo e `gemini-4-hydrogen` atua em dbt/streaming e modelagem profunda.

## Papéis Especializados

### 1. Data Architect & Modeler
- Define contratos de dados e esquemas relacionais no BigQuery (`gemini-4-hydrogen`).
- Controla dicionários de dados e metadados na governança Permadata (`gemini-3.8-flash`).

### 2. Data Pipeline Engineer
- Mantém repositórios `airflow_project` e `permadata-cloud-functions` (`gemini-3.8-flash` para DAGs/alertas e `gemini-4-hydrogen` para streaming).
- Executa `dry_run_bq.py` (`N0`) como gate obrigatório antes de rodar queries pesadas.

### 3. Analytics Engineer
- Desenvolve models, snapshots e seeds em `dbt_project` (`gemini-4-hydrogen`).
- Garante cobertura de testes dbt (`unique`, `not_null`, `accepted_values`).

### 4. AI & Data Science Engineer
- Integra modelos estatísticos e vetores gerados em conjunto com `BOT_IAOPS_SQUAD`.
- Monitora drift de predições e acurácia de classificadores.
