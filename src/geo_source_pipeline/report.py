from __future__ import annotations

import json
from pathlib import Path


def render_markdown(result: dict) -> str:
    lines = [
        "# Synthetic GEO Source Analysis",
        "",
        "> Generated from fictional citations and locally saved synthetic HTML.",
        "",
        "## Overview",
        f"- Citation occurrences: {result['citation_count']}",
        f"- Unique canonical sources: {result['unique_source_count']}",
        "",
        "## Sources",
        "",
    ]
    for source in result["sources"]:
        lines.extend(
            [
                f"### {source['domain']}",
                f"- Canonical URL: `{source['canonical_url']}`",
                f"- Status: {source['status']}",
                f"- Occurrences: {len(source['occurrences'])}",
                f"- Extracted characters: {source['char_count']}",
                "",
            ]
        )

    lines.extend(["## Domain occurrence counts", ""])
    for domain, count in result["aggregates"]["by_domain"].items():
        lines.append(f"- {domain}: {count}")

    lines.extend(
        [
            "",
            "## Interpretation boundary",
            "",
            "This demo validates normalization, extraction, checkpointing, and aggregation "
            "mechanics. It does not collect live third-party pages or reproduce customer corpora.",
        ]
    )
    return "\n".join(lines) + "\n"


def write_outputs(result: dict, output_dir: Path) -> tuple[Path, Path]:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "source-results.json"
    markdown_path = output_dir / "source-report.md"
    json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    markdown_path.write_text(render_markdown(result), encoding="utf-8")
    return json_path, markdown_path
