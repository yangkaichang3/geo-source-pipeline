from __future__ import annotations

import argparse
from pathlib import Path

from .pipeline import run_pipeline
from .report import write_outputs


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the synthetic GEO source demo")
    parser.add_argument("--citations", type=Path, default=Path("examples/citations.json"))
    parser.add_argument("--fixture-map", type=Path, default=Path("examples/fixture-map.json"))
    parser.add_argument("--html-root", type=Path, default=Path("examples/html"))
    parser.add_argument("--output", type=Path, default=Path("output"))
    args = parser.parse_args()

    checkpoint = args.output / "checkpoint.json"
    result = run_pipeline(
        args.citations,
        args.fixture_map,
        args.html_root,
        checkpoint,
    )
    json_path, markdown_path = write_outputs(result, args.output)
    print(f"Wrote {json_path}")
    print(f"Wrote {markdown_path}")
