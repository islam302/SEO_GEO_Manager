"""Validate patches-articles-proof.json before applying it.

Usage:  python -I validate_patches.py [patches.json] [articles.json]

- Public posts (no verify_live): `old` is checked against the LIVE API body/body_ar.
- verify_live posts: checked against articles.json, and ALSO against the live API
  when the post has since become public (if it is still not public, that check is skipped
  and must be re-run right before applying).
- Rules: `old` occurs exactly once, `new` contains `old`, language-matched project links,
  project slugs exist on the live API, no banned projects, no em dash, no best/demo/prices.
Read-only: never writes to production.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PATCHES = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "patches-articles-proof.json")
ARTICLES = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "data", "articles.json")
API = "https://www.etqanpp.com/etqan_api/api"
BANNED = {"ds-mate", "ds-mate-tutorial", "islamportfolio"}
BAD_WORDS = re.compile(r"(?i)\bbest\b|\bdemo\b|أفضل|ديمو|جنيه|ريال|\$|EGP|SAR")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "etqan-patch-validator"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


patches = json.load(open(PATCHES, encoding="utf-8"))
local = {a["slug"]: a for a in json.load(open(ARTICLES, encoding="utf-8"))}
local_field = {"body_ar": "content", "body": "contentEn"}
live_cache, proj_cache = {}, {}
errors, notes = [], []


def live(slug):
    if slug not in live_cache:
        live_cache[slug] = get(f"{API}/blog/{slug}/")
    return live_cache[slug]


def check_text(label, text, p):
    n = text.count(p["old"])
    if n != 1:
        errors.append(f"{label}: old occurs {n} times")
        return
    applied = text.replace(p["old"], p["new"], 1)
    if applied.count(p["new"]) != 1:
        errors.append(f"{label}: new not unique after apply")


for i, p in enumerate(patches):
    tag = f"[{i}] {p['slug']}/{p['field']}"
    if p["old"] in p["new"]:
        added = p["new"].replace(p["old"], "", 1)
    elif re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", p["new"]) == p["old"]:
        added = p["new"]  # link-only patch: plain name in `old` becomes a markdown link
    else:
        errors.append(f"{tag}: new is neither old + insertion nor old with a link added")
        added = p["new"]
    links = re.findall(r"\]\((/[^)]*)\)", added)
    for href in links:
        m = re.fullmatch(r"(/ar)?/projects/([a-z0-9-]+)", href)
        if not m:
            errors.append(f"{tag}: unexpected link {href}")
            continue
        is_ar, slug = bool(m.group(1)), m.group(2)
        if is_ar != (p["field"] == "body_ar"):
            errors.append(f"{tag}: link language mismatch {href}")
        if slug in BANNED:
            errors.append(f"{tag}: banned project {slug}")
        if slug not in proj_cache:
            proj_cache[slug] = get(f"{API}/projects/{slug}/") is not None
        if not proj_cache[slug]:
            errors.append(f"{tag}: project {slug} not found on live API")
    if not links:
        errors.append(f"{tag}: no project link added")
    if "\u2014" in added or "\u2013" in added:
        errors.append(f"{tag}: dash character in inserted text")
    if BAD_WORDS.search(added):
        errors.append(f"{tag}: banned word/price in inserted text")

    lv = live(p["slug"])
    if not p.get("verify_live"):
        if lv is None:
            errors.append(f"{tag}: expected public post but live API returned 404")
        else:
            check_text(tag + " (live)", lv.get(p["field"]) or "", p)
    else:
        src = local.get(p["slug"])
        if not src:
            errors.append(f"{tag}: not in articles.json")
        else:
            check_text(tag + " (articles.json)", src[local_field[p["field"]]] or "", p)
        if lv is not None:
            check_text(tag + " (live, now public)", lv.get(p["field"]) or "", p)
        else:
            notes.append(f"{tag}: not public yet, re-run before applying")

print(f"patches: {len(patches)} | public checked live: {sum(1 for p in patches if not p.get('verify_live'))} "
      f"| verify_live: {sum(1 for p in patches if p.get('verify_live'))}")
print(f"projects checked on live API: {sorted(proj_cache)}")
print(f"pending live re-check: {len(notes)}")
if errors:
    print("ERRORS:")
    print("\n".join(errors))
    sys.exit(1)
print("OK: all patches valid")
