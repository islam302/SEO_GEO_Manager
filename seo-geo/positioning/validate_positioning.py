"""Check the new positioning copy (ERP/CRM first) against Etqan's banned list.

Usage (from the repo root):
    python -I SEO/seo-geo/positioning/validate_positioning.py

Checks:
1. settings-patch.json and services-patch.json: shape, field names, length limits, banned list.
2. code-changes.json: every new ("after") string written to en.ts / ar.ts, full banned list.
3. Code files: the positioning blocks (SITE, SERVICES, PROCESS, llms.txt, schema, seed SETTINGS /
   SERVICES) for AI-headline phrases, "agency", Arabic em dashes, the 60,000 claim and banned names.
Exit code 1 if anything fails.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ARABIC = re.compile(r"[\u0600-\u06FF]")
LATIN = re.compile(r"[A-Za-z]")


def is_arabic(text: str) -> bool:
    """Mostly Arabic text (an English sentence that quotes «إتقان» is still English)."""
    return len(ARABIC.findall(text)) > len(LATIN.findall(text))

# (label, regex). Case-insensitive.
BANNED = [
    ("em dash in Arabic", None),  # handled separately: only where the text is Arabic
    ("price / currency", r"\$|\bUSD\b|\bEGP\b|\bSAR\b|\bAED\b|\bKWD\b|جنيه|ريال|دولار|درهم|دينار"),
    ("superlative", r"\bbest\b|\bcheapest\b|#1|number one|\bleading\b|\bmost trusted\b|أفضل|الأفضل|الأرخص|ارخص|أرخص|رقم 1|الأقوى|الأكثر ثقة"),
    ("demo claim", r"\bdemo\b|ديمو|عرض تجريبي|نسخة تجريبية"),
    ("e-invoicing claim", r"e-invoic|\bZATCA\b|\bETA\b|الفاتورة الإلكترونية|فاتورة إلكترونية|الفوترة"),
    ("banned name", r"DS[ -]?Mate|\bUNA\b|fact[- ]?check|تقصي الحقائق|تدقيق الأخبار"),
    ("AI headline", r"AI products?|AI[- ]powered|AI[- ]native|AI (company|agency|studio|solutions)|intelligent (systems?|software)|منتجات ذكاء|منتج ذكاء|مدعومة بالذكاء|حلول ذكاء|شركة ذكاء|استوديو .*ذكاء"),
    ("agency", r"\bagency\b|وكالة"),
    # 60,000 claim, "40% faster", "+100 clients" (the +20 phone prefix is allowed).
    ("invented number", r"60[,.]?000|\b\d+\s?%(?=\s+[A-Za-z\u0600-\u06FF])|\+(?!20\b)\d{2,}"),
    ("Gulf client claim", r"(clients|customers) in (Saudi|the Gulf|the UAE|Kuwait)|عملاء(نا)? في (السعودية|الخليج|الإمارات|الكويت)|نعمل مع الشركات في (مصر و)?السعودية"),
    ("AI never errs / replaces team", r"never (makes mistakes|errs)|replaces? your team|لا يخطئ|يستبدل فريقك"),
]
BANNED_RX = [(label, re.compile(rx, re.I)) for label, rx in BANNED if rx]

SETTINGS_FIELDS = {
    "hero_title": 200, "hero_title_ar": 200, "hero_subtitle": 300, "hero_subtitle_ar": 300,
    "announcement_text": 255, "announcement_text_ar": 255, "company_about": None, "company_about_ar": None,
    "mission": None, "mission_ar": None, "vision": None, "vision_ar": None, "values": None, "stats": None,
}
SERVICE_FIELDS = {
    "title": 150, "short_description": 255, "long_description": None, "features": None,
    "title_ar": 150, "short_description_ar": 255, "long_description_ar": None, "features_ar": None,
    "meta_title": 200, "meta_description": 300, "order": None,
}
SERVICE_SLUGS = {"custom-software-development", "web-development", "mobile-app-development", "ui-ux-design-branding"}
HEADLINE_FIELDS = {"hero_title", "hero_title_ar", "title", "title_ar", "meta_title"}
TITLE_SUFFIX = len(" | ETQAN")  # service pages get this suffix

errors: list[str] = []
warnings: list[str] = []


def texts(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for v in value:
            yield from texts(v)
    elif isinstance(value, dict):
        for v in value.values():
            yield from texts(v)


def check_text(where: str, text: str) -> None:
    if "—" in text and is_arabic(text):
        errors.append(f"{where}: em dash in Arabic text")
    for label, rx in BANNED_RX:
        m = rx.search(text)
        if m:
            errors.append(f"{where}: {label} -> {m.group(0)!r}")


def check_headline(where: str, field: str, text: str) -> None:
    if field in HEADLINE_FIELDS and re.search(r"\bAI\b|ذكاء", text):
        errors.append(f"{where}: AI in a headline field ({field})")


# ---------------------------------------------------------------- 1. patches
settings = json.loads((HERE / "settings-patch.json").read_text(encoding="utf-8"))
if not isinstance(settings, dict):
    errors.append("settings-patch.json must be one object of field -> value")
    settings = {}
for field, value in settings.items():
    if field not in SETTINGS_FIELDS:
        errors.append(f"settings.{field}: unknown field")
        continue
    limit = SETTINGS_FIELDS[field]
    if limit and isinstance(value, str) and len(value) > limit:
        errors.append(f"settings.{field}: {len(value)} chars > model limit {limit}")
    for t in texts(value):
        check_text(f"settings.{field}", t)
        check_headline(f"settings.{field}", field, t)
for field in ("hero_title", "hero_title_ar"):
    if field in settings and "\n" not in settings[field]:
        warnings.append(f"settings.{field}: no line break; the hero shows one line plus an accent word")

services = json.loads((HERE / "services-patch.json").read_text(encoding="utf-8"))
if not isinstance(services, list):
    errors.append("services-patch.json must be a list of {slug, field, value}")
    services = []
seen = set()
for i, row in enumerate(services):
    where = f"services[{i}]"
    if set(row) != {"slug", "field", "value"}:
        errors.append(f"{where}: keys must be slug, field, value")
        continue
    slug, field, value = row["slug"], row["field"], row["value"]
    where = f"services.{slug}.{field}"
    if (slug, field) in seen:
        errors.append(f"{where}: duplicate")
    seen.add((slug, field))
    if slug not in SERVICE_SLUGS:
        errors.append(f"{where}: unknown slug")
    if field not in SERVICE_FIELDS:
        errors.append(f"{where}: unknown field")
        continue
    limit = SERVICE_FIELDS[field]
    if limit and isinstance(value, str) and len(value) > limit:
        errors.append(f"{where}: {len(value)} chars > model limit {limit}")
    if field in ("features", "features_ar") and not (isinstance(value, list) and all(isinstance(v, str) for v in value)):
        errors.append(f"{where}: must be a list of strings")
    if field == "meta_title" and not 40 <= len(value) + TITLE_SUFFIX <= 62:
        warnings.append(f"{where}: {len(value) + TITLE_SUFFIX} chars with suffix (target 50-60)")
    if field == "meta_description" and not 140 <= len(value) <= 160:
        errors.append(f"{where}: {len(value)} chars (target 140-160)")
    if field == "title_ar" and len(value) + TITLE_SUFFIX > 60:
        errors.append(f"{where}: {len(value) + TITLE_SUFFIX} chars with suffix (> 60)")
    if field == "short_description_ar" and len(value) > 160:
        errors.append(f"{where}: {len(value)} chars (Arabic meta description, > 160)")
    for t in texts(value):
        check_text(where, t)
        check_headline(where, field, t)

# ---------------------------------------------------------- 2. code strings
changes_file = HERE / "code-changes.json"
if changes_file.exists():
    for i, ch in enumerate(json.loads(changes_file.read_text(encoding="utf-8"))):
        for line in ch["after"].splitlines():
            if line.strip().startswith(("//", "/**", "*")):
                continue
            check_text(f"code-changes[{i}] {ch['file']}", line)
            m = re.match(r'\s*(title|h1Line1|h1Line2|h1Accent|metaTitle|h1|heading):\s*"(.*)"', line)
            if m and re.search(r"\bAI\b|ذكاء", m.group(2)):
                errors.append(f"code-changes[{i}] {ch['file']}: AI in headline key {m.group(1)}")

# ------------------------------------------------------------ 3. code files
CODE_RX = [(l, r) for l, r in BANNED_RX if l in ("AI headline", "agency", "banned name", "invented number")]


def block(text: str, start: str, end: str) -> str:
    a = text.find(start)
    if a < 0:
        errors.append(f"block not found: {start!r}")
        return ""
    return text[a: text.find(end, a + len(start)) + len(end)]


def scan(where: str, text: str, rules=CODE_RX) -> None:
    for n, line in enumerate(text.splitlines(), 1):
        if "—" in line and is_arabic(line) and not line.strip().startswith(("//", "/*", "*", "#")):
            errors.append(f"{where}:{n}: em dash in Arabic text")
        for label, rx in rules:
            m = rx.search(line)
            if m:
                errors.append(f"{where}:{n}: {label} -> {m.group(0)!r}")


fe = ROOT / "frontend" / "src"
data = (fe / "lib" / "data.ts").read_text(encoding="utf-8")
for start, end in [
    ("export const SITE: SiteContent", "\n};"), ("export const SERVICES: Service[]", "\n];"),
    ("export const PROCESS: TimelineItem[]", "\n];"), ("export const SITE_AR: SiteContent", "\n};"),
    ("export const SERVICES_AR:", "\n};"), ("export const PROCESS_AR: TimelineItem[]", "\n];"),
]:
    scan(f"data.ts[{start.split()[2]}]", block(data, start, end))
for start in ('    id: "etqan-studio",', '  "etqan-studio": {'):
    scan("data.ts[etqan-studio]", block(data, start, "\n  },"))

for name in ("en.ts", "ar.ts"):
    d = (fe / "i18n" / name).read_text(encoding="utf-8")
    # Everything before the tools section; tool pages and form budgets are owner decision D07.
    head = d[: d.find("\n  tools: {")]
    scan(f"{name}[copy]", head.replace(block(head, "  form: {", "\n  },"), ""))

for rel in ("app/llms.txt/route.ts", "components/StructuredData.tsx", "lib/site.ts", "app/opengraph-image.tsx",
            "components/FeaturedProduct.tsx"):
    scan(rel, (fe / rel).read_text(encoding="utf-8"))

seed = (ROOT / "backend" / "apps" / "common" / "management" / "commands" / "seed_site.py").read_text(encoding="utf-8")
scan("seed_site.py[SERVICES]", block(seed, "SERVICES = [", "\n]\n"))
scan("seed_site.py[SETTINGS]", block(seed, "SETTINGS = {", "\n}\n"))
scan("seed_site.py[etqan-studio]", block(seed, '"slug": "etqan-studio"', '"service_slugs"'))

# ------------------------------------------------------------------ report
sys.stdout.reconfigure(encoding="utf-8")  # Arabic in messages on Windows consoles
for w in warnings:
    print("WARN ", w)
for e in errors:
    print("FAIL ", e)
print(f"\n{len(settings)} settings fields, {len(services)} service rows checked. "
      f"{len(errors)} failures, {len(warnings)} warnings.")
sys.exit(1 if errors else 0)
