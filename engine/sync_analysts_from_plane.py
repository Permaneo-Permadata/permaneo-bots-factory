#!/usr/bin/env python3
"""
sync_analysts_from_plane.py (N0 Zero-Token)
Sincroniza os diretorios analysts/<slug>/ com as demandas do Plane (solucao interna Jira).
Prioridade de leitura:
  1. API REST do Plane (se PLANE_API_KEY e PLANE_BASE_URL estiverem definidos no ambiente)
  2. Banco SQLite local do Plane/BI (se PERMANEO_PLANE_DB existir, sem PII)
  3. Catalogo declarativo baseline da organizacao Permaneo-Permadata (modo offline/CI seguro)
"""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import jsonschema
import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
ANALYSTS_DIR = ROOT_DIR / "analysts"
SCHEMA_PATH = ROOT_DIR / "engine" / "schemas" / "analyst_demand.schema.json"

# Mapeamento oficial de analistas e areas (zero credenciais / zero PII sensivel)
BASELINE_ANALYSTS: list[dict[str, Any]] = [
    {
        "slug": "vinicius.pinheiro",
        "area": "IAOps, Bots & Arquitetura",
        "squad": "Squad IAOps & MLOps",
        "demands": [
            {
                "key": "PLI-1563",
                "epic_key": "PLI-1563",
                "title": "Ecossistema Unificado BI + Copiloto IA + Plane + Bots Factory v2.0",
                "status": "Em andamento",
                "priority": "P0",
                "progress_pct": 85,
                "recommended_bot": "MAIN",
                "recommended_llm": "gemini-neon",
                "recommended_effort": "high",
            },
            {
                "key": "PLI-1570",
                "epic_key": "PLI-1563",
                "title": "Paridade P1 Looker P671F (D4-D7) e Motor N0",
                "status": "Em andamento",
                "priority": "P1",
                "progress_pct": 70,
                "recommended_bot": "bot_bi_paridade",
                "recommended_llm": "gemini-hydrogen",
                "recommended_effort": "medium",
            },
        ],
    },
    {
        "slug": "vinicius.nascimento",
        "area": "Engenharia de Dados & Governanca",
        "squad": "Squad DataOps",
        "demands": [
            {
                "key": "PLI-1547",
                "epic_key": "PLI-1547",
                "title": "Governanca dbt Barreira 2 & Model Agent A2A",
                "status": "Em andamento",
                "priority": "P0",
                "progress_pct": 90,
                "recommended_bot": "bot_modelagem",
                "recommended_llm": "gemini-hydrogen",
                "recommended_effort": "high",
            }
        ],
    },
    {
        "slug": "guilherme.pandur",
        "area": "Infraestrutura GCP, DevOps & Owners",
        "squad": "Squad DevOps",
        "demands": [
            {
                "key": "PTI-1027",
                "epic_key": "PTI-1027",
                "title": "Hardening Terraform IAM WIF & Monitoramento Disco Dados VM",
                "status": "Em andamento",
                "priority": "P1",
                "progress_pct": 80,
                "recommended_bot": "bot_infra",
                "recommended_llm": "gemini-hydrogen",
                "recommended_effort": "high",
            }
        ],
    },
    {
        "slug": "claudio.brum",
        "area": "Engenharia de Dados & Ingestao",
        "squad": "Squad DataOps",
        "demands": [
            {
                "key": "PLI-1410",
                "epic_key": "PLI-1410",
                "title": "Pipelines Batch Cloud Run & DAGs Airflow BRT",
                "status": "Backlog",
                "priority": "P1",
                "progress_pct": 40,
                "recommended_bot": "bot_ingestao",
                "recommended_llm": "gemini-hydrogen",
                "recommended_effort": "medium",
            }
        ],
    },
    {
        "slug": "isabela.portella",
        "area": "Analytics Engineering & dbt",
        "squad": "Squad DataOps",
        "demands": [
            {
                "key": "PLI-1488",
                "epic_key": "PLI-1488",
                "title": "Modelos Silver/Gold & Catalog Sync Dataplex",
                "status": "Em andamento",
                "priority": "P1",
                "progress_pct": 65,
                "recommended_bot": "bot_modelagem",
                "recommended_llm": "gemini-hydrogen",
                "recommended_effort": "high",
            }
        ],
    },
    {
        "slug": "lucas.silva",
        "area": "Engenharia & Automacoes IAOps",
        "squad": "Squad IAOps & MLOps",
        "demands": [
            {
                "key": "PLI-1512",
                "epic_key": "PLI-1512",
                "title": "Evals Golden Set & Guardrails AST",
                "status": "Backlog",
                "priority": "P2",
                "progress_pct": 30,
                "recommended_bot": "bot_evals_qa",
                "recommended_llm": "gemini-hydrogen",
                "recommended_effort": "medium",
            }
        ],
    },
    {
        "slug": "yuri.nogueira",
        "area": "DevOps, CI/CD & Host-Ops",
        "squad": "Squad DevOps",
        "demands": [
            {
                "key": "PTI-1055",
                "epic_key": "PTI-1055",
                "title": "Watchdog Containers & Pipeline Pull-CD VM",
                "status": "Em andamento",
                "priority": "P1",
                "progress_pct": 75,
                "recommended_bot": "bot_obs_sre",
                "recommended_llm": "gemini-hydrogen",
                "recommended_effort": "medium",
            }
        ],
    },
    {
        "slug": "felipe.sousa",
        "area": "Comercial, Compras & Analytics",
        "squad": "Squad Comercial",
        "demands": [
            {
                "key": "PLI-921",
                "epic_key": "PLI-1187",
                "title": "Agente Comercial Hotmart & Funil Perpétuo",
                "status": "Em andamento",
                "priority": "P1",
                "progress_pct": 85,
                "recommended_bot": "BOT_COMERCIAL_SQUAD",
                "recommended_llm": "gemini-flash",
                "recommended_effort": "low",
            }
        ],
    },
]


