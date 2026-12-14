# Permaneo Bots Factory 🤖🏭

Plataforma unificada de engenharia, governança e orquestração multi-agente e bots da **Permaneo-Permadata**.

## 📌 Visão Geral

A **Permaneo Bots Factory** é um ecossistema projetado para gerar, manter e orquestrar bots modulares divididos por squads de negócio e tecnologia, garantindo eficiência de custos (Tokens Zero via scripts locais N0) e precisão cognitiva máxima com a família **Google Gemini** (`gemini-flash`, `gemini-hydrogen`, `gemini-neon`).

```
BOTS/
├── MAIN/                    # Orquestrador Central e Fabrica de Bots
│   ├── routing/             # Matrizes de criticidade (N0..N5), perfis (P0..P5) e escalonamento
│   ├── skills/              # Skills do orquestrador (blueprint, factory, delegator)
│   ├── memories/            # Registro canônico de bots e projetos
│   ├── aux/                 # Schemas JSON e templates dos 7 Ambientes
│   └── scripts/             # Ferramentas CLI para inspecao e registro
├── BOT_DATA_SQUAD/          # Squad de Dados (Modelagem, DBT, BQ, Airflow)
│   ├── skills/              # dbt-orchestrator, bq-guardrail, pipeline-engineer
│   ├── memories/            # Cache de catalogos e linhagem
│   ├── aux/                 # Dicionarios de metadados e limites de custo BQ
│   └── scripts/             # dry_run_bq.py (Zero-token validator)
├── BOT_COMERCIAL_SQUAD/     # Squad Comercial (Aquisicao, Conversao, Retencao, Churn)
│   ├── skills/              # hotmart-analyzer, sales-funnel, customer-retention
│   ├── memories/            # Playbook rules e memoria de engajamento
│   ├── aux/                 # Matrizes de objecao e tabelas de preco
│   └── scripts/             # calculate_cac_ltv.py (Determinismo financeiro)
└── tests/                   # Suite de testes de integridade e contratos
```

---

## 🧭 Matriz de Alocação de Modelos e Perfis de Hiperparâmetros

| Criticidade | Descrição | Modelo Alocado | Effort | Temp | Perfil |
|---|---|---|---|---|---|
| **N0** | Cálculos determinísticos, parsing, validação de schema | `local-python` (Script) | N/A | 0.0 | **P0** |
| **N1** | Triagem, classificação, extração rápida | `gemini-flash` | `minimal` | 0.1 | **P1** |
| **N2** | Resumos estruturados, documentação, copy preliminar | `gemini-flash` | `low` | 0.3 | **P2** |
| **N3** | Raciocínio analítico, resolução de bugs, query planning | `gemini-hydrogen` | `medium` | 0.2 | **P3** |
| **N4** | Otimização avançada de SQL, arquitetura de dados | `gemini-hydrogen` | `high` | 0.2 | **P4** |
| **N5** | Blueprints estratégicos, orquestração mãe, governança | `gemini-neon` | `high` | 0.3 | **P5** |

---

## 🚀 Como Adicionar um Novo Bot

Para criar um novo bot na fábrica, basta utilizar o script de registro ou delegar ao bot `MAIN`:
```bash
python MAIN/scripts/register_bot.py --name BOT_NOVO_SQUAD --type specialized --orchestrator MAIN --profile P2
```

O orquestrador `MAIN` valida o schema contra `MAIN/aux/schemas/bot.schema.json` e cria a árvore padronizada com `bot.yaml`, `SOUL.md`, `AGENTS.md`, `skills/`, `memories/`, `aux/` e `scripts/`.

---

## 👥 Onboarding do Time (Para Pares)

Qualquer analista ou engenheiro pode configurar o ambiente completo em 3 minutos:
1. Clone o repositório e execute `.\automation\ps1\install_team_setup.ps1 -AnalystSlug "<seu_slug>"`
2. Cole o conteúdo gerado em `global_instructions/MY_USER_RULES.md` nas suas Global Rules do Antigravity.
3. Veja o passo a passo completo em [`docs/ONBOARDING_TIME.md`](docs/ONBOARDING_TIME.md).
