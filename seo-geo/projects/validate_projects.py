"""Validate SEO/seo-geo/projects/patches-projects.json against a projects API snapshot.

Usage:  python -I validate_projects.py patches-projects.json projects.json

Checks: allowed slugs only; every field exists in the API record; field types
match (list vs string); model max_length for CharFields; no banned terms in any
value; no em dash in *_ar values; meta_title 50-60 chars, meta_description
140-160 chars; meta_title must not contain the brand (template adds " | ETQAN");
results/results_ar items are {value,label,source}; team projects keep the
founder wording in summary/contribution. Exits 1 on failure.
"""
import json, re, sys

ALLOWED = {"etqan-tutor", "qalamy-academy", "original-software", "tazakka", "hawadeet",
           "teslla-study", "agentopia", "lmfoundry", "etqan-studio"}
MAXLEN = {"title_ar": 200, "summary": 300, "summary_ar": 300, "industry": 100, "industry_ar": 100,
          "country": 100, "country_ar": 100, "duration": 100, "duration_ar": 100, "meta_title": 200}
BANNED = [
    r"\bdemo\b", r"ديمو", r"\bbest\b", r"#\s?1\b", r"\bnumber one\b", r"\bcheapest\b", r"أفضل", r"الأرخص", r"رقم\s?1\b",
    r"DS[\s-]?Mate", r"Almdrasa", r"\bUNA\b", r"fact[\s-]?check", r"تدقيق الأخبار",
    r"e-?invoic", r"الفاتورة الإلكترونية", r"الفوترة الإلكترونية", r"\bZATCA\b", r"\bETA\b",
    r"\bGulf\b", r"الخليج", r"Saudi", r"السعودية", r"\bUAE\b", r"الإمارات", r"Kuwait", r"الكويت",
    r"\$", r"\bEGP\b", r"\bUSD\b", r"\bIQD\b", r"جنيه", r"دينار", r"dinar", r"دولار", r"\bprice", r"سعر", r"أسعار",
    r"\d+\s?%", r"source code", r"الكود المصدري", r"own(s)? the code", r"ملكية الكود",
]
BANNED_RE = [re.compile(p, re.I) for p in BANNED]
EM = "\u2014"
TEAM = {"tazakka", "hawadeet", "teslla-study", "agentopia", "lmfoundry"}


def walk(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, list):
        for x in v:
            yield from walk(x)
    elif isinstance(v, dict):
        for x in v.values():
            yield from walk(x)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    patches = json.load(open(sys.argv[1], encoding="utf-8"))
    api = json.load(open(sys.argv[2], encoding="utf-8"))
    recs = {r["slug"]: r for r in (api["results"] if isinstance(api, dict) else api)}
    errs, seen = [], set()
    for i, p in enumerate(patches):
        s, f, v = p.get("slug"), p.get("field"), p.get("value")
        tag = f"[{i}] {s}.{f}"
        if set(p) != {"slug", "field", "value"}:
            errs.append(f"{tag}: keys must be slug/field/value")
        if s not in ALLOWED:
            errs.append(f"{tag}: slug not allowed"); continue
        if s not in recs:
            errs.append(f"{tag}: slug not in API"); continue
        if f not in recs[s]:
            errs.append(f"{tag}: field not in API"); continue
        if (s, f) in seen:
            errs.append(f"{tag}: duplicate patch")
        seen.add((s, f))
        cur = recs[s][f]
        if isinstance(cur, list) != isinstance(v, list):
            errs.append(f"{tag}: type mismatch (api {type(cur).__name__}, patch {type(v).__name__})")
        if f in MAXLEN and isinstance(v, str) and len(v) > MAXLEN[f]:
            errs.append(f"{tag}: {len(v)} chars > max_length {MAXLEN[f]}")
        for text in walk(v):
            for rx in BANNED_RE:
                m = rx.search(text)
                if m:
                    errs.append(f"{tag}: banned term {m.group(0)!r}")
            if f.endswith("_ar") and EM in text:
                errs.append(f"{tag}: em dash in Arabic")
        if f == "meta_title":
            n = len(v)
            if not 50 <= n <= 60:
                errs.append(f"{tag}: meta_title {n} chars (want 50-60)")
            if "ETQAN" in v:
                errs.append(f"{tag}: brand in meta_title (template appends | ETQAN)")
        if f == "meta_description" and not 140 <= len(v) <= 160:
            errs.append(f"{tag}: meta_description {len(v)} chars (want 140-160)")
        if f in ("results", "results_ar"):
            for it in v:
                if set(it) != {"value", "label", "source"}:
                    errs.append(f"{tag}: result item keys {sorted(it)}")
        if s in TEAM and f in ("summary", "summary_ar") and not re.search(r"founder|مؤسس إتقان", v):
            errs.append(f"{tag}: team project summary must name the founder, not ETQAN, as builder")
    by = {}
    for p in patches:
        by.setdefault(p["slug"], []).append(p["field"])
    for s in sorted(by):
        mt = next((p["value"] for p in patches if p["slug"] == s and p["field"] == "meta_title"), "")
        md = next((p["value"] for p in patches if p["slug"] == s and p["field"] == "meta_description"), "")
        print(f"{s:18} {len(by[s]):2} fields  meta_title={len(mt)}  meta_description={len(md)}")
    if errs:
        print("\nFAIL"); print("\n".join(errs)); return 1
    print(f"\nOK: {len(patches)} patches, {len(by)} projects, no errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
