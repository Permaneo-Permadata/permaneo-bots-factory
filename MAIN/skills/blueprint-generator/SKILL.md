---
name: blueprint-generator
description: Gera o blueprint executivo completo de novos projetos estruturado nos 7 Ambientes de Ciclo de Vida.
---

# Blueprint Generator — Orquestrador MAIN

Esta skill implementa o **Project Blueprint Engine** da Permaneo para estruturar qualquer novo projeto ou bot:

## Procedimento
1. Coletar o nome do projeto e a visão central do usuário.
2. Utilizar o motor **Gemini Neon** com perfil `P5_BLUEPRINT_ORCHESTRATION` (`effort: high`, `temperature: 0.15`).
3. Estruturar rigorosamente nos 7 Ambientes:
   - **Ambiente 1: Escopo do Projeto** (Missão, Dores, Unit Economics, Negative Scope, Critérios de Aceite).
   - **Ambiente 2: Sandbox** (Hipóteses Críticas, PoC barata, Viabilidade de IA, Kill Switches).
   - **Ambiente 3: Arquitetura & Infraestrutura** (Alocação Local vs Nuvem, Dados, APIs, Credenciais).
   - **Ambiente 4: Desenvolvimento** (Pipeline Multi-Agente, Stack, Tarefas T1..Tn, Git).
   - **Ambiente 5: Homologação e Testes** (Pirâmide de Testes, Evals, Cenários Adversariais, Gate).
   - **Ambiente 6: Deploy** (Lançamento Técnico, CI/CD, Rollback, Go-To-Market).
   - **Ambiente 7: Monitoramento & Operação Contínua** (Telemetria, Auditoria, Manutenção, Ponto de Retomada).
4. Gravar o blueprint renderizado na memória do projeto (`MAIN/memories/projects_history.json`).
