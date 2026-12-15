---
name: terraform-guardrail
description: Valida módulos Terraform, Cloud Run, IAM least privilege e POL-SEGREDOS antes de aplicar mudanças de infraestrutura.
---

# Skill: Terraform Guardrail (`bot_infra` + `bot_sec_gov`)

## Quando usar
- Revisar, gerar ou alterar módulos Terraform, regras de firewall, IAM e Workload Identity Federation.

## Fluxo obrigatório
1. Rodar `scripts/validate_iac_guardrails.py` (`N0`) sobre o código IaC proposto.
2. Bloquear qualquer ocorrência de `roles/owner`, `0.0.0.0/0`, segredos hardcoded ou ausência de `labels`/`tags`.
3. Exigir `terraform plan` revisado antes de qualquer aplicação em `staging` ou `prod`.
