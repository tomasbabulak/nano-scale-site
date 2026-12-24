#!/usr/bin/env python3
"""Check the site before publishing: python3 scripts/check.py

The pages the App Store listing links to exist, every relative link and
#anchor leads somewhere, and every page has a title and a language.
"""
import pathlib
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = ["index.html", "privacy/index.html", "support/index.html", "style.css"]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.tags, self.lang = [], set(), set(), None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.add(tag)
        if tag == "html":
            self.lang = attrs.get("lang")
        if "id" in attrs:
            self.ids.add(attrs["id"])
        self.links += [attrs[a] for a in ("href", "src") if attrs.get(a)]


errors = [f"missing: {name}" for name in REQUIRED if not (ROOT / name).is_file()]
pages = {path: Page(path) for path in sorted(ROOT.rglob("*.html")) if "_site" not in path.parts}
for path, page in pages.items():
    name = path.relative_to(ROOT)
    if "title" not in page.tags or not page.lang:
        errors.append(f"{name}: no title or language")
    for link in page.links:
        if link.startswith(("https://", "mailto:")):
            continue
        target, _, anchor = link.partition("#")
        file = (path.parent / target).resolve() if target else path
        if file.is_dir():
            file /= "index.html"
        if not file.is_file():
            errors.append(f"{name}: broken link {link}")
        elif anchor and file in pages and anchor not in pages[file].ids:
            errors.append(f"{name}: no #{anchor} in {link}")
print("\n".join(errors) or f"{len(pages)} pages OK")
sys.exit(1 if errors else 0)
