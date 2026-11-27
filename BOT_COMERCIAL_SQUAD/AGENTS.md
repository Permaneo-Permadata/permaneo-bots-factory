# AGENTES DO BOT_COMERCIAL_SQUAD

| Agente | Responsabilidade | Perfil LLM | Gatilho de Entrada |
|---|---|---|---|
| `agent_acquisicao` | Triagem de inbound, copy para outbound e nutrição de leads | P2 (`gemini-flash` low effort) | Novo lead gerado ou lista fria |
| `agent_retencao_churn` | Prevenção de evasão, reengajamento e NPS tracking | P3 (`gemini-hydrogen` medium effort) | Sinal de inatividade ou pedido de cancelamento |
| `agent_sales_engineer` | Elaboração de propostas sob medida e demonstrações técnicas | P3 (`gemini-hydrogen` medium effort) | Reunião comercial agendada |
| `agent_hotmart_front` | Análise de transações Hotmart, abandono e recuperação | P1 (`gemini-flash` minimal effort) | Webhook Hotmart ou relatório de vendas |
