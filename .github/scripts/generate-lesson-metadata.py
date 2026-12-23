#!/usr/bin/env python3
"""Fill missing metadata for published Python lessons before Pages upload."""
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://salpmusic.github.io/tools/python/"

class Head(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.meta = {}
        self.canonical = None
        self.title_parts = []
        self.in_title = False
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = a.get("content") or ""
        elif tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical = a.get("href")
    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
    @property
    def title(self):
        return "".join(self.title_parts).strip()

def esc(value):
    return html.escape(value, quote=True)

def clean(value):
    return re.sub(r"\s+", " ", str(value or "")).strip()

def process(lesson):
    ref = lesson.get("html", "")
    if not isinstance(ref, str) or not re.fullmatch(r"lessons/[0-9]+\.html", ref):
        raise ValueError(f"Unexpected published lesson path: {ref!r}")
    path = ROOT / "python" / ref
    original = path.read_bytes().decode("utf-8")
    match = re.search(r"</head\s*>", original, re.I)
    if not match:
        raise ValueError(f"{ref} is missing a closing head")
    before, rest = original[:match.start()], original[match.start():]
    head = Head(before)
    robots = " ".join(head.meta.get(x, "") for x in ("robots", "googlebot")).lower().replace(",", " ").split()
    if "noindex" in robots or "none" in robots:
        return "skipped_noindex", None
    url = BASE + ref
    if head.canonical and head.canonical != url:
        return "skipped_canonical", None
    topic = clean(lesson["title"])
    goal = clean(lesson["goal"]).rstrip("。")
    no = int(lesson["no"])
    if not topic or not goal:
        raise ValueError(f"{ref} is missing its title or goal")
    title = head.title or f"Python入門 第{no}回 {topic} | salp Tools"
    # The published lesson's own title is kept when present.
    description = head.meta.get("description") or (
        f"Python入門 第{no}回。{goal}。BASIC経験者・初心者向けの無料レッスンで、コード例を読みながら学べます。"
    )
    tags = []
    if not head.title:
        tags.append(f"<title>{esc(title)}</title>")
    if "description" not in head.meta:
        tags.append(f'<meta name="description" content="{esc(description)}">')
    elif not head.meta["description"].strip():
        raise ValueError(f"{ref} has an empty existing description")
    if not head.canonical:
        tags.append(f'<link rel="canonical" href="{esc(url)}">')
    fields = {
        "og:type": "article", "og:url": url, "og:title": title, "og:description": description,
        "twitter:card": "summary", "twitter:title": title, "twitter:description": description,
    }
    for key, value in fields.items():
        if key not in head.meta:
            attr = "property" if key.startswith("og:") else "name"
            tags.append(f'<meta {attr}="{key}" content="{esc(value)}">')
    if not tags:
        return "unchanged", None
    result = before + "\n" + "\n".join(tags) + "\n" + rest
    new_head = Head(result[:re.search(r"</head\s*>", result, re.I).start()])
    assert new_head.title == title and new_head.canonical == url
    assert new_head.meta.get("description")
    assert result[result.index(rest):] == rest
    return "updated", (path, result.encode("utf-8"))

def main():
    manifest = json.loads((ROOT / "python/lessons.json").read_text(encoding="utf-8-sig"))
    lessons = manifest["lessons"]
    if not lessons:
        raise ValueError("No published Python lessons")
    paths = [x["html"] for x in lessons]
    if len(set(paths)) != len(paths):
        raise ValueError("Duplicate published lesson paths")
    stats = {}
    changes = []
    for lesson in lessons:
        status, change = process(lesson)
        stats[status] = stats.get(status, 0) + 1
        if change:
            changes.append(change)
    for path, output in changes:
        path.write_bytes(output)
    print(f"Python lesson metadata: {len(lessons)} published lessons; {stats}")

if __name__ == "__main__":
    main()
