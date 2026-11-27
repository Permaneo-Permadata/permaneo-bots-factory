# INSTRUÇÕES GLOBAIS DO TIME PERMANEO (`permaneo-bots-factory` v2.0)

> Este arquivo é **compartilhado globalmente** com todos os analistas e engenheiros que clonam este repositório.

## 1. Princípio N0-First (Autonomia Determinística)
1. **Rode a automação antes da LLM:** Execute `.\automation\ps1\run_pipeline.ps1` (ou `python engine/stage_runner.py`) antes de acionar qualquer agente.
2. **Decisão Baseada em JSON:** Os bots e subagents leem **apenas** o `decision_packet.json` e o `analysts/<seu_slug>/demands.json` para decidir entre `PROSSEGUIR`, `CORRIGIR`, `ESCALAR` ou `ABORTAR`.
3. **Zero Desperdício de Tokens:** Nunca peça a `gemini-neon` ou `gemini-hydrogen` o que um script `.py`, `.ps1` ou `.ipynb` resolve em `N0` (0 tokens).

## 2. Como Cada Analista Opera Sua Área
1. Localize sua pasta em `analysts/<seu_slug>/` (`profile.yaml` + `demands.json` sincronizados do Plane/Jira interno).
2. Rode `python engine/sync_analysts_from_plane.py --analyst <seu_slug>` para atualizar suas demandas.
3. Acione o `BOT MAIN` na sua IDE (`Antigravity` / `VSCode`) passando o `decision_packet.json` da sua demanda.

## 3. Regras Inegociáveis
- **Zero Segredos (`POL-SEGREDOS`):** Nunca commitar `.env`, chaves `.key`/`.pem` ou tokens do Plane/Jira/GCP.
- **Gates Obrigatórios:** Toda mudança de escopo passa pelo Gate 1 e todo deploy/PR na `main` passa pelo Gate 2 (`ruff` + `pytest` + validação de schemas).
