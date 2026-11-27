#!/usr/bin/env python3
"""
calculate_cac_ltv.py
Script deterministico N0 (0-token) para calculo financeiro e metricas unit economics de clientes Permaneo.
"""

import json
import sys
from dataclasses import dataclass


@dataclass
class UnitEconomics:
    cac: float
    ltv: float
    ltv_cac_ratio: float
    payback_months: float
    health_status: str


def compute_metrics(
    marketing_sales_cost: float,
    new_customers: int,
    ticket_medio: float,
    gross_margin_percent: float,
    monthly_churn_rate: float,
) -> UnitEconomics:
    if new_customers <= 0:
        raise ValueError("Numero de novos clientes deve ser maior que zero")
    if monthly_churn_rate <= 0:
        raise ValueError("Taxa de churn deve ser maior que zero")

    cac = marketing_sales_cost / new_customers
    customer_lifespan_months = 1.0 / monthly_churn_rate
    gross_margin = gross_margin_percent / 100.0 if gross_margin_percent > 1.0 else gross_margin_percent
    ltv = ticket_medio * gross_margin * customer_lifespan_months
    ltv_cac = ltv / cac if cac > 0 else 0.0

    monthly_gross_profit_per_customer = ticket_medio * gross_margin
    payback = cac / monthly_gross_profit_per_customer if monthly_gross_profit_per_customer > 0 else 999.0

    if ltv_cac >= 3.0 and payback <= 12.0:
        status = "HEALTHY"
    elif ltv_cac >= 2.0:
        status = "ACCEPTABLE"
    else:
        status = "RISKY_OR_CRITICAL"

    return UnitEconomics(
        cac=round(cac, 2),
        ltv=round(ltv, 2),
        ltv_cac_ratio=round(ltv_cac, 2),
        payback_months=round(payback, 1),
        health_status=status,
    )


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        res = compute_metrics(
            marketing_sales_cost=30000.0,
            new_customers=10,
            ticket_medio=4500.0,
            gross_margin_percent=0.75,
            monthly_churn_rate=0.03,
        )
        print(json.dumps(res.__dict__, indent=2))
        return

    print("Uso: calculate_cac_ltv.py --demo")


if __name__ == "__main__":
    main()
