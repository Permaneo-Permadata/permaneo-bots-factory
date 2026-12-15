# INSTRUÇÕES GLOBAIS DO TIME PERMANEO (`permaneo-bots-factory` v3.0 — Dual-Plane)

> Este arquivo é **compartilhado globalmente** com todos os analistas e engenheiros que clonam este repositório.

## 1. Arquitetura `DEC-006 Dual-Plane` & Princípio N0-First
1. **Roteamento Antes da LLM (`Bypass Anti-Over-Orchestration`):** Execute `.\automation\ps1\run_pipeline.ps1` (ou `python engine/orchestrator_router.py --demo` / `python engine/stage_runner.py`) antes de acionar qualquer agente. Tarefas determinísticas (`>= 45%` da carga) ficam em **N0 (`local-python`, 0 tokens)**.
2. **Separação Control Plane vs. Execution Plane:**
   - **Control Plane (Orquestração):** `L0` `orchestrator-gemini-4-neon` (estratégico / cross-squad), `L1` `orchestrator-gemini-4-carbon` (tático por squad), `L2` `orchestrator-gemini-4-argon` (micro-orquestração).
   - **Execution Plane (Workers):** `N0` `local-python`, `N1/N2` `gemini-3.8-flash`, `N3/N4` `gemini-4-hydrogen`.
3. **Bypass Direto:** Se a tarefa for atômica (single-file, triagem, script determinístico ou correção pontual), **faça bypass do Control Plane** e acione diretamente `N0 Python`, `gemini-3.8-flash` ou `gemini-4-hydrogen`.
4. **Decisão Baseada em Context Slices (`<= 900 tokens`):** Os bots leem apenas `decision_packet.json`, `analysts/<seu_slug>/demands.json` e o slice atômico da tarefa (com Prefix Caching ativo).

## 2. Como Cada Analista Opera Sua Área
1. Localize sua pasta em `analysts/<seu_slug>/` (`profile.yaml` + `demands.json` sincronizados do Plane/Jira interno).
2. Rode `python engine/sync_analysts_from_plane.py --analyst <seu_slug>` para atualizar suas demandas.
3. Acione o `BOT MAIN` (`L0`) apenas para demandas multi-squad/complexas, ou use o roteador `engine/orchestrator_router.py` para despacho direto no Execution Plane.

## 3. Regras Inegociáveis
- **Zero Segredos (`POL-SEGREDOS`):** Nunca commitar `.env`, chaves `.key`/`.pem` ou tokens do Plane/Jira/GCP.
- **Gates Obrigatórios:** Toda mudança de escopo passa pelo Gate 1 e todo deploy/PR na `main` passa pelo Gate 2 (`ruff` + `pytest` + validação de schemas).
- **Anti-Jobs Obrigatórios:** Nenhum bot físico (`MAIN`, `BOT_DEVOPS_SQUAD`, `BOT_DATA_SQUAD`, `BOT_IAOPS_SQUAD`, `BOT_COMERCIAL_SQUAD`) pode invadir o escopo ou executar tarefas proibidas em seus `anti_jobs`.
