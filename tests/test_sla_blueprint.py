"""Unit tests for the Enterprise AI Agent Infrastructure SLA & latency budget simulator."""

from __future__ import annotations

import unittest

from profile_engine.sla_simulator import DEFAULT_PIPELINE_STAGES, run_pipeline_sla_simulation


class TestSlaBlueprint(unittest.TestCase):
    def test_default_pipeline_meets_380ms_p95_sla(self) -> None:
        summary = run_pipeline_sla_simulation(sample_count=1000, adversarial_ratio=0.15, seed=7)
        self.assertTrue(summary.sla_compliant)
        self.assertLess(summary.p95_ttft_ms, 380.0)
        self.assertGreaterEqual(summary.composite_availability_pct, 99.95)
        self.assertEqual(summary.guardrail_block_precision, 1.0)
        self.assertGreater(summary.adversarial_blocked_count, 0)
        self.assertEqual(len(summary.stage_p95_breakdown_ms), len(DEFAULT_PIPELINE_STAGES))

    def test_deterministic_reproducibility_with_seed(self) -> None:
        run_a = run_pipeline_sla_simulation(sample_count=400, seed=123)
        run_b = run_pipeline_sla_simulation(sample_count=400, seed=123)
        self.assertEqual(run_a.p50_ttft_ms, run_b.p50_ttft_ms)
        self.assertEqual(run_a.p95_ttft_ms, run_b.p95_ttft_ms)
        self.assertEqual(run_a.p99_ttft_ms, run_b.p99_ttft_ms)

    def test_rejects_too_small_sample_count(self) -> None:
        with self.assertRaises(ValueError):
            run_pipeline_sla_simulation(sample_count=10)


if __name__ == "__main__":
    unittest.main()
