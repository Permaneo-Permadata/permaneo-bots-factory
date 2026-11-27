"""Script de consulta rápida de squads e bots disponíveis (Custo 0 Tokens - N0)."""

import json
from pathlib import Path


def inspecionar() -> None:
    registry_file = Path(__file__).resolve().parents[1] / "memories" / "bot_registry.json"
    if not registry_file.exists():
        print("Catálogo ainda não inicializado.")
        return

    with open(registry_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("\n=== SQUADS E BOTS DISPONÍVEIS NA FÁBRICA PERMANEO ===")
    for bid, info in data.get("bots", {}).items():
        print(f"• [{bid}] {info['name']}")
        print(f"  Motor: {info['engine']} | Criticidade: {info['criticality']} | Status: {info['status']}")
    print("===================================================\n")


if __name__ == "__main__":
    inspecionar()
