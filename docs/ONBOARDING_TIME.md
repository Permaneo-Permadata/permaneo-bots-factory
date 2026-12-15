# Onboarding do Time — Permaneo Bots Factory (v3.0 Dual-Plane)

Guia rápido para qualquer analista ou engenheiro do time clonar e ativar os bots (`BOT MAIN` + `BOT_DEVOPS_SQUAD`, `BOT_DATA_SQUAD`, `BOT_IAOPS_SQUAD`, `BOT_COMERCIAL_SQUAD`) na própria máquina.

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
python engine/orchestrator_router.py --demo
pytest tests/
```

---

## Como usar no dia a dia (`DEC-006 Dual-Plane`)
* **Demandas complexas / cross-squad:** Selecione **`Orchestrator Neon` (`L0`, `high`/`extra`)** para Blueprint dos 7 Ambientes, Meta-Prompt v2.0 e Gates.
* **Orquestração tática de uma Squad:** Use **`Orchestrator Carbon` (`L1`, `medium`/`high`)** ou **`Orchestrator Argon` (`L2`, `low`/`medium`)** para triagem e micro-orquestração.
* **Bypass Direto (Sem Control Plane):**
  * **Tarefas determinísticas (0 tokens):** Rode `.\automation\ps1\run_pipeline.ps1`, `python engine/stage_runner.py` ou `python engine/orchestrator_router.py` (**`N0` Python**).
  * **Triagem, docs, resumos rápidos:** Use **`Gemini 3.8 Flash`** diretamente.
  * **Código isolado, SQL/dbt, Terraform, bugfix pontual:** Use **`Gemini 4 Hydrogen`** diretamente.

> **Segurança (`POL-SEGREDOS`):** Nunca commite `.env`, tokens do Plane/Jira/GitHub ou chaves GCP. O arquivo `global_instructions/MY_USER_RULES.md` já está no `.gitignore`.
