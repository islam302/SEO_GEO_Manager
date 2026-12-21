"""Validate patches-A against live-snapshot.json.

Usage: python -I validate_patches_A.py [--only slug1,slug2] [--dump out.json] patches.json [more_patches.json ...]
Patch files are applied in the order given, each patch in file order.
Checks: 'old' occurs exactly once when applied; new links point to allowed targets
(store-inventory-not-accurate-causes-and-fix only allowed in a file whose name contains 'after-0800');
final fields of every checked article: no currency figures, no $ / USD / SAR / EGP / ر.س,
no Odoo/Zoho next to a number, no ready-demo claims, no em dash in Arabic fields,
meta_title <= 52, meta_description <= 155.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIELDS = ["title", "title_ar", "body", "body_ar", "excerpt", "excerpt_ar", "meta_title",
          "meta_title_ar", "meta_description", "meta_description_ar"]
AR = {f for f in FIELDS if f.endswith("_ar")}
LIVE = {"website-or-mobile-app-or-custom-software", "build-app-for-gulf-market-saudi-uae-kuwait",
        "erp-crm-system-cost-small-business", "website-development-cost-egypt-gulf",
        "mobile-app-development-cost-egypt-gulf", "arabic-rtl-ux-mistakes", "flutter-vs-react-native",
        "how-to-choose-a-software-development-company", "organize-whatsapp-website-sheet-orders"}
LATER = "store-inventory-not-accurate-causes-and-fix"
STATIC = {"/ar/services/custom-software-development", "/services/custom-software-development",
          "/ar/projects/etqan-tutor", "/projects/etqan-tutor", "/ar/contact", "/contact"}
NUM = r"\d[\d,.\u066c\u066b]*"
CUR = r"(?:\$|USD|SAR|EGP|AED|KWD|دولار|جنيه|ريال|درهم|دينار|ر\.س)"
FORBID = [
    (re.compile(NUM + r"\s*[+]?\s*(?:k|K|ألف|آلاف)?\s*" + CUR), "number+currency"),
    (re.compile(CUR + r"\s*" + NUM), "currency+number"),
    (re.compile(r"\$"), "$"),
    (re.compile(r"دولار"), "دولار"),
    (re.compile(r"\b(?:USD|SAR|EGP)\b"), "currency code"),
    (re.compile(r"(?:Odoo|Zoho|أودو|زوهو)[^.\n]{0,40}\d|\d[^.\n]{0,40}(?:Odoo|Zoho|أودو|زوهو)", re.I), "Odoo/Zoho near number"),
    (re.compile(r"Demo\s*جاهز|ديمو\s*جاهز", re.I), "Demo جاهز"),
    (re.compile(r"ready[- ]?(?:made\s+)?demo", re.I), "ready demo"),
]
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    only, dump, files = None, None, []
    it = iter(argv)
    for a in it:
        if a == "--only":
            only = set(next(it).split(","))
        elif a == "--dump":
            dump = next(it)
        else:
            files.append(a)
    snap = json.load(open(os.path.join(HERE, "live-snapshot.json"), encoding="utf-8"))
    texts = {s: dict(v) for s, v in snap.items()}
    errors, counts = [], {}
    for fp in files:
        later_ok = "after-0800" in os.path.basename(fp)
        patches = json.load(open(fp, encoding="utf-8"))
        for i, p in enumerate(patches):
            tag = f"{os.path.basename(fp)}#{i} {p.get('slug')}/{p.get('field')}"
            if set(p) != {"slug", "field", "old", "new", "reason"}:
                errors.append(f"{tag}: bad keys {sorted(p)}")
                continue
            s, f = p["slug"], p["field"]
            if s not in texts or f not in FIELDS:
                errors.append(f"{tag}: unknown slug/field")
                continue
            if not p["old"] or not p["reason"]:
                errors.append(f"{tag}: empty old/reason")
                continue
            cur = texts[s][f]
            n = cur.count(p["old"])
            if n != 1:
                errors.append(f"{tag}: old occurs {n}x: {p['old'][:90]!r}")
                continue
            texts[s][f] = cur.replace(p["old"], p["new"], 1)
            counts[s] = counts.get(s, 0) + 1
            old_links = set(LINK_RE.findall(p["old"]))
            for url in LINK_RE.findall(p["new"]):
                if url in old_links or url.startswith("https://"):
                    continue
                path = url.split("#")[0].rstrip("/")
                m = re.fullmatch(r"/(?:ar/)?blog/([a-z0-9-]+)", path)
                if m:
                    ok = m.group(1) in LIVE or (later_ok and m.group(1) == LATER)
                    if not ok:
                        errors.append(f"{tag}: link to non-allowed post {url}")
                    if m.group(1) == s:
                        errors.append(f"{tag}: self link {url}")
                elif path not in STATIC:
                    errors.append(f"{tag}: link to non-allowed page {url}")
                if f in AR and path.startswith("/blog/"):
                    errors.append(f"{tag}: AR field links EN url {url}")
                if f not in AR and path.startswith("/ar/"):
                    errors.append(f"{tag}: EN field links AR url {url}")
    for s in sorted(texts):
        if only and s not in only:
            continue
        for f in FIELDS:
            t = texts[s][f]
            for rx, lab in FORBID:
                for m in rx.finditer(t):
                    ctx = t[max(0, m.start() - 50): m.end() + 30].replace("\n", " ")
                    errors.append(f"final {s}/{f}: {lab}: ...{ctx}...")
            if f in AR and "\u2014" in t:
                errors.append(f"final {s}/{f}: em dash")
        for f, lim in (("meta_title", 52), ("meta_title_ar", 52), ("meta_description", 155), ("meta_description_ar", 155)):
            if len(texts[s][f]) > lim:
                errors.append(f"final {s}/{f}: {len(texts[s][f])} chars > {lim}")
    if dump:
        json.dump(texts, open(dump, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("patches per article:")
    for s, n in sorted(counts.items()):
        print(f"  {n:3d}  {s}")
    if errors:
        print(f"FAIL ({len(errors)})")
        for e in errors:
            print("  - " + e)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
