#!/usr/bin/env python3
"""
context_pack.py (N0 Zero-Token Context Packager v3.0)
Compacta o estado dos squads, bots, analistas e camadas Dual-Plane v3.0 em um resumo JSON
ultra-enxuto para reduzir o consumo de tokens na tomada de decisao agêntica.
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


def build_dual_plane_summary() -> dict[str, Any]:
    return {
        "architecture": "v3.0-dual-plane",
        "anti_over_orchestration": {
            "enabled": True,
            "max_slice_tokens": 900,
            "direct_bypass_rule": "files_changed<=1 and single_squad and not force_regulated",
        },
        "control_plane": {
            "Neon": {
                "plane_id": "control_l0_neon",
                "model": "orchestrator-gemini-4-neon",
                "efforts": ["high", "extra"],
                "focus": "Blueprint 7 Ambientes, epicos multi-squad (>=3) e seguranca critica",
            },
            "Carbon": {
                "plane_id": "control_l1_carbon",
                "model": "orchestrator-gemini-4-carbon",
                "efforts": ["medium", "high"],
                "focus": "Engenharia multi-arquivo DevOps/DataOps/IAOps, refactor e Join Gate QA",
            },
            "Argon": {
                "plane_id": "control_l2_argon",
                "model": "orchestrator-gemini-4-argon",
                "efforts": ["low", "medium"],
                "focus": "Comercial, ITSM, sync Plane/Jira, copy e demandas taticas simples",
            },
        },
        "execution_plane": {
            "local-python": {
                "tier": "N0",
                "efforts": ["none"],
                "focus": "Scripts deterministicos 0-token, lint, schemas, dry-run e metricas",
            },
            "gemini-3.8-flash": {
                "tier": "FastWorker",
                "antigravity_subagents": ["flash_lite", "flash"],
                "efforts": ["low", "medium"],
                "focus": "Execucao direta single-file, copy comercial, triagem e sync leve",
            },
            "gemini-4-hydrogen": {
                "tier": "DeepWorker",
                "antigravity_subagents": ["inherit"],
                "efforts": ["medium", "high"],
                "focus": "Engenharia profunda Terraform, dbt/BigQuery, RAG, codigo e evals",
            },
        },
    }


def build_context_pack() -> dict[str, Any]:
    squads_summary: dict[str, Any] = {}
    if CATALOG_PATH.exists():
        with open(CATALOG_PATH, "r", encoding="utf-8") as f:
            cat = yaml.safe_load(f) or {}
        for sq_name, sq_body in (cat.get("squads") or {}).items():
            bots = sq_body.get("bots") or {}
            sub_total = sum(len((b or {}).get("subagents") or []) for b in bots.values())
            squads_summary[sq_name] = {
                "doc": sq_body.get("doc"),
                "bots_count": len(bots),
                "subagents_count": sub_total,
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

    pack: dict[str, Any] = {
        "schema_version": "2.0.0",
        "engine_version": "3.0.0",
        "orchestrator_architecture": "v3.0-dual-plane",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dual_plane_routing": build_dual_plane_summary(),
        "squads": squads_summary,
        "analysts": analysts_summary,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(pack, indent=2, ensure_ascii=False)
    OUT_PATH.write_text(serialized + "\n", encoding="utf-8")
    return pack


if __name__ == "__main__":
    result = build_context_pack()
    print(json.dumps(result, indent=2, ensure_ascii=False))
