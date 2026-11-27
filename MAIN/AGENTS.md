# Catálogo de Sub-Bots e Squads Delegáveis — MAIN

O bot MAIN orquestra e delega atividades para os squads especializados descritos abaixo:

---

## 1. Squad de Dados (`BOT_DATA_SQUAD`)
Especializado no ciclo de vida de dados e infraestrutura analítica Permaneo:
- **Modelagem e Arquitetura:** Modelagem dimensional Star Schema, Data Vault, Kimball no BigQuery.
- **Engenharia de Dados:** Pipelines em Cloud Functions, Airflow e carregamento BigQuery.
- **Analytics Engineering:** Modelos dbt, testes de unicidade, schema e documentação.
- **Data Science & AI Engineering:** Feature engineering, embeddings e modelos preditivos via `iaops_nucleo`.

## 2. Squad Comercial (`BOT_COMERCIAL_SQUAD`)
Especializado em crescimento, conversão e retenção de receita:
- **Aquisição & SDR:** Qualificação automática de leads, roteamento de contatos e playbooks de vendas.
- **Sales Engineering:** Demonstração técnica, cálculo de ROI e propostas para clientes Permadata.
- **Inteligência Hotmart:** Acompanhamento de transações, conciliação e radar de churn.
- **Retenção & Suporte ao Aluno:** Acompanhamento de engajamento em cursos e prevenção de cancelamentos.

---

## 3. Protocolo de Despacho
O MAIN avalia a solicitação do usuário, identifica as competências exigidas e:
1. Se a demanda for coberta por um squad existente, gera a ordem de serviço em formato JSON e aciona o sub-bot.
2. Se a demanda for um domínio novo, aciona o `bot-factory` para instanciar um novo bot parametrizado no diretório raiz.
