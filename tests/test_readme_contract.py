"""Contract tests for GitHub Profile README.md and trilingual executive summary."""

from __future__ import annotations

from pathlib import Path
import unittest

from profile_engine.readme_auditor import audit_profile_readme

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestReadmeContract(unittest.TestCase):
    def test_profile_readme_passes_full_contract(self) -> None:
        report = audit_profile_readme(REPO_ROOT / "README.md", REPO_ROOT)
        self.assertTrue(report.embedded_svgs_verified, f"Missing SVG embeds: {report.missing_local_assets}")
        self.assertEqual(report.missing_live_urls, [])
        self.assertEqual(report.missing_repo_urls, [])
        self.assertEqual(report.missing_ci_badges, [])
        self.assertEqual(report.missing_stack_categories, [])
        self.assertTrue(report.has_english_summary)
        self.assertTrue(report.has_chinese_summary)
        self.assertTrue(report.has_japanese_summary)
        self.assertTrue(report.passed)


if __name__ == "__main__":
    unittest.main()
