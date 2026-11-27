---
name: bot-factory
description: Cria novos bots especializados dentro do diretório BOTS/, gerando sua estrutura de arquivos e registrando no catálogo.
---

# Bot Factory — Criação de Novos Bots

Esta skill instancia novos bots quando uma demanda não pode ser atendida pelos bots ou squads existentes:

## Estrutura Gerada para Cada Novo Bot
Ao criar uma pasta `BOTS/<NOME_BOT>/`, a skill obrigatoriamente gera:
1. `bot.yaml`: manifesto canônico com `bot_id`, `engine`, `criticality`, `hyperparameter_profile`, `role`, `responsibilities`.
2. `SOUL.md`: persona, missão, limites e negative space.
3. `AGENTS.md`: squads e competências internas.
4. `skills/`: subdiretório com ao menos 1 skill operacional com `SKILL.md`.
5. `memories/`: arquivos `.json` de estado e aprendizado persistente.
6. `aux/`: arquivos auxiliares estáticos (tabelas, esquemas, listas) para economizar tokens.
7. `scripts/`: automações em Python (N0) para operações determinísticas.
8. Executa `python MAIN/scripts/register_bot.py` para cadastrar o novo bot no catálogo global.
