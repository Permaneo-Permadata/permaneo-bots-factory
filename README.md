# Permaneo Bots Factory 🤖🏭 (v3.0 — Dual-Plane Orchestrator-Native)

Plataforma unificada de engenharia, governança e orquestração multi-agente e bots da **Permaneo-Permadata**.

## 📌 Visão Geral

A **Permaneo Bots Factory v3.0** implementa a arquitetura **`DEC-006 Dual-Plane`**, separando o **Control Plane** (`Orchestrator Neon L0`, `Carbon L1`, `Argon L2`) do **Execution Plane** (`N0 local-python` a 0 tokens, `gemini-3.8-flash`, `gemini-4-hydrogen`), com **Bypass Anti-Over-Orchestration** via `engine/orchestrator_router.py` e **Context Slices `<= 900` tokens** com Prefix Caching.

```
BOTS/
├── MAIN/                    # Control Plane L0 — Orquestrador Central e Fábrica de Bots
│   ├── routing/             # Matrizes DEC-006 Dual-Plane, perfis (P0..P5) e escalonamento
│   ├── skills/              # Skills do orquestrador (blueprint, factory, delegator)
│   ├── memories/            # Registro canônico de bots (bot_registry.json)
│   ├── auxiliary/           # Schemas JSON (bot.schema.json) e templates dos 7 Ambientes
│   └── scripts/             # CLI de registro (register_bot.py)
├── engine/                  # Motor determinístico N0 (stage_runner, context_pack, orchestrator_router)
├── BOT_DEVOPS_SQUAD/        # Squad DevOps (CI/CD, Infra/Terraform, Sec&Gov, SRE)
├── BOT_DATA_SQUAD/          # Squad DataOps (Ingestão, Airflow, dbt/BQ, BI Paridade + dry_run_bq.py)
├── BOT_IAOPS_SQUAD/         # Squad IAOps & MLOps (Agent Eng, FinOps Routing, Evals/AST, ITSM)
├── BOT_COMERCIAL_SQUAD/     # Extensão Comercial (Aquisição, Funil, Retenção + calculate_cac_ltv.py)
├── global_instructions/     # SQUADS_CATALOG.yaml, GLOBAL_RULES.md, USER_RULES_TEMPLATE.md, skills/
└── tests/                   # Suíte de testes de integridade, roteamento e contratos (pytest)
```

---

## 🧭 Matriz `DEC-006 Dual-Plane` (Control Plane vs. Execution Plane)

### Control Plane (Orquestração & Gates)
| Tier | Modelo | Effort | Escopo |
| :--- | :--- | :---: | :--- |
| **L0** | `orchestrator-gemini-4-neon` | `high` / `extra` | `BOT MAIN`: Blueprint 7 Ambientes, Meta-Prompt v2.0, Gates 1 & 2, coordenação cross-squad. |
| **L1** | `orchestrator-gemini-4-carbon` | `medium` / `high` / `extra` | Orquestrador tático intra-squad (`BOT_DEVOPS_SQUAD`, `BOT_DATA_SQUAD`, `BOT_IAOPS_SQUAD`, `BOT_COMERCIAL_SQUAD`). |
| **L2** | `orchestrator-gemini-4-argon` | `low` / `medium` | Micro-orquestração, triagem rápida de DAGs e despacho de sub-workflows. |

### Execution Plane (Workers & Bypass Direto)
| Nível | Descrição | Modelo / Engine | Effort | Temp | Perfil |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **N0** | Cálculos determinísticos, parsing, schema, AST, `pytest` | `local-python` (Script) | `N/A` | `0.0` | **P0** |
| **N1** | Triagem, classificação, tags SHA, sync Jira/Plane | `gemini-3.8-flash` | `minimal` | `0.1` | **P1** |
| **N2** | Resumos estruturados, docs `.md`, alertas, DAGs simples | `gemini-3.8-flash` | `low` | `0.3` | **P2** |
| **N3** | Raciocínio analítico, CI/CD, Docker, UI/UX BI, PR review | `gemini-4-hydrogen` | `medium` | `0.2` | **P3** |
| **N4** | Terraform IaC, streaming/DLQ, dbt, agentes ADK/A2A | `gemini-4-hydrogen` | `high` | `0.2` | **P4** |
| **N5** | Blueprints estratégicos, orquestração mãe (`BOT MAIN`) | `orchestrator-gemini-4-neon` | `high` | `0.3` | **P5** |

---

## 🚀 CLIs de Roteamento & Registro de Bots

### 1. Testar o Roteador Dual-Plane (`Bypass Anti-Over-Orchestration`)
```bash
python engine/orchestrator_router.py --demo
```

### 2. Registrar um Novo Bot na Fábrica
```bash
python MAIN/scripts/register_bot.py --bot-id BOT_NOVO_SQUAD --name "Novo Squad" --type specialized --orchestrator MAIN --profile P2
```

O orquestrador `MAIN` valida o schema contra `MAIN/auxiliary/schemas/bot.schema.json` e mantém o catálogo canônico com `bot.yaml`, `SOUL.md`, `AGENTS.md`, `skills/`, `memories/`, `auxiliary/` e `scripts/`.

---

## 👥 Onboarding do Time (Para Pares)

Qualquer analista ou engenheiro pode configurar o ambiente completo em 3 minutos:
1. Clone o repositório e execute `.\automation\ps1\install_team_setup.ps1 -AnalystSlug "<seu_slug>"`
2. Cole o conteúdo gerado em `global_instructions/MY_USER_RULES.md` nas suas Global Rules do Antigravity.
3. Veja o passo a passo completo em [`docs/ONBOARDING_TIME.md`](docs/ONBOARDING_TIME.md).
