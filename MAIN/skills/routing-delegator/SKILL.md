---
name: routing-delegator
description: Determina a criticidade de cada atividade e delega a execução para o LLM ou script correto na escada Gemini.
---

# Routing Delegator — Matriz e Escada de Escalonamento

Esta skill implementa o roteamento dinâmico conforme a **DEC-005**:

## Níveis de Criticidade
- **N0 (Local Script 0-Tokens):** Execução determinística local via Python.
- **N1 (Gemini Flash Minimal Effort):** Triagem e extração de entidades simples.
- **N2 (Gemini Flash Low Effort):** Operação de rotina e atendimento a usuários.
- **N3 (Gemini Hydrogen Medium Effort):** Análise contextual, diagnósticos e correlações.
- **N4 (Gemini Hydrogen High Effort):** Engenharia analítica profunda, modelagem de dados e conciliações.
- **N5 (Gemini Neon High Effort):** Orquestração geral, blueprints de arquitetura e supervisão da fábrica.

## Regra de Escalonamento
Em caso de erro na resposta de um agente:
1. Primeiro, subir o `effort` mantendo o mesmo modelo.
2. Se persistir, subir o modelo conforme a escada `N1 -> N2 -> N3 -> N4 -> N5`.
3. Nunca inventar modelos fora da assinatura Gemini.
