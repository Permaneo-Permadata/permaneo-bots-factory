---
name: bq-guardrail
description: Executa inspeção de sintaxe, dry-run e estimativa de bytes faturados antes de qualquer query no BigQuery.
---

# BigQuery Guardrail — Data Squad

Aplica as regras de segurança e limite de custos:
- Bloqueia queries sem filtro de partição em tabelas particionadas por data.
- Bloqueia consultas cujo `totalBytesProcessed` ultrapasse o limite do contrato (ex: 20 GB).
- Proíbe comandos DDL/DML sem aprovação explícita.
