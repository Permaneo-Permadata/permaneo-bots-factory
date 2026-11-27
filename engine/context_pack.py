#!/usr/bin/env python3
"""
context_pack.py (N0 Zero-Token)
Compacta o estado dos squads, bots e demandas por analista em um resumo JSON ultra-enxuto
para reduzir o consumo de tokens quando um agente LLM (N1-N5) precisar tomar decisao.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT_DIR / "global_instructions" / "SQUADS_CATALOG.yaml"
REGISTRY_PATH = ROOT_DIR / "analysts" / "registry.json"
OUT_PATH = ROOT_DIR / "engine" / "context_pack.json"


def build_context_pack() -> dict[str, Any]:
    squads_summary: dict[str, Any] = {}
    if CATALOG_PATH.exists():
        with open(CATALOG_PATH, "r", encoding="utf-8") as f:
            cat = yaml.safe_load(f) or {}
        for sq_name, sq_body in (cat.get("squads") or {}).items():
            bots = sq_body.get("bots") or {}
            squads_summary[sq_name] = {
                "doc": sq_body.get("doc"),
                "bots_count": len(bots),
                "subagents_count": sum(len((b or {}).get("subagents") or []) for b in bots.values()),
            }

    analysts_summary: dict[str, Any] = {"total": 0, "analysts": []}
    if REGISTRY_PATH.exists():
        with open(REGISTRY_PATH, "r", encoding="utf-8") as rf:
            reg = json.load(rf)
        analysts_summary["total"] = reg.get("total_analysts", 0)
        analysts_summary["analysts"] = [
            {
                "slug": a["slug"],
                "squad": a["squad"],
                "open_demands": a["open_demands"],
            }
            for a in reg.get("analysts", [])
        ]

    pack = {
        "schema_version": "2.0.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "squads": squads_summary,
        "analysts": analysts_summary,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as of:
        json.dump(pack, of, indent=2, ensure_ascii=False)
    return pack


if __name__ == "__main__":
    result = build_context_pack()
    print(json.dumps(result, indent=2, ensure_ascii=False))
