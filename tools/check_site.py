#!/usr/bin/env python3
"""Static checks for the site. Run from the repository root:

    python3 tools/check_site.py

Checks: JSON validity, identical keys in all locales, every data-i18n key
exists, unused keys, one h1 per page, <html lang>, title/description keys,
images have alt text, local links and assets exist, no empty aria-label,
no phone-like numbers, no leftover template or placeholder text.
Exit code 1 if anything fails.
"""
import json
import pathlib
import re
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ["en", "ru", "kk"]
problems = []


def fail(msg):
    problems.append(msg)
    print("FAIL", msg)


def ok(msg):
    print("ok  ", msg)


# 1. locales -----------------------------------------------------------------
dicts = {}
for lang in LANGS:
    try:
        dicts[lang] = json.loads((ROOT / "locales" / f"{lang}.json").read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"locales/{lang}.json is not valid JSON: {exc}")
if len(dicts) == len(LANGS):
    ok("all locale files are valid JSON")
    base = set(dicts["en"])
    for lang in LANGS[1:]:
        missing, extra = base - set(dicts[lang]), set(dicts[lang]) - base
        if missing or extra:
            fail(f"{lang}.json key mismatch. missing={sorted(missing)} extra={sorted(extra)}")
        else:
            ok(f"{lang}.json has exactly the same {len(base)} keys as en.json")
    for lang in LANGS:
        empty = [k for k, v in dicts[lang].items() if not str(v).strip()]
        if empty:
            fail(f"{lang}.json has empty values: {empty}")

# Kazakh letters actually used (information only; no letter is required to appear)
if "kk" in dicts:
    letters = set("әғқңөұүһі") & set("".join(dicts["kk"].values()).lower())
    ok("Kazakh letters present in kk.json: " + " ".join(sorted(letters)))


# 2. HTML --------------------------------------------------------------------
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.keys = set()
        self.refs = []
        self.imgs_no_alt = []
        self.empty_aria = 0
        self.html_attrs = {}
        self.ids = []
        self.text = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.html_attrs = a
        if tag == "h1":
            self.h1 += 1
        if "data-i18n" in a:
            self.keys.add(a["data-i18n"])
        if "data-i18n-attr" in a:
            for pair in a["data-i18n-attr"].split(";"):
                self.keys.add(pair.split(":", 1)[1].strip())
        if tag == "img" and a.get("alt") is None and "data-i18n-attr" not in a:
            self.imgs_no_alt.append(a.get("src"))
        if a.get("aria-label") == "":
            self.empty_aria += 1
        if "id" in a:
            self.ids.append(a["id"])
        for attr in ("href", "src"):
            if attr in a and a[attr]:
                self.refs.append(a[attr])

    def handle_data(self, data):
        self.text += data


used_keys = set()
pages = sorted(ROOT.glob("*.html"))
for page in pages:
    p = Page()
    raw = page.read_text(encoding="utf-8")
    p.feed(raw)
    name = page.name
    if p.h1 != 1:
        fail(f"{name}: expected exactly one h1, found {p.h1}")
    if p.html_attrs.get("lang") != "en":
        fail(f"{name}: <html lang> should default to en")
    if not p.html_attrs.get("data-title-key"):
        fail(f"{name}: missing data-title-key")
    if name != "404.html" and not p.html_attrs.get("data-desc-key"):
        fail(f"{name}: missing data-desc-key")
    for key in {p.html_attrs.get("data-title-key"), p.html_attrs.get("data-desc-key")} - {None}:
        p.keys.add(key)
    for key in sorted(p.keys):
        used_keys.add(key)
        for lang in LANGS:
            if lang in dicts and key not in dicts[lang]:
                fail(f"{name}: key {key} missing in {lang}.json")
    if p.imgs_no_alt:
        fail(f"{name}: images without alt: {p.imgs_no_alt}")
    if p.empty_aria:
        fail(f"{name}: {p.empty_aria} empty aria-label attribute(s)")
    for ref in p.refs:
        if re.match(r"^(https?:|mailto:|#|data:)", ref):
            continue
        target = ref.split("#")[0].split("?")[0]
        if not target:
            continue
        path = (ROOT / target.lstrip("/")) if target.startswith("/") else (ROOT / target)
        if not path.exists():
            fail(f"{name}: missing local file {ref}")
    if re.search(r"bolt\.new/static|lorem ipsum|TODO", raw, re.I):
        fail(f"{name}: leftover template or placeholder text")
    dupes = {i for i in p.ids if p.ids.count(i) > 1}
    if dupes:
        fail(f"{name}: duplicate ids {sorted(dupes)}")
    ok(f"{name}: structure, keys, alt text and links checked")

# keys used only by JS
js_keys = set()
for js in (ROOT / "js").glob("*.js"):
    js_keys |= set(re.findall(r"'((?:nav|theme|contact)\.[A-Za-z]+)'", js.read_text(encoding="utf-8")))
    js_keys |= set(re.findall(r'data-i18n="([^"]+)"', js.read_text(encoding="utf-8")))
    for pair in re.findall(r'data-i18n-attr="([^"]+)"', js.read_text(encoding="utf-8")):
        js_keys |= {x.split(":", 1)[1] for x in pair.split(";")}
js_keys |= {"theme.toDark", "theme.toLight", "nav.menuOpen", "nav.menuClose", "nav.site", "nav.lang",
            "contact.copied", "contact.copy", "contact.privacy.title", "brand.tagline",
            "footer.tagline", "footer.built", "footer.ai"}
js_keys |= {f"nav.{n}" for n in ["home", "education", "subjects", "interests", "projects", "plans", "contact"]}
if "en" in dicts:
    unused = sorted(set(dicts["en"]) - used_keys - js_keys)
    if unused:
        fail(f"unused locale keys: {unused}")
    else:
        ok("no unused locale keys")

# 3. privacy ------------------------------------------------------------------
phone = re.compile(r"(?<!\d)(\+?\d[\d\s().-]{8,}\d)(?!\d)")
for path in list(ROOT.glob("*.html")) + list((ROOT / "locales").glob("*.json")):
    text = path.read_text(encoding="utf-8")
    for m in phone.finditer(text):
        if not re.fullmatch(r"\d{4}", m.group(1)):
            fail(f"{path.name}: phone-like number {m.group(1)!r}")
    if re.search(r"eldanabalseit670@gmail\.com", text) and path.suffix == ".html":
        fail(f"{path.name}: plain-text e-mail address in HTML (must be built in js/main.js)")
ok("privacy scan done (no phone-like numbers, no plain-text e-mail in HTML)")

# 4. leftovers -----------------------------------------------------------------
for leftover in ["package.json", "package-lock.json", "vite.config.js", ".bolt"]:
    if (ROOT / leftover).exists():
        fail(f"template leftover present: {leftover}")
ok("no Vite/bolt template leftovers")

print()
if problems:
    print(f"{len(problems)} problem(s) found")
    sys.exit(1)
print("ALL CHECKS PASSED")
