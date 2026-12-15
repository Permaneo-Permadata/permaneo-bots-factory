# Catálogo de Squads Físicos & Topologia Dual-Plane — MAIN (v3.0)

O bot **MAIN** atua no **Plano de Controle L0 (`orchestrator-gemini-4-neon`)**, consumindo pacotes compactados (`decision_packet.json` / `context_slice <= 900 tokens`) e delegando a execução para os **4 squads físicos** da fábrica Permaneo.

---

## 1. Matriz Resumo Dual-Plane (Control Plane vs Execution Plane)

| Bot / Squad Físico | Papel no Plano de Controle | Orquestrador Vinculado | Motor de Execução Principal | Criticidade | Subagent Model (AGY) |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **`MAIN`** | L0 Master Orchestrator | `orchestrator-gemini-4-neon` | `orchestrator-gemini-4-neon` | `N5` | `pro` |
| **`BOT_DEVOPS_SQUAD`** | L1 Engineering & QA | `orchestrator-gemini-4-carbon` | `gemini-4-hydrogen` + `local-python` | `N4` | `inherit` |
| **`BOT_DATA_SQUAD`** | L1 Engineering & QA | `orchestrator-gemini-4-carbon` | `gemini-4-hydrogen` + `local-python` | `N4` | `inherit` |
| **`BOT_IAOPS_SQUAD`** | L1 Engineering & QA | `orchestrator-gemini-4-carbon` | `gemini-4-hydrogen` + `local-python` | `N4` | `inherit` |
| **`BOT_COMERCIAL_SQUAD`** | L2 Tactical Orchestrator | `orchestrator-gemini-4-argon` | `gemini-3.8-flash` + `local-python` | `N2` | `flash` |

> **Regra de FinOps Dual-Plane:** `N0 (local-python) >= 45%` | `gemini-3.8-flash ~25%` | `gemini-4-hydrogen ~20%` | `Orchestrators (Argon/Carbon/Neon) <= 10%`.

---

## 2. Os 4 Squads Físicos Delegáveis

### 2.1 Squad DevOps & SRE (`BOT_DEVOPS_SQUAD`)
- **Control Plane:** `orchestrator-gemini-4-carbon` (`P4_L1_ENGINEERING_ORCHESTRATOR`, slice `<= 900` tokens).
- **Execution Plane:** `local-python` (`N0`), `gemini-3.8-flash` (`N1/N2`) e `gemini-4-hydrogen` (`N3/N4`).
- **Domínios:**
  - **CI/CD & Qualidade:** Esteiras GitHub Actions, linting `ruff`, releases serverless/VM e rollback automatizado (`< 2 min`).
  - **Infraestrutura & Runtime:** Terraform/IaC, provisionamento de VMs, contêineres Docker e proxy/ingress.
  - **Segurança & Governança:** Políticas IAM least-privilege, auditoria de IaC e blindagem contra vazamento de segredos.
  - **Observabilidade & SRE:** Coletores de telemetria, roteamento de alertas e manutenção preventiva Day-2.

### 2.2 Squad DataOps & Analytics (`BOT_DATA_SQUAD`)
- **Control Plane:** `orchestrator-gemini-4-carbon` (`P4_L1_ENGINEERING_ORCHESTRATOR`, slice `<= 900` tokens).
- **Execution Plane:** `local-python` (`N0`), `gemini-3.8-flash` (`N1/N2`) e `gemini-4-hydrogen` (`N3/N4`).
- **Domínios:**
  - **Ingestão de Dados:** Extratores batch, webhooks/streaming e rotinas de backfill resilientes.
  - **Orquestração de Pipelines:** Construção e validação determinística de DAGs Airflow / Cloud Functions e triagem de SLA.
  - **Modelagem & Governança:** Arquitetura dimensional (Star Schema / Kimball / Data Vault) no BigQuery, modelos `dbt` e catálogo/lineage.
  - **BI & Paridade:** Reconciliação de indicadores, UX executiva de painéis e QA ponta a ponta de métricas.

### 2.3 Squad IAOps & MLOps (`BOT_IAOPS_SQUAD`)
- **Control Plane:** `orchestrator-gemini-4-carbon` (`P4_L1_ENGINEERING_ORCHESTRATOR`, slice `<= 900` tokens).
- **Execution Plane:** `local-python` (`N0`), `gemini-3.8-flash` (`N1/N2`) e `gemini-4-hydrogen` (`N3/N4`).
- **Domínios:**
  - **Engenharia de Agentes & RAG:** Construção de agentes autônomos, arquitetura de prompts e indexação semântica (`iaops_nucleo`).
  - **FinOps & Roteamento LLM:** Governança de cotas, ledger determinístico de custos (`N0`) e otimização de cache/tokens.
  - **Evals, Guardrails & Red-Teaming:** Golden datasets, validação estática AST (`N0`), detecção de alucinação e testes adversariais.
  - **ITSM & Documentação Viva:** Sincronização Plane/Jira/Confluence, revisão automatizada de PRs e handoff operacional.

### 2.4 Squad Comercial & Growth (`BOT_COMERCIAL_SQUAD`)
- **Control Plane:** `orchestrator-gemini-4-argon` (`P2_L2_TACTICAL_ORCHESTRATOR`, slice `<= 900` tokens).
- **Execution Plane:** `local-python` (`N0`), `gemini-3.8-flash` (`N1/N2`) e `gemini-4-hydrogen` (`N3/N4` para negociações/churn complexo).
- **Domínios:**
  - **Aquisição & SDR:** Qualificação de leads, cadências outbound/inbound e matrizes de objeção.
  - **Sales Engineering:** Cálculo determinístico de CAC/LTV/ROI (`N0`), demos técnicas e propostas consultivas Permadata.
  - **Conversão Hotmart:** Monitoramento de checkout, recuperação de carrinho abandonado e conciliação de vendas.
  - **Retenção & Anti-Churn:** Radar preditivo de engajamento de alunos e ações proativas de renovação.

---

## 3. Protocolo de Despacho Dual-Plane
1. **Pré-processamento N0 (`0 tokens`):** Scripts locais validam contratos e geram `decision_packet.json` / `context_pack.json`.
2. **Gate 1 (Escopo & Blueprint):** O `MAIN` (`Neon`) estrutura os 7 Ambientes e valida o escopo com o usuário antes da execução pesada.
3. **Execução Paralela Multi-Squad:** Aprovado o Gate 1, o `MAIN` despacha ordens de serviço enxutas em paralelo aos orquestradores `Carbon` (`DEVOPS`, `DATA`, `IAOPS`) e `Argon` (`COMERCIAL`).
4. **Homologação & Gate 2 (Deploy):** Os orquestradores L1/L2 consolidam resultados dos subagentes de execução (`N0`/`3.8-Flash`/`4-Hydrogen`), validam QA/contratos e submetem o plano de deploy ao Gate 2.
5. **Expansão da Fábrica:** Caso surja um domínio inédito fora dos 4 squads, o `MAIN` instancia um novo manifesto aderente a `MAIN/auxiliary/schemas/bot.schema.json` e o registra via `MAIN/scripts/register_bot.py`.
