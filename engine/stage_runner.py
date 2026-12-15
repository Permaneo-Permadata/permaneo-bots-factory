#!/usr/bin/env python3
"""
stage_runner.py (N0 Zero-Token Parallel Wave Runner v3.0)
Executa as etapas deterministicas declaradas em engine/pipeline_stages.yaml agrupadas por
ondas concorrentes (ThreadPoolExecutor), medindo duration_ms e wall_clock_ms, e gera um
decision_packet.json validado contra schema para tomada de decisao.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import jsonschema
import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
STAGES_CFG = ROOT_DIR / "engine" / "pipeline_stages.yaml"
SCHEMA_PATH = ROOT_DIR / "engine" / "schemas" / "decision_packet.schema.json"
DEFAULT_OUT = ROOT_DIR / "engine" / "decision_packet.json"


def _execute_stage(stage: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any] | None]:
    sid = stage["id"]
    wave_num = int(stage.get("wave", 1))
    executor = stage.get("executor", "N0")
    timeout_sec = int(stage.get("timeout_seconds", 60))

    t0 = time.perf_counter()
    try:
        proc = subprocess.run(
            stage["command"],
            cwd=str(ROOT_DIR),
            capture_output=True,
            text=True,
            timeout=timeout_sec,
            check=False,
        )
        dur_ms = round((time.perf_counter() - t0) * 1000, 2)
        returncode = proc.returncode
        raw_err = proc.stderr or proc.stdout or "Exit code != 0"
    except subprocess.TimeoutExpired:
        dur_ms = round((time.perf_counter() - t0) * 1000, 2)
        returncode = -1
        raw_err = f"Timeout expired after {timeout_sec}s"

    if returncode == 0:
        return (
            {
                "id": sid,
                "wave": wave_num,
                "status": "PASS",
                "executor": executor,
                "duration_ms": dur_ms,
            },
            None,
        )

    fail_cfg = stage.get("decision_on_fail", {})
    fail_escalation = {
        "bot": fail_cfg.get("target_bot", "MAIN"),
        "subagent": fail_cfg.get("subagent", "none"),
        "llm": fail_cfg.get("llm", "gemini-4-hydrogen"),
        "effort": fail_cfg.get("effort", "medium"),
    }
    return (
        {
            "id": sid,
            "wave": wave_num,
            "status": "FAIL",
            "executor": executor,
            "duration_ms": dur_ms,
            "error_snippet": raw_err.strip()[-400:],
        },
        fail_escalation,
    )


def run_stages(
    config_path: Path = STAGES_CFG,
    out_path: Path = DEFAULT_OUT,
    analyst_slug: str = "global",
    skip_ids: set[str] | None = None,
) -> dict[str, Any]:
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    all_stages: list[dict[str, Any]] = cfg.get("stages", [])
    skip_set = skip_ids or set()

    waves_map: dict[int, list[dict[str, Any]]] = {}
    for stage in all_stages:
        w_num = int(stage.get("wave", 1))
        waves_map.setdefault(w_num, []).append(stage)

    sorted_waves = sorted(waves_map.keys())
    results_by_id: dict[str, dict[str, Any]] = {}
    escalation = {
        "bot": "MAIN",
        "subagent": "none",
        "llm": "orchestrator-gemini-4-neon",
        "effort": "high",
    }

    wall_t0 = time.perf_counter()

    for w_num in sorted_waves:
        wave_stages = waves_map[w_num]
        runnable: list[dict[str, Any]] = []
        for stage in wave_stages:
            sid = stage["id"]
            if sid in skip_set:
                results_by_id[sid] = {
                    "id": sid,
                    "wave": w_num,
                    "status": "SKIPPED",
                    "executor": stage.get("executor", "N0"),
                    "duration_ms": 0.0,
                }
            else:
                runnable.append(stage)

        if runnable:
            with ThreadPoolExecutor(max_workers=len(runnable)) as pool:
                futures = [pool.submit(_execute_stage, st) for st in runnable]
                for fut in futures:
                    res, fail_esc = fut.result()
                    results_by_id[res["id"]] = res
                    if fail_esc is not None:
                        escalation = fail_esc

    wall_clock_ms = round((time.perf_counter() - wall_t0) * 1000, 2)

    stages_results = [results_by_id[st["id"]] for st in all_stages]
    passed = sum(1 for s in stages_results if s["status"] == "PASS")
    failed = sum(1 for s in stages_results if s["status"] == "FAIL")
    total_ms = round(sum(float(s["duration_ms"]) for s in stages_results), 2)

    n0_count = sum(1 for s in stages_results if s["executor"] == "N0")
    total_exec = max(1, len(stages_results))
    n0_pct = round((n0_count / total_exec) * 100.0, 1)

    if failed == 0:
        decision = "PROSSEGUIR"
        escalation = {
            "bot": "MAIN",
            "subagent": "none",
            "llm": "local-python",
            "effort": "none",
        }
    elif failed == 1:
        decision = "CORRIGIR"
    else:
        decision = "ESCALAR"

    packet: dict[str, Any] = {
        "schema_version": "2.0.0",
        "engine_version": "3.0.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "analyst_slug": analyst_slug,
        "recommended_decision": decision,
        "n0_autonomy_pct": n0_pct,
        "summary": {
            "total_stages": len(stages_results),
            "passed": passed,
            "failed": failed,
            "duration_ms": total_ms,
            "wall_clock_ms": wall_clock_ms,
            "waves_executed": len(sorted_waves),
        },
        "stages": stages_results,
        "escalation_target": escalation,
    }

    with open(SCHEMA_PATH, "r", encoding="utf-8") as sf:
        schema = json.load(sf)
    jsonschema.validate(instance=packet, schema=schema)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(packet, indent=2, ensure_ascii=False)
    out_path.write_text(serialized + "\n", encoding="utf-8")

    return packet


def main() -> int:
    parser = argparse.ArgumentParser(description="Permaneo v3.0 N0 Parallel Wave Stage Runner")
    parser.add_argument("--analyst", default="global", help="Slug do analista")
    parser.add_argument(
        "--out",
        default=str(DEFAULT_OUT),
        help="Caminho do decision_packet.json",
    )
    parser.add_argument("--skip", nargs="*", default=[], help="IDs de stages a pular")
    args = parser.parse_args()

    packet = run_stages(
        out_path=Path(args.out),
        analyst_slug=args.analyst,
        skip_ids=set(args.skip),
    )
    print(json.dumps(packet, indent=2, ensure_ascii=False))
    return 0 if packet["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
