from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class Citation:
    platform: str
    query: str
    url: str
    title: str = ""


@dataclass
class SourceGroup:
    canonical_url: str
    domain: str
    occurrences: list[Citation] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical_url": self.canonical_url,
            "domain": self.domain,
            "occurrences": [asdict(item) for item in self.occurrences],
        }


@dataclass(frozen=True)
class ExtractedSource:
    canonical_url: str
    domain: str
    status: str
    fetch_method: str
    text: str
    char_count: int
    occurrences: list[dict[str, str]]
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
