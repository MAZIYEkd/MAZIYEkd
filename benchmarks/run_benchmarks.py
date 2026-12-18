"""Real measured benchmark suite for MAZIYEkd GitHub Profile SVG assets, README contract, and SLA stack."""

from __future__ import annotations

from dataclasses import asdict
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import time

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from profile_engine import (  # noqa: E402
    audit_profile_readme,
    run_pipeline_sla_simulation,
    validate_svg_file,
)

HERO_REQUIRED_PHRASES = [
    "MA ZIYE",
    "@MAZIYEkd",
    "AI Systems & Full-Stack LLM Engineer · M.S. @ Kyushu University",
    "Multi-Agent DAG Runtimes",
    "Hybrid BM25+Vector RAG",
    "Zero-Trust LLM Guardrails",
    "Full-Stack TypeScript & Python",
    "Query",
    "Sentinel Guard",
    "Prism Hybrid RAG",
    "Aegis DAG Runtime",
    "Verified Stream",
]

ARCH_REQUIRED_PHRASES = [
    "Sentinel-Eval",
    "Aegis-Flow",
    "Prism-RAG",
    "SLA 99.95% Uptime",
    "P95 TTFT < 380ms",
]


def run_all_benchmarks(iterations: int = 200) -> dict:
    hero_path = REPO_ROOT / "assets" / "hero-banner.svg"
    arch_path = REPO_ROOT / "assets" / "system-architecture.svg"
    readme_path = REPO_ROOT / "README.md"

    hero_report = validate_svg_file(hero_path, 1200, 320, HERO_REQUIRED_PHRASES)
    arch_report = validate_svg_file(arch_path, 1200, 380, ARCH_REQUIRED_PHRASES)

    # Measure sustained XML/SVG AST validation throughput
    t0 = time.perf_counter()
    for _ in range(iterations):
        validate_svg_file(hero_path, 1200, 320, HERO_REQUIRED_PHRASES)
        validate_svg_file(arch_path, 1200, 380, ARCH_REQUIRED_PHRASES)
    svg_bench_elapsed_s = max(1e-9, time.perf_counter() - t0)
    svg_parses_per_sec = round((iterations * 2) / svg_bench_elapsed_s, 1)
    avg_svg_parse_ms = round((svg_bench_elapsed_s * 1000.0) / (iterations * 2), 4)

    # Measure README contract audit
    t1 = time.perf_counter()
    readme_report = audit_profile_readme(readme_path, REPO_ROOT)
    for _ in range(iterations - 1):
        audit_profile_readme(readme_path, REPO_ROOT)
    readme_elapsed_s = max(1e-9, time.perf_counter() - t1)
    avg_readme_audit_ms = round((readme_elapsed_s * 1000.0) / iterations, 4)

    # Run 2,000-trace Enterprise AI Agent Infrastructure SLA simulation
    t2 = time.perf_counter()
    sla_summary = run_pipeline_sla_simulation(sample_count=2000, adversarial_ratio=0.15, seed=42)
    sla_sim_ms = round((time.perf_counter() - t2) * 1000.0, 3)

    if not hero_report.passed:
        raise RuntimeError(f"hero-banner.svg failed audit: {hero_report}")
    if not arch_report.passed:
        raise RuntimeError(f"system-architecture.svg failed audit: {arch_report}")
    if not readme_report.passed:
        raise RuntimeError(f"README.md failed contract audit: {readme_report}")
    if not sla_summary.sla_compliant:
        raise RuntimeError(f"SLA simulation violated P95 budget: {sla_summary}")

    results = {
        "repository": "MAZIYEkd",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "svg_validation": {
            "iterations_per_asset": iterations,
            "avg_parse_and_audit_ms": avg_svg_parse_ms,
            "throughput_audits_per_sec": svg_parses_per_sec,
            "hero_banner": asdict(hero_report),
            "system_architecture": asdict(arch_report),
        },
        "readme_contract": {
            "avg_audit_ms": avg_readme_audit_ms,
            "passed": readme_report.passed,
            "report": asdict(readme_report),
        },
        "enterprise_stack_sla_simulation": {
            "simulation_wall_time_ms": sla_sim_ms,
            "summary": asdict(sla_summary),
        },
    }

    output_path = REPO_ROOT / "benchmarks" / "results.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return results


if __name__ == "__main__":
    summary = run_all_benchmarks()
    print(
        f"[OK] SVG audits/sec: {summary['svg_validation']['throughput_audits_per_sec']} | "
        f"README contract passed: {summary['readme_contract']['passed']} | "
        f"E2E P95 TTFT: {summary['enterprise_stack_sla_simulation']['summary']['p95_ttft_ms']}ms "
        f"(Availability: {summary['enterprise_stack_sla_simulation']['summary']['composite_availability_pct']}%)"
    )
