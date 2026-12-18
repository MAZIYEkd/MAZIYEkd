"""Strict XML & visual contract tests for hero-banner.svg and system-architecture.svg."""

from __future__ import annotations

from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

from profile_engine.svg_validator import validate_svg_file

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestSvgAssets(unittest.TestCase):
    def test_hero_banner_xml_and_required_tokens(self) -> None:
        svg_path = REPO_ROOT / "assets" / "hero-banner.svg"
        tree = ET.parse(svg_path)
        self.assertIsNotNone(tree.getroot())

        required = [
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
        report = validate_svg_file(svg_path, expected_width=1200, expected_height=320, required_phrases=required)
        self.assertTrue(report.passed, f"Hero banner audit failed: {report}")
        self.assertEqual(report.width, 1200)
        self.assertEqual(report.height, 320)
        self.assertEqual(report.view_box, "0 0 1200 320")
        self.assertFalse(report.has_external_dependencies)
        self.assertTrue(report.has_accessibility_labels)

    def test_system_architecture_xml_and_sla_annotations(self) -> None:
        svg_path = REPO_ROOT / "assets" / "system-architecture.svg"
        tree = ET.parse(svg_path)
        self.assertIsNotNone(tree.getroot())

        required = [
            "Sentinel-Eval",
            "Aegis-Flow",
            "Prism-RAG",
            "SLA 99.95% Uptime",
            "P95 TTFT < 380ms",
            "NDCG@10 >= 0.91",
        ]
        report = validate_svg_file(svg_path, expected_width=1200, expected_height=380, required_phrases=required)
        self.assertTrue(report.passed, f"System architecture audit failed: {report}")
        self.assertEqual(report.width, 1200)
        self.assertEqual(report.height, 380)
        self.assertEqual(report.view_box, "0 0 1200 380")
        self.assertFalse(report.has_external_dependencies)

    def test_validator_rejects_external_image_or_wrong_dimensions(self) -> None:
        bad_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 200" width="800" height="200" role="img">
          <title>Test</title><desc>Desc</desc>
          <image href="https://example.com/font.png" width="10" height="10" />
          <text x="10" y="20">Hello</text>
        </svg>"""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.svg"
            p.write_text(bad_svg, encoding="utf-8")
            with self.assertRaises(ValueError):
                validate_svg_file(p, expected_width=1200, expected_height=320)

            rep = validate_svg_file(p, expected_width=800, expected_height=200, required_phrases=["MissingToken"])
            self.assertTrue(rep.has_external_dependencies)
            self.assertIn("MissingToken", rep.missing_phrases)
            self.assertFalse(rep.passed)


if __name__ == "__main__":
    unittest.main()
