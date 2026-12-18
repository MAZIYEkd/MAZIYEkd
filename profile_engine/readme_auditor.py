"""Profile README contract auditor for links, SVG embeds, CI badges, and trilingual coverage."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re


REQUIRED_LIVE_URLS = [
    "https://maziyekd.github.io/",
    "https://maziyekd.github.io/aegis-flow/",
    "https://maziyekd.github.io/prism-rag/",
    "https://maziyekd.github.io/sentinel-eval/",
]

REQUIRED_REPO_URLS = [
    "https://github.com/MAZIYEkd/aegis-flow",
    "https://github.com/MAZIYEkd/prism-rag",
    "https://github.com/MAZIYEkd/sentinel-eval",
]

REQUIRED_CI_BADGES = [
    "https://github.com/MAZIYEkd/aegis-flow/actions/workflows/ci.yml/badge.svg",
    "https://github.com/MAZIYEkd/prism-rag/actions/workflows/ci.yml/badge.svg",
    "https://github.com/MAZIYEkd/sentinel-eval/actions/workflows/ci.yml/badge.svg",
]

REQUIRED_LOCAL_SVGS = [
    "./assets/hero-banner.svg",
    "./assets/system-architecture.svg",
]

REQUIRED_STACK_CATEGORIES = [
    "AI/LLM Systems",
    "Backend & Cloud",
    "Frontend & Visualization",
    "Evaluation & Observability",
]


@dataclass(frozen=True)
class ReadmeAuditReport:
    readme_path: str
    character_count: int
    embedded_svgs_verified: bool
    has_english_summary: bool
    has_chinese_summary: bool
    has_japanese_summary: bool
    missing_live_urls: list[str] = field(default_factory=list)
    missing_repo_urls: list[str] = field(default_factory=list)
    missing_ci_badges: list[str] = field(default_factory=list)
    missing_stack_categories: list[str] = field(default_factory=list)
    missing_local_assets: list[str] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return (
            self.embedded_svgs_verified
            and self.has_english_summary
            and self.has_chinese_summary
            and self.has_japanese_summary
            and not self.missing_live_urls
            and not self.missing_repo_urls
            and not self.missing_ci_badges
            and not self.missing_stack_categories
            and not self.missing_local_assets
        )


def _contains_cjk_ideographs(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]{10,}", text))


def _contains_japanese_kana(text: str) -> bool:
    return bool(re.search(r"[\u3040-\u309f\u30a0-\u30ff]{6,}", text))


def audit_profile_readme(readme_path: str | Path, repo_root: str | Path | None = None) -> ReadmeAuditReport:
    path = Path(readme_path)
    if not path.is_file():
        raise FileNotFoundError(f"README not found: {path}")

    root = Path(repo_root) if repo_root is not None else path.parent
    content = path.read_text(encoding="utf-8")

    missing_assets: list[str] = []
    for rel_svg in REQUIRED_LOCAL_SVGS:
        if rel_svg not in content:
            missing_assets.append(rel_svg)
        else:
            disk_path = root / rel_svg.lstrip("./")
            if not disk_path.is_file():
                missing_assets.append(f"{rel_svg} (missing on disk)")

    missing_live = [url for url in REQUIRED_LIVE_URLS if url not in content]
    missing_repos = [url for url in REQUIRED_REPO_URLS if url not in content]
    missing_badges = [badge for badge in REQUIRED_CI_BADGES if badge not in content]
    missing_stack = [cat for cat in REQUIRED_STACK_CATEGORIES if cat not in content]

    has_en = "English" in content and "Kyushu University" in content and "MA ZIYE" in content
    has_zh = "中文" in content and _contains_cjk_ideographs(content)
    has_ja = "日本語" in content and _contains_japanese_kana(content)

    return ReadmeAuditReport(
        readme_path=str(path),
        character_count=len(content),
        embedded_svgs_verified=len(missing_assets) == 0,
        has_english_summary=has_en,
        has_chinese_summary=has_zh,
        has_japanese_summary=has_ja,
        missing_live_urls=missing_live,
        missing_repo_urls=missing_repos,
        missing_ci_badges=missing_badges,
        missing_stack_categories=missing_stack,
        missing_local_assets=missing_assets,
    )
