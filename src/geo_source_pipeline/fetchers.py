from __future__ import annotations

import json
from pathlib import Path
from typing import Protocol

from .normalize import canonicalize_url


class SourceFetcher(Protocol):
    def fetch(self, url: str) -> tuple[str, str]: ...


class FixtureFetcher:
    """Fetch synthetic saved HTML without making network requests."""

    def __init__(self, mapping_path: Path, html_root: Path) -> None:
        raw_mapping = json.loads(Path(mapping_path).read_text(encoding="utf-8"))
        self.mapping = {canonicalize_url(key): value for key, value in raw_mapping.items()}
        self.html_root = Path(html_root)

    def fetch(self, url: str) -> tuple[str, str]:
        canonical = canonicalize_url(url)
        try:
            filename = self.mapping[canonical]
        except KeyError as exc:
            raise LookupError(f"no synthetic HTML fixture for {canonical}") from exc
        return (self.html_root / filename).read_text(encoding="utf-8"), "saved-fixture"
