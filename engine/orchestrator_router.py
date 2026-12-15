#!/usr/bin/env python3
"""
orchestrator_router.py (N0 Zero-Token Task Slicer & Context Compiler v3.0)
Classifica demandas deterministicamente em N0, aplica Anti-Over-Orchestration Bypass,
seleciona o Control Plane (Neon/Carbon/Argon) ou Execution Plane direto, monta ondas DAG
paralelas e compila fatias enxutas de contexto (<= 900 tokens) com prefixo imutavel.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent

MONOLITHIC_BASELINE_TOKENS_PER_AGENT = 12_000
MAX_SLICE_TOKENS = 900

IMMUTABLE_GOVERNANCE_PREFIX = (
    "PERMANEO_OS_V3_IMMUTABLE_PREFIX|N0_FIRST=true|POL_SEGREDOS=strict|"
    "ZERO_FULL_TRANSCRIPT=true|MAX_SLICE_TOKENS=900|SCHEMA=2.0.0"
)
IMMUTABLE_PREFIX_HASH = hashlib.sha256(
    IMMUTABLE_GOVERNANCE_PREFIX.encode("utf-8")
).hexdigest()[:16]

SQUAD_ORDER: tuple[str, ...] = (
    "BOT_DEVOPS_SQUAD",
    "BOT_DATA_SQUAD",
    "BOT_IAOPS_SQUAD",
    "BOT_COMERCIAL_SQUAD",
)

SQUAD_KEYWORDS: dict[str, tuple[str, ...]] = {
    "BOT_DEVOPS_SQUAD": (
        "devops",
        "terraform",
        "iac",
        "gcp",
        "cloud run",
        "docker",
        "dockerfile",
        "container",
        "containers",
        "vm",
        "vms",
        "hostops",
        "ci/cd",
        "cicd",
        "github actions",
        "deploy",
        "rollback",
        "iam",
        "wif",
        "secret",
        "secrets",
        "firewall",
        "ingress",
        "nginx",
        "proxy",
        "sre",
        "prometheus",
        "grafana",
        "watchdog",
        "infra",
        "infraestrutura",
        "kubernetes",
        "k8s",
    ),
    "BOT_DATA_SQUAD": (
        "dataops",
        "dbt",
        "bigquery",
        "bq",
        "sql",
        "airflow",
        "dag",
        "dags",
        "ingestao",
        "batch",
        "streaming",
        "webhook",
        "webhooks",
        "backfill",
        "silver",
        "gold",
        "bronze",
        "medallion",
        "dataplex",
        "lineage",
        "looker",
        "bi",
        "paridade",
        "dashboard",
        "dashboards",
        "etl",
        "elt",
        "warehouse",
        "lakehouse",
        "parquet",
        "pipeline de dados",
        "engenharia de dados",
        "modelo de dados",
        "qualidade de dados",
        "star schema",
        "dataset",
        "datasets",
    ),
    "BOT_IAOPS_SQUAD": (
        "iaops",
        "mlops",
        "llm",
        "llms",
        "prompt",
        "prompts",
        "rag",
        "agent",
        "agents",
        "agente",
        "agentes",
        "subagent",
        "subagents",
        "subagente",
        "subagentes",
        "eval",
        "evals",
        "golden set",
        "guardrail",
        "guardrails",
        "ast",
        "redteam",
        "drift",
        "finops",
        "token",
        "tokens",
        "router",
        "roteamento",
        "gemini",
        "embedding",
        "embeddings",
        "vetorial",
        "itsm",
        "jira",
        "plane",
        "confluence",
        "handoff",
        "copiloto",
        "ia",
    ),
    "BOT_COMERCIAL_SQUAD": (
        "comercial",
        "vendas",
        "sales",
        "hotmart",
        "funil",
        "perpetuo",
        "cac",
        "ltv",
        "payback",
        "roas",
        "copy",
        "copywriting",
        "lead",
        "leads",
        "crm",
        "checkout",
        "carrinho",
        "oferta",
        "campanha",
        "campanhas",
        "ads",
        "trafego",
        "lancamento",
        "upsell",
        "downsell",
        "churn",
        "retencao",
        "pricing",
        "prospeccao",
        "conversao",
    ),
}

ANALYST_DEFAULT_SQUAD: dict[str, str] = {
    "guilherme.pandur": "BOT_DEVOPS_SQUAD",
    "yuri.nogueira": "BOT_DEVOPS_SQUAD",
    "vinicius.nascimento": "BOT_DATA_SQUAD",
    "claudio.brum": "BOT_DATA_SQUAD",
    "isabela.portella": "BOT_DATA_SQUAD",
    "vinicius.pinheiro": "BOT_IAOPS_SQUAD",
    "lucas.silva": "BOT_IAOPS_SQUAD",
    "felipe.sousa": "BOT_COMERCIAL_SQUAD",
}

SQUAD_PREFLIGHT_SCRIPTS: dict[str, tuple[str, str]] = {
    "BOT_DEVOPS_SQUAD": (
        "validate_iac_guardrails.py",
        "BOT_DEVOPS_SQUAD/scripts/validate_iac_guardrails.py",
    ),
    "BOT_DATA_SQUAD": (
        "dry_run_bq.py",
        "BOT_DATA_SQUAD/scripts/dry_run_bq.py",
    ),
    "BOT_IAOPS_SQUAD": (
        "audit_token_budget.py",
        "BOT_IAOPS_SQUAD/scripts/audit_token_budget.py",
    ),
    "BOT_COMERCIAL_SQUAD": (
        "calculate_cac_ltv.py",
        "BOT_COMERCIAL_SQUAD/scripts/calculate_cac_ltv.py",
    ),
}

SQUAD_ALLOWED_POINTERS: dict[str, tuple[str, ...]] = {
    "BOT_DEVOPS_SQUAD": (
        "BOT_DEVOPS_SQUAD/bot.yaml",
        "BOT_DEVOPS_SQUAD/AGENTS.md",
        "BOT_DEVOPS_SQUAD/scripts/validate_iac_guardrails.py",
    ),
    "BOT_DATA_SQUAD": (
        "BOT_DATA_SQUAD/bot.yaml",
        "BOT_DATA_SQUAD/AGENTS.md",
        "BOT_DATA_SQUAD/scripts/dry_run_bq.py",
        "BOT_DATA_SQUAD/memories/catalog_cache.json",
    ),
    "BOT_IAOPS_SQUAD": (
        "BOT_IAOPS_SQUAD/bot.yaml",
        "BOT_IAOPS_SQUAD/AGENTS.md",
        "BOT_IAOPS_SQUAD/scripts/audit_token_budget.py",
    ),
    "BOT_COMERCIAL_SQUAD": (
        "BOT_COMERCIAL_SQUAD/bot.yaml",
        "BOT_COMERCIAL_SQUAD/AGENTS.md",
        "BOT_COMERCIAL_SQUAD/scripts/calculate_cac_ltv.py",
        "BOT_COMERCIAL_SQUAD/auxiliary/pricing_tables.json",
    ),
}

CRITICAL_OR_ARCH_TERMS: tuple[str, ...] = (
    "arquitetura",
    "architecture",
    "epico",
    "epic",
    "rebuild",
    "novo projeto",
    "blueprint",
    "7 ambientes",
    "sete ambientes",
    "producao critica",
    "critical prod",
    "seguranca critica",
    "critical security",
    "iam",
    "wif",
    "lgpd",
    "secret leak",
    "vazamento",
    "breaking change",
    "migracao global",
    "multi-squad",
    "multi squad",
)

L0_NEON_TERMS: tuple[str, ...] = (
    "novo projeto",
    "epico",
    "epic",
    "blueprint",
    "7 ambientes",
    "sete ambientes",
    "rebuild",
    "arquitetura global",
    "seguranca critica",
    "critical security",
    "iam",
    "wif",
    "lgpd",
    "secret leak",
    "vazamento",
    "producao critica",
    "multi-squad",
    "multi squad",
)

L2_ARGON_TERMS: tuple[str, ...] = (
    "comercial",
    "hotmart",
    "copy",
    "copywriting",
    "funil",
    "itsm",
    "jira",
    "plane",
    "sync",
    "sincronizar",
    "sincronizacao",
    "handoff",
    "tatico",
    "card",
    "cards",
)

HEAVY_ENGINEERING_TERMS: tuple[str, ...] = (
    "terraform",
    "iac",
    "dbt",
    "bigquery",
    "airflow",
    "rag",
    "refactor",
    "refatorar",
    "refatoracao",
    "migracao",
    "evals",
    "guardrail",
    "guardrails",
    "docker",
    "kubernetes",
    "qa",
)

DETERMINISTIC_TERMS: tuple[str, ...] = (
    "deterministico",
    "deterministic",
    "calculo",
    "calcular",
    "compute",
    "cac",
    "ltv",
    "payback",
    "lint",
    "ruff",
    "schema",
    "jsonschema",
    "dry run",
    "dry-run",
    "dry_run",
    "validar",
    "validacao",
    "hash",
    "regex",
)

GENERATIVE_OVERRIDE_TERMS: tuple[str, ...] = (
    "copy",
    "copywriting",
    "redigir",
    "reescrever",
    "criar prompt",
    "estrategia",
    "proposta comercial",
)


def _normalize(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def _has_term(norm_text: str, term: str) -> bool:
    pattern = rf"\b{re.escape(term)}\b"
    return re.search(pattern, norm_text) is not None


def _has_any(norm_text: str, terms: tuple[str, ...]) -> bool:
    return any(_has_term(norm_text, term) for term in terms)


def classify_squads(demand_text: str, analyst_slug: str = "global") -> list[str]:
    norm_text = _normalize(demand_text)
    if _has_any(norm_text, ("todas as squads", "multi-squad", "multi squad", "4 squads")):
        return list(SQUAD_ORDER)

    matched: list[str] = []
    for squad_id in SQUAD_ORDER:
        if _has_any(norm_text, SQUAD_KEYWORDS[squad_id]):
            matched.append(squad_id)

    if not matched:
        fallback = ANALYST_DEFAULT_SQUAD.get(analyst_slug.strip().lower(), "BOT_IAOPS_SQUAD")
        matched.append(fallback)

    return matched


def _is_deterministic_n0_task(norm_text: str) -> bool:
    if _has_any(norm_text, GENERATIVE_OVERRIDE_TERMS):
        return False
    return _has_any(norm_text, DETERMINISTIC_TERMS)


def _build_worker_spec(
    squad_id: str,
    norm_text: str,
    bypass_orchestrator: bool,
    is_deterministic: bool,
    files_changed: int,
    force_regulated: bool,
) -> dict[str, Any]:
    if bypass_orchestrator:
        if is_deterministic:
            return {
                "squad": squad_id,
                "target_bot": squad_id,
                "worker_model": "local-python",
                "antigravity_subagent_model": "flash_lite",
                "effort": "none",
                "max_context_tokens": MAX_SLICE_TOKENS,
            }
        return {
            "squad": squad_id,
            "target_bot": squad_id,
            "worker_model": "gemini-3.8-flash",
            "antigravity_subagent_model": "flash",
            "effort": "low",
            "max_context_tokens": MAX_SLICE_TOKENS,
        }

    is_lightweight_iaops = (
        squad_id == "BOT_IAOPS_SQUAD"
        and _has_any(norm_text, ("itsm", "jira", "plane", "sync", "handoff"))
        and not _has_any(norm_text, ("rag", "evals", "guardrail", "ast", "redteam"))
    )

    if squad_id == "BOT_COMERCIAL_SQUAD" or is_lightweight_iaops:
        sub_model = "flash_lite" if is_lightweight_iaops else "flash"
        effort = "medium" if files_changed >= 4 else "low"
        return {
            "squad": squad_id,
            "target_bot": squad_id,
            "worker_model": "gemini-3.8-flash",
            "antigravity_subagent_model": sub_model,
            "effort": effort,
            "max_context_tokens": MAX_SLICE_TOKENS,
        }

    deep_effort = (
        "high"
        if (force_regulated or files_changed >= 5 or _has_any(norm_text, ("iam", "wif", "dbt")))
        else "medium"
    )
    return {
        "squad": squad_id,
        "target_bot": squad_id,
        "worker_model": "gemini-4-hydrogen",
        "antigravity_subagent_model": "inherit",
        "effort": deep_effort,
        "max_context_tokens": MAX_SLICE_TOKENS,
    }


def _compile_context_slices(
    impacted_squads: list[str],
    demand_text: str,
) -> list[dict[str, Any]]:
    compact_brief = " ".join(demand_text.strip().split())[:280]
    brief_tokens = max(25, len(compact_brief) // 4)
    prefix_tokens = 48
    metadata_tokens = 72

    slices: list[dict[str, Any]] = []
    for squad_id in impacted_squads:
        pointers = list(SQUAD_ALLOWED_POINTERS[squad_id])
        raw_tokens = prefix_tokens + metadata_tokens + brief_tokens + (len(pointers) * 95)
        estimated_tokens = min(MAX_SLICE_TOKENS, raw_tokens)
        slices.append(
            {
                "squad": squad_id,
                "target_bot": squad_id,
                "immutable_prefix_hash": IMMUTABLE_PREFIX_HASH,
                "estimated_tokens": estimated_tokens,
                "max_context_tokens": MAX_SLICE_TOKENS,
                "allowed_pointers": pointers,
                "compact_brief": compact_brief,
                "full_transcript_attached": False,
            }
        )
    return slices


def route_demand(
    demand_text: str,
    analyst_slug: str = "global",
    files_changed: int = 1,
    force_regulated: bool = False,
) -> dict[str, Any]:
    """Roteia demanda em N0 (0 tokens) entre bypass direto e Control Plane L0/L1/L2."""
    norm_text = _normalize(demand_text)
    impacted_squads = classify_squads(demand_text=demand_text, analyst_slug=analyst_slug)
    is_deterministic = _is_deterministic_n0_task(norm_text)
    has_critical_or_arch = _has_any(norm_text, CRITICAL_OR_ARCH_TERMS)

    bypass_orchestrator = (
        files_changed <= 1
        and len(impacted_squads) == 1
        and not force_regulated
        and not has_critical_or_arch
    )

    direct_model: str | None = None
    direct_effort: str = "none"

    if bypass_orchestrator:
        selected_plane = "execution_direct"
        orchestrator: dict[str, Any] = {"model": None, "effort": "none"}
        if is_deterministic:
            direct_model = "local-python"
            direct_effort = "none"
        else:
            direct_model = "gemini-3.8-flash"
            direct_effort = "low"
    else:
        is_l0_neon = len(impacted_squads) >= 3 or _has_any(norm_text, L0_NEON_TERMS)
        is_l2_argon = (
            not is_l0_neon
            and not force_regulated
            and not _has_any(norm_text, HEAVY_ENGINEERING_TERMS)
            and (
                impacted_squads == ["BOT_COMERCIAL_SQUAD"]
                or _has_any(norm_text, L2_ARGON_TERMS)
            )
        )

        if is_l0_neon:
            selected_plane = "control_l0_neon"
            extra_triggers = ("7 ambientes", "sete ambientes", "blueprint", "seguranca critica")
            neon_effort = (
                "extra"
                if (
                    _has_any(norm_text, extra_triggers)
                    or (force_regulated and len(impacted_squads) >= 3)
                    or files_changed >= 10
                )
                else "high"
            )
            orchestrator = {"model": "orchestrator-gemini-4-neon", "effort": neon_effort}
        elif is_l2_argon:
            selected_plane = "control_l2_argon"
            argon_effort = (
                "low" if (files_changed <= 2 and len(impacted_squads) == 1) else "medium"
            )
            orchestrator = {"model": "orchestrator-gemini-4-argon", "effort": argon_effort}
        else:
            selected_plane = "control_l1_carbon"
            carbon_effort = (
                "high"
                if (force_regulated or files_changed >= 5 or len(impacted_squads) >= 2)
                else "medium"
            )
            orchestrator = {"model": "orchestrator-gemini-4-carbon", "effort": carbon_effort}

    wave_0_preflight: list[dict[str, Any]] = [
        {
            "script": "stage_runner.py",
            "path": "engine/stage_runner.py",
            "squad": "GLOBAL_N0",
            "executor": "local-python",
            "tokens": 0,
        }
    ]
    for squad_id in impacted_squads:
        script_name, script_path = SQUAD_PREFLIGHT_SCRIPTS[squad_id]
        wave_0_preflight.append(
            {
                "script": script_name,
                "path": script_path,
                "squad": squad_id,
                "executor": "local-python",
                "tokens": 0,
            }
        )

    wave_1_workers = [
        _build_worker_spec(
            squad_id=sq,
            norm_text=norm_text,
            bypass_orchestrator=bypass_orchestrator,
            is_deterministic=is_deterministic,
            files_changed=files_changed,
            force_regulated=force_regulated,
        )
        for sq in impacted_squads
    ]

    wave_2_join_qa: dict[str, Any] = {
        "n0_validators": [
            {"tool": "ruff", "command": ["python", "-m", "ruff", "check", "."]},
            {"tool": "pytest", "command": ["python", "-m", "pytest", "tests/", "-q"]},
        ],
        "join_gate": {
            "model": "orchestrator-gemini-4-carbon",
            "effort": "medium",
            "active": not bypass_orchestrator,
        },
    }

    context_slices = _compile_context_slices(
        impacted_squads=impacted_squads,
        demand_text=demand_text,
    )

    baseline_tokens = MONOLITHIC_BASELINE_TOKENS_PER_AGENT * max(1, len(context_slices))
    if bypass_orchestrator and direct_model == "local-python":
        compiled_llm_tokens = 0
    else:
        compiled_llm_tokens = sum(s["estimated_tokens"] for s in context_slices)
    savings_pct = round((1.0 - (compiled_llm_tokens / baseline_tokens)) * 100.0, 2)

    return {
        "engine_version": "3.0.0",
        "orchestrator_architecture": "v3.0-dual-plane",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "analyst_slug": analyst_slug,
        "files_changed": files_changed,
        "force_regulated": force_regulated,
        "impacted_squads": impacted_squads,
        "target_squads": impacted_squads,
        "bypass_orchestrator": bypass_orchestrator,
        "selected_plane": selected_plane,
        "orchestrator": orchestrator,
        "direct_target": {
            "active": bypass_orchestrator,
            "model": direct_model,
            "effort": direct_effort,
        },
        "dag_waves": {
            "wave_0_n0_preflight": wave_0_preflight,
            "wave_1_parallel_workers": wave_1_workers,
            "wave_2_join_qa": wave_2_join_qa,
        },
        "context_slices": context_slices,
        "baseline_monolithic_tokens": baseline_tokens,
        "compiled_llm_tokens": compiled_llm_tokens,
        "estimated_token_savings_pct": savings_pct,
    }


def run_demo() -> dict[str, Any]:
    scenarios = [
        {
            "label": "1_bypass_n0_local_python",
            "demand": "Calcular CAC, LTV e Payback da campanha Q4 em N0",
            "analyst": "felipe.sousa",
            "files": 1,
            "regulated": False,
        },
        {
            "label": "2_bypass_direct_flash",
            "demand": "Ajustar copy de recuperacao de carrinho abandonado no Hotmart",
            "analyst": "felipe.sousa",
            "files": 1,
            "regulated": False,
        },
        {
            "label": "3_control_l2_argon",
            "demand": "Atualizar funil comercial Hotmart e sincronizar cards de vendas no Plane",
            "analyst": "felipe.sousa",
            "files": 3,
            "regulated": False,
        },
        {
            "label": "4_control_l1_carbon",
            "demand": "Refatorar modelos dbt Silver/Gold no BigQuery e validar evals QA",
            "analyst": "vinicius.nascimento",
            "files": 5,
            "regulated": False,
        },
        {
            "label": "5_control_l0_neon",
            "demand": (
                "Novo projeto Blueprint 7 Ambientes: arquitetura multi-squad com "
                "Terraform IAM WIF, dbt BigQuery, RAG guardrails e funil Hotmart"
            ),
            "analyst": "vinicius.pinheiro",
            "files": 12,
            "regulated": True,
        },
    ]

    results = []
    for item in scenarios:
        routed = route_demand(
            demand_text=str(item["demand"]),
            analyst_slug=str(item["analyst"]),
            files_changed=int(item["files"]),
            force_regulated=bool(item["regulated"]),
        )
        results.append({"scenario": item["label"], "routing": routed})

    return {
        "engine_version": "3.0.0",
        "demo_scenarios_count": len(results),
        "scenarios": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Permaneo v3.0 N0 Zero-Token Orchestrator Router & Context Compiler"
    )
    parser.add_argument("--demand", default="", help="Texto descritivo da demanda ou card")
    parser.add_argument("--analyst", default="global", help="Slug do analista responsavel")
    parser.add_argument("--files", type=int, default=1, help="Quantidade estimada de arquivos")
    parser.add_argument(
        "--regulated",
        action="store_true",
        help="Forca governanca estrita de producao critica/regulada",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Executa demonstracao dos 5 cenarios canonicos Dual-Plane v3.0",
    )
    parser.add_argument("--out", default=None, help="Caminho opcional para salvar JSON gerado")
    args = parser.parse_args()

    if args.demo:
        payload = run_demo()
    else:
        demand_str = args.demand.strip() or "Validar lint ruff e schema JSON do pacote"
        payload = route_demand(
            demand_text=demand_str,
            analyst_slug=args.analyst,
            files_changed=args.files,
            force_regulated=args.regulated,
        )

    serialized = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.out:
        out_file = Path(args.out)
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text(serialized + "\n", encoding="utf-8")

    print(serialized)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
