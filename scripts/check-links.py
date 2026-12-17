#!/usr/bin/env python3
"""Check internal links in the checked-out site, offline.

Checks every href and src in *.html against local files and ids. External
links are ignored. The console/ directory is assembled by pages.yml at deploy
time, so links into it are ignored here.
"""
import os
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
site_prefixes = ("http:", "https:", "mailto:", "tel:", "data:", "javascript:")


class Pages(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value is None:
                continue
            if name == "id" or (name == "name" and tag == "a"):
                self.ids.add(value)
            if name in ("href", "src"):
                self.links.append((tag, name, value))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def target_file(path):
    if os.path.isdir(path):
        return os.path.join(path, "index.html")
    return path


pages = {}
for base, dirs, files in os.walk(root):
    dirs[:] = [d for d in dirs if d not in (".git", ".github", "scripts")]
    for name in files:
        if name.endswith(".html"):
            full = os.path.join(base, name)
            parser = Pages()
            with open(full, encoding="utf-8") as f:
                parser.feed(f.read())
            pages[full] = parser

errors = []
for page, parser in sorted(pages.items()):
    relpage = os.path.relpath(page, root)
    for tag, attr, raw in parser.links:
        value = raw.strip()
        if not value or value.startswith("//"):
            continue
        parts = urlsplit(value)
        if parts.scheme.lower() in ("http", "https", "mailto", "tel", "data", "javascript"):
            continue
        if parts.scheme:
            continue
        target_rel = unquote(parts.path)
        if target_rel.startswith("/"):
            candidate = os.path.normpath(os.path.join(root, target_rel.lstrip("/")))
        else:
            candidate = os.path.normpath(os.path.join(os.path.dirname(page), target_rel)) if target_rel else page
        if os.path.commonpath([root, candidate]) != root:
            errors.append(f"{relpage}: <{tag} {attr}=\"{raw}\"> points outside the site")
            continue
        target = target_file(candidate)
        reltarget = os.path.relpath(candidate, root)
        if reltarget == "console" or reltarget.startswith("console" + os.sep):
            continue
        if not os.path.isfile(target):
            errors.append(f"{relpage}: <{tag} {attr}=\"{raw}\"> missing {reltarget}")
            continue
        if parts.fragment and target.endswith(".html"):
            ids = pages.get(target)
            if ids is None:
                ids = Pages()
                with open(target, encoding="utf-8") as f:
                    ids.feed(f.read())
                pages[target] = ids
            if unquote(parts.fragment) not in ids.ids:
                errors.append(f"{relpage}: <{tag} {attr}=\"{raw}\"> missing id {parts.fragment} in {reltarget}")

if errors:
    for line in errors:
        print(line)
    print(f"{len(errors)} broken internal link(s)")
    sys.exit(1)
print(f"checked {len(pages)} HTML files: all internal links resolve")
