# patches-B.json: notes

Source review: `REVIEW-B-drafts.md`. Source text: `../data/articles.json`, which matches the dashboard fields.
Fields: content→body_ar, contentEn→body, title→title_ar, titleEn→title, metaTitle→meta_title_ar, metaTitleEn→meta_title, metaDesc→meta_description_ar, metaDescEn→meta_description.

## Result

- **242 patches across 12 articles.** Apply them in file order. In each patch, `old` matches exactly once in that field at the moment it is applied.
- `python -I validate_patches.py patches-B.json` passed. This is the shared validator. It checks that each patch applies, that nothing says demo, that there are no currency amounts, no em dash in Arabic, and that every link target exists.
- `python -I validate_patches_B.py patches-B.json` passed. This validator is specific to this file. On top of the shared checks, it looks for:
  - Arabic claims of e-invoicing compatibility (متوافق/يتوافق … الفاتورة/الفوترة);
  - "compatible with (the) e-invoic" in English;
  - mentions of "AI Copilot";
  - English meta titles over 52 characters and meta descriptions over 155;
  - links to any service page other than custom-software-development.

| slug | patches | status |
|---|---|---|
| what-is-erp-simple-explanation | 18 | complete |
| whatsapp-customers-getting-lost-follow-up | 22 | complete |
| academy-subscription-renewal-and-teacher-accounts | 24 | complete (see deviations) |
| monthly-stocktake-takes-days-how-to-make-it-easier | 22 | complete |
| student-attendance-and-fee-collection-without-paper | 29 | complete |
| order-tracking-and-returns-management-for-online-stores | 20 | complete |
| system-permissions-who-sees-what | 25 | complete (see deviations) |
| unify-online-and-branch-sales | 25 | complete |
| start-with-one-module-instead-of-a-huge-system | 14 | complete |
| how-to-know-your-new-system-succeeded | 25 | complete |
| e-invoicing-egypt-and-custom-business-system | 6 | **REWRITE PENDING** (rule-breach removals only) |
| ksa-custom-or-ready-erp-for-small-business-in-saudi | 12 | **REWRITE PENDING** (rule breaches, math and meta only) |

## Rewrite pending: what is done and what is still open

**e-invoicing-egypt-and-custom-business-system.** Done: all 6 compatibility claims are removed: the Etqan section, the compatibility FAQ and the "outside Egypt" FAQ, in both AR and EN. The FAQ answer now names only facts the review marks verified: registration on the system, an e-signature and approved item codes. Still open for the rewrite:
- item 5: «هيئة الضرائب» → «مصلحة الضرائب المصرية». The intro also refuses to state any fact.
- item 6: JSON/XML, signature and validation.
- items 7 and 7a: the e-invoice vs e-receipt section with its table, and GS1/EGS.
- item 8.
- the new title and meta (item 9).
- every link in the "links to add" list, including the service link with the anchor «نظام مخصص بينظم بيانات الأصناف والفواتير».
- the linkmap row-177 anchor change (item 10a).

The 2020 decrees (188/386) are marked "confirm on eta.gov.eg" and were not added.

**ksa-custom-or-ready-erp-for-small-business-in-saudi.** Done:
- EN meta title: 56 → 40 characters.
- EN meta description: 158 → 137 characters. It deliberately leaves out Fatoorah, Salla and Zid until the article covers them.
- Units changed from per day to per week (AR and EN), and "≈ 24 h/month, taking a month as 4 weeks".
- "7 of 10" is now framed as an example.
- The FAQ no longer promises a later "one unit at a time" article that will never be published.
- «كلاهما».
- EN "A demo always looks tidy" → "A sales presentation…". It is not an Etqan claim, but the shared validator flags any use of "demo".

Still open for the rewrite:
- item 1, the commercial paragraph («نركز حاليًا على السوق المصري…»).
- item 2, the ZATCA section. ZATCA's official site confirms it, but it belongs to the rewrite.
- item 10, the overlapping cost sections.
- the AR title and meta retarget («برنامج ERP في السعودية»).
- the slug `custom-vs-ready-erp-saudi-arabia`.
- merging ksa-build into this article.
- all the "links to add".

## Deviations from the review (deliberate)

