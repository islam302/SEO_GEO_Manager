"""Extra checks for patches-B.json on top of validate_patches.py.

Usage:  python -I validate_patches_B.py [patches-B.json] [articles.json]

Applies patches in order (each "old" must occur exactly once when applied),
then on every touched article checks:
  * Arabic fields: no "Demo", no em dash, no currency, no e-invoicing
    compatibility claim (متوافق/يتوافق/بتتوافق ... الفاتورة);
  * English fields: no "demo", no "compatible with (the) e-invoic", no currency;
  * English meta title <= 52 chars (site appends " | ETQAN"), every meta
    description <= 155 chars;
  * no link to /services/erp*, /ar/services/erp-system-development or any
    service page other than custom-software-development.
Exits 1 on any failure.
"""
import json
import os
import re
import sys

FIELD_MAP = {
    "body_ar": "content", "body": "contentEn", "title_ar": "title", "title": "titleEn",
    "excerpt_ar": "excerpt", "excerpt": "excerptEn", "meta_title_ar": "metaTitle",
    "meta_title": "metaTitleEn", "meta_description_ar": "metaDesc",
    "meta_description": "metaDescEn",
}
AR = {"body_ar", "title_ar", "excerpt_ar", "meta_title_ar", "meta_description_ar"}
AR_BAD = [
    (re.compile(r"Demo", re.I), "Demo"),
    (re.compile("\u2014"), "em dash"),
    (re.compile(r"جنيه|ريال|درهم|\bEGP\b|\bSAR\b|\$"), "currency"),
    (re.compile(r"(متوافق|يتوافق|بتتوافق|تتوافق)[^.\n]{0,60}(الفاتورة|الفوترة)"), "e-invoicing compatibility claim"),
    (re.compile(r"AI Copilot"), "AI Copilot"),
]
EN_BAD = [
    (re.compile(r"\bdemo\b", re.I), "demo"),
    (re.compile(r"compatible with (the )?e-invoic", re.I), "e-invoicing compatibility claim"),
    (re.compile(r"\$|\bEGP\b|\bSAR\b|\bAED\b"), "currency"),
    (re.compile(r"AI Copilot"), "AI Copilot"),
]
BAD_LINK = re.compile(r"\]\((/ar)?/services/(?!custom-software-development\))[^)]*\)")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    patch_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "patches-B.json")
    art_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "..", "data", "articles.json")
    arts = {a["slug"]: a for a in json.load(open(art_path, encoding="utf-8"))}
    patches = json.load(open(patch_path, encoding="utf-8"))
    texts, touched, errors = {}, set(), []
    for i, p in enumerate(patches):
        key = (p["slug"], p["field"])
        if key not in texts:
            texts[key] = arts[p["slug"]][FIELD_MAP[p["field"]]] or ""
        n = texts[key].count(p["old"])
        if n != 1:
            errors.append(f"#{i} {key}: old occurs {n} times: {p['old'][:70]!r}")
            continue
        texts[key] = texts[key].replace(p["old"], p["new"], 1)
        touched.add(p["slug"])
        for m in BAD_LINK.finditer(p["new"]):
            errors.append(f"#{i} {key}: forbidden service link {m.group(0)}")
    for slug in sorted(touched):
        for field, src in FIELD_MAP.items():
            t = texts.get((slug, field), arts[slug][src] or "")
            for rx, lab in (AR_BAD if field in AR else EN_BAD):
                m = rx.search(t)
                if m:
                    errors.append(f"final {slug}/{field}: {lab}: ...{t[max(0, m.start()-40):m.end()+40]!r}...")
        mt = texts.get((slug, "meta_title"), arts[slug]["metaTitleEn"] or "")
        if len(mt) > 52:
            errors.append(f"final {slug}/meta_title: {len(mt)} chars > 52")
        for f in ("meta_description", "meta_description_ar"):
            v = texts.get((slug, f), arts[slug][FIELD_MAP[f]] or "")
            if len(v) > 155:
                errors.append(f"final {slug}/{f}: {len(v)} chars > 155")
    print(f"patches: {len(patches)}  articles touched: {len(touched)}")
    if errors:
        print(f"FAIL ({len(errors)})")
        for e in errors:
            print("  - " + e)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
