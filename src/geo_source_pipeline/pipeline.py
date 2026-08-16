from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from .aggregate import aggregate_sources
from .checkpoint import Checkpoint
from .dedup import group_citations
from .extract import extract_main_text
from .fetchers import FixtureFetcher, SourceFetcher
from .models import Citation, ExtractedSource


def _load_citations(path: Path) -> list[Citation]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return [Citation(**item) for item in payload]


def run_pipeline(
    citations_path: Path,
    fixture_map_path: Path,
    html_root: Path,
    checkpoint_path: Path,
    *,
    fetcher: SourceFetcher | None = None,
) -> dict:
    citations = _load_citations(citations_path)
    groups = group_citations(citations)
    source_fetcher = fetcher or FixtureFetcher(fixture_map_path, html_root)
    checkpoint = Checkpoint(checkpoint_path)
    extracted: list[dict] = []

    for group in groups:
        cached = checkpoint.get(group.canonical_url)
        if cached:
            extracted.append(cached)
            continue

        occurrence_dicts = [asdict(item) for item in group.occurrences]
        try:
            html, method = source_fetcher.fetch(group.canonical_url)
            text = extract_main_text(html)
            status = "ok" if len(text) >= 80 else "too_short"
            item = ExtractedSource(
                canonical_url=group.canonical_url,
                domain=group.domain,
                status=status,
                fetch_method=method,
                text=text,
                char_count=len(text),
                occurrences=occurrence_dicts,
            ).to_dict()
        except (OSError, LookupError, ValueError) as exc:
            item = ExtractedSource(
                canonical_url=group.canonical_url,
                domain=group.domain,
                status="failed",
                fetch_method="fixture",
                text="",
                char_count=0,
                occurrences=occurrence_dicts,
                error=str(exc),
            ).to_dict()

        checkpoint.put(group.canonical_url, item)
        extracted.append(item)

    return {
        "prototype_scope": "synthetic-fixture-demo",
        "citation_count": len(citations),
        "unique_source_count": len(groups),
        "sources": extracted,
        "aggregates": aggregate_sources(extracted),
    }
