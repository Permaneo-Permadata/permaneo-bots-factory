"""
test_v2_engine.py
Testes automatizados da Versao 2.0 (Motor N0, Sync de Analistas Plane/Jira, Context Pack, Schemas e Notebook).
"""

import json
import sys
from pathlib import Path

import jsonschema
import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "engine"))

import context_pack  # noqa: E402
import stage_runner  # noqa: E402
import sync_analysts_from_plane  # noqa: E402


def test_global_instructions_and_catalog():
    cat_path = ROOT_DIR / "global_instructions" / "SQUADS_CATALOG.yaml"
    rules_path = ROOT_DIR / "global_instructions" / "GLOBAL_RULES.md"
    assert cat_path.exists()
    assert rules_path.exists()

    with open(cat_path, "r", encoding="utf-8") as f:
        cat = yaml.safe_load(f)
    assert cat["orchestrator"]["id"] == "MAIN"
    assert cat["orchestrator"]["llm"] in {
        "orchestrator-gemini-4-neon",
        "gemini-neon",
    }
    assert len(cat["squads"]) == 3


def test_sync_analysts_from_plane_offline(tmp_path):
    res = sync_analysts_from_plane.sync_analysts(mode="offline")
    assert res["total_analysts"] >= 8
    reg_file = ROOT_DIR / "analysts" / "registry.json"
    assert reg_file.exists()

    with open(ROOT_DIR / "engine" / "schemas" / "analyst_demand.schema.json", "r", encoding="utf-8") as sf:
        schema = json.load(sf)

    for entry in res["analysts"]:
        demands_file = ROOT_DIR / entry["path"] / "demands.json"
        profile_file = ROOT_DIR / entry["path"] / "profile.yaml"
        assert demands_file.exists()
        assert profile_file.exists()
        with open(demands_file, "r", encoding="utf-8") as df:
            jsonschema.validate(instance=json.load(df), schema=schema)


def test_context_pack_generation():
    pack = context_pack.build_context_pack()
    assert pack["schema_version"] == "2.0.0"
    assert len(pack["squads"]) == 3
    assert pack["analysts"]["total"] >= 8


def test_stage_runner_generates_valid_decision_packet(tmp_path):
    out_file = tmp_path / "decision_packet.json"
    packet = stage_runner.run_stages(
        out_path=out_file,
        analyst_slug="vinicius.pinheiro",
        skip_ids={"S2_INTEGRITY_TESTS"},
    )
    assert out_file.exists()
    assert packet["recommended_decision"] == "PROSSEGUIR"
    assert packet["n0_autonomy_pct"] == 100.0


def test_notebook_valid_json_and_cells():
    nb_path = ROOT_DIR / "notebooks" / "autonomy_and_finops_eval.ipynb"
    assert nb_path.exists()
    with open(nb_path, "r", encoding="utf-8") as f:
        nb = json.load(f)
    assert nb["nbformat"] == 4
    assert len(nb["cells"]) >= 3


def test_final_html_map_present():
    html_path = ROOT_DIR / "permaneo_v2_final_map.html"
    assert html_path.exists()
    assert "PERMANEO v2.0" in html_path.read_text(encoding="utf-8")
