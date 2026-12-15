---
name: permaneo-bots-orchestrator
description: Orquestrador global do ecossistema Permaneo v3.0 (DEC-006 Dual-Plane — BOT MAIN + Squads DevOps, DataOps, IAOps/MLOps e Comercial). Acione sempre que o usuário iniciar um novo projeto, enviar um card/épico, ou pedir para os bots e squads atuarem neste repositório.
---

# Permaneo Bots Orchestrator (`BOT MAIN` — Workspace Skill v3.0)

Esta skill replica localmente no workspace `Permaneo-Permadata/permaneo-bots-factory` o fluxo oficial **DEC-006 Dual-Plane** (`BOT MAIN` + `BOT_DEVOPS_SQUAD`, `BOT_DATA_SQUAD`, `BOT_IAOPS_SQUAD`, `BOT_COMERCIAL_SQUAD`).

Para instalar também como skill global em todas as sessões da sua máquina, execute:

```powershell
.\automation\ps1\install_team_setup.ps1
```

## Roteamento `DEC-006 Dual-Plane` (Resumo)
- **Bypass Direto (`engine/orchestrator_router.py`):**
  - Determinístico (`>= 45%`): `N0` `local-python` (0 tokens).
  - Simples/Triagem/Docs: `gemini-3.8-flash` (`N1/N2`).
  - Engenharia/Código isolado: `gemini-4-hydrogen` (`N3/N4`).
- **Control Plane (Orquestração):**
  - `L0` `orchestrator-gemini-4-neon` (`high`/`extra`): `BOT MAIN` (cross-squad, Blueprint, Gates).
  - `L1` `orchestrator-gemini-4-carbon` (`medium`/`high`/`extra`): Orquestrador de Squad.
  - `L2` `orchestrator-gemini-4-argon` (`low`/`medium`): Micro-orquestração e triagem.

## Máquina de Estados Obrigatória
1. **Recebimento, Router & Meta-Prompt v2.0:** Avaliar bypass em `engine/orchestrator_router.py`; se multi-squad, estruturar pedido eliminando ambiguidades, definindo Negative Space e critérios de aceite.
2. **Blueprint (7 Ambientes) & Delegação:** Declarar a matriz `Etapa × Squad/Bot Físico × Plano (L0–L2 / N0–N4) × Modelo × effort`.
3. **GATE 1 (Confirmação):** Pedir aprovação do usuário antes de disparar squads ou alterar código.
4. **Squads & Paralelismo:** Executar passos determinísticos `N0` em Python (`engine/`, `MAIN/scripts/`, `BOT_*/scripts/`) e disparar subagentes em paralelo com Context Slices `<= 900` tokens (`N1/N2` -> `flash`, `N3/N4` -> `inherit`/`pro`, `L0/L1` -> `inherit`/`pro`).
5. **Unificação, QA & Homologação:** Rodar `pytest tests/` e `ruff check .` e validar item a item contra o Gate 1.
6. **GATE 2 (Deploy):** Propor e confirmar estratégia de deploy/rollback antes de publicar.
7. **Observabilidade & Entrega:** Atualizar docs (`README.md`, `DevOps.md`, `DataOps.md`, `MLOps.md`, `IAOps.md`) e sincronizar Jira/Plane.
