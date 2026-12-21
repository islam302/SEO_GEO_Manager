"""Validate a blog patch file against SEO/seo-geo/data/articles.json.

Usage:  python -I validate_patches.py <patches.json> [articles.json]

Each patch is {"slug", "field", "old", "new", "reason"} where "field" is the
dashboard field name (body_ar, body, title_ar, title, excerpt_ar, excerpt,
meta_title_ar, meta_title, meta_description_ar, meta_description).

Checks:
  * every patch targets a known slug and field;
  * patches are applied in file order per (slug, field) and "old" must occur
    exactly once in the field text at the moment it is applied;
  * on the final text of every touched article: no demo claims, no currency
    (جنيه / EGP / $), no em dash in Arabic fields;
  * every markdown link added by a patch points to a page that exists
    (live post, draft slug, service/project/contact page) or to https://.
Exits 1 on any failure.
"""
import json
import os
import re
import sys

FIELD_MAP = {
    "body_ar": "content",
    "body": "contentEn",
    "title_ar": "title",
    "title": "titleEn",
    "excerpt_ar": "excerpt",
    "excerpt": "excerptEn",
    "meta_title_ar": "metaTitle",
    "meta_title": "metaTitleEn",
    "meta_description_ar": "metaDesc",
    "meta_description": "metaDescEn",
}
AR_FIELDS = {"body_ar", "title_ar", "excerpt_ar", "meta_title_ar", "meta_description_ar"}

LIVE_POSTS = {
    "website-or-mobile-app-or-custom-software",
    "build-app-for-gulf-market-saudi-uae-kuwait",
    "erp-crm-system-cost-small-business",
    "website-development-cost-egypt-gulf",
    "mobile-app-development-cost-egypt-gulf",
    "arabic-rtl-ux-mistakes",
    "flutter-vs-react-native",
    "how-to-choose-a-software-development-company",
    "organize-whatsapp-website-sheet-orders",
    "store-inventory-not-accurate-causes-and-fix",
}
# Drafts that stay drafts (rewrite / merge): never link to them.
NO_LINK = {
    "teacher-accounts-and-payouts-for-online-academies",
    "ksa-build-your-system-step-by-step-one-unit-at-a-time",
}
STATIC_PAGES = {
    "/ar/services/custom-software-development",
    "/services/custom-software-development",
    "/ar/projects/etqan-tutor",
    "/projects/etqan-tutor",
    "/ar/contact",
    "/contact",
}

FORBIDDEN_ALL = [
    (re.compile(r"Demo\s*جاهز"), "Demo جاهز"),
    (re.compile(r"ready\s+demo", re.I), "ready demo"),
    (re.compile(r"\bdemo\b", re.I), "demo"),
    (re.compile(r"جنيه"), "جنيه"),
    (re.compile(r"\bEGP\b"), "EGP"),
    (re.compile(r"\$"), "$"),
]
EM_DASH = "\u2014"
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    patch_path = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    articles_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "..", "data", "articles.json")

    with open(articles_path, encoding="utf-8") as f:
        articles = {a["slug"]: a for a in json.load(f)}
    with open(patch_path, encoding="utf-8") as f:
        patches = json.load(f)

    allowed_slugs = (set(articles) | LIVE_POSTS) - NO_LINK
    errors = []
    texts = {}  # (slug, field) -> current text
    touched = set()

    for i, p in enumerate(patches):
        tag = f"#{i} {p.get('slug')}/{p.get('field')}"
        for k in ("slug", "field", "old", "new", "reason"):
            if not isinstance(p.get(k), str) or (k != "new" and not p.get(k)):
                errors.append(f"{tag}: missing/empty '{k}'")
        slug, field = p.get("slug"), p.get("field")
        if slug not in articles:
            errors.append(f"{tag}: unknown slug")
            continue
        if field not in FIELD_MAP:
            errors.append(f"{tag}: unknown field")
            continue
        key = (slug, field)
        if key not in texts:
            texts[key] = articles[slug][FIELD_MAP[field]] or ""
        cur = texts[key]
        n = cur.count(p["old"])
        if n != 1:
            errors.append(f"{tag}: 'old' occurs {n} times: {p['old'][:80]!r}")
            continue
        texts[key] = cur.replace(p["old"], p["new"], 1)
        touched.add(slug)
        for url in LINK_RE.findall(p["new"]):
            if url.startswith("https://"):
                continue
            path = url.split("#")[0].rstrip("/")
            m = re.fullmatch(r"/(?:ar/)?blog/([a-z0-9-]+)", path)
            if m:
                if m.group(1) not in allowed_slugs:
                    errors.append(f"{tag}: link to unknown/blocked post {url}")
            elif path not in STATIC_PAGES:
                errors.append(f"{tag}: link to non-existent page {url}")
            if field in AR_FIELDS and path.startswith("/blog/"):
                errors.append(f"{tag}: Arabic field links to English URL {url}")
            if field not in AR_FIELDS and path.startswith("/ar/"):
                errors.append(f"{tag}: English field links to Arabic URL {url}")

    for slug in sorted(touched):
        for field, key in FIELD_MAP.items():
            text = texts.get((slug, field), articles[slug][key] or "")
            for rx, label in FORBIDDEN_ALL:
                if rx.search(text):
                    m = rx.search(text)
                    ctx = text[max(0, m.start() - 40): m.end() + 40].replace("\n", " ")
                    errors.append(f"final {slug}/{field}: contains {label!r}: ...{ctx}...")
            if field in AR_FIELDS and EM_DASH in text:
                errors.append(f"final {slug}/{field}: contains em dash")
        md = texts.get((slug, "meta_description_ar"), articles[slug]["metaDesc"] or "")
        mde = texts.get((slug, "meta_description"), articles[slug]["metaDescEn"] or "")
        for lab, v in (("meta_description_ar", md), ("meta_description", mde)):
            if len(v) > 160:
                errors.append(f"final {slug}/{lab}: {len(v)} chars (> 160)")

    per = {}
    for p in patches:
        per[p.get("slug")] = per.get(p.get("slug"), 0) + 1
    print(f"patches: {len(patches)}  articles: {len(per)}")
    for s, n in sorted(per.items()):
        print(f"  {n:3d}  {s}")
    if errors:
        print(f"FAIL ({len(errors)} errors)")
        for e in errors:
            print("  - " + e)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
