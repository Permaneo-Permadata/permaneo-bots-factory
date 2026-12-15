"""Deterministic N0 token budget and prefix caching auditor for BOT_IAOPS_SQUAD."""

from __future__ import annotations

import argparse
import json


def evaluate_slice_budget(
    prompt_text: str,
    max_tokens: int = 900,
    has_immutable_prefix: bool = True,
) -> dict[str, object]:
    """Estimate slice tokens and verify budget and prefix-caching compliance."""
    estimated_tokens = len(prompt_text) // 4
    within_budget = estimated_tokens <= max_tokens
    cache_optimized = bool(has_immutable_prefix and within_budget)
    return {
        "within_budget": within_budget,
        "estimated_tokens": estimated_tokens,
        "cache_optimized": cache_optimized,
    }


def _run_demo() -> int:
    compact_slice = (
        "SYSTEM_PREFIX: Permaneo IAOps v3.0.\n"
        "TASK: Validate AST and return JSON summary."
    )
    oversized_slice = "TOKEN_PAYLOAD " * 320
    demo_output = {
        "compact_slice": evaluate_slice_budget(
            compact_slice, max_tokens=900, has_immutable_prefix=True
        ),
        "oversized_no_prefix": evaluate_slice_budget(
            oversized_slice, max_tokens=900, has_immutable_prefix=False
        ),
    }
    print(json.dumps(demo_output, indent=2, ensure_ascii=False))
    return 0


def main() -> int:
    """CLI entrypoint for deterministic token slice budget auditing."""
    parser = argparse.ArgumentParser(
        description="Auditoria determinística N0 de orçamento de tokens e prefix cache."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Executa validação demonstrativa com slice compacto e slice excedente.",
    )
    args = parser.parse_args()
    if args.demo:
        return _run_demo()
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
