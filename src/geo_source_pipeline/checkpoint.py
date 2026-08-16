from __future__ import annotations

import json
from pathlib import Path


class Checkpoint:
    def __init__(self, path: Path) -> None:
        self.path = Path(path)
        if self.path.exists():
            self.items = json.loads(self.path.read_text(encoding="utf-8"))
        else:
            self.items: dict[str, dict] = {}

    def get(self, canonical_url: str) -> dict | None:
        return self.items.get(canonical_url)

    def put(self, canonical_url: str, result: dict) -> None:
        self.items[canonical_url] = result
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.path.with_suffix(self.path.suffix + ".tmp")
        temporary.write_text(
            json.dumps(self.items, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        temporary.replace(self.path)
