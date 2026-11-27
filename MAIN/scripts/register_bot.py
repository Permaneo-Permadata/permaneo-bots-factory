"""Script determinístico para registro de bots no catálogo (Custo 0 Tokens - N0)."""

import json
import sys
from pathlib import Path


def registrar_bot(bot_dir: str, name: str, engine: str, criticality: str) -> None:
    raiz = Path(__file__).resolve().parents[2]
    registry_file = Path(__file__).resolve().parents[1] / "memories" / "bot_registry.json"

    if not registry_file.exists():
        data = {"version": "1.0.0", "bots": {}}
    else:
        with open(registry_file, "r", encoding="utf-8") as f:
            data = json.load(f)

    bot_path = raiz / bot_dir
    if not bot_path.exists():
        print(f"Erro: diretório {bot_path} não existe.")
        sys.exit(1)

    data["bots"][bot_dir] = {
        "name": name,
        "path": bot_dir,
        "engine": engine,
        "criticality": criticality,
        "status": "active",
    }

    with open(registry_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"✓ Bot '{bot_dir}' registrado com sucesso no catálogo com motor {engine} ({criticality}).")


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Uso: python register_bot.py <bot_dir> <name> <engine> <criticality>")
        sys.exit(1)
    registrar_bot(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