- **academy 3#9:** the link to `teacher-accounts-and-payouts-for-online-academies` is left out, because the shared validator blocks that post (it stays a draft). The short «وحساب حصص المدرسين؟» section is in place without it. Item 3#4 sat in a removed section, so it is covered.
- **permissions 8#1:** the law sentence names only Law 151/2020. The executive regulation's date and decree number (Nov 2025, 816/81) come only from law-firm sources, not an official source, so they are left out. The sentence tells readers to ask a legal adviser.
- **order-tracking 7#5:** the Consumer Protection Law 181/2018 sentence is added with the review's cautious wording. The text is on WIPO Lex. No day counts, because the sources conflict on distance selling.
- **whatsapp 2#7:** WhatsApp Business tools (labels, quick replies, greeting and away messages) are verified on whatsappbusiness.com. No limits or counts are given.
- **what-is-erp 1#9:** the «جاهز ولا مخصص؟» section is already about 3 sentences, so only its link was fixed. The EN intro is unchanged because the review rates the EN as fine; only the AR intro was rewritten (1#6). The permissions link inside the comparison table cell is skipped, because a table cell is not a paragraph.
- **attendance:** the links to `academy-schedule-and-classes-management` and `/ar/projects/qalamy-academy` are skipped; Qalamy is not on the allowed-target list. «إدارة المواعيد» → «إدارة جدول الحصص», the same product-wording fix the review made for academy.
- **stocktake:** the `unify-online-and-branch-sales` link was meant for the «البيع من أكتر من قناة» bullet, which 4#8 removes, so it is skipped.
- **Extra fixes of the same kind as the review's:** a second «جوال» in whatsapp («الرد من أكتر من جوال»), «كل ثلاثة شهور» in permissions, «قيس ثلاث حاجات» in unify, two more «أو ثلاثة» in how-to-know, and the EN H2 and FAQ mirrors of the AR retargets.
- **New H2s the review asked for** (order-tracking «إمتى تحتاج سيستم أوردرات بدل الشيت؟» and unify «إزاي تربط الكاشير…») use only existing facts, with no new numbers.

## Not in this patch file

- **The `kw` (keyword) field** is not one of the dashboard fields mapped above. Recommended retargets:
  - what-is-erp: «ايه هو erp»
  - whatsapp: «برنامج متابعة العملاء» / «crm واتساب»
  - academy: «برنامج ادارة اشتراكات»
  - stocktake: «برنامج جرد مخازن»
  - attendance: «برنامج حضور وغياب الطلاب»
  - order-tracking: «سيستم اوردرات»
  - unify: «سيستم مخازن ومبيعات»
- **Suggested slug changes** are not applied: academy → `student-subscription-renewal-academy`, ksa → `custom-vs-ready-erp-saudi-arabia`. If the academy slug changes, update the attendance link to `/ar/blog/academy-subscription-renewal-and-teacher-accounts` (and its EN version).
- **Inbound links on other posts** are out of scope for this file:
  - erp-crm-system-cost-small-business (live) → what-is-erp, start-with-one-module, ksa
  - organize-whatsapp-website-sheet-orders (live) → whatsapp
  - store-inventory-not-accurate-causes-and-fix → stocktake
  - what-is-erp → permissions

## Links to drafts that are scheduled after the source article

All targets exist in articles.json, but each will return 404 until it is published. Either publish the target first or hold the source until then. Source (day) → target (day), using the `day` field:

- what-is-erp (3) → difference-between-erp-and-crm (7), start-with-one-module (28)
- whatsapp (6) → quotations-sales-follow-up-in-one-system (17), ai-customer-conversation-summary-inside-crm (22), crm-for-small-service-company (10)
- academy (8) → student-attendance-and-fee-collection-without-paper (13)
- attendance (13) → how-to-know-your-new-system-succeeded (30)
- permissions (21) → how-to-train-your-team-on-a-new-system (27)
- start-with-one-module (28) → how-to-know-your-new-system-succeeded (30), prepare-your-requirements-before-contacting-a-software-company (29)

Every other blog link points to a live post or to a draft scheduled earlier. Service and project links use only `/ar/services/custom-software-development`, `/services/custom-software-development`, `/ar/projects/etqan-tutor` and `/projects/etqan-tutor`.
