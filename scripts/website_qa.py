#!/usr/bin/env python3
"""Static-site regression checks for local links, anchors and duplicate IDs."""
# Runs in the Website QA GitHub Actions workflow on site changes.

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "archive"}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.duplicates: set[str] = set()
        self.links: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)
        for attribute in ("href", "src"):
            value = values.get(attribute)
            if value:
                self.links.append((attribute, value))


def local_target(page: Path, raw_url: str) -> tuple[Path, str]:
    parsed = urlsplit(raw_url)
    path_part = unquote(parsed.path)
    target = (ROOT / path_part.lstrip("/")) if path_part.startswith("/") else (page.parent / path_part)
    if not path_part:
        target = page
    target = target.resolve()
    if target.is_dir() or (not target.suffix and not target.exists()):
        target = target / "index.html"
    return target, unquote(parsed.fragment)


def main() -> int:
    pages = sorted(
        path for path in ROOT.rglob("*.html")
        if not any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts)
    )
    parsed_pages: dict[Path, PageParser] = {}
    failures: list[str] = []

    for page in pages:
        parser = PageParser()
        parser.feed(page.read_text(encoding="utf-8"))
        parsed_pages[page.resolve()] = parser
        if parser.duplicates:
            failures.append(
                f"{page.relative_to(ROOT)}: duplicate IDs: {', '.join(sorted(parser.duplicates))}"
            )

    for stylesheet in ROOT.rglob("*.css"):
        if any(part in SKIP_DIRS for part in stylesheet.relative_to(ROOT).parts):
            continue
        css = stylesheet.read_text(encoding="utf-8")
        for raw_url in re.findall(r"url\\(\\s*['\\\"]?([^)'\"\\s]+)", css, flags=re.IGNORECASE):
            scheme = urlsplit(raw_url).scheme.lower()
            if scheme or raw_url.startswith(("//", "#")):
                continue
            target, _ = local_target(stylesheet, raw_url)
            if not target.is_file():
                failures.append(
                    f"{stylesheet.relative_to(ROOT)}: missing CSS asset: {raw_url}"
                )

    for page, parser in parsed_pages.items():
        for attribute, raw_url in parser.links:
            scheme = urlsplit(raw_url).scheme.lower()
            if scheme or raw_url.startswith("//"):
                continue
            target, fragment = local_target(page, raw_url)
            if not target.is_file():
                failures.append(
                    f"{page.relative_to(ROOT)}: missing local {attribute}: {raw_url}"
                )
                continue
            if fragment and target.suffix.lower() == ".html":
                target_parser = parsed_pages.get(target)
                if target_parser and fragment not in target_parser.ids:
                    failures.append(
                        f"{page.relative_to(ROOT)}: missing anchor #{fragment} in "
                        f"{target.relative_to(ROOT)}"
                    )

    if failures:
        print("Website QA failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(
        f"Website QA passed: {len(pages)} HTML pages; "
        "all local href/src targets and HTML anchors resolve; no duplicate IDs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
