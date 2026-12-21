# patches-A: notes

- Source: REVIEW-A-live.md, built against the live API text fetched 2026-12-20 (`live-snapshot.json`), after the ~20:00Z fixes.
- Files:
  - `patches-A.json` has 198 patches. Apply them in file order.
  - `patches-A-after-0800.json` has 2 patches. Apply them after `patches-A.json`, and only once store-inventory is public (2026-12-21 08:00Z).
  - `validate_patches_A.py` checks the patches.
- Validation: `python -I validate_patches_A.py patches-A.json patches-A-after-0800.json` returns PASS. Every `old` occurs exactly once when it is applied. The final text of all 9 posts has:
  - no currency figures and no `$`, دولار, USD, SAR or EGP;
  - no Odoo or Zoho near a number;
  - no claim of a ready demo;
  - no em dash in Arabic fields;
  - meta_title at 52 characters or fewer, and meta_description at 155 or fewer;
  - new links only to the allowed targets.

## Patches per article

| Article | Patches | Main changes |
|---|---|---|
| organize-whatsapp-website-sheet-orders | 14 (+2 after 08:00) | AI label on the order-status bot changed to automation, with AI as optional; «إنت» and «تلات» wording; H2 and table now use «برنامج أوردرات / سيستم»; WhatsApp Business API FAQ added (24-hour window, templates, no amounts); service link added; meta_description_ar rewritten. The demo line, link text and meta titles were already fixed live. |
| website-or-mobile-app-or-custom-software | 22 | Price table removed and replaced by "what makes a project bigger or smaller" (AR+EN); FAQ, excerpts and meta no longer mention prices; titles and meta now say "custom system"; 80% figure now stated as a rough rule; calculator link replaced by contact; link to organize-whatsapp added. |
| build-app-for-gulf-market-saudi-uae-kuwait | 28 | Gulf presence claim now "Egypt-based team, working remotely"; time difference corrected (0–1 h with KSA/Kuwait depending on Egypt's DST, 1–2 h with the UAE); Kuwait has no VAT; STC Pay changed to STC Bank; ZATCA, PDPL, UAE e-invoicing and Sharjah weekend facts from the review's cited sources; FAQ #11 rewritten; EN meta_title; commercial paragraph with service link added. |
| erp-crm-system-cost-small-business | 33 | Short answer rewritten as five cost factors; price table replaced by a scope table; Odoo/Zoho comparison and "cheaper" claims removed; four price FAQs rewritten; Gulf client claim removed; Kuwait VAT corrected; meta and excerpts updated; early service link added; «أفضل» changed to «الأنسب» in the H2. |
| website-development-cost-egypt-gulf | 30 | All dollar figures removed, about 8 sets in each language; price table now a size table; FAQs rewritten, with the Saudi and UAE/Kuwait questions merged; "2026" and «دليل الأسعار» removed from titles and meta, which now use the «سعر عمل موقع» keyword; client claim and "quality agency" removed; Shopify «نموذج رسومه»; link to organize-whatsapp added. |
| mobile-app-development-cost-egypt-gulf | 39 | Dollar figures removed from meta, intro, table, MVP line and 5 FAQs; «تطبيق بـ 2,000 دولار؟ نعم» now «هل أستطيع البدء بميزانية صغيرة؟»; unsourced 15–20% maintenance figure removed; "2026" removed; titles and meta use «سعر عمل تطبيق موبايل»; both calculator links replaced by contact. |
| arabic-rtl-ux-mistakes | 2 | Repeated «من البداية إلى النهاية» / "end to end" fixed; bridge to custom ERP/CRM systems added (AR+EN). |
| flutter-vs-react-native | 14 | "2026" removed from titles, meta, H2 and FAQ; "best" H2 reworded; the unverifiable 60,000 active-user figure replaced by the public figure of 100K+ downloads on Google Play; calculator links (cost section and FAQ) replaced by the cost guide, the service page and contact; admin-panel/backend bridge to custom systems added. |
| how-to-choose-a-software-development-company | 16 | New section «## 8. برنامج جاهز أم نظام مخصص؟» / "Ready-made software or a custom system?" placed before the warning signs; summary now says eight points instead of seven; mobile-cost link anchor now refers to cost factors; calculator FAQ now says to ask for a price broken down by phase; link to erp-cost added; closing line no longer lists countries. The meta_title was already fixed live. |

## Skipped or not done

- **store-inventory-not-accurate-causes-and-fix:** skipped entirely. It is not public yet and was already fixed.
- **Links to posts not yet published:** 7-signs, monthly-stocktake, connect-store-inventory-whatsapp and the ksa-* posts are not added. Add them when those posts go live.
- **Links to project pages not on the allowed list:** /ar/projects/hawadeet (flutter #2) is not added; the text is fixed but has no link. Existing project and service links were kept as they were, including original-software, tazakka, web-development, mobile-app-development and ui-ux-design-branding.
- **Rewrites the review rates lower priority:**
  - the Egyptian-dialect version of erp-cost (P2);
  - the overlap trims against unpublished posts.
- **Changes outside the text fields:** author name ("khaled sakr" / "ETQAN Admin"), dateModified, and JSON-LD.

## For the owner to decide

1. **Cost calculator** (`/ar/tools/project-cost-calculator`): the calculator page still shows currency ranges, such as SAR ranges in its FAQ and output. Links were removed from website-or-mobile, mobile-cost, flutter and how-to-choose. Six links remain, with wording that no longer promises a price or budget range:
   - build-app: 1 AR, 1 EN;
   - erp-cost: 2 AR, 2 EN;
   - website-cost: 1 AR, 1 EN.

   Once the calculator stops showing figures, these links can stay as they are. If it keeps showing figures, point them to /contact.
2. **Contact form** on the project pages: its budget dropdown is in USD ("less than $3,000" … "more than $30,000").
3. **Arabic footer:** it has em dashes, and the line «منتجات ذكاء اصطناعي وأنظمة جاهزة للإنتاج» leads with AI.
4. **Time-sensitive facts to recheck before applying:** UAE e-invoicing dates and Kuwait VAT, as worded in build-app and erp-cost and sourced in the review.
