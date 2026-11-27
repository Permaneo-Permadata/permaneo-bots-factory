# SKILL: hotmart-analyzer

## Descrição
Monitora e sumariza métricas de conversão de checkout, taxas de reembolso e abandono de carrinho na plataforma Hotmart.

## Gatilhos
- Importação de relatórios Hotmart (.csv/.json).
- Verificação diária/semanal de GMV e taxa de aprovação.

## Procedimento
1. Executar script N0 para parse do relatório e agregação de transações.
2. Identificar principais motivos de recusa ou abandono.
3. Se taxa de recusa > 15%, acionar alerta crítico para o time comercial.
