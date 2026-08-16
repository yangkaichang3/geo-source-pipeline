from __future__ import annotations

from .models import Citation, SourceGroup
from .normalize import canonicalize_url, domain_from_url


def group_citations(citations: list[Citation]) -> list[SourceGroup]:
    groups: dict[str, SourceGroup] = {}
    order: list[str] = []
    for citation in citations:
        canonical = canonicalize_url(citation.url)
        if not canonical:
            continue
        if canonical not in groups:
            groups[canonical] = SourceGroup(canonical, domain_from_url(canonical))
            order.append(canonical)
        groups[canonical].occurrences.append(citation)
    return [groups[key] for key in order]