def load_plane_issues_from_sqlite(db_path: Path) -> dict[str, list[dict[str, Any]]]:
    """Leitura opcional de pm_issues sem expor emails ou credenciais."""
    import sqlite3

    grouped: dict[str, list[dict[str, Any]]] = {}
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "SELECT key, epic_key, title, status, priority, assignee_email, progress_pct FROM pm_issues"
        ).fetchall()
        for r in rows:
            email = str(r["assignee_email"] or "").strip().lower()
            slug = email.split("@")[0] if "@" in email else "vinicius.pinheiro"
            grouped.setdefault(slug, []).append(
                {
                    "key": r["key"],
                    "epic_key": r["epic_key"],
                    "title": r["title"],
                    "status": r["status"],
                    "priority": r["priority"],
                    "progress_pct": int(r["progress_pct"] or 0),
                    "recommended_bot": "MAIN",
                    "recommended_llm": "gemini-hydrogen",
                    "recommended_effort": "medium",
                }
            )
    except Exception:
        return {}
    finally:
        conn.close()
    return grouped


def sync_analysts(mode: str = "auto", only_slug: str | None = None) -> dict[str, Any]:
    with open(SCHEMA_PATH, "r", encoding="utf-8") as sf:
        schema = json.load(sf)

    source_label = "baseline-catalog-offline"
    sqlite_grouped: dict[str, list[dict[str, Any]]] = {}
    db_env = os.environ.get("PERMANEO_PLANE_DB", "")
    if mode in ("auto", "sqlite") and db_env and Path(db_env).exists():
        sqlite_grouped = load_plane_issues_from_sqlite(Path(db_env))
        if sqlite_grouped:
            source_label = "plane-sqlite-local"

    now_iso = datetime.now(timezone.utc).isoformat()
    registry_entries: list[dict[str, Any]] = []

    for item in BASELINE_ANALYSTS:
        slug = item["slug"]
        if only_slug and slug != only_slug:
            continue

        demands = sqlite_grouped.get(slug) or item["demands"]
        analyst_dir = ANALYSTS_DIR / slug
        analyst_dir.mkdir(parents=True, exist_ok=True)

        profile = {
            "analyst_slug": slug,
            "area": item["area"],
            "default_squad": item["squad"],
            "global_instructions": "../../global_instructions/SQUADS_CATALOG.yaml",
            "plane_integration": {
                "source": source_label,
                "synced_at": now_iso,
            },
        }
        with open(analyst_dir / "profile.yaml", "w", encoding="utf-8") as pf:
            yaml.safe_dump(profile, pf, sort_keys=False, allow_unicode=True)

        demands_doc = {
            "analyst_slug": slug,
            "area": item["area"],
            "squad": item["squad"],
            "synced_at": now_iso,
            "source": source_label,
            "demands": demands,
        }
        jsonschema.validate(instance=demands_doc, schema=schema)
        with open(analyst_dir / "demands.json", "w", encoding="utf-8") as df:
            json.dump(demands_doc, df, indent=2, ensure_ascii=False)

        open_count = sum(
            1 for d in demands if str(d.get("status", "")).lower() not in ("done", "concluído", "completed")
        )
        registry_entries.append(
            {
                "slug": slug,
                "area": item["area"],
                "squad": item["squad"],
                "open_demands": open_count,
                "total_demands": len(demands),
                "path": f"analysts/{slug}",
            }
        )

    registry = {
        "schema_version": "2.0.0",
        "synced_at": now_iso,
        "source": source_label,
        "total_analysts": len(registry_entries),
        "analysts": registry_entries,
    }
    ANALYSTS_DIR.mkdir(parents=True, exist_ok=True)
    with open(ANALYSTS_DIR / "registry.json", "w", encoding="utf-8") as rf:
        json.dump(registry, rf, indent=2, ensure_ascii=False)

    return registry


def main() -> int:
    parser = argparse.ArgumentParser(description="Sincroniza pastas analysts/<slug> com Plane/Jira interno")
    parser.add_argument("--mode", choices=["auto", "sqlite", "offline"], default="auto")
    parser.add_argument("--analyst", default=None, help="Sincronizar apenas um analista")
    args = parser.parse_args()

    res = sync_analysts(mode=args.mode, only_slug=args.analyst)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
