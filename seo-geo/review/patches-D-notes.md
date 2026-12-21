# patches-D: notes

Source review: `REVIEW-D-drafts.md`. Patch file: `patches-D.json` (284 patches, 9 articles).
Validator: `python -I validate_patches.py patches-D.json` → **PASS**. It checks that every `old` occurs exactly once at apply time, that the final text has no demo claim, no جنيه/EGP/$, and no em dash in Arabic fields, that meta descriptions are 160 characters or less, and that every added link points to an existing page.

## Patches per article

| Article | Verdict | Patches |
|---|---|---|
| 7-signs-your-store-outgrew-spreadsheets | publish-after-fixes | 24 |
| difference-between-erp-and-crm | publish-after-fixes | 21 |
| crm-for-small-service-company | publish-after-fixes | 38 |
| automation-for-small-business-how-to-start | publish-after-fixes | 24 |
| whatsapp-order-status-bot-what-it-does-and-its-limits | partial rewrite | 31 |
| quotations-sales-follow-up-in-one-system | publish-after-fixes | 30 |
| ai-customer-conversation-summary-inside-crm | publish-after-fixes | 34 |
| link-expenses-and-accounting-to-sales | publish-after-fixes | 37 |
| how-to-train-your-team-on-a-new-system | publish-after-fixes | 45 |

Patches apply in file order per (slug, field). Later patches assume the earlier ones are already applied.

## No patches (they stay drafts)

- **teacher-accounts-and-payouts-for-online-academies**: verdict *rewrite*. The article treats a teacher's login account and their payout as one thing, and implies Etqan Tutor calculates payouts. That contradicts academy-subscription-renewal, which says the feature is not announced. It also has amounts in جنيه, a demo claim, and calls Tutor «منصة ERP كاملة». The product section, the example and the FAQ need rewriting, not patching.
- **ksa-build-your-system-step-by-step-one-unit-at-a-time**: verdict *merge* into `ksa-custom-or-ready-erp-for-small-business-in-saudi`. It copies the structure of start-with-one-module and targets an invented keyword. It is never published on its own; if it goes live by mistake, 301 it to the target.

## Skipped items

- **whatsapp-order-status-bot #5**, Meta's ban on general-purpose AI chatbots on the API: skipped because only press coverage confirms it, and the review says the official Meta text was not checked. Add it once it is confirmed against the WhatsApp Business Solution Terms.
- **how-to-train #8**, CTA: the claim that training is part of Etqan's delivery is unverified, so the boilerplate was replaced with a neutral «إحنا» sentence that makes no service claim.
- **how-to-train #9**, reorder: only partly done. The before-delivery, session and new-employee sections moved. The other sections keep their relative order. As a result, «سفير النظام» is now mentioned one section before the section that explains it. Check this in the dashboard.
- **Meta fields the review didn't specify** were left unchanged: automation `meta_description_ar`, and `meta_title` (EN) for automation and quotations.
- **Optional keyword ideas** from the «الكلمة والنية» sections were not added as content: the extra FAQs «ايه هو crm» and «ما هو crm و erp» in difference, «crm واتساب» in ai-summary, and «نظام محاسبي للشركات الصغيرة» in link-expenses.
- **7-signs**: only the «أنت» in row #7 became «إنت». Other «أنت» spellings stay.

Not in the review but fixed anyway: the English bodies of quotations and link-expenses wrote amounts as "pounds" rather than EGP, and those were converted too. crm-for-small: «مش اثنين» → «مش اتنين».

## Incoming links, to add in other articles (not in this file)

These links go into source articles outside the 9 patched here, or into live posts:

- → 7-signs: from website-or-mobile-app-or-custom-software (live)
- → difference: from erp-crm-system-cost-small-business (live), and from what-is-erp-simple-explanation (its FAQ «إيه الفرق بين ERP وCRM؟»)
- → crm-for-small: from whatsapp-customers-getting-lost-follow-up and scheduling-visits-and-appointments-for-service-company
- → automation: from what-is-api-and-system-integration-simple-explanation (and the custom-software-development service page)
- → whatsapp-bot: from organize-whatsapp-website-sheet-orders (live), connect-store-inventory-whatsapp-in-one-system and order-tracking-and-returns-management-for-online-stores
- → quotations: from scheduling-visits-and-appointments-for-service-company and whatsapp-customers-getting-lost-follow-up
- → ai-summary: from whatsapp-customers-getting-lost-follow-up
- → link-expenses: from daily-dashboard-numbers-business-owner-should-see and e-invoicing-egypt-and-custom-business-system
- → how-to-train: from system-permissions-who-sees-what, how-to-know-your-new-system-succeeded and move-data-from-spreadsheets-to-new-system

Links between two of the 9 patched articles are already in `patches-D.json`, for example difference → crm-for-small, crm-for-small → quotations, and whatsapp-bot ↔ automation.
