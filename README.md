# GEO Source Pipeline

An exploratory prototype built to validate whether citations from AI answers could be transformed into a clean, comparable corpus for GEO source analysis. It prioritizes workflow validation and inspectable data transformations over production crawling scale.

## At a glance

| | |
| --- | --- |
| **Problem** | Raw AI citations contain duplicate pages, tracking parameters, inconsistent URL forms, and extraction failures that make simple counts unreliable. |
| **My role** | Framed the source-analysis question, defined URL identity and provenance rules, separated extraction states, designed checkpoint behavior, and evaluated what the pipeline could support as product evidence. |
| **Prototype outcome** | A deterministic demo transforms four fictional citation occurrences into three canonical sources while preserving where each citation appeared and reusing completed checkpoints. |
| **Evidence in this repo** | URL normalization, provenance-preserving deduplication, fixture extraction, atomic checkpoints, aggregation, unit tests, CI, and a synthetic end-to-end report. |

**Start with the result:** [read the synthetic sample report](docs/sample-report.md). It exposes the normalized sources, occurrence counts, extraction states, and interpretation boundary without collecting live pages.

## Why

AI answers may expose citations in different UI structures and URL forms. The same page can appear several times with tracking parameters, fragments, and platform-specific metadata. Raw links are therefore a weak foundation for source analysis.

The product hypothesis was that citation extraction followed by normalization, deduplication, text cleaning, checkpointing, and aggregation could make recurring source patterns visible.

## What I explored

```mermaid
flowchart LR
    A[Synthetic AI citations] --> N[URL normalization]
    N --> D[Deduplication]
    D --> F[Fixture fetch boundary]
    F --> E[Main-text extraction]
    E --> C[Checkpoint]
    C --> G[Domain/query aggregation]
    G --> O[JSON and Markdown report]
```

## Run the synthetic demo

Requirements: Python 3.11+

```bash
python -m pip install -e .
geo-source-demo --output output
python -m unittest discover -s tests -v
```

The demo processes four citation occurrences into three canonical sources and writes:

- `output/source-results.json`
- `output/source-report.md`
- `output/checkpoint.json`

Running it again demonstrates checkpoint reuse.

## Technical exploration

- URL canonicalization with tracking removal and stable query ordering;
- occurrence-preserving deduplication;
- fixture or live-fetch adapter boundary;
- focused `<main>`/`<article>` extraction with fallback;
- explicit `ok`, `too_short`, and `failed` states;
- atomic JSON checkpoint updates;
- domain, query, and platform aggregation;
- deterministic tests and CI.

## Product decisions

### Deduplicate the page, preserve the evidence

Collapsing duplicate URLs should not erase where a citation appeared. Each canonical source therefore retains its platform and query occurrences.

### Empty and broken extraction are different

A short page, a failed fetch, and a successfully extracted article have different analytical value. The pipeline keeps these states explicit instead of treating every URL as equivalent evidence.

### Saved fixtures make the demo reproducible

Live pages change and may restrict automated access. The public demo uses synthetic saved HTML so the data transformation can be inspected without network, copyright, or account dependencies.

## What I learned

- Citation counts are misleading until URL identity is normalized.
- Platform extraction and web-page extraction fail for different reasons and should be observed separately.
- Checkpoints are product behavior, not only an engineering optimization: they determine whether interrupted research can be trusted and resumed.
- Aggregation is useful only when provenance survives cleaning and deduplication.

## Limitations

- The repository does not extract citations from live AI products.
- The standard-library HTML extractor is intentionally small and not a general web-content parser.
- JavaScript rendering, robots policies, rate limiting, consent, and site-specific restrictions are outside the fixture demo.
- The examples do not reproduce real articles or customer corpora.
- This is not a production crawler or a recommendation to crawl any particular service.

## Productionization gap

A production workflow would need a compliant acquisition policy, platform adapters with regression tests, a robust extraction library and rendering fallback, content hashing, durable queues, rate controls, observability, reprocessing rules, retention controls, and human review of failed or ambiguous sources.

## Development approach

Built rapidly with AI-assisted coding during GEO business exploration. My role was to define the source-analysis problem, separate platform and webpage failure states, design URL identity and provenance rules, specify checkpoints and aggregation, and evaluate what the pipeline could and could not support as product evidence.

## Privacy and copyright

All citations, domains, titles, pages, queries, and outputs under `examples/` are synthetic. Reserved example domains are used, and fixture pages were written specifically for this repository. The public Git history was created from scratch after privacy review.

## License

Source is published for portfolio review and educational inspection. See [LICENSE](LICENSE).
