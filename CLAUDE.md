# Instruções de Projeto - Permaneo Bots Factory

## Diretrizes de Governança e Engenharia
1. **Modelos Autorizados:** Apenas a família Google Gemini autorizada na assinatura (`gemini-flash`, `gemini-hydrogen`, `gemini-neon`) e scripts locais N0 (`local-python`).
2. **Calibração de Effort:** Sempre respeitar os perfis de hiperparâmetros declarados em `MAIN/routing/hyperparameter_profiles.yaml`.
3. **Zero Credenciais (`POL-SEGREDOS`):** Nenhum arquivo `.env` ou chaves de serviço de nuvem podem ser comitados.
4. **Verificação Pré-Commit:** Todo bot novo deve ter seu `bot.yaml`, `SOUL.md` e `AGENTS.md` validados pela suíte `pytest tests/`.
