# AGENTES DO BOT_COMERCIAL_SQUAD

## Arquitetura de Dispatch v3.0
- **Orquestrador:** `Orchestrator Argon` (`orchestrator-gemini-4-argon`, `default_effort: low`, `escalate_effort_to: medium`) garante dispatch ultra-rápido para interações comerciais em tempo real.
- **Camada Determinística (`N0`):** `scripts/calculate_cac_ltv.py` (`local-python`) executa cálculos de CAC, LTV, margem e payback sem custo de tokens.
- **Engine Principal:** `gemini-3.8-flash` (`N2` / `P2_OPERATIONAL_AGENT`), com escalonamento pontual para `gemini-4-hydrogen` em objeções complexas e estratégia de churn.

| Agente | Responsabilidade | Roteamento / Perfil | Gatilho de Entrada |
|---|---|---|---|
| `agent_acquisicao` | Triagem de inbound, copy para outbound e nutrição de leads | `Orchestrator Argon` -> `gemini-3.8-flash` (P2) | Novo lead gerado ou lista fria |
| `agent_retencao_churn` | Prevenção de evasão, reengajamento e NPS tracking | `N0` (`calculate_cac_ltv.py`) -> `gemini-4-hydrogen` (P3) | Sinal de inatividade ou pedido de cancelamento |
| `agent_sales_engineer` | Elaboração de propostas sob medida e demonstrações técnicas | `N0` (`calculate_cac_ltv.py`) -> `gemini-4-hydrogen` (P3) | Reunião comercial agendada |
| `agent_hotmart_front` | Análise de transações Hotmart, abandono e recuperação | `Orchestrator Argon` -> `gemini-3.8-flash` (P1) | Webhook Hotmart ou relatório de vendas |
