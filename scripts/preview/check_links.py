#!/usr/bin/env python3
"""Checks the built site: every link and picture inside the site points to a file
that exists, and every #anchor to an id on its page. Usage: check_links.py <site dir>"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

site = Path(sys.argv[1])


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id" and value:
                self.ids.add(value)
            if name in ("href", "src") and value:
                self.links.append(value)


def target(path):
    """The file a site path is served from, or None."""
    f = site / unquote(path).lstrip("/")
    for c in (f, f / "index.html", f.with_name(f.name + ".html")):
        if c.is_file():
            return c
    return None


pages = {p: Page() for p in site.rglob("*.html")}
for p, parser in pages.items():
    parser.feed(p.read_text(encoding="utf-8"))
problems = []
for p, parser in pages.items():
    name = "/" + str(p.relative_to(site))
    for link in parser.links:
        u = urlsplit(link)
        if u.scheme or link.startswith("//") or u.scheme in ("mailto", "tel"):
            continue
        if link.startswith("#"):
            if u.fragment and u.fragment not in parser.ids:
                problems.append(f"{name}: no id for {link}")
            continue
        path = u.path if u.path.startswith("/") else str((Path("/" + str(p.relative_to(site))).parent / u.path))
        found = target(path)
        if not found:
            problems.append(f"{name}: {link} not found")
        elif u.fragment and found in pages and u.fragment not in pages[found].ids:
            problems.append(f"{name}: no id for {link}")
for x in problems:
    print(x)
print(f"{len(pages)} pages, {len(problems)} broken link(s)")
sys.exit(1 if problems else 0)
