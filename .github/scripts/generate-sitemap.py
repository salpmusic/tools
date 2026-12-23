#!/usr/bin/env python3
"""Generate the public Pages sitemap from linked pages and published lessons."""
import json
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import urljoin, urlsplit, unquote, quote
import xml.etree.ElementTree as ET

BASE = "https://salpmusic.github.io/tools/"
ROOT = Path(__file__).resolve().parents[2]
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
# Member-only chat is linked publicly but should not be promoted to search engines.
EXCLUDED = {"chat.html"}
COLLECTIONS = ("python/index.html", "railway/index.html", "mv/index.html")

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.canonical = None
        self.noindex = False
        self.base = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        rel = (a.get("rel") or "").lower().split()
        if tag == "a" and a.get("href") and "nofollow" not in rel:
            self.links.append(a["href"])
        if tag == "base" and a.get("href"):
            self.base = a["href"]
        if tag == "link" and "canonical" in rel and a.get("href"):
            self.canonical = a["href"]
        if tag == "meta" and (a.get("name") or "").lower() in ("robots", "googlebot"):
            tokens = (a.get("content") or "").lower().replace(",", " ").split()
            if "noindex" in tokens or "none" in tokens:
                self.noindex = True

def read_page(path):
    page = Page()
    page.feed((ROOT / path).read_text(encoding="utf-8-sig", errors="replace"))
    return page

def resolve(ref, source=BASE):
    try:
        u = urlsplit(urljoin(source, ref))
    except ValueError:
        return None
    if u.scheme != "https" or u.netloc != "salpmusic.github.io" or not u.path.startswith("/tools/"):
        return None
    path = unquote(u.path[len("/tools/"):])
    if ".." in PurePosixPath(path).parts or "\\" in path or path.startswith("/"):
        return None
    if not path or path.endswith("/"):
        path += "index.html"
    elif (ROOT / path).is_dir():
        path += "/index.html"
    if not path.lower().endswith((".html", ".htm")) or not (ROOT / path).is_file():
        return None
    return path

def public_url(path):
    if path == "index.html":
        path = ""
    elif path.endswith("/index.html"):
        path = path[:-len("index.html")]
    return BASE + quote(path, safe="/-._~")

def main():
    candidates = {"index.html"}
    for source in ("index.html", *COLLECTIONS):
        if not (ROOT / source).is_file():
            continue
        page = read_page(source)
        if page.noindex:
            continue
        origin = urljoin(public_url(source), page.base) if page.base else public_url(source)
        candidates.add(source)
        for link in page.links:
            path = resolve(link, origin)
            if path:
                candidates.add(path)

    manifest = ROOT / "python/lessons.json"
    if manifest.is_file():
        data = json.loads(manifest.read_text(encoding="utf-8-sig"))
        for lesson in data.get("lessons", []):
            ref = lesson.get("html")
            if not isinstance(ref, str):
                continue
            path = resolve(ref, BASE + "python/")
            if path and path.startswith("python/lessons/"):
                candidates.add(path)

    urls = set()
    excluded = []
    for path in sorted(candidates):
        if path in EXCLUDED:
            excluded.append((path, "member only"))
            continue
        page = read_page(path)
        if page.noindex:
            excluded.append((path, "noindex"))
            continue
        if page.canonical:
            origin = urljoin(public_url(path), page.base) if page.base else public_url(path)
            if resolve(page.canonical, origin) != path:
                excluded.append((path, "different or unavailable canonical"))
                continue
        urls.add(public_url(path))
    if BASE not in urls:
        raise ValueError("Homepage is missing from sitemap")
    ET.register_namespace("", NS)
    root = ET.Element(f"{{{NS}}}urlset")
    for url in sorted(urls):
        ET.SubElement(ET.SubElement(root, f"{{{NS}}}url"), f"{{{NS}}}loc").text = url
    ET.indent(root, space="  ")
    output = ROOT / "sitemap.xml"
    ET.ElementTree(root).write(output, encoding="utf-8", xml_declaration=True)
    assert len(ET.parse(output).getroot()) == len(urls)
    print(f"Sitemap: {len(urls)} public URLs ({len(excluded)} excluded)")
    for path, reason in excluded:
        print(f"Excluded: {path} ({reason})")

if __name__ == "__main__":
    main()
