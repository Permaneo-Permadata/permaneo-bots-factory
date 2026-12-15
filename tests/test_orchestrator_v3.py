"""
test_orchestrator_v3.py
Suite de validacao da arquitetura v3.0 Dual-Plane Orchestrator-Native:
- Bypass Anti-Over-Orchestration (ganho de tempo)
- Roteamento L2 Argon, L1 Carbon e L0 Neon
- Compilacao de Context Slices <= 900 tokens com Prefix Anchoring (economia de tokens)
- Guardrails N0 de DevOps e IAOps + Mapas HTML 100% offline
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "engine"))
sys.path.insert(0, str(ROOT_DIR / "BOT_DEVOPS_SQUAD" / "scripts"))
sys.path.insert(0, str(ROOT_DIR / "BOT_IAOPS_SQUAD" / "scripts"))

import audit_token_budget  # noqa: E402
import orchestrator_router  # noqa: E402
import stage_runner  # noqa: E402
import validate_iac_guardrails  # noqa: E402


def test_bypass_direct_n0_for_deterministic_task():
    plan = orchestrator_router.route_demand(
        "Validar schema JSON e rodar lint do manifesto",
        files_changed=1,
    )
    assert plan["bypass_orchestrator"] is True
    assert plan["selected_plane"] == "execution_direct"
    assert plan["orchestrator"]["model"] is None


def test_l2_argon_tactical_dispatch():
    plan = orchestrator_router.route_demand(
        "Atualizar playbook comercial de objecoes Hotmart e copy de retencao",
        files_changed=3,
    )
    assert plan["bypass_orchestrator"] is False
    assert plan["selected_plane"] == "control_l2_argon"
    assert plan["orchestrator"]["model"] == "orchestrator-gemini-4-argon"


def test_l1_carbon_engineering_orchestrator():
    plan = orchestrator_router.route_demand(
        "Refatorar modelos dbt no BigQuery e DAG Airflow de ingestao batch",
        files_changed=4,
    )
    assert plan["bypass_orchestrator"] is False
    assert plan["selected_plane"] == "control_l1_carbon"
    assert plan["orchestrator"]["model"] == "orchestrator-gemini-4-carbon"


def test_l0_neon_master_epic_and_slice_budgets():
    plan = orchestrator_router.route_demand(
        "Novo projeto epico integrando Terraform GCP, modelos dbt, agentes IAOps e funil Hotmart",
        files_changed=10,
        force_regulated=True,
    )
    assert plan["bypass_orchestrator"] is False
    assert plan["selected_plane"] == "control_l0_neon"
    assert plan["orchestrator"]["model"] == "orchestrator-gemini-4-neon"
    assert len(plan["target_squads"]) >= 3
    assert plan["estimated_token_savings_pct"] >= 70.0
    for slc in plan["context_slices"]:
        assert slc["estimated_tokens"] <= 900
        assert len(slc["immutable_prefix_hash"]) >= 8


def test_n0_devops_and_iaops_guardrail_scripts():
    bad_iac = 'resource "google_project_iam_member" "x" { role = "roles/owner" cidr = "0.0.0.0/0" }'
    res_bad = validate_iac_guardrails.audit_iac_snippet(bad_iac)
    assert res_bad["passed"] is False
    assert len(res_bad["violations"]) >= 1

    budget_ok = audit_token_budget.evaluate_slice_budget(
        "Context slice enxuto com ponteiros JSON",
        max_tokens=900,
        has_immutable_prefix=True,
    )
    assert budget_ok["within_budget"] is True
    assert budget_ok["cache_optimized"] is True


def test_parallel_waves_in_stage_runner(tmp_path):
    out_file = tmp_path / "decision_packet_v3.json"
    packet = stage_runner.run_stages(
        out_path=out_file,
        analyst_slug="vinicius.pinheiro",
        skip_ids={"S2_INTEGRITY_TESTS"},
    )
    assert packet["recommended_decision"] == "PROSSEGUIR"
    assert "wall_clock_ms" in packet["summary"]


def test_interactive_maps_offline_and_dual_plane():
    for map_name in ("permaneo_v2_final_map.html", "permaneo_ecosystem_flowchart.html"):
        html = (ROOT_DIR / map_name).read_text(encoding="utf-8")
        assert "<script src=" not in html.lower()
        assert "orchestrator-gemini-4-neon" in html
        assert "orchestrator-gemini-4-carbon" in html
        assert "orchestrator-gemini-4-argon" in html
