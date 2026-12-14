---
name: permaneo-bots-orchestrator
description: Orquestrador global do ecossistema Permaneo (BOT MAIN + Squads DevOps, DataOps e IAOps/MLOps). Acione sempre que o usuário iniciar um novo projeto, enviar um card/épico, ou pedir para os bots e squads atuarem neste repositório.
---

# Permaneo Bots Orchestrator (`BOT MAIN` — Workspace Skill)

Esta skill replica localmente no workspace `Permaneo-Permadata/permaneo-bots-factory` o fluxo oficial de orquestração (`BOT MAIN` + Squads `DevOps`, `DataOps`, `IAOps & MLOps`).

Para instalar também como skill global em todas as sessões da sua máquina, execute:

```powershell
.\automation\ps1\install_team_setup.ps1
```

## Máquina de Estados Obrigatória
1. **Recebimento & Meta-Prompt v2.0:** Estruturar o pedido eliminando ambiguidades, definindo Negative Space e critérios de aceite.
2. **Blueprint (7 Ambientes) & Delegação:** Declarar a matriz `Etapa × Squad × Bot × Subagent × LLM (N0–N5) × effort`.
3. **GATE 1 (Confirmação):** Pedir aprovação do usuário antes de disparar squads ou alterar código.
4. **Squads & Paralelismo:** Executar passos determinísticos `N0` em Python (`engine/`, `MAIN/scripts/`, `BOT_*/scripts/`) e disparar subagentes em paralelo (`N1/N2` -> `flash`, `N3/N4` -> `inherit`/`pro`, `N5` -> `Orchestrator`).
5. **Unificação, QA & Homologação:** Rodar `pytest tests/` e `ruff check .` e validar item a item contra o Gate 1.
6. **GATE 2 (Deploy):** Propor e confirmar estratégia de deploy/rollback antes de publicar.
7. **Observabilidade & Entrega:** Atualizar docs (`README.md`, `DevOps.md`, `DataOps.md`, `MLOps.md`, `IAOps.md`) e sincronizar Jira/Plane.
