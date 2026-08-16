from __future__ import annotations

import re
from html.parser import HTMLParser


class _TextExtractor(HTMLParser):
    SKIP_TAGS = {"script", "style", "noscript", "svg", "nav", "footer"}
    FOCUS_TAGS = {"main", "article"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.skip_depth = 0
        self.focus_depth = 0
        self.all_text: list[str] = []
        self.focus_text: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        lowered = tag.lower()
        if lowered in self.SKIP_TAGS:
            self.skip_depth += 1
        if lowered in self.FOCUS_TAGS:
            self.focus_depth += 1

    def handle_endtag(self, tag: str) -> None:
        lowered = tag.lower()
        if lowered in self.SKIP_TAGS and self.skip_depth:
            self.skip_depth -= 1
        if lowered in self.FOCUS_TAGS and self.focus_depth:
            self.focus_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.skip_depth:
            return
        cleaned = re.sub(r"\s+", " ", data).strip()
        if not cleaned:
            return
        self.all_text.append(cleaned)
        if self.focus_depth:
            self.focus_text.append(cleaned)


def extract_main_text(html: str) -> str:
    parser = _TextExtractor()
    parser.feed(html)
    parts = parser.focus_text or parser.all_text
    return "\n".join(parts).strip()
