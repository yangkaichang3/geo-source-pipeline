from __future__ import annotations

from collections import Counter


def aggregate_sources(sources: list[dict]) -> dict:
    domain_occurrences: Counter[str] = Counter()
    query_occurrences: Counter[str] = Counter()
    platform_occurrences: Counter[str] = Counter()

    for source in sources:
        for occurrence in source["occurrences"]:
            domain_occurrences[source["domain"]] += 1
            query_occurrences[occurrence["query"]] += 1
            platform_occurrences[occurrence["platform"]] += 1

    return {
        "by_domain": dict(domain_occurrences.most_common()),
        "by_query": dict(query_occurrences.most_common()),
        "by_platform": dict(platform_occurrences.most_common()),
    }
