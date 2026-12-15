#!/usr/bin/env python3
"""Script determinístico v3.0 de consulta de squads e bots disponíveis (Custo 0 Tokens - N0)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

DEFAULT_REGISTRY = Path(__file__).resolve().parents[1] / "memories" / "bot_registry.json"


def inspecionar(registry_file: Path | None = None, as_json: bool = False) -> dict:
    """Exibe os bots/squads ativos do catálogo incluindo motor, orquestrador e criticidade."""
    reg_path = registry_file or DEFAULT_REGISTRY
    if not reg_path.exists():
        print("Catálogo ainda não inicializado.")
        return {}

    with open(reg_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if as_json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return data

    version = data.get("version", "3.0.0")
    print(f"\n=== SQUADS E BOTS DISPONÍVEIS NA FÁBRICA PERMANEO (v{version}) ===")
    for bid, info in data.get("bots", {}).items():
        orch = info.get("orchestrator", "n/a")
        plane = info.get("plane", "hybrid")
        print(f"• [{bid}] {info['name']} (plane: {plane})")
        print(
            f"  Motor: {info['engine']} | Orquestrador: {orch} | "
            f"Criticidade: {info['criticality']} | Status: {info['status']}"
        )
    print("=================================================================\n")
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Inspeciona os bots e squads registrados no catálogo da fábrica (N0)."
    )
    parser.add_argument("--registry", dest="registry_opt", help="Caminho opcional do catálogo")
    parser.add_argument("--json", action="store_true", help="Imprime saída em JSON estruturado")
    args = parser.parse_args(argv)

    reg_path = Path(args.registry_opt) if args.registry_opt else None
    inspecionar(registry_file=reg_path, as_json=args.json)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
