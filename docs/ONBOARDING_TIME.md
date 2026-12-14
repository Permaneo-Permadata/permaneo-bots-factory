# Onboarding do Time — Permaneo Bots Factory

Guia rápido para qualquer analista ou engenheiro do time clonar e ativar os bots (`BOT MAIN` + Squads `DevOps`, `DataOps`, `IAOps & MLOps`) na própria máquina.

---

## Pré-requisitos
- Acesso ao repositório `Permaneo-Permadata/permaneo-bots-factory` no GitHub
- Python 3.10+ instalado
- Antigravity (ou IDE compatível)

---

## Passo a Passo (3 minutos)

### 1. Clonar o repositório
```powershell
git clone https://github.com/Permaneo-Permadata/permaneo-bots-factory.git
cd permaneo-bots-factory
```

### 2. Executar o instalador automático do time
Este script instala a skill global `permaneo-bots-orchestrator` no seu perfil do Antigravity (`%USERPROFILE%\.gemini\config\skills\`) e gera o arquivo local `global_instructions/MY_USER_RULES.md` já com os caminhos da sua máquina:

```powershell
.\automation\ps1\install_team_setup.ps1 -AnalystSlug "<seu_slug>"
```
*(Exemplo: `-AnalystSlug "guilherme.pandur"` — veja sua pasta em `analysts/`.)*

### 3. Ativar as Regras Globais no Antigravity
1. Abra o arquivo gerado `global_instructions/MY_USER_RULES.md`.
2. Copie todo o conteúdo e cole nas **Global Rules / Custom Instructions (`GEMINI.md`)** do seu Antigravity.

### 4. Sincronizar suas demandas e validar
```powershell
python engine/sync_analysts_from_plane.py --analyst <seu_slug>
pytest tests/
```

---

## Como usar no dia a dia
* **Modo recomendado para demandas complexas:** Selecione **Orchestrator** (com esforço `Medium` ou `High` para planejamento/arquitetura) — os subagentes de execução usarão `flash` ou `N0` Python automaticamente.
* **Para demandas simples ou pontuais:** Use `Gemini 4 Hydrogen` ou `Gemini 3.8 Flash`.
* **Regra de ouro:** Sempre rode `.\automation\ps1\run_pipeline.ps1` (ou `python engine/stage_runner.py`) antes de acionar os bots para economizar tokens (`N0-First`).

> **Segurança (`POL-SEGREDOS`):** Nunca commite `.env`, tokens do Plane/Jira/GitHub ou chaves GCP. O arquivo `global_instructions/MY_USER_RULES.md` já está no `.gitignore`.
