"""
test_bots_integrity.py
Valida a integridade estrutural, sintatica e de governanca de todos os bots e squads da fabrica.
"""

import json
from pathlib import Path

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent


def test_main_routing_files_exist():
    routing_dir = ROOT_DIR / "MAIN" / "routing"
    assert (routing_dir / "hyperparameter_profiles.yaml").exists()
    assert (routing_dir / "llm_criticality_matrix.yaml").exists()
    assert (routing_dir / "escalation_ladder.yaml").exists()


def test_hyperparameter_profiles_valid():
    profiles_path = ROOT_DIR / "MAIN" / "routing" / "hyperparameter_profiles.yaml"
    with open(profiles_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    assert "profiles" in data
    profiles = data["profiles"]
    profile_keys = list(profiles.keys())
    assert len(profile_keys) == 6
    for p_name, profile in profiles.items():
        assert "model" in profile
        assert "effort" in profile
        if profile["model"] is not None:
            assert profile["model"] in ["gemini-flash", "gemini-hydrogen", "gemini-neon"]
        assert profile["effort"] in [None, "minimal", "low", "medium", "high"]


def test_criticality_matrix_valid():
    matrix_path = ROOT_DIR / "MAIN" / "routing" / "llm_criticality_matrix.yaml"
    with open(matrix_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    assert "levels" in data
    levels = data["levels"]
    level_codes = [lvl["level"] for lvl in levels]
    for expected in ["N0", "N1", "N2", "N3", "N4", "N5"]:
        assert expected in level_codes


def test_bots_manifests():
    expected_bots = ["MAIN", "BOT_DATA_SQUAD", "BOT_COMERCIAL_SQUAD"]
    for bot_dir_name in expected_bots:
        bot_dir = ROOT_DIR / bot_dir_name
        assert bot_dir.exists()
        manifest_file = bot_dir / "bot.yaml"
        soul_file = bot_dir / "SOUL.md"
        agents_file = bot_dir / "AGENTS.md"
        assert manifest_file.exists(), f"Falta bot.yaml em {bot_dir_name}"
        assert soul_file.exists(), f"Falta SOUL.md em {bot_dir_name}"
        assert agents_file.exists(), f"Falta AGENTS.md em {bot_dir_name}"

        with open(manifest_file, "r", encoding="utf-8") as f:
            manifest = yaml.safe_load(f)
        assert "name" in manifest
        assert "version" in manifest
        assert "allowed_models" in manifest
        for model in manifest["allowed_models"]:
            assert model in ["gemini-flash", "gemini-hydrogen", "gemini-neon", "local-python"]


def test_schemas_and_memories():
    schema_path = ROOT_DIR / "MAIN" / "auxiliary" / "schemas" / "bot.schema.json"
    assert schema_path.exists()
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = json.load(f)
    assert schema["$schema"] == "http://json-schema.org/draft-07/schema#"

    registry_path = ROOT_DIR / "MAIN" / "memories" / "bot_registry.json"
    assert registry_path.exists()
    with open(registry_path, "r", encoding="utf-8") as f:
        registry = json.load(f)
    assert "bots" in registry
    assert len(registry["bots"]) >= 3


def test_deterministic_scripts():
    cac_script = ROOT_DIR / "BOT_COMERCIAL_SQUAD" / "scripts" / "calculate_cac_ltv.py"
    assert cac_script.exists()
    import sys

    sys.path.insert(0, str(cac_script.parent))
    import calculate_cac_ltv

    res = calculate_cac_ltv.compute_metrics(30000, 10, 4500, 0.75, 0.03)
    assert res.cac == 3000.0
    assert res.health_status == "HEALTHY"
