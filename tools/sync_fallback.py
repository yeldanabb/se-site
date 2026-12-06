#!/usr/bin/env python3
"""Copy the English text from locales/en.json into the HTML pages.

Every page ships English text inside its data-i18n elements, so the site stays
readable if JavaScript or a locale file fails to load. JavaScript replaces that
text with the chosen language. Run this after you change en.json or a page:

    python3 tools/sync_fallback.py

It is safe to run repeatedly. It also fills <title> and the meta description.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EN = json.loads((ROOT / "locales" / "en.json").read_text(encoding="utf-8"))

TEXT_RE = re.compile(r'(<(\w+)\b[^>]*\bdata-i18n="([^"]+)"[^>]*>)([^<]*)(</\2>)')
TAG_ATTR_RE = re.compile(r'<[^>]*\bdata-i18n-attr="([^"]+)"[^>]*>')


def fill_text(match):
    key = match.group(3)
    if key not in EN:
        print(f"  ! unknown key {key}")
        return match.group(0)
    return match.group(1) + html.escape(EN[key], quote=False) + match.group(5)


def fill_attrs(match):
    tag = match.group(0)
    for pair in match.group(1).split(";"):
        attr, _, key = pair.partition(":")
        attr, key = attr.strip(), key.strip()
        if key not in EN:
            continue
        value = html.escape(EN[key], quote=True)
        if re.search(rf'\s{attr}="[^"]*"', tag):
            tag = re.sub(rf'(\s{attr}=")[^"]*(")', lambda m: m.group(1) + value + m.group(2), tag, count=1)
        else:
            tag = tag[:-1].rstrip("/ ").rstrip() + f' {attr}="{value}">'
    return tag


def sync(path):
    text = path.read_text(encoding="utf-8")
    original = text
    text = TEXT_RE.sub(fill_text, text)
    text = TAG_ATTR_RE.sub(fill_attrs, text)

    title_key = re.search(r'data-title-key="([^"]+)"', text)
    if title_key and title_key.group(1) in EN:
        text = re.sub(r"<title>[^<]*</title>", "<title>" + html.escape(EN[title_key.group(1)], quote=False) + "</title>", text, count=1)
    desc_key = re.search(r'data-desc-key="([^"]+)"', text)
    if desc_key and desc_key.group(1) in EN:
        value = html.escape(EN[desc_key.group(1)], quote=True)
        text = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + value + m.group(2), text, count=1)

    if text != original:
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"updated {path.name}")
    else:
        print(f"unchanged {path.name}")


if __name__ == "__main__":
    pages = sorted(ROOT.glob("*.html"))
    if not pages:
        sys.exit("no HTML pages found")
    for page in pages:
        sync(page)
