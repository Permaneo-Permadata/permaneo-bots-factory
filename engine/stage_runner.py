#!/usr/bin/env python3
"""
stage_runner.py (N0 Zero-Token)
Executa todas as etapas deterministicas declaradas em engine/pipeline_stages.yaml
e gera um decision_packet.json validado contra schema para o BOT MAIN / Squads decidirem.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import jsonschema
import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
STAGES_CFG = ROOT_DIR / "engine" / "pipeline_stages.yaml"
SCHEMA_PATH = ROOT_DIR / "engine" / "schemas" / "decision_packet.schema.json"
DEFAULT_OUT = ROOT_DIR / "engine" / "decision_packet.json"


def run_stages(
    config_path: Path = STAGES_CFG,
    out_path: Path = DEFAULT_OUT,
    analyst_slug: str = "global",
    skip_ids: set[str] | None = None,
) -> dict[str, Any]:
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    stages_results: list[dict[str, Any]] = []
    passed = 0
    failed = 0
    total_ms = 0.0
    escalation = {"bot": "MAIN", "subagent": "none", "llm": "gemini-neon", "effort": "high"}
    skip_ids = skip_ids or set()

    for stage in cfg.get("stages", []):
        sid = stage["id"]
        if sid in skip_ids:
            stages_results.append(
                {
                    "id": sid,
                    "status": "SKIPPED",
                    "executor": stage.get("executor", "N0"),
                    "duration_ms": 0.0,
                }
            )
            continue

        t0 = time.perf_counter()
        proc = subprocess.run(
            stage["command"],
            cwd=str(ROOT_DIR),
            capture_output=True,
            text=True,
            timeout=stage.get("timeout_seconds", 60),
            check=False,
        )
        dur_ms = round((time.perf_counter() - t0) * 1000, 2)
        total_ms += dur_ms

        if proc.returncode == 0:
            passed += 1
            stages_results.append(
                {
                    "id": sid,
                    "status": "PASS",
                    "executor": stage.get("executor", "N0"),
                    "duration_ms": dur_ms,
                }
            )
        else:
            failed += 1
            snippet = (proc.stderr or proc.stdout or "Exit code != 0").strip()[-400:]
            stages_results.append(
                {
                    "id": sid,
                    "status": "FAIL",
                    "executor": stage.get("executor", "N0"),
                    "duration_ms": dur_ms,
                    "error_snippet": snippet,
                }
            )
            fail_cfg = stage.get("decision_on_fail", {})
            escalation = {
                "bot": fail_cfg.get("target_bot", "MAIN"),
                "subagent": fail_cfg.get("subagent", "none"),
                "llm": fail_cfg.get("llm", "gemini-hydrogen"),
                "effort": fail_cfg.get("effort", "medium"),
            }

    n0_count = sum(1 for s in stages_results if s["executor"] == "N0")
    total_exec = max(1, len(stages_results))
    n0_pct = round((n0_count / total_exec) * 100.0, 1)

    if failed == 0:
        decision = "PROSSEGUIR"
        escalation = {"bot": "MAIN", "subagent": "none", "llm": "local-python", "effort": "none"}
    elif failed == 1:
        decision = "CORRIGIR"
    else:
        decision = "ESCALAR"

    packet: dict[str, Any] = {
        "schema_version": "2.0.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "analyst_slug": analyst_slug,
        "recommended_decision": decision,
        "n0_autonomy_pct": n0_pct,
        "summary": {
            "total_stages": len(stages_results),
            "passed": passed,
            "failed": failed,
            "duration_ms": round(total_ms, 2),
        },
        "stages": stages_results,
        "escalation_target": escalation,
    }

    with open(SCHEMA_PATH, "r", encoding="utf-8") as sf:
        schema = json.load(sf)
    jsonschema.validate(instance=packet, schema=schema)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as of:
        json.dump(packet, of, indent=2, ensure_ascii=False)

    return packet


def main() -> int:
    parser = argparse.ArgumentParser(description="Permaneo v2.0 N0 Stage Runner")
    parser.add_argument("--analyst", default="global", help="Slug do analista")
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="Caminho do decision_packet.json")
    parser.add_argument("--skip", nargs="*", default=[], help="IDs de stages a pular")
    args = parser.parse_args()

    packet = run_stages(out_path=Path(args.out), analyst_slug=args.analyst, skip_ids=set(args.skip))
    print(json.dumps(packet, indent=2, ensure_ascii=False))
    return 0 if packet["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
