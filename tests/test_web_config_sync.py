"""Cross-verification tests ensuring profile.config.ts, vite.config.ts, and workflows stay synchronized."""

from __future__ import annotations

from pathlib import Path
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestWebConfigSync(unittest.TestCase):
    def test_profile_config_isolates_unified_identity(self) -> None:
        cfg_path = REPO_ROOT / "src" / "config" / "profile.config.ts"
        self.assertTrue(cfg_path.is_file(), "src/config/profile.config.ts must exist")
        text = cfg_path.read_text(encoding="utf-8")

        expected_tokens = [
            "MA ZIYE",
            "MAZIYEkd",
            "M.S. @ Kyushu University",
            "bbchanchannel",
            "https://maziyekd.github.io/",
            "https://maziyekd.github.io/aegis-flow/",
            "https://maziyekd.github.io/prism-rag/",
            "https://maziyekd.github.io/sentinel-eval/",
            "https://github.com/MAZIYEkd/aegis-flow",
            "https://github.com/MAZIYEkd/prism-rag",
            "https://github.com/MAZIYEkd/sentinel-eval",
        ]
        for token in expected_tokens:
            self.assertIn(token, text, f"Missing unified identity token in profile.config.ts: {token}")

    def test_vite_config_uses_relative_base(self) -> None:
        vite_cfg = (REPO_ROOT / "vite.config.ts").read_text(encoding="utf-8")
        self.assertIn("base: './'", vite_cfg)

    def test_gitignore_preserves_lockfile_and_benchmark_results(self) -> None:
        gitignore = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
        for required_ignore in ["node_modules/", "dist/", "__pycache__/", "*.pyc", ".pytest_cache/", ".venv/", ".env"]:
            self.assertIn(required_ignore, gitignore)
        self.assertIn("!package-lock.json", gitignore)
        self.assertIn("!benchmarks/results.json", gitignore)

    def test_github_workflows_and_benchmark_artifact_exist(self) -> None:
        ci_yml = (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        pages_yml = (REPO_ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("python-version: '3.11'", ci_yml)
        self.assertIn("node-version: '22'", ci_yml)
        self.assertIn("actions/configure-pages@v5", pages_yml)
        self.assertIn("actions/upload-pages-artifact@v3", pages_yml)
        self.assertIn("actions/deploy-pages@v4", pages_yml)

        results_path = REPO_ROOT / "benchmarks" / "results.json"
        self.assertTrue(results_path.is_file(), "benchmarks/results.json must exist")
        self.assertGreater(results_path.stat().st_size, 200)


if __name__ == "__main__":
    unittest.main()
