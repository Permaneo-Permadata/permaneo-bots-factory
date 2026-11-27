"""Script de validação e dry-run de queries BigQuery (Custo 0 Tokens - N0)."""

import sys


def dry_run_query(sql_query: str) -> None:
    # Simula validação sintática e de guardrails localmente
    sql_upper = sql_query.upper().strip()
    destrutivos = ["DROP TABLE", "DROP DATASET", "TRUNCATE TABLE", "DELETE FROM"]

    for d in destrutivos:
        if d in sql_upper:
            print(f"[BLOQUEIO] Comando destrutivo proibido detectado: {d}")
            sys.exit(1)

    print("✓ Query pré-validada localmente com sucesso (sem comandos destrutivos).")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python dry_run_bq.py '<sql_query>'")
        sys.exit(0)
    dry_run_query(" ".join(sys.argv[1:]))
