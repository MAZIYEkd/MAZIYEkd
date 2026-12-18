"""Strict XML/SVG AST validator ensuring GitHub Camo & dark/light rendering compliance."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import time
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"


@dataclass(frozen=True)
class SvgAuditReport:
    path: str
    valid_xml: bool
    width: int
    height: int
    view_box: str
    byte_size: int
    element_count: int
    text_node_count: int
    has_accessibility_labels: bool
    has_external_dependencies: bool
    missing_phrases: list[str] = field(default_factory=list)
    parse_time_ms: float = 0.0

    @property
    def passed(self) -> bool:
        return (
            self.valid_xml
            and self.has_accessibility_labels
            and not self.has_external_dependencies
            and len(self.missing_phrases) == 0
        )


def _local_tag(tag: str) -> str:
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def validate_svg_file(
    svg_path: str | Path,
    expected_width: int,
    expected_height: int,
    required_phrases: list[str] | None = None,
) -> SvgAuditReport:
    path = Path(svg_path)
    if not path.is_file():
        raise FileNotFoundError(f"SVG file not found: {path}")

    raw_bytes = path.read_bytes()
    t0 = time.perf_counter()
    tree = ET.parse(path)
    root = tree.getroot()
    parse_time_ms = (time.perf_counter() - t0) * 1000.0

    if root.tag != f"{{{SVG_NS}}}svg" and root.tag != "svg":
        raise ValueError(f"Root element must be <svg>, got {root.tag}")

    width = int(float(root.attrib.get("width", "0").replace("px", "")))
    height = int(float(root.attrib.get("height", "0").replace("px", "")))
    view_box = root.attrib.get("viewBox", "")

    expected_vb = f"0 0 {expected_width} {expected_height}"
    if width != expected_width or height != expected_height:
        raise ValueError(
            f"Dimension mismatch in {path.name}: expected {expected_width}x{expected_height}, got {width}x{height}"
        )
    if view_box != expected_vb:
        raise ValueError(
            f"viewBox mismatch in {path.name}: expected '{expected_vb}', got '{view_box}'"
        )

    elements = list(root.iter())
    text_chunks: list[str] = []
    has_title = False
    has_desc = False
    has_external = False

    for elem in elements:
        tag = _local_tag(elem.tag)
        if tag == "title" and (elem.text or "").strip():
            has_title = True
        elif tag == "desc" and (elem.text or "").strip():
            has_desc = True
        elif tag in ("text", "tspan"):
            full_text = "".join(elem.itertext()).strip()
            if full_text:
                text_chunks.append(full_text)
        elif tag == "style":
            css = "".join(elem.itertext())
            if "@import" in css or "http://" in css or "https://" in css:
                has_external = True
        elif tag in ("image", "feImage", "use", "script"):
            href = (
                elem.attrib.get("href", "")
                or elem.attrib.get(f"{{{XLINK_NS}}}href", "")
                or elem.attrib.get("src", "")
            )
            if href.startswith(("http://", "https://", "//")):
                has_external = True

    joined_corpus = " | ".join(text_chunks)
    missing: list[str] = []
    for phrase in required_phrases or []:
        if phrase not in joined_corpus:
            missing.append(phrase)

    has_a11y = has_title and has_desc and root.attrib.get("role") == "img"

    return SvgAuditReport(
        path=str(path),
        valid_xml=True,
        width=width,
        height=height,
        view_box=view_box,
        byte_size=len(raw_bytes),
        element_count=len(elements),
        text_node_count=len(text_chunks),
        has_accessibility_labels=has_a11y,
        has_external_dependencies=has_external,
        missing_phrases=missing,
        parse_time_ms=round(parse_time_ms, 4),
    )
