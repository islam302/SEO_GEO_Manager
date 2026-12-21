# patches-C: notes

Source: `REVIEW-C-drafts.md`. Patch file: `patches-C.json` (212 patches, 9 articles).
Validation: `python -I validate_patches.py patches-C.json` gives **PASS**. Every `old` occurs exactly once when applied in order. The final text has no ready-demo claim, no currency (ريال / جنيه / SAR / EGP / $) and no em dash in Arabic. All links point to existing pages. Every metaDesc is 160 characters or less, and every EN metaTitle is 52 or less, so it stays at 60 or less once " | ETQAN" is added.
An extra check also passed: no Egyptian words (جوه، أنهي، برضه، إزاي، عايز، دلوقتي، ده، دي، مش، إيش) are left in the two ksa- pieces.

## Patches per article

| Article | Patches | Main fixes |
|---|---|---|
| academy-schedule-and-classes-management | 24 | demo removed (AR+EN), "custom system" contradiction, room claim dropped, feature list matched to the live product page, unused math line, spelling/dialect, excerpt, title/meta (سنتر), direct answer, links (Etqan Tutor project, attendance, subscription renewal) |
| ksa-e-invoicing-fatoorah-small-business-guide | 22 | 320 min = 5 h 20 min (AR+EN), official phase names and waves (AR+EN), ZATCA page and solution-providers directory linked, Egyptian words (أنهي، جوه، بنشرح), typo الناسب, من وين, title/meta AR + EN title/metaTitle, links (custom-software service, Gulf market post) |
| connect-store-inventory-whatsapp-in-one-system | 25 | demo removed (body + FAQ, AR+EN), store-platform API caveat, WhatsApp Platform + 24-hour window, تلات, link text "complete guide" fixed, direct answer + "سيستم", 6 cluster links (AR+EN) |
| daily-dashboard-numbers-business-owner-should-see | 26 | demo removed (body + FAQ, AR+EN), count contradiction unified to "start with three, add gradually" (3 places AR+EN), dialect fixes, quotable rule bolded, overlap section shortened and linked to how-to-know-your-new-system-succeeded, excerptEn, title/meta, links |
| move-data-from-spreadsheets-to-new-system | 23 | sections reordered (formats after "إزاي تبدأ؟", old copies after the move steps, "this week" now before the mistakes) in AR+EN, training section shortened and linked, language fixes, "Migration steps", title/meta with إكسل AR+EN, links (7-signs, training, service) |
| ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits | 16 | demo removed (body + FAQ, AR+EN), the two stable WhatsApp rules (Platform/API + 24-hour window) plus the official pricing link, new section «لو متجرك على سلة أو زد» (official API + webhooks, links to docs.salla.dev and docs.zid.sa), إيش changed to وش everywhere, «ومو بديل», title/meta, EN metaTitle 71 → 46, links |
| scheduling-visits-and-appointments-for-service-company | 24 | demo removed (body + FAQ, AR+EN), WhatsApp reminder caveat (24-hour window), Gulf/MSA wording made Egyptian, direct answer, title/meta, EN metaTitle 56 → 44, links (CRM draft, quotations draft, service) |
| what-is-api-and-system-integration-simple-explanation | 25 | demo FAQ removed (the example is now linked in the body), MSA replaced by Egyptian wording (headings, FAQ, mistakes), «ربطات نص مخلصة», real-time vs periodic table, softened "costs more", Salla/Zid webhook example, metaDescEn 158 → 146, title «يعني إيه API؟», links |
| prepare-your-requirements-before-contacting-a-software-company | 27 | 5 vs 7 headings fixed, unsourced "2-3 hours" and "half an hour" removed, "a third of the list" reframed, sections duplicated from how-to-choose removed or shortened with a link, one-page template with sample data (promised by the new metaDesc), MSA fixes, title/meta, EN metaTitle 62 → 51, links |

## Not patched (stay drafts)

| Slug | Verdict | Reason |
|---|---|---|
| ksa-custom-crm-for-service-company | drop / merge | It has riyal amounts (3000 / 9000), ready-demo claims, H2s copied from `quotations-sales-follow-up-in-one-system`, and no real Saudi angle. The review suggests merging it into `crm-for-small-service-company` as a short section «لو شركتك في السعودية». That belongs to that article's own patch set, so it is not done here. |
| ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom | rewrite | It is a general ready-vs-custom article with no Salla/Zid substance, and it claims the platform "does not know your warehouse stock", which is wrong for Zid (Multi-Inventory). It needs a rewrite: a "وش توفر سلة وزد للربط؟" section, dialect fixes and a new title. No patches. |

No patch links to either of these two slugs.

## Review items skipped or changed, and why

- **Qalamy Academy link** (academy #1/#2): `/ar/projects/qalamy-academy` is not on the allowed link list. The demo line now links to `/ar/projects/etqan-tutor` instead.
- **"إشعار بالتجديد" in the Etqan Tutor feature list**: the review marks it as not named on the product page. It was dropped from the list, which now has only the verified features.
- **Etqan Tutor rooms / in-person centre**: not verified, so the "غرفة" case was changed to teacher double-booking only. The review's comparison table was not added, because its "conflict alert" column needs product confirmation first.
- **«والهيئة تبلّغ كل منشأة بموعد موجتها»** (e-invoicing #3): this needs checking first, so only «على موجات» was kept.
- **ksa e-invoicing links to `ksa-custom-or-ready-erp-for-small-business-in-saudi` and `e-invoicing-egypt-and-custom-business-system`**: skipped, because the review says both articles must be rewritten before anything links to them.
- **Short «المرحلة الثانية يعني إيه عمليًا» section** (e-invoicing caveat): not written. Only the phase names and the wave rollout are verified. The new title and metaTitle promise only what the article now states (the names and the waves). Someone should add that section from the ZATCA page later.
- **Law 151/2020** (move-data #9), **Salla multi-warehouse**, **WhatsApp opt-in**: unverified, so none was added.
- **`/ar/tools/project-cost-calculator`** (requirements, budget FAQ): not on the allowed link list, so skipped.
- **Link to `ksa-connect-salla-zid-…`** from connect-store, ksa-whatsapp and the review's list: skipped because that article is being rewritten. The ksa-whatsapp Salla/Zid section links to the official developer docs instead.
- **linkmap anchors #77, #126 and #152** (they imply e-invoicing integration): these belong to `linkmap_table.md`, not to an article field, so there is no patch here. No anchor in this patch set implies e-invoicing integration.
- **connect-store extra H2 «إزاي تربط المخزون بالمبيعات والأوردرات؟»** and **metaTitleEn** (51, already 52 or less): left as they are.
- **Dashboard count**: the review proposed "up to five". That conflicts with the six-item list and the new "6 أرقام" title, so all three places now say «ابدأ بتلات أرقام بس، وزوّد بالتدريج».
- **The repeated Etqan boilerplate sentence** (shared issue 6) and **«جوه النظام» in the eg pieces**: left as they are. It is not a rule breach, and rewriting it is an editorial choice for each article. The ksa pieces have no «جوه» left.
- **Arabic-only articles** (academy, dashboard, ksa-whatsapp, scheduling): the English body was still cleaned of demo claims and given matching fixes, so the EN fields pass if they are ever published.
