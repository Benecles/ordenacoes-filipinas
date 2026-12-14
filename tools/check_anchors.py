#!/usr/bin/env python3
"""Check local HTML links from the homepage and all course pages, including legacy lessons."""
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.anchors.add(attributes["id"])
        if tag == "a":
            if attributes.get("name"):
                self.anchors.add(attributes["name"])
            if attributes.get("href"):
                self.links.append(attributes["href"].strip())


def check(root):
    @lru_cache(maxsize=None)
    def read(path):
        return Page(path.read_text(encoding="utf-8", errors="replace"))

    problems = []
    pages = [root / "index.html", *sorted((root / "courses").rglob("*.html"))]
    for page in pages:
        for href in dict.fromkeys(read(page).links):
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            path = unquote(url.path)
            if not path:
                target = page
            else:
                base = root if path.startswith("/") else page.parent
                target = (base / path.lstrip("/")).resolve()
            if not target.is_relative_to(root):
                continue
            if target.is_dir():
                target = target / "index.html"
            if target.suffix.lower() not in (".html", ".htm"):
                continue
            name = unquote(url.fragment.split(":~:text=", 1)[0])
            if not target.is_file():
                problems.append((page.relative_to(root), "page", href))
            elif name and name not in read(target).anchors:
                problems.append((page.relative_to(root), "anchor", href))
    return len(pages), problems


def main():
    count, problems = check(ROOT)
    for page, kind, href in problems:
        print(f"FAIL {page}: link to missing {kind} {href}")
    status = "FAIL" if problems else "PASS"
    print(f"anchors: {status} ({count} pages, {len(problems)} dead links)")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
