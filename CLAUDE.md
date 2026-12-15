# Instruções de Projeto - Permaneo Bots Factory (v3.0 Dual-Plane)

## Diretrizes de Governança e Engenharia (`DEC-006 Dual-Plane`)
1. **Modelos Autorizados:**
   - **Control Plane:** `orchestrator-gemini-4-neon` (`L0`), `orchestrator-gemini-4-carbon` (`L1`), `orchestrator-gemini-4-argon` (`L2`).
   - **Execution Plane:** `local-python` (`N0`, 0 tokens), `gemini-3.8-flash` (`N1/N2`), `gemini-4-hydrogen` (`N3/N4`).
2. **Bypass Anti-Over-Orchestration:** Sempre rotear demandas determinísticas para `N0` e tarefas simples/isoladas diretamente para `gemini-3.8-flash` ou `gemini-4-hydrogen` via `engine/orchestrator_router.py`, evitando acionar o Control Plane sem necessidade.
3. **Calibração de Effort & Context Slices:** Respeitar os perfis em `MAIN/routing/hyperparameter_profiles.yaml` e manter Context Slices em `<= 900` tokens.
4. **Zero Credenciais (`POL-SEGREDOS`):** Nenhum arquivo `.env` ou chaves de serviço de nuvem podem ser comitados.
5. **Verificação Pré-Commit:** Todo bot físico (`MAIN`, `BOT_DEVOPS_SQUAD`, `BOT_DATA_SQUAD`, `BOT_IAOPS_SQUAD`, `BOT_COMERCIAL_SQUAD`) deve ter seu `bot.yaml`, `SOUL.md` e `AGENTS.md` validados por `pytest tests/` e `ruff check .`.
