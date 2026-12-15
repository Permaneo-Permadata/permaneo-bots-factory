"""Deterministic N0 IaC guardrail auditor for BOT_DEVOPS_SQUAD."""

from __future__ import annotations

import argparse
import json
import re

SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("google_api_key", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    ("github_token", re.compile(r"ghp_[0-9A-Za-z]{36}")),
    ("generic_sk_key", re.compile(r"sk-[0-9A-Za-z]{20,}")),
    ("private_key_block", re.compile(r"BEGIN [A-Z ]*PRIVATE KEY")),
    (
        "hardcoded_secret_assignment",
        re.compile(
            r"(?i)\b(password|passwd|secret|api_key|token)\s*[:=]\s*[\"'][^\"'\n]{4,}[\"']"
        ),
    ),
)

OPEN_CIDR_PATTERN = re.compile(r"0\.0\.0\.0/0")
OWNER_ROLE_PATTERN = re.compile(r"roles/owner\b")
TAGS_OR_LABELS_PATTERN = re.compile(r"(?i)\b(tags|labels)\s*=")


def audit_iac_snippet(content: str) -> dict[str, object]:
    """Audit an IaC snippet against deterministic security and tagging guardrails."""
    violations: list[str] = []

    for secret_name, pattern in SECRET_PATTERNS:
        if pattern.search(content):
            violations.append(
                f"POL-SEGREDOS: segredo hardcoded detectado ({secret_name})."
            )

    if OPEN_CIDR_PATTERN.search(content):
        violations.append(
            "NETWORK-GUARDRAIL: CIDR irrestrito 0.0.0.0/0 detectado."
        )

    if OWNER_ROLE_PATTERN.search(content):
        violations.append(
            "IAM-LEAST-PRIVILEGE: uso proibido de roles/owner detectado."
        )

    if not TAGS_OR_LABELS_PATTERN.search(content):
        violations.append(
            "TAGGING-GUARDRAIL: bloco obrigatório de tags/labels ausente."
        )

    return {
        "passed": len(violations) == 0,
        "violations": violations,
    }


def _run_demo() -> int:
    bad_snippet = """
    resource "google_project_iam_member" "bad" {
      role   = "roles/owner"
      member = "user:dev@example.com"
    }
    resource "google_compute_firewall" "open" {
      source_ranges = ["0.0.0.0/0"]
      api_key       = "sk-1234567890abcdefghijklmnop"
    }
    """
    good_snippet = """
    resource "google_cloud_run_v2_service" "api" {
      name     = "permaneo-api"
      location = "southamerica-east1"
      labels = {
        environment = "prod"
        owner       = "devops"
        cost_center = "core"
      }
    }
    """
    demo_output = {
        "bad_snippet": audit_iac_snippet(bad_snippet),
        "good_snippet": audit_iac_snippet(good_snippet),
    }
    print(json.dumps(demo_output, indent=2, ensure_ascii=False))
    return 0


def main() -> int:
    """CLI entrypoint for deterministic IaC guardrail checks."""
    parser = argparse.ArgumentParser(
        description="Auditoria determinística N0 de snippets IaC."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Executa validação demonstrativa com snippets válido e inválido.",
    )
    args = parser.parse_args()
    if args.demo:
        return _run_demo()
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
