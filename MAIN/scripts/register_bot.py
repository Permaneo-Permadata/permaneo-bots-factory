#!/usr/bin/env python3
"""Script determinístico v3.0 para registro de bots no catálogo (Custo 0 Tokens - N0)."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_REGISTRY = Path(__file__).resolve().parents[1] / "memories" / "bot_registry.json"


def inferir_orquestrador(engine: str, criticality: str) -> str:
    """Infere o orquestrador Dual-Plane padrão quando omitido em chamadas legadas."""
    if engine.startswith("orchestrator-"):
        return engine
    if criticality == "N5" or engine in {"gemini-neon", "gemini-4-neon"}:
        return "orchestrator-gemini-4-neon"
    if criticality in {"N3", "N4"} or engine in {
        "gemini-4-hydrogen",
        "gemini-hydrogen",
        "gemini-4-carbon",
    }:
        return "orchestrator-gemini-4-carbon"
    return "orchestrator-gemini-4-argon"


def registrar_bot(
    bot_dir: str,
    name: str,
    engine: str,
    criticality: str,
    orchestrator: str | None = None,
    plane: str | None = None,
    registry_file: Path | None = None,
    root_dir: Path | None = None,
) -> dict[str, str]:
    """Registra ou atualiza um bot no catálogo JSON v3.0."""
    raiz = root_dir or DEFAULT_ROOT
    reg_path = registry_file or DEFAULT_REGISTRY

    if not reg_path.exists():
        data: dict = {"version": "3.0.0", "bots": {}}
    else:
        with open(reg_path, "r", encoding="utf-8") as f:
            data = json.load(f)

    bot_path = raiz / bot_dir
    if not bot_path.exists():
        print(f"Erro: diretório {bot_path} não existe.")
        sys.exit(1)

    resolved_orch = orchestrator or inferir_orquestrador(engine, criticality)
    resolved_plane = plane or ("control" if engine.startswith("orchestrator-") else "hybrid")

    entry = {
        "name": name,
        "path": bot_dir,
        "plane": resolved_plane,
        "engine": engine,
        "orchestrator": resolved_orch,
        "criticality": criticality,
        "status": "active",
    }
    data["version"] = data.get("version", "3.0.0")
    data["last_updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    data.setdefault("bots", {})[bot_dir] = entry

    reg_path.parent.mkdir(parents=True, exist_ok=True)
    with open(reg_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(
        f"✓ Bot '{bot_dir}' registrado com motor {engine}, "
        f"orquestrador {resolved_orch} ({criticality})."
    )
    return entry


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Registra um bot/squad no catálogo MAIN/memories/bot_registry.json (N0)."
    )
    parser.add_argument("pos_bot_dir", nargs="?", help="ID/diretório do bot (modo posicional)")
    parser.add_argument("pos_name", nargs="?", help="Nome de exibição do bot (modo posicional)")
    parser.add_argument("pos_engine", nargs="?", help="Motor principal do bot (modo posicional)")
    parser.add_argument("pos_criticality", nargs="?", help="Nível N0..N5 (modo posicional)")
    parser.add_argument("pos_orchestrator", nargs="?", help="Orquestrador (modo posicional)")

    parser.add_argument("--bot-id", "--bot-dir", dest="bot_id_opt", help="ID/diretório do bot")
    parser.add_argument("--name", dest="name_opt", help="Nome do bot (ou ID se --bot-id omitido)")
    parser.add_argument("--engine", dest="engine_opt", help="Motor principal do bot")
    parser.add_argument("--criticality", dest="criticality_opt", help="Criticidade (N0..N5)")
    parser.add_argument(
        "--orchestrator",
        dest="orchestrator_opt",
        help="Orquestrador vinculado (orchestrator-gemini-4-{argon,carbon,neon})",
    )
    parser.add_argument("--plane", dest="plane_opt", help="Plano (control, execution, hybrid)")
    parser.add_argument("--registry", dest="registry_opt", help="Caminho opcional do catálogo")
    parser.add_argument("--root-dir", dest="root_opt", help="Diretório raiz opcional da fábrica")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    bot_dir = args.bot_id_opt or args.pos_bot_dir or args.name_opt
    name = args.name_opt or args.pos_name or bot_dir
    engine = args.engine_opt or args.pos_engine
    criticality = args.criticality_opt or args.pos_criticality
    orchestrator = args.orchestrator_opt or args.pos_orchestrator

    if not (bot_dir and name and engine and criticality):
        parser.print_usage(sys.stderr)
        print(
            "Uso: python register_bot.py --bot-id <ID> --name <NOME> "
            "--engine <ENGINE> --criticality <N0..N5> [--orchestrator <ORCH>]\n"
            "  ou: python register_bot.py <bot_dir> <name> <engine> <criticality> [orchestrator]",
            file=sys.stderr,
        )
        return 1

    reg_path = Path(args.registry_opt) if args.registry_opt else None
    root_path = Path(args.root_opt) if args.root_opt else None
    registrar_bot(
        bot_dir=bot_dir,
        name=name,
        engine=engine,
        criticality=criticality,
        orchestrator=orchestrator,
        plane=args.plane_opt,
        registry_file=reg_path,
        root_dir=root_path,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
