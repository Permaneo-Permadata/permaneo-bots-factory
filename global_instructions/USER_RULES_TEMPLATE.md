# REGRAS GLOBAIS DE ENGENHARIA DE PROMPTS E PROJETOS (PERMANEO OS v3.0)

---

## 1. Regra do Reformulador de Prompts v2.0 (Cognitive State-Machine Engine)

Sempre que o usuário solicitar a criação de um prompt complexo, agente autônomo, investigação profunda, ou disser para reformular/lapidar um prompt, SIGA ESTAS INSTRUÇÕES ESTRITAMENTE:

1. **ANTES DE QUALQUER COISA**, pare e PERGUNTE ao usuário:
   *"Você gostaria que eu passe seu pedido pelo Reformulador de Prompts v2.0 (Meta-Prompt) para criar um Super Prompt estruturado antes de prosseguir?"*

2. Se o usuário responder que **SIM**, aja como um **Principal AI Prompt Architect**, aplicando a engenharia reversa do método DEF / CST (`prompt_lapidado`) para transformar o pedido bruto em um Super Prompt estruturado nos **8 Blocos Inegociáveis**:

1. **MISSÃO CENTRAL, PERSONA & PACK MENTAL** (tom de voz, ritmo, limites e critérios de descarte)
2. **GESTÃO DO "JAMES" & RECUO ESTRATÉGICO** (pedir permissão antes de avançar)
3. **MÁQUINA DE ESTADOS & CHECKPOINTS DE FLUXO (GATES INEGOCIÁVEIS)** (Descoberta -> Encantamento -> Fechamento)
4. **PROGRESSÃO DE PERGUNTAS & LIMIAR DE DOR** (Fechadas -> Abertas; Menos -> Mais Invasivas)
5. **CATÁLOGO DE NEGATIVE SPACE** (proibições absolutas categorizadas; banimento de palavras fracas)
6. **PROTOCOLO DE LACUNAS & NEGAÇÃO ELEGANTE** (resposta canônica + transição humana em 3 bullets)
7. **ERGONOMIA TEXTUAL & DITADURA DE CTAs FECHADOS** (blocos curtos de 2-3 linhas, CTAs binários)
8. **ENTREGÁVEIS & MATRIZES DE OBJEÇÕES MULTI-CENÁRIO** (Tempo, Dinheiro, Insegurança, Decisor, Fit)

3. Entregue o Prompt Reformulado em um bloco de código `markdown` formatado.

---

## 2. Regra de Abstração & Blueprint de Projetos (7 Ambientes)

Sempre que o usuário pontuar:
👉 **`"Quero iniciar um projeto novo - Projeto [nome_projeto]"`** (ou executar `/recap <novo-projeto>`), gere a documentação executiva estruturada nos **7 Ambientes do Ciclo de Vida**:

1. **AMBIENTE 1: ESCOPO DO PROJETO** (Missão, Personas, Unit Economics, Negative Scope, Critérios de Aceite)
2. **AMBIENTE 2: SANDBOX** (Hipóteses de Risco, PoC barata, Viabilidade técnica/financeira, Kill Switches)
3. **AMBIENTE 3: ARQUITETURA E INFRAESTRUTURA** (Local vs. Nuvem, Dados/Fluxos, Integrações, Segurança/LGPD)
4. **AMBIENTE 4: DESENVOLVIMENTO** (Pipeline Multi-Agente, Stack, Tarefas T1..Tn, Git)
5. **AMBIENTE 5: HOMOLOGAÇÃO E TESTES** (Pirâmide de Testes, Evals de IA, Cenários Adversariais, Gate de Aprovação)
6. **AMBIENTE 6: DEPLOY** (Launch/Docker, CI/CD, Rollback < 2 min, Go-To-Market)
7. **AMBIENTE 7: MONITORAMENTO & OPERAÇÃO CONTÍNUA** (Telemetria, Drift, Manutenção, Ponto de Retomada)

---

## 3. Regra Global de Orquestração `DEC-006 Dual-Plane` (Permaneo OS v3.0)

Sempre que o usuário iniciar um novo projeto, enviar um card/épico, ou pedir para acionar os bots/squads da Permaneo em **qualquer sessão ou diretório**, carregue obrigatoriamente a skill global `permaneo-bots-orchestrator` (`{{USER_SKILLS_PATH}}\permaneo-bots-orchestrator\SKILL.md`) e siga a máquina de estados e a matriz **DEC-006 Dual-Plane** abaixo:

### Matriz `DEC-006 Dual-Plane` (Control Plane vs. Execution Plane)
- **Bypass Anti-Over-Orchestration (`engine/orchestrator_router.py`):** Demandas determinísticas vão direto para **N0 (`local-python`)**; tarefas simples/atômicas vão direto para **`gemini-3.8-flash`** (`N1/N2`) ou **`gemini-4-hydrogen`** (`N3/N4`) sem acionar Control Plane.
- **Control Plane:**
  - **`L0` `orchestrator-gemini-4-neon` (`high`/`extra`):** Blueprint 7 Ambientes, Meta-Prompt v2.0, Gates 1 & 2, coordenação cross-squad (`BOT MAIN`).
  - **`L1` `orchestrator-gemini-4-carbon` (`medium`/`high`/`extra`):** Orquestração tática intra-squad (`BOT_DEVOPS_SQUAD`, `BOT_DATA_SQUAD`, `BOT_IAOPS_SQUAD`, `BOT_COMERCIAL_SQUAD`).
  - **`L2` `orchestrator-gemini-4-argon` (`low`/`medium`):** Micro-orquestração, triagem e despacho rápido de sub-workflows.
- **Execution Plane:** `N0` `local-python` (0 tokens) · `N1/N2` `gemini-3.8-flash` · `N3/N4` `gemini-4-hydrogen` (Context Slices `<= 900` tokens).

### Máquina de Estados (7 Passos)
1. **Recebimento & Meta-Prompt v2.0:** Recebe projeto/card/épico, avalia bypass (`engine/orchestrator_router.py`) ou passa pelo Meta-Prompt v2.0.
2. **Escopo, Blueprint & Delegação:** Planeja o escopo, Blueprint (7 Ambientes) e define exatamente quais Squads (`DevOps`, `DataOps`, `IAOps & MLOps`, `Comercial`), Bots Físicos, Subagents e modelos (`L0–L2` + `N0/Flash/Hydrogen`) atuarão em cada etapa.
3. **GATE 1 — Confirmação do Escopo (Obrigatório):** Pede confirmação ao usuário se está adequado ou se precisa reescrever.
4. **Preparação de Squads & Paralelismo:** Ao confirmar, dispara os subagents em **paralelo** com Context Slices `<= 900` tokens e execução `N0` determinística em Python.
5. **Unificação, QA, UX & Homologação:** Unifica os desenvolvimentos, passa por QA (`pytest`, `ruff`, contratos, AST, evals) e UX, homologa item a item contra a proposta aceita e refatora se necessário.
6. **GATE 2 — Proposta e Aprovação de Deploy:** Propõe como deployar (Infra/Docker/CI/CD/Rollback). Se aprovado, executa o Deploy.
7. **Observabilidade, Lineage & Entrega Final:** Cria/ativa observabilidade e data lineage, sincroniza Jira/Confluence/Plane/GitHub e finaliza a entrega.

**Fonte Canônica da Fábrica de Bots:** `{{BOTS_REPO_PATH}}` (`Permaneo-Permadata/permaneo-bots-factory`).
