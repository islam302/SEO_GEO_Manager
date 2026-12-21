# 13 — هيكل الروابط الداخلية (Internal Linking Architecture)

- **تاريخ البيانات:** 2026-12-20
- **النطاق:** https://www.etqanpp.com (EN على الجذر، AR تحت `/ar/`)، و44 مقال (9 منشورين + 1 مجدول + 34 مسودة)، وصفحات الخدمات والمشاريع والأدوات.
- **نوع العمل:** قراءة بس، من غير أي تعديل.
- **علاقته بباقي التقارير:** 03b فيه روابط مقترحة جوه كل مقال تجاه صفحات **موجودة**. التقرير ده بيكمّله بـ: صفحات الخدمات الجديدة كوجهة نهائية، والروابط الداخلة لكل مقال، والقوايم والفوتر والـbreadcrumb، والقواعد. ولو فيه اختلاف، الجدول في قسم 4 هو المرجع.

---

## 0) الخلاصة

1. **الرسم الحالي للروابط شكله نجمة حوالين صفحة التواصل.** الرئيسية مش بتربط بالخدمات ولا بالمدونة من جوه المحتوى (بس من الـnav والفوتر). مقال ERP، وهو أهم مقال تجاريًا، بيوصله **3 روابط داخلية بس** (02). و**29 من 36 مسودة** مفيهاش غير رابط واحد لـ`/contact`، والـ7 الباقيين بيضيفوا رابط لمقال واحد هو `how-to-choose-a-software-development-company`. **ولا مسودة فيها رابط لصفحة خدمة.**
2. **الهيكل المقترح:** 6 محاور (hubs). كل محور ليه **صفحة فلوس** (خدمة)، و**pillar** (مقال محوري)، و**مقالات داعمة**. الداعم بيربط بالـpillar وبصفحة الخدمة، والـpillar بيربط بكل الداعمين، وصفحة الخدمة بتعرض «مقالات ذات صلة».
3. **4 صفحات فلوس لسه مش موجودة:** ERP، وCRM، وربط الواتساب/المتجر/الأنظمة، وEtqan Tutor. لحد ما تتعمل، الروابط بتروح للبديل المؤقت (custom software أو صفحة مشروع Etqan Tutor). وأول ما الصفحة تتعمل، **نبدّل الـhref بس**.
4. **جدول الروابط (قسم 4) فيه 230 رابط** بيغطي الـ44 مقال وصفحات الخدمات والمشاريع. كل مقال (غير المدموج) بيوصله رابطين داخليين أو أكتر في الخطة.
5. **تعديلات الكود المطلوبة:** كروت «What We Do» في الرئيسية تبقى روابط، وقسم «أحدث المقالات» في الرئيسية، وبلوك «مقالات ذات صلة» في صفحة الخدمة، وتحسين خوارزمية المقالات المرتبطة، وعمود «أدلة» في الفوتر.

---

## 1) المصادر والأدلة

| المصدر | المستخدم |
|---|---|
| `02-COMPLETE-WEBSITE-INVENTORY.csv` | `internal_links_in_count`/`out_count` لكل URL (بيعدّ روابط الـnav والفوتر، فالأرقام أعلى من الروابط اللي جوه المحتوى) |
| `03-EXISTING-CONTENT-AUDIT.csv` | `internal_links_count` والتداخل والقرار لكل مقال |
| `03b-ARTICLE-OPTIMIZATION-BRIEFS.md` | تقسيم الأدوار بين المقالات المتداخلة، والدمج |
| `05-KEYWORD-CLUSTERS.md` | المجموعات C1–C15 وصفحات الفجوات |
| `09-TECHNICAL-SEO-AUDIT.md` §9 | صفر صفحات يتيمة، والرئيسية مش بتربط بالخدمات من المحتوى |
| `articles.json` | استخراج كل `href` و`[](…)` من `content`/`contentEn` للمسودات الـ36 |
| HTML حي (2026-12-20): `/ar`، `/ar/blog/erp-crm-system-cost-small-business`، `/ar/blog/organize-whatsapp-website-sheet-orders` | الروابط الفعلية جوه `<main>` و`<article>` |
| الكود: `app/[locale]/page.tsx`، `components/Footer.tsx`، `lib/nav.ts`، `components/detail/Breadcrumbs.tsx`، `app/[locale]/blog/[slug]/page.tsx`، `app/[locale]/services/[slug]/page.tsx`، `app/[locale]/projects/[slug]/page.tsx` | سلوك الـnav والفوتر والـbreadcrumb والمقالات المرتبطة |
| السكريبت اللي ولّد الجدول: `C:\Users\DELL\AppData\Local\Temp\claude\s\427246925560\scratchpad\linkmap.py` | بيبني جدول قسم 4 وجدول الروابط الداخلة، وبيتأكد إن كل مقال واصله رابطين على الأقل |

---

## 2) الرسم الحالي للروابط

### 2.1 الصفحات الثابتة

| الصفحة | الروابط جوه المحتوى | ملاحظة |
|---|---|---|
| `/ar` (الرئيسية) | 18 رابط داخلي جوه `<main>`: 12 مشروع، و`/ar/projects` ×3، و`/ar/about`، و`/ar/privacy`، وmailto. **صفر روابط لـ`/services/*` أو `/blog`** | `WhatWeDo` مفيهوش روابط. `FeaturedProduct` بيروح لـ`/projects` العامة مش لـEtqan Tutor (`app/[locale]/page.tsx` سطر 63) |
| الـnav | من نوع: About، Services (dropdown فيه كل الخدمات من الـAPI)، Projects، Blog (لو فيه ≥3 مقالات)، Tools، Contact | `lib/nav.ts`. أي خدمة جديدة بتظهر في الـnav والفوتر والـsitemap لوحدها |
| الفوتر | الـnav + كل الخدمات + التواصل + السوشيال + الشروط والخصوصية | `components/Footer.tsx`. **مفيهوش مقالات ولا أدوات** |
| صفحة الخدمة | Breadcrumb، و«أعمال ذات صلة» (مشاريع بنفس الخدمة)، وFAQ (صفر حاليًا)، وقايمة بالخدمات التانية | `services/[slug]/page.tsx`. **مفيهاش مقالات** |
| صفحة المشروع | Breadcrumb، وروابط للخدمات المرتبطة، و«المشروع التالي» | `projects/[slug]/page.tsx`. **مفيهاش مقالات** |
| صفحة المقال | Breadcrumb (Home › Blog › المقال)، والنص، و«مقالات ذات صلة» (3 مقالات حسب تطابق الوسوم) | `blog/[slug]/page.tsx`. **مفيهاش رابط ثابت لصفحة خدمة** |

### 2.2 المقالات المنشورة (الروابط الداخلة من 02، والطالعة من 03)

| المقال | داخلة (02، شاملة المدونة والمرتبطة) | طالعة من النص (03) |
|---|---|---|
| `website-or-mobile-app-or-custom-software` | 9 | 7 |
| `website-development-cost-egypt-gulf` | 8 | 6 |
| `mobile-app-development-cost-egypt-gulf` | 8 | 5 |
| `build-app-for-gulf-market-saudi-uae-kuwait` | 7 | 10 |
| `how-to-choose-a-software-development-company` | 6 | 8 |
| `flutter-vs-react-native` | 4 | 5 |
| `erp-crm-system-cost-small-business` | **3** | 4 |
| `arabic-rtl-ux-mistakes` | 3 | 4 |
| `organize-whatsapp-website-sheet-orders` (اتنشر 19:00Z) | — (مش موجود في 02) | 1 مقال + contact |

**الملاحظة الأهم:** أكتر مقال بيوصله روابط هو مقال «موقع ولا تطبيق»، وأقل واحد هو مقال ERP، أهم مقال للتخصص الجديد. يعني توزيع الروابط معكوس مع الأولوية التجارية.

**HTML المقال `erp-crm-system-cost-small-business` النهارده:** الروابط جوه `<article>` هي `/ar/tools/project-cost-calculator` ×2، و`how-to-choose…` ×2، و`website-or-mobile…`، و`/ar/contact`، و`/ar/services/custom-software-development`، والـbreadcrumb. **ومفيش رابط لمقالات ERP/CRM التانية** لأنها لسه مسودات.

### 2.3 المسودات (من `articles.json`)

- 36 مسودة. **29** مفيهاش غير `https://www.etqanpp.com/ar/contact`. و**7** فيهم كمان `/ar/blog/how-to-choose-a-software-development-company`: organize-whatsapp، what-is-erp، store-inventory، difference-erp-crm، prepare-requirements، connect-store، monthly-stocktake.
- **0 روابط لصفحات الخدمات.** و**0 روابط بين المسودات وبعضها.**
- رابط التواصل مكتوب **absolute** (`https://www.etqanpp.com/ar/contact`)، والروابط التانية relative. ده مش غلط، بس الأحسن يبقى كله relative (`/ar/contact`) عشان يشتغل على staging.

### 2.4 بلوك «مقالات ذات صلة» النهارده

الخوارزمية بترتب المقالات حسب عدد الوسوم المشتركة وتاخد أول 3. ولو مفيش وسوم مشتركة، الترتيب بيفضل زي ما الـAPI رجّعه، يعني الأحدث. مثال: `organize-whatsapp-website-sheet-orders` بيقترح ERP-cost وwebsite-or-app وGulf-app، وده ما بيخدمش القارئ اللي عنده مشكلة أوردرات.

---

## 3) الهيكل المقترح: محاور وفروع

### 3.1 صفحات الفلوس (Money pages)

| المفتاح | الـURL (AR / EN) | موجودة؟ | البديل المؤقت |
|---|---|---|---|
| CS | `/ar/services/custom-software-development` / `/services/custom-software-development` | ✔ | — |
| WEB | `/ar/services/web-development` | ✔ | — |
| MOB | `/ar/services/mobile-app-development` | ✔ | — |
| UX | `/ar/services/ui-ux-design-branding` | ✔ | — |
| **ERP** | `/ar/services/erp-system-development` | ⏳ لأ | CS |
| **CRM** | `/ar/services/crm-system-development` | ⏳ لأ | CS |
| **INT** | `/ar/services/system-integration`: ربط الواتساب والمتجر والأنظمة (Shopify/سلة/زد/الفاتورة الإلكترونية) | ⏳ لأ | CS |
| **TUT** | `/ar/services/academy-management-system` (Etqan Tutor) | ⏳ لأ | `/ar/projects/etqan-tutor` |
| أدوات | `/ar/tools/project-cost-calculator`، `/ar/tools/website-or-app-quiz` | ✔ | — |

**ملاحظات على الأسماء:**
- 09 اقترح `erp-system-development` و`crm-system-development` كصفحتين منفصلتين، و05 اقترح صفحة واحدة «ERP/CRM». التقرير ده ماشي على **صفحتين**، لأن النية مختلفة: ERP = مخزون ومبيعات وحسابات، وCRM = متابعة عملاء وعروض أسعار. وده بيمنع إن صفحة واحدة تتشد في اتجاهين. **القرار للفريق.** لو اختاروا صفحة واحدة، صفوف ERP وCRM في الجدول كلها تروح لنفس الـURL.
- Etqan Tutor كـ«خدمة» في الـdashboard بيستخدم الـroute الموجود (`services/[slug]`) من غير كود جديد. البديل إن نعمل route `products/` جديد، وده تكلفته أعلى.
- صفحة «عايز سيستم لشركتك؟» (05 C1) **تتدمج في CS** بدل ما تبقى صفحة هبوط لوحدها، عشان ما يبقاش عندنا صفحتين بنفس النية.
- صفحة السعودية: **متأجلة بشروط** (تقرير 12 §9)، ومش موجودة في الجدول.

### 3.2 المحاور

| المحور | صفحة الفلوس | الـPillar | المقالات الداعمة |
|---|---|---|---|
| **A. أنظمة الإدارة (ERP)** | ERP ⏳ (مؤقتًا CS) | `erp-crm-system-cost-small-business` (منشور) | what-is-erp، difference-erp-crm، start-with-one-module، system-permissions، move-data، how-to-train، how-to-know-succeeded، daily-dashboard، link-expenses، prepare-requirements |
| **B. متابعة العملاء (CRM)** | CRM ⏳ | `crm-for-small-service-company` | quotations، whatsapp-customers-lost، scheduling-visits، ai-customer-summary |
| **C. المتجر والمخزون والواتساب** | INT ⏳ + ERP ⏳ | `connect-store-inventory-whatsapp-in-one-system` | organize-whatsapp (منشور)، store-inventory (مجدول)، 7-signs، unify-online-branch، monthly-stocktake، order-tracking-returns، whatsapp-order-status-bot، what-is-api، automation، e-invoicing-egypt |
| **D. Etqan Tutor (سناتر وأكاديميات)** | TUT ⏳ (مؤقتًا مشروع etqan-tutor) | `academy-schedule-and-classes-management` | teacher-accounts، academy-subscription (يتخصص في التجديد بس، 03b)، student-attendance + مشروع qalamy-academy |
| **E. قرار الشراء والتكلفة** | CS، WEB، MOB، UX، الحاسبة | `how-to-choose-a-software-development-company` (منشور) | website-or-app، website-cost، mobile-cost، flutter، rtl، prepare-requirements |
| **F. السعودية والخليج** | نفس صفحات A وB وC (من غير نسخ) | `build-app-for-gulf-market-saudi-uae-kuwait` (منشور، ومحتاج تحسين حسب 03b) | ksa-custom-or-ready-erp (+ ksa-build المدموج)، ksa-e-invoicing، ksa-salla-zid، ksa-whatsapp، ksa-custom-crm (متأجل) |

**اتجاه الروابط في كل محور:**
```
صفحة الخدمة  ⇄  Pillar  ⇄  كل مقال داعم
     ↑                         │
     └─────────(رابط واحد)─────┘
داعم ⇄ داعم (اللي جنبه في رحلة القارئ بس، مش كل الداعمين)
```
**الروابط بين المحاور:** مسموحة بس لما رحلة القارئ بتعدّي فعلًا من محور لمحور. أمثلة: ERP ↔ CRM عن طريق `difference-between-erp-and-crm`، والمتجر ↔ ERP عن طريق `7-signs` و`unify`، والمصري ↔ السعودي عن طريق جملة «لو منشأتك في السعودية».

---

## 4) جدول الروابط الكامل

**إزاي تقرا الجدول:**
- «الهدف» مكتوب بالـURL العربي. النسخة الإنجليزي من المقال تستخدم نفس الـpath من غير `/ar` ومعاها الـanchor الإنجليزي. **ولو المقال الهدف مش هيتنشر بالإنجليزي (تقرير 12 §8)، الرابط ده يتشال من النسخة الإنجليزي.**
- «⏳» يعني الصفحة الهدف لسه مش موجودة. نحط البديل المكتوب لحد ما تتعمل، وبعدين نبدّل الـhref.
- «بعد نشر الهدف» يعني الرابط يتضاف يوم ما المقال الهدف يتنشر (قاعدة 6.1).
- الـanchor اقتراح. ممكن يتعدّل عشان يمشي مع الجملة، بس بشرط ما يبقاش كلمة مفتاحية بالحرف (قسم 7).

| # | المصدر (slug) | حالة المصدر | الهدف (AR) | anchor عربي | anchor EN | السبب | الاعتماد |
|---|---|---|---|---|---|---|---|
| 1 | `website-or-mobile-app-or-custom-software` | منشور | `/ar/tools/website-or-app-quiz` | اختبار سريع: موقع ولا تطبيق ولا سيستم؟ | a quick website, app or system quiz | أداة تكمل نفس القرار | — |
| 2 | `website-or-mobile-app-or-custom-software` | منشور | `/ar/services/custom-software-development` | سيستم مخصص لإدارة شغل شركتك | custom software for running your business | الخيار الثالث في المقال = صفحة الفلوس | — |
| 3 | `website-or-mobile-app-or-custom-software` | منشور | `/ar/services/web-development` | تصميم وبرمجة موقع لشركتك | website development | خدمة مباشرة للي اختار موقع | — |
| 4 | `website-or-mobile-app-or-custom-software` | منشور | `/ar/services/mobile-app-development` | برمجة تطبيق موبايل | mobile app development | خدمة مباشرة للي اختار تطبيق | — |
| 5 | `website-or-mobile-app-or-custom-software` | منشور | `/ar/blog/7-signs-your-store-outgrew-spreadsheets` | علامات إن الإكسل مابقاش مكفّي | signs you have outgrown spreadsheets | يوجّه القارئ لمسار السيستم (يُضاف بعد نشره) | بعد نشر الهدف (مسودة) |
| 6 | `build-app-for-gulf-market-saudi-uae-kuwait` | منشور | `/ar/services/mobile-app-development` | تطوير تطبيقات للسوق السعودي والخليجي | app development for Saudi and Gulf businesses | صفحة الخدمة الأقرب لنية المقال | — |
| 7 | `build-app-for-gulf-market-saudi-uae-kuwait` | منشور | `/ar/blog/ksa-e-invoicing-fatoorah-small-business-guide` | الفوترة الإلكترونية (فاتورة) في السعودية | Saudi e-invoicing (Fatoorah) | موضوع سعودي فعلي، المقال يذكره بدون تفصيل | بعد نشر الهدف (مسودة) |
| 8 | `build-app-for-gulf-market-saudi-uae-kuwait` | منشور | `/ar/blog/ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | ربط متجر سلة أو زد بالمخزون | connecting a Salla or Zid store to inventory | موضوع سعودي فعلي | بعد نشر الهدف (مسودة) |
| 9 | `build-app-for-gulf-market-saudi-uae-kuwait` | منشور | `/ar/blog/ksa-custom-or-ready-erp-for-small-business-in-saudi` | نظام ERP جاهز ولا مخصص للمنشآت في السعودية | custom vs ready-made ERP in Saudi Arabia | يحوّل من التطبيقات لأنظمة الإدارة (التخصص) | بعد نشر الهدف (مسودة) |
| 10 | `build-app-for-gulf-market-saudi-uae-kuwait` | منشور | `/ar/tools/project-cost-calculator` | حاسبة تكلفة المشروع (بالريال أو الجنيه) | project cost calculator (SAR or EGP) | الحاسبة فيها اختيار السوق والعملة | — |
| 11 | `build-app-for-gulf-market-saudi-uae-kuwait` | منشور | `/ar/blog/arabic-rtl-ux-mistakes` | أخطاء تصميم الواجهات العربية RTL | Arabic RTL design mistakes | تفصيلة تصميم للسوق نفسه | — |
| 12 | `erp-crm-system-cost-small-business` | منشور | `/ar/services/erp-system-development` | تطوير نظام ERP مخصص | custom ERP development | الـpillar التجاري لازم يصب في صفحة الخدمة | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 13 | `erp-crm-system-cost-small-business` | منشور | `/ar/services/crm-system-development` | نظام CRM مخصص لمتابعة العملاء | custom CRM development | نصف المقال عن CRM | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 14 | `erp-crm-system-cost-small-business` | منشور | `/ar/blog/what-is-erp-simple-explanation` | يعني إيه نظام ERP أصلًا | what an ERP system is | تعريف لمن بدأ من التكلفة | بعد نشر الهدف (مسودة) |
| 15 | `erp-crm-system-cost-small-business` | منشور | `/ar/blog/difference-between-erp-and-crm` | الفرق بين ERP وCRM | ERP vs CRM | يحل سؤال «أحتاج أنهي واحد» | بعد نشر الهدف (مسودة) |
| 16 | `erp-crm-system-cost-small-business` | منشور | `/ar/blog/start-with-one-module-instead-of-a-huge-system` | تبدأ بوحدة واحدة بدل نظام ضخم | start with one module | أهم طريقة لتقليل التكلفة | بعد نشر الهدف (مسودة) |
| 17 | `erp-crm-system-cost-small-business` | منشور | `/ar/blog/ksa-custom-or-ready-erp-for-small-business-in-saudi` | لو منشأتك في السعودية | if your business is in Saudi Arabia | يفصل نية السوق السعودي بدل ما المقال يخاطب السوقين | بعد نشر الهدف (مسودة) |
| 18 | `website-development-cost-egypt-gulf` | منشور | `/ar/services/web-development` | خدمة تصميم وبرمجة المواقع | website development service | صفحة الفلوس | — |
| 19 | `website-development-cost-egypt-gulf` | منشور | `/ar/tools/project-cost-calculator` | احسب تكلفة موقعك التقريبية | estimate your website cost | أداة تحويل | — |
| 20 | `website-development-cost-egypt-gulf` | منشور | `/ar/blog/website-or-mobile-app-or-custom-software` | موقع ولا تطبيق ولا سيستم؟ | website, app or custom system? | قرار قبل التكلفة | — |
| 21 | `website-development-cost-egypt-gulf` | منشور | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر بالمخزون والواتساب | connecting your store, inventory and WhatsApp | يحوّل قارئ المتجر الإلكتروني لتخصص إتقان (بعد النشر) | بعد نشر الهدف (مسودة) |
| 22 | `mobile-app-development-cost-egypt-gulf` | منشور | `/ar/services/mobile-app-development` | خدمة برمجة تطبيقات الموبايل | mobile app development service | صفحة الفلوس | — |
| 23 | `mobile-app-development-cost-egypt-gulf` | منشور | `/ar/tools/project-cost-calculator` | احسب تكلفة تطبيقك التقريبية | estimate your app cost | أداة تحويل | — |
| 24 | `mobile-app-development-cost-egypt-gulf` | منشور | `/ar/blog/flutter-vs-react-native` | Flutter ولا React Native | Flutter vs React Native | قرار تقني بيأثر على التكلفة | — |
| 25 | `mobile-app-development-cost-egypt-gulf` | منشور | `/ar/blog/build-app-for-gulf-market-saudi-uae-kuwait` | متطلبات التطبيق في السوق الخليجي | Gulf market requirements | سياق خليجي للقارئ من الخليج | — |
| 26 | `arabic-rtl-ux-mistakes` | منشور | `/ar/services/ui-ux-design-branding` | تصميم واجهات عربية (UI/UX) | Arabic UI/UX design | صفحة الفلوس الوحيدة المناسبة | — |
| 27 | `arabic-rtl-ux-mistakes` | منشور | `/ar/services/web-development` | برمجة مواقع عربية وثنائية اللغة | bilingual website development | خدمة مكمّلة | — |
| 28 | `arabic-rtl-ux-mistakes` | منشور | `/ar/blog/build-app-for-gulf-market-saudi-uae-kuwait` | تطبيقات للسوق الخليجي | apps for the Gulf market | نفس الجمهور | — |
| 29 | `flutter-vs-react-native` | منشور | `/ar/services/mobile-app-development` | برمجة تطبيق موبايل | mobile app development | صفحة الفلوس | — |
| 30 | `flutter-vs-react-native` | منشور | `/ar/blog/mobile-app-development-cost-egypt-gulf` | تكلفة تطوير تطبيق موبايل | mobile app development cost | السؤال اللي بعده عند صاحب القرار | — |
| 31 | `flutter-vs-react-native` | منشور | `/ar/projects/tazakka` | تطبيق تزكّى (React Native) | the Tazakka app (React Native) | دليل عملي من خبرة الفريق | — |
| 32 | `how-to-choose-a-software-development-company` | منشور | `/ar/services/custom-software-development` | برمجة سيستم مخصص لشركتك | custom software development | صفحة الفلوس | — |
| 33 | `how-to-choose-a-software-development-company` | منشور | `/ar/blog/prepare-your-requirements-before-contacting-a-software-company` | إزاي تجهّز متطلباتك قبل ما تكلم شركة | how to prepare your requirements | الخطوة التالية في نفس الرحلة (بعد النشر) | بعد نشر الهدف (مسودة) |
| 34 | `how-to-choose-a-software-development-company` | منشور | `/ar/blog/erp-crm-system-cost-small-business` | تكلفة نظام ERP أو CRM | ERP or CRM system cost | يربط قرار الاختيار بالتخصص | — |
| 35 | `how-to-choose-a-software-development-company` | منشور | `/ar/projects` | أعمال إتقان السابقة | ETQAN's past projects | دليل خبرة (E-E-A-T) | — |
| 36 | `organize-whatsapp-website-sheet-orders` | منشور | `/ar/services/system-integration` | ربط الواتساب والمتجر بسيستم واحد | connecting WhatsApp and your store to one system | صفحة الفلوس للمشكلة دي | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 37 | `organize-whatsapp-website-sheet-orders` | منشور | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر بالمخزون والواتساب | connect store, inventory and WhatsApp | الـpillar التجاري (بعد نشره) | بعد نشر الهدف (مسودة) |
| 38 | `organize-whatsapp-website-sheet-orders` | منشور | `/ar/blog/store-inventory-not-accurate-causes-and-fix` | ليه المخزون مش مظبوط | why your stock numbers are wrong | المقال المجدول بكرة | بعد نشر الهدف (مجدول 21/12) |
| 39 | `organize-whatsapp-website-sheet-orders` | منشور | `/ar/blog/whatsapp-order-status-bot-what-it-does-and-its-limits` | بوت حالة الطلب على الواتساب وحدوده | a WhatsApp order-status bot and its limits | خطوة أتمتة بعد التنظيم | بعد نشر الهدف (مسودة) |
| 40 | `organize-whatsapp-website-sheet-orders` | منشور | `/ar/blog/7-signs-your-store-outgrew-spreadsheets` | علامات إن الشيت مابقاش مكفّي | signs you have outgrown the sheet | تشخيص مكمّل | بعد نشر الهدف (مسودة) |
| 41 | `store-inventory-not-accurate-causes-and-fix` | مجدول 21/12 | `/ar/services/erp-system-development` | سيستم إدارة مخزون ومبيعات | an inventory and sales system | الحل التجاري | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 42 | `store-inventory-not-accurate-causes-and-fix` | مجدول 21/12 | `/ar/blog/organize-whatsapp-website-sheet-orders` | تجميع أوردرات الواتساب والموقع في مكان واحد | bring WhatsApp and website orders together | منشور، ونفس الجمهور | — |
| 43 | `store-inventory-not-accurate-causes-and-fix` | مجدول 21/12 | `/ar/blog/monthly-stocktake-takes-days-how-to-make-it-easier` | إزاي الجرد ياخد ساعات مش أيام | make stocktaking faster | الإجراء بعد الأسباب | بعد نشر الهدف (مسودة) |
| 44 | `store-inventory-not-accurate-causes-and-fix` | مجدول 21/12 | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر بالمخزون | connecting your store to inventory | الـpillar | بعد نشر الهدف (مسودة) |
| 45 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/services/system-integration` | خدمة ربط المتجر والواتساب بالسيستم | store and WhatsApp integration service | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 46 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/services/erp-system-development` | سيستم مخزون ومبيعات مخصص | custom inventory and sales system | الشق الإداري | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 47 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/blog/organize-whatsapp-website-sheet-orders` | تنظيم أوردرات الواتساب | organizing WhatsApp orders | مقال فرعي | — |
| 48 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/blog/store-inventory-not-accurate-causes-and-fix` | أسباب إن المخزون مش مظبوط | why inventory is inaccurate | مقال فرعي | بعد نشر الهدف (مجدول 21/12) |
| 49 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/blog/unify-online-and-branch-sales` | ربط مخزون الفرع بالمتجر الأونلاين | unifying branch and online stock | مقال فرعي | بعد نشر الهدف (مسودة) |
| 50 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/blog/whatsapp-order-status-bot-what-it-does-and-its-limits` | بوت حالة الطلب | order-status bot | مقال فرعي | بعد نشر الهدف (مسودة) |
| 51 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/blog/what-is-api-and-system-integration-simple-explanation` | يعني إيه API وربط الأنظمة | what an API is | تعريف تقني مبسط | بعد نشر الهدف (مسودة) |
| 52 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/blog/ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | لو متجرك على سلة أو زد | if your store runs on Salla or Zid | توجيه القارئ السعودي | بعد نشر الهدف (مسودة) |
| 53 | `connect-store-inventory-whatsapp-in-one-system` | مسودة | `/ar/blog/order-tracking-and-returns-management-for-online-stores` | تتبع الشحنات والمرتجعات | shipment tracking and returns | مقال فرعي | بعد نشر الهدف (مسودة) |
| 54 | `7-signs-your-store-outgrew-spreadsheets` | مسودة | `/ar/services/erp-system-development` | سيستم لإدارة المتجر بدل الإكسل | a store management system instead of Excel | صفحة الفلوس (مؤقتًا CS) | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 55 | `7-signs-your-store-outgrew-spreadsheets` | مسودة | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر والمخزون والواتساب | connect store, inventory and WhatsApp | الـpillar | بعد نشر الهدف (مسودة) |
| 56 | `7-signs-your-store-outgrew-spreadsheets` | مسودة | `/ar/blog/move-data-from-spreadsheets-to-new-system` | نقل بياناتك من الإكسل للسيستم | moving your data from Excel | الخطوة التالية | بعد نشر الهدف (مسودة) |
| 57 | `7-signs-your-store-outgrew-spreadsheets` | مسودة | `/ar/blog/organize-whatsapp-website-sheet-orders` | تجميع الأوردرات من الواتساب والموقع | collecting orders from WhatsApp and the site | منشور | — |
| 58 | `whatsapp-order-status-bot-what-it-does-and-its-limits` | مسودة | `/ar/services/system-integration` | ربط الواتساب بسيستم الأوردرات | connecting WhatsApp to your order system | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 59 | `whatsapp-order-status-bot-what-it-does-and-its-limits` | مسودة | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر والمخزون والواتساب | connect store, inventory and WhatsApp | الـpillar | بعد نشر الهدف (مسودة) |
| 60 | `whatsapp-order-status-bot-what-it-does-and-its-limits` | مسودة | `/ar/blog/order-tracking-and-returns-management-for-online-stores` | تتبع الطلبات والمرتجعات | order tracking and returns | مقال مكمّل | بعد نشر الهدف (مسودة) |
| 61 | `whatsapp-order-status-bot-what-it-does-and-its-limits` | مسودة | `/ar/blog/ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` | النسخة الخاصة بمتاجر سلة وزد | the Salla/Zid version | يفصل السوقين (بعد النشر) | بعد نشر الهدف (مسودة) |
| 62 | `whatsapp-order-status-bot-what-it-does-and-its-limits` | مسودة | `/ar/blog/automation-for-small-business-how-to-start` | أتمتة الشغل للشركات الصغيرة | small-business automation | الصورة الأوسع | بعد نشر الهدف (مسودة) |
| 63 | `whatsapp-customers-getting-lost-follow-up` | مسودة | `/ar/services/crm-system-development` | نظام متابعة عملاء (CRM) مخصص | a custom CRM | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 64 | `whatsapp-customers-getting-lost-follow-up` | مسودة | `/ar/blog/crm-for-small-service-company` | CRM لشركة خدمات صغيرة | CRM for a small service company | الـpillar | بعد نشر الهدف (مسودة) |
| 65 | `whatsapp-customers-getting-lost-follow-up` | مسودة | `/ar/blog/quotations-sales-follow-up-in-one-system` | متابعة عروض الأسعار | following up quotations | مقال فرعي | بعد نشر الهدف (مسودة) |
| 66 | `whatsapp-customers-getting-lost-follow-up` | مسودة | `/ar/blog/ai-customer-conversation-summary-inside-crm` | تلخيص محادثات العملاء جوه الـCRM | summarizing customer chats inside the CRM | الذكاء الاصطناعي كميزة | بعد نشر الهدف (مسودة) |
| 67 | `what-is-erp-simple-explanation` | مسودة | `/ar/services/erp-system-development` | تطوير نظام ERP مخصص | custom ERP development | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 68 | `what-is-erp-simple-explanation` | مسودة | `/ar/blog/difference-between-erp-and-crm` | الفرق بين ERP وCRM | ERP vs CRM | السؤال التالي | بعد نشر الهدف (مسودة) |
| 69 | `what-is-erp-simple-explanation` | مسودة | `/ar/blog/erp-crm-system-cost-small-business` | تكلفة نظام ERP | ERP system cost | الـpillar التجاري | — |
| 70 | `what-is-erp-simple-explanation` | مسودة | `/ar/blog/system-permissions-who-sees-what` | صلاحيات المستخدمين في النظام | user permissions | تفصيلة داعمة | بعد نشر الهدف (مسودة) |
| 71 | `difference-between-erp-and-crm` | مسودة | `/ar/services/erp-system-development` | نظام ERP مخصص | custom ERP | صفحة فلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 72 | `difference-between-erp-and-crm` | مسودة | `/ar/services/crm-system-development` | نظام CRM مخصص | custom CRM | صفحة فلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 73 | `difference-between-erp-and-crm` | مسودة | `/ar/blog/what-is-erp-simple-explanation` | شرح مبسط لنظام ERP | ERP explained simply | تعريف | بعد نشر الهدف (مسودة) |
| 74 | `difference-between-erp-and-crm` | مسودة | `/ar/blog/crm-for-small-service-company` | CRM لشركة خدمات | CRM for a service company | pillar الـCRM | بعد نشر الهدف (مسودة) |
| 75 | `difference-between-erp-and-crm` | مسودة | `/ar/blog/erp-crm-system-cost-small-business` | تكلفة ERP وCRM | ERP and CRM cost | pillar التكلفة | — |
| 76 | `ksa-custom-or-ready-erp-for-small-business-in-saudi` | مسودة | `/ar/services/erp-system-development` | تطوير نظام ERP مخصص لمنشأتك | custom ERP development | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 77 | `ksa-custom-or-ready-erp-for-small-business-in-saudi` | مسودة | `/ar/blog/ksa-e-invoicing-fatoorah-small-business-guide` | ربط النظام بالفوترة الإلكترونية (فاتورة) | linking the system to Fatoorah | فرق سعودي حقيقي | بعد نشر الهدف (مسودة) |
| 78 | `ksa-custom-or-ready-erp-for-small-business-in-saudi` | مسودة | `/ar/blog/ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | ربط سلة وزد بالمخزون | Salla/Zid inventory integration | فرق سعودي حقيقي | بعد نشر الهدف (مسودة) |
| 79 | `ksa-custom-or-ready-erp-for-small-business-in-saudi` | مسودة | `/ar/blog/erp-crm-system-cost-small-business` | إيش يرفع تكلفة نظام ERP | what drives ERP cost | pillar التكلفة | — |
| 80 | `ksa-custom-or-ready-erp-for-small-business-in-saudi` | مسودة | `/ar/blog/build-app-for-gulf-market-saudi-uae-kuwait` | متطلبات السوق الخليجي | Gulf market requirements | pillar الخليج | — |
| 81 | `ksa-custom-or-ready-erp-for-small-business-in-saudi` | مسودة | `/ar/blog/ksa-custom-crm-for-service-company` | نظام CRM مخصص لشركات الخدمات | a custom CRM for service companies | سعودي مكمّل | بعد نشر الهدف (مسودة) |
| 82 | `ksa-build-your-system-step-by-step-one-unit-at-a-time` | يُدمج | — | — | — | يُدمج في `ksa-custom-or-ready-erp-for-small-business-in-saudi` (توصية 03b)؛ ما يتنشرش منفصل | — |
| 83 | `quotations-sales-follow-up-in-one-system` | مسودة | `/ar/services/crm-system-development` | نظام CRM يتابع عروض الأسعار | a CRM that tracks quotations | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 84 | `quotations-sales-follow-up-in-one-system` | مسودة | `/ar/blog/crm-for-small-service-company` | CRM لشركة خدمات صغيرة | CRM for a small service company | الـpillar | بعد نشر الهدف (مسودة) |
| 85 | `quotations-sales-follow-up-in-one-system` | مسودة | `/ar/blog/whatsapp-customers-getting-lost-follow-up` | عملاء الواتساب اللي بيضيعوا | WhatsApp leads that get lost | مقال فرعي | بعد نشر الهدف (مسودة) |
| 86 | `quotations-sales-follow-up-in-one-system` | مسودة | `/ar/blog/scheduling-visits-and-appointments-for-service-company` | جدولة الزيارة بعد قبول العرض | scheduling the visit after acceptance | الخطوة التالية في نفس العملية | بعد نشر الهدف (مسودة) |
| 87 | `crm-for-small-service-company` | مسودة | `/ar/services/crm-system-development` | تطوير CRM مخصص لشركتك | custom CRM development | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 88 | `crm-for-small-service-company` | مسودة | `/ar/blog/quotations-sales-follow-up-in-one-system` | متابعة عروض الأسعار | quotation follow-up | فرعي | بعد نشر الهدف (مسودة) |
| 89 | `crm-for-small-service-company` | مسودة | `/ar/blog/whatsapp-customers-getting-lost-follow-up` | متابعة عملاء الواتساب | WhatsApp customer follow-up | فرعي | بعد نشر الهدف (مسودة) |
| 90 | `crm-for-small-service-company` | مسودة | `/ar/blog/scheduling-visits-and-appointments-for-service-company` | جدولة زيارات الفنيين | scheduling technician visits | فرعي | بعد نشر الهدف (مسودة) |
| 91 | `crm-for-small-service-company` | مسودة | `/ar/blog/ai-customer-conversation-summary-inside-crm` | تلخيص المحادثات بالذكاء الاصطناعي | AI conversation summaries | فرعي | بعد نشر الهدف (مسودة) |
| 92 | `crm-for-small-service-company` | مسودة | `/ar/blog/difference-between-erp-and-crm` | الفرق بين CRM وERP | CRM vs ERP | توضيح | بعد نشر الهدف (مسودة) |
| 93 | `crm-for-small-service-company` | مسودة | `/ar/blog/ksa-custom-crm-for-service-company` | لو شركتك في السعودية | if your company is in Saudi Arabia | يفصل السوقين | بعد نشر الهدف (مسودة) |
| 94 | `academy-schedule-and-classes-management` | مسودة | `/ar/services/academy-management-system` | Etqan Tutor لإدارة السنتر والأكاديمية | Etqan Tutor academy management | صفحة الفلوس (مؤقتًا صفحة المشروع) | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/projects/etqan-tutor |
| 95 | `academy-schedule-and-classes-management` | مسودة | `/ar/projects/qalamy-academy` | تجربة أكاديمية قلمي | the Qalamy Academy case | دليل حقيقي | — |
| 96 | `academy-schedule-and-classes-management` | مسودة | `/ar/blog/teacher-accounts-and-payouts-for-online-academies` | حساب مستحقات المدرسين | teacher payouts | فرعي | بعد نشر الهدف (مسودة) |
| 97 | `academy-schedule-and-classes-management` | مسودة | `/ar/blog/student-attendance-and-fee-collection-without-paper` | حضور الطلاب وتحصيل المصاريف | attendance and fee collection | فرعي | بعد نشر الهدف (مسودة) |
| 98 | `academy-schedule-and-classes-management` | مسودة | `/ar/blog/academy-subscription-renewal-and-teacher-accounts` | متابعة تجديد الاشتراكات | subscription renewals | فرعي | بعد نشر الهدف (مسودة) |
| 99 | `teacher-accounts-and-payouts-for-online-academies` | مسودة | `/ar/services/academy-management-system` | برنامج إدارة الأكاديمية Etqan Tutor | Etqan Tutor | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/projects/etqan-tutor |
| 100 | `teacher-accounts-and-payouts-for-online-academies` | مسودة | `/ar/blog/academy-schedule-and-classes-management` | تنظيم جدول الحصص والمجموعات | class scheduling | الـpillar | بعد نشر الهدف (مسودة) |
| 101 | `teacher-accounts-and-payouts-for-online-academies` | مسودة | `/ar/blog/academy-subscription-renewal-and-teacher-accounts` | تجديد اشتراكات الطلاب | student renewals | مكمّل | بعد نشر الهدف (مسودة) |
| 102 | `academy-subscription-renewal-and-teacher-accounts` | مسودة | `/ar/services/academy-management-system` | متابعة الاشتراكات في Etqan Tutor | renewals in Etqan Tutor | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/projects/etqan-tutor |
| 103 | `academy-subscription-renewal-and-teacher-accounts` | مسودة | `/ar/blog/academy-schedule-and-classes-management` | إدارة جدول السنتر | managing the centre timetable | الـpillar | بعد نشر الهدف (مسودة) |
| 104 | `academy-subscription-renewal-and-teacher-accounts` | مسودة | `/ar/blog/student-attendance-and-fee-collection-without-paper` | تحصيل المصاريف من غير ورق | paperless fee collection | مكمّل | بعد نشر الهدف (مسودة) |
| 105 | `order-tracking-and-returns-management-for-online-stores` | مسودة | `/ar/services/system-integration` | ربط تتبع الشحن بسيستم الأوردرات | linking shipment tracking to your order system | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 106 | `order-tracking-and-returns-management-for-online-stores` | مسودة | `/ar/blog/whatsapp-order-status-bot-what-it-does-and-its-limits` | بوت حالة الطلب على الواتساب | WhatsApp order-status bot | مكمّل | بعد نشر الهدف (مسودة) |
| 107 | `order-tracking-and-returns-management-for-online-stores` | مسودة | `/ar/blog/store-inventory-not-accurate-causes-and-fix` | المرتجع وأثره على دقة المخزون | returns and stock accuracy | مكمّل | بعد نشر الهدف (مجدول 21/12) |
| 108 | `order-tracking-and-returns-management-for-online-stores` | مسودة | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر والمخزون | store-inventory integration | الـpillar | بعد نشر الهدف (مسودة) |
| 109 | `unify-online-and-branch-sales` | مسودة | `/ar/services/erp-system-development` | سيستم مخزون واحد للفرع والأونلاين | one stock system for branch and online | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 110 | `unify-online-and-branch-sales` | مسودة | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر بالمخزون | store-inventory integration | الـpillar | بعد نشر الهدف (مسودة) |
| 111 | `unify-online-and-branch-sales` | مسودة | `/ar/blog/store-inventory-not-accurate-causes-and-fix` | ليه أرقام المخزون بتختلف | why stock numbers drift | مكمّل | بعد نشر الهدف (مجدول 21/12) |
| 112 | `unify-online-and-branch-sales` | مسودة | `/ar/blog/monthly-stocktake-takes-days-how-to-make-it-easier` | جرد أسرع | faster stocktakes | مكمّل | بعد نشر الهدف (مسودة) |
| 113 | `monthly-stocktake-takes-days-how-to-make-it-easier` | مسودة | `/ar/services/erp-system-development` | سيستم مخازن بيسهّل الجرد | an inventory system that eases stocktakes | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 114 | `monthly-stocktake-takes-days-how-to-make-it-easier` | مسودة | `/ar/blog/store-inventory-not-accurate-causes-and-fix` | أسباب فرق الجرد | causes of stock variance | مكمّل | بعد نشر الهدف (مجدول 21/12) |
| 115 | `monthly-stocktake-takes-days-how-to-make-it-easier` | مسودة | `/ar/blog/unify-online-and-branch-sales` | توحيد مخزون الفرع والأونلاين | unifying branch and online stock | مكمّل | بعد نشر الهدف (مسودة) |
| 116 | `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | مسودة | `/ar/services/system-integration` | ربط مخصص بين المتجر ونظام المخزون | custom store-inventory integration | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 117 | `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | مسودة | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | شرح أوسع لربط المتجر والمخزون والواتساب | a fuller guide to store, stock and WhatsApp integration | الـpillar (لغة محايدة في الـanchor) | بعد نشر الهدف (مسودة) |
| 118 | `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | مسودة | `/ar/blog/ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` | أتمتة طلبات الواتساب للمتجر | WhatsApp order automation | سعودي مكمّل | بعد نشر الهدف (مسودة) |
| 119 | `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | مسودة | `/ar/blog/ksa-custom-or-ready-erp-for-small-business-in-saudi` | نظام ERP جاهز ولا مخصص | ready vs custom ERP | سعودي مكمّل | بعد نشر الهدف (مسودة) |
| 120 | `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` | مسودة | `/ar/services/system-integration` | ربط الواتساب بنظام الطلبات | connecting WhatsApp to your orders | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 121 | `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` | مسودة | `/ar/blog/ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | ربط سلة أو زد بالمخزون | Salla/Zid inventory integration | سعودي مكمّل | بعد نشر الهدف (مسودة) |
| 122 | `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` | مسودة | `/ar/blog/whatsapp-order-status-bot-what-it-does-and-its-limits` | قواعد واتساب بزنس وحدود البوت بالتفصيل | WhatsApp Business rules and bot limits in detail | التوأم المصري أعمق في القواعد | بعد نشر الهدف (مسودة) |
| 123 | `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` | مسودة | `/ar/blog/build-app-for-gulf-market-saudi-uae-kuwait` | متطلبات السوق الخليجي | Gulf market requirements | pillar الخليج | — |
| 124 | `what-is-api-and-system-integration-simple-explanation` | مسودة | `/ar/services/system-integration` | خدمة ربط الأنظمة ببعض | system integration service | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 125 | `what-is-api-and-system-integration-simple-explanation` | مسودة | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | مثال عملي: ربط المتجر بالمخزون والواتساب | a worked example: store, stock and WhatsApp | الـpillar | بعد نشر الهدف (مسودة) |
| 126 | `what-is-api-and-system-integration-simple-explanation` | مسودة | `/ar/blog/e-invoicing-egypt-and-custom-business-system` | ربط السيستم بمنظومة الفاتورة الإلكترونية | linking to Egypt's e-invoice system | مثال ربط حكومي | بعد نشر الهدف (مسودة) |
| 127 | `what-is-api-and-system-integration-simple-explanation` | مسودة | `/ar/blog/automation-for-small-business-how-to-start` | أتمتة الشغل: تبدأ منين | where to start with automation | استخدام عملي للربط | بعد نشر الهدف (مسودة) |
| 128 | `prepare-your-requirements-before-contacting-a-software-company` | مسودة | `/ar/services/custom-software-development` | تطوير سيستم مخصص | custom software development | صفحة الفلوس | — |
| 129 | `prepare-your-requirements-before-contacting-a-software-company` | مسودة | `/ar/blog/how-to-choose-a-software-development-company` | إزاي تختار شركة برمجة | how to choose a software company | منشور، نفس الرحلة | — |
| 130 | `prepare-your-requirements-before-contacting-a-software-company` | مسودة | `/ar/blog/start-with-one-module-instead-of-a-huge-system` | ابدأ بوحدة واحدة | start with one module | يقلل النطاق | بعد نشر الهدف (مسودة) |
| 131 | `prepare-your-requirements-before-contacting-a-software-company` | مسودة | `/ar/tools/project-cost-calculator` | حاسبة تكلفة المشروع | project cost calculator | أداة | — |
| 132 | `start-with-one-module-instead-of-a-huge-system` | مسودة | `/ar/services/erp-system-development` | نظام ERP بيتبني على مراحل | an ERP built in phases | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 133 | `start-with-one-module-instead-of-a-huge-system` | مسودة | `/ar/blog/erp-crm-system-cost-small-business` | تكلفة نظام ERP | ERP cost | pillar | — |
| 134 | `start-with-one-module-instead-of-a-huge-system` | مسودة | `/ar/blog/prepare-your-requirements-before-contacting-a-software-company` | تجهيز متطلبات المرحلة الأولى | preparing phase-one requirements | مكمّل | بعد نشر الهدف (مسودة) |
| 135 | `start-with-one-module-instead-of-a-huge-system` | مسودة | `/ar/blog/how-to-know-your-new-system-succeeded` | تعرف إزاي إن السيستم نجح | how to tell the system worked | مكمّل | بعد نشر الهدف (مسودة) |
| 136 | `scheduling-visits-and-appointments-for-service-company` | مسودة | `/ar/services/crm-system-development` | CRM فيه جدولة الزيارات | a CRM with visit scheduling | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 137 | `scheduling-visits-and-appointments-for-service-company` | مسودة | `/ar/blog/crm-for-small-service-company` | CRM لشركة خدمات صغيرة | CRM for a small service company | الـpillar | بعد نشر الهدف (مسودة) |
| 138 | `scheduling-visits-and-appointments-for-service-company` | مسودة | `/ar/blog/quotations-sales-follow-up-in-one-system` | من عرض السعر للزيارة | from quotation to visit | مكمّل | بعد نشر الهدف (مسودة) |
| 139 | `daily-dashboard-numbers-business-owner-should-see` | مسودة | `/ar/services/erp-system-development` | داشبورد جوه نظام الإدارة | a dashboard inside your management system | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 140 | `daily-dashboard-numbers-business-owner-should-see` | مسودة | `/ar/blog/link-expenses-and-accounting-to-sales` | حساب صافي الربح الحقيقي | calculating real profit | مكمّل | بعد نشر الهدف (مسودة) |
| 141 | `daily-dashboard-numbers-business-owner-should-see` | مسودة | `/ar/blog/how-to-know-your-new-system-succeeded` | مؤشرات نجاح السيستم | system success indicators | مكمّل | بعد نشر الهدف (مسودة) |
| 142 | `ai-customer-conversation-summary-inside-crm` | مسودة | `/ar/services/crm-system-development` | CRM مخصص فيه ميزات ذكاء اصطناعي | a custom CRM with AI features | صفحة الفلوس (AI ميزة مش عنوان) | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 143 | `ai-customer-conversation-summary-inside-crm` | مسودة | `/ar/blog/crm-for-small-service-company` | أساسيات CRM لشركة خدمات | CRM basics for service firms | الـpillar | بعد نشر الهدف (مسودة) |
| 144 | `ai-customer-conversation-summary-inside-crm` | مسودة | `/ar/blog/whatsapp-customers-getting-lost-follow-up` | متابعة محادثات الواتساب | following up WhatsApp chats | مكمّل | بعد نشر الهدف (مسودة) |
| 145 | `ksa-custom-crm-for-service-company` | مسودة | `/ar/services/crm-system-development` | نظام CRM مخصص لمنشأتك | custom CRM development | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 146 | `ksa-custom-crm-for-service-company` | مسودة | `/ar/blog/ksa-custom-or-ready-erp-for-small-business-in-saudi` | نظام ERP جاهز ولا مخصص | ready vs custom ERP | سعودي مكمّل | بعد نشر الهدف (مسودة) |
| 147 | `ksa-custom-crm-for-service-company` | مسودة | `/ar/blog/ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` | أتمتة الواتساب | WhatsApp automation | سعودي مكمّل | بعد نشر الهدف (مسودة) |
| 148 | `student-attendance-and-fee-collection-without-paper` | مسودة | `/ar/services/academy-management-system` | الحضور والمصاريف في Etqan Tutor | attendance and fees in Etqan Tutor | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/projects/etqan-tutor |
| 149 | `student-attendance-and-fee-collection-without-paper` | مسودة | `/ar/blog/academy-schedule-and-classes-management` | إدارة جدول السنتر | managing the timetable | الـpillar | بعد نشر الهدف (مسودة) |
| 150 | `student-attendance-and-fee-collection-without-paper` | مسودة | `/ar/projects/qalamy-academy` | أكاديمية قلمي | Qalamy Academy | دليل | — |
| 151 | `student-attendance-and-fee-collection-without-paper` | مسودة | `/ar/blog/academy-subscription-renewal-and-teacher-accounts` | تجديد الاشتراكات | renewals | مكمّل | بعد نشر الهدف (مسودة) |
| 152 | `ksa-e-invoicing-fatoorah-small-business-guide` | مسودة | `/ar/services/system-integration` | ربط نظامك بمنصة فاتورة | integrating your system with Fatoorah | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 153 | `ksa-e-invoicing-fatoorah-small-business-guide` | مسودة | `/ar/blog/ksa-custom-or-ready-erp-for-small-business-in-saudi` | نظام ERP جاهز ولا مخصص | ready vs custom ERP | سعودي مكمّل | بعد نشر الهدف (مسودة) |
| 154 | `ksa-e-invoicing-fatoorah-small-business-guide` | مسودة | `/ar/blog/e-invoicing-egypt-and-custom-business-system` | منظومة الفاتورة الإلكترونية في مصر | Egypt's e-invoice system | توضيح السوق لمن عنده فرعين | بعد نشر الهدف (مسودة) |
| 155 | `ksa-e-invoicing-fatoorah-small-business-guide` | مسودة | `/ar/blog/build-app-for-gulf-market-saudi-uae-kuwait` | متطلبات السوق الخليجي | Gulf market requirements | pillar الخليج | — |
| 156 | `link-expenses-and-accounting-to-sales` | مسودة | `/ar/services/erp-system-development` | نظام يربط المصروفات بالمبيعات | a system that ties expenses to sales | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 157 | `link-expenses-and-accounting-to-sales` | مسودة | `/ar/blog/daily-dashboard-numbers-business-owner-should-see` | الأرقام اليومية اللي تتابعها | daily numbers to watch | مكمّل | بعد نشر الهدف (مسودة) |
| 158 | `link-expenses-and-accounting-to-sales` | مسودة | `/ar/blog/unify-online-and-branch-sales` | توحيد مبيعات الفرع والأونلاين | unifying branch and online sales | مكمّل | بعد نشر الهدف (مسودة) |
| 159 | `automation-for-small-business-how-to-start` | مسودة | `/ar/services/system-integration` | ربط وأتمتة الأنظمة | integration and automation | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 160 | `automation-for-small-business-how-to-start` | مسودة | `/ar/services/custom-software-development` | سيستم مخصص | custom software | صفحة فلوس بديلة | — |
| 161 | `automation-for-small-business-how-to-start` | مسودة | `/ar/blog/whatsapp-order-status-bot-what-it-does-and-its-limits` | مثال: بوت حالة الطلب | example: an order-status bot | مثال | بعد نشر الهدف (مسودة) |
| 162 | `automation-for-small-business-how-to-start` | مسودة | `/ar/blog/start-with-one-module-instead-of-a-huge-system` | ابدأ بخطوة واحدة | start with one step | مكمّل | بعد نشر الهدف (مسودة) |
| 163 | `system-permissions-who-sees-what` | مسودة | `/ar/services/erp-system-development` | صلاحيات مضبوطة في نظام ERP مخصص | role permissions in a custom ERP | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 164 | `system-permissions-who-sees-what` | مسودة | `/ar/blog/what-is-erp-simple-explanation` | يعني إيه ERP | what ERP is | pillar معرفي | بعد نشر الهدف (مسودة) |
| 165 | `system-permissions-who-sees-what` | مسودة | `/ar/blog/how-to-train-your-team-on-a-new-system` | تدريب الفريق على السيستم | training your team | مكمّل | بعد نشر الهدف (مسودة) |
| 166 | `how-to-know-your-new-system-succeeded` | مسودة | `/ar/services/erp-system-development` | تطوير نظام إدارة مخصص | custom management system development | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 167 | `how-to-know-your-new-system-succeeded` | مسودة | `/ar/blog/daily-dashboard-numbers-business-owner-should-see` | الأرقام اليومية | daily numbers | مكمّل | بعد نشر الهدف (مسودة) |
| 168 | `how-to-know-your-new-system-succeeded` | مسودة | `/ar/blog/how-to-train-your-team-on-a-new-system` | تدريب الفريق | team training | مكمّل | بعد نشر الهدف (مسودة) |
| 169 | `how-to-know-your-new-system-succeeded` | مسودة | `/ar/blog/start-with-one-module-instead-of-a-huge-system` | البداية بوحدة واحدة | starting with one module | مكمّل | بعد نشر الهدف (مسودة) |
| 170 | `how-to-train-your-team-on-a-new-system` | مسودة | `/ar/services/custom-software-development` | سيستم مخصص لشركتك | custom business software | صفحة الفلوس | — |
| 171 | `how-to-train-your-team-on-a-new-system` | مسودة | `/ar/blog/move-data-from-spreadsheets-to-new-system` | نقل البيانات من الإكسل | migrating from Excel | مكمّل | بعد نشر الهدف (مسودة) |
| 172 | `how-to-train-your-team-on-a-new-system` | مسودة | `/ar/blog/how-to-know-your-new-system-succeeded` | قياس نجاح السيستم | measuring success | مكمّل | بعد نشر الهدف (مسودة) |
| 173 | `how-to-train-your-team-on-a-new-system` | مسودة | `/ar/blog/system-permissions-who-sees-what` | مين يشوف إيه في السيستم | who sees what | مكمّل | بعد نشر الهدف (مسودة) |
| 174 | `move-data-from-spreadsheets-to-new-system` | مسودة | `/ar/services/erp-system-development` | نظام إدارة بيستقبل بياناتك القديمة | a management system that takes your old data | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 175 | `move-data-from-spreadsheets-to-new-system` | مسودة | `/ar/blog/7-signs-your-store-outgrew-spreadsheets` | علامات إن الإكسل مابقاش مكفّي | signs you outgrew Excel | مكمّل | بعد نشر الهدف (مسودة) |
| 176 | `move-data-from-spreadsheets-to-new-system` | مسودة | `/ar/blog/how-to-train-your-team-on-a-new-system` | تدريب الفريق بعد النقل | training after migration | مكمّل | بعد نشر الهدف (مسودة) |
| 177 | `e-invoicing-egypt-and-custom-business-system` | مسودة | `/ar/services/system-integration` | ربط السيستم بمنظومة الفاتورة الإلكترونية | e-invoice integration | صفحة الفلوس | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 178 | `e-invoicing-egypt-and-custom-business-system` | مسودة | `/ar/blog/what-is-api-and-system-integration-simple-explanation` | يعني إيه API | what an API is | تعريف | بعد نشر الهدف (مسودة) |
| 179 | `e-invoicing-egypt-and-custom-business-system` | مسودة | `/ar/blog/link-expenses-and-accounting-to-sales` | ربط الحسابات بالمبيعات | linking accounts to sales | مكمّل | بعد نشر الهدف (مسودة) |
| 180 | `e-invoicing-egypt-and-custom-business-system` | مسودة | `/ar/blog/ksa-e-invoicing-fatoorah-small-business-guide` | لو منشأتك في السعودية: فاتورة | if you operate in Saudi Arabia: Fatoorah | يفصل السوقين | بعد نشر الهدف (مسودة) |
| 181 | `/ar` | موجودة | `/ar/services/custom-software-development` | سيستم مخصص لشركتك | custom business software | كروت What We Do | — |
| 182 | `/ar` | موجودة | `/ar/services/erp-system-development` | أنظمة ERP | ERP systems | كروت | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 183 | `/ar` | موجودة | `/ar/services/crm-system-development` | أنظمة CRM | CRM systems | كروت | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 184 | `/ar` | موجودة | `/ar/services/system-integration` | ربط الواتساب والمتجر | WhatsApp and store integration | كروت | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 185 | `/ar` | موجودة | `/ar/services/academy-management-system` | Etqan Tutor | Etqan Tutor | FeaturedProduct بدل /projects | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/projects/etqan-tutor |
| 186 | `/ar` | موجودة | `/ar/blog/erp-crm-system-cost-small-business` | تكلفة نظام ERP | ERP system cost | قسم أحدث/أهم المقالات | — |
| 187 | `/ar/services/custom-software-development` | موجودة | `/ar/blog/erp-crm-system-cost-small-business` | تكلفة نظام ERP أو CRM | ERP/CRM cost | مقالات ذات صلة | — |
| 188 | `/ar/services/custom-software-development` | موجودة | `/ar/blog/prepare-your-requirements-before-contacting-a-software-company` | جهّز متطلباتك | prepare your requirements | مقالات ذات صلة | بعد نشر الهدف (مسودة) |
| 189 | `/ar/services/custom-software-development` | موجودة | `/ar/blog/how-to-choose-a-software-development-company` | إزاي تختار شركة برمجة | choosing a software company | مقالات ذات صلة | — |
| 190 | `/ar/services/custom-software-development` | موجودة | `/ar/services/erp-system-development` | أنظمة ERP | ERP | خدمة شقيقة | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 191 | `/ar/services/custom-software-development` | موجودة | `/ar/services/crm-system-development` | أنظمة CRM | CRM | خدمة شقيقة | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/services/custom-software-development |
| 192 | `/ar/services/custom-software-development` | موجودة | `/ar/blog/automation-for-small-business-how-to-start` | أتمتة الشغل | business automation | مقالات ذات صلة | بعد نشر الهدف (مسودة) |
| 193 | `/ar/services/web-development` | موجودة | `/ar/blog/website-development-cost-egypt-gulf` | تكلفة تصميم موقع | website cost | مقالات ذات صلة | — |
| 194 | `/ar/services/web-development` | موجودة | `/ar/blog/website-or-mobile-app-or-custom-software` | موقع ولا تطبيق | website or app | مقالات ذات صلة | — |
| 195 | `/ar/services/web-development` | موجودة | `/ar/blog/arabic-rtl-ux-mistakes` | أخطاء الواجهات العربية | Arabic RTL mistakes | مقالات ذات صلة | — |
| 196 | `/ar/services/mobile-app-development` | موجودة | `/ar/blog/mobile-app-development-cost-egypt-gulf` | تكلفة تطبيق موبايل | app cost | مقالات ذات صلة | — |
| 197 | `/ar/services/mobile-app-development` | موجودة | `/ar/blog/flutter-vs-react-native` | Flutter ولا React Native | Flutter vs React Native | مقالات ذات صلة | — |
| 198 | `/ar/services/mobile-app-development` | موجودة | `/ar/blog/build-app-for-gulf-market-saudi-uae-kuwait` | تطبيقات للسوق الخليجي | apps for the Gulf | مقالات ذات صلة | — |
| 199 | `/ar/services/ui-ux-design-branding` | موجودة | `/ar/blog/arabic-rtl-ux-mistakes` | أخطاء تصميم الواجهات العربية | Arabic RTL mistakes | مقالات ذات صلة | — |
| 200 | `/ar/services/erp-system-development` | ⏳ غير موجودة | `/ar/blog/erp-crm-system-cost-small-business` | تكلفة نظام ERP | ERP cost | pillar | — |
| 201 | `/ar/services/erp-system-development` | ⏳ غير موجودة | `/ar/blog/what-is-erp-simple-explanation` | يعني إيه ERP | what is ERP | تعريف | بعد نشر الهدف (مسودة) |
| 202 | `/ar/services/erp-system-development` | ⏳ غير موجودة | `/ar/blog/start-with-one-module-instead-of-a-huge-system` | البداية بوحدة واحدة | one module first | منهجية | بعد نشر الهدف (مسودة) |
| 203 | `/ar/services/erp-system-development` | ⏳ غير موجودة | `/ar/blog/store-inventory-not-accurate-causes-and-fix` | دقة المخزون | stock accuracy | مشكلة | بعد نشر الهدف (مجدول 21/12) |
| 204 | `/ar/services/erp-system-development` | ⏳ غير موجودة | `/ar/blog/ksa-custom-or-ready-erp-for-small-business-in-saudi` | ERP للمنشآت في السعودية | ERP in Saudi Arabia | سوق ثاني | بعد نشر الهدف (مسودة) |
| 205 | `/ar/services/crm-system-development` | ⏳ غير موجودة | `/ar/blog/crm-for-small-service-company` | CRM لشركة خدمات | CRM for service firms | pillar | بعد نشر الهدف (مسودة) |
| 206 | `/ar/services/crm-system-development` | ⏳ غير موجودة | `/ar/blog/quotations-sales-follow-up-in-one-system` | متابعة عروض الأسعار | quotation follow-up | فرعي | بعد نشر الهدف (مسودة) |
| 207 | `/ar/services/crm-system-development` | ⏳ غير موجودة | `/ar/blog/whatsapp-customers-getting-lost-follow-up` | عملاء الواتساب | WhatsApp leads | فرعي | بعد نشر الهدف (مسودة) |
| 208 | `/ar/services/crm-system-development` | ⏳ غير موجودة | `/ar/blog/ai-customer-conversation-summary-inside-crm` | تلخيص المحادثات بالذكاء الاصطناعي | AI summaries | ميزة | بعد نشر الهدف (مسودة) |
| 209 | `/ar/services/crm-system-development` | ⏳ غير موجودة | `/ar/blog/scheduling-visits-and-appointments-for-service-company` | جدولة الزيارات | visit scheduling | فرعي | بعد نشر الهدف (مسودة) |
| 210 | `/ar/services/crm-system-development` | ⏳ غير موجودة | `/ar/blog/ksa-custom-crm-for-service-company` | CRM للشركات في السعودية | CRM in Saudi Arabia | سوق ثاني | بعد نشر الهدف (مسودة) |
| 211 | `/ar/services/system-integration` | ⏳ غير موجودة | `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر والمخزون والواتساب | store-stock-WhatsApp integration | pillar | بعد نشر الهدف (مسودة) |
| 212 | `/ar/services/system-integration` | ⏳ غير موجودة | `/ar/blog/organize-whatsapp-website-sheet-orders` | تنظيم أوردرات الواتساب | organizing WhatsApp orders | فرعي | — |
| 213 | `/ar/services/system-integration` | ⏳ غير موجودة | `/ar/blog/whatsapp-order-status-bot-what-it-does-and-its-limits` | بوت حالة الطلب | order-status bot | فرعي | بعد نشر الهدف (مسودة) |
| 214 | `/ar/services/system-integration` | ⏳ غير موجودة | `/ar/blog/what-is-api-and-system-integration-simple-explanation` | يعني إيه API | what is an API | تعريف | بعد نشر الهدف (مسودة) |
| 215 | `/ar/services/system-integration` | ⏳ غير موجودة | `/ar/blog/ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | ربط سلة وزد | Salla/Zid integration | سوق ثاني | بعد نشر الهدف (مسودة) |
| 216 | `/ar/services/system-integration` | ⏳ غير موجودة | `/ar/blog/e-invoicing-egypt-and-custom-business-system` | ربط الفاتورة الإلكترونية | e-invoice integration | حالة ربط | بعد نشر الهدف (مسودة) |
| 217 | `/ar/services/system-integration` | ⏳ غير موجودة | `/ar/blog/order-tracking-and-returns-management-for-online-stores` | تتبع الطلبات والمرتجعات | order tracking and returns | فرعي | بعد نشر الهدف (مسودة) |
| 218 | `/ar/services/academy-management-system` | ⏳ غير موجودة | `/ar/blog/academy-schedule-and-classes-management` | إدارة جدول السنتر | centre timetable | pillar | بعد نشر الهدف (مسودة) |
| 219 | `/ar/services/academy-management-system` | ⏳ غير موجودة | `/ar/blog/teacher-accounts-and-payouts-for-online-academies` | مستحقات المدرسين | teacher payouts | فرعي | بعد نشر الهدف (مسودة) |
| 220 | `/ar/services/academy-management-system` | ⏳ غير موجودة | `/ar/blog/student-attendance-and-fee-collection-without-paper` | الحضور والمصاريف | attendance and fees | فرعي | بعد نشر الهدف (مسودة) |
| 221 | `/ar/services/academy-management-system` | ⏳ غير موجودة | `/ar/projects/etqan-tutor` | مشروع Etqan Tutor | Etqan Tutor project | دليل | — |
| 222 | `/ar/services/academy-management-system` | ⏳ غير موجودة | `/ar/projects/qalamy-academy` | أكاديمية قلمي | Qalamy Academy | دليل | — |
| 223 | `/ar/projects/etqan-tutor` | موجودة | `/ar/services/academy-management-system` | صفحة Etqan Tutor | Etqan Tutor page | المشروع يصب في صفحة المنتج | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/projects/etqan-tutor |
| 224 | `/ar/projects/etqan-tutor` | موجودة | `/ar/blog/academy-schedule-and-classes-management` | إدارة جدول السنتر | centre timetable | محتوى | بعد نشر الهدف (مسودة) |
| 225 | `/ar/projects/qalamy-academy` | موجودة | `/ar/services/academy-management-system` | برنامج إدارة الأكاديمية | academy management software | المشروع يصب في المنتج | ⏳ صفحة غير موجودة؛ مؤقتًا → /ar/projects/etqan-tutor |
| 226 | `/ar/projects/qalamy-academy` | موجودة | `/ar/blog/student-attendance-and-fee-collection-without-paper` | الحضور والمصاريف | attendance and fees | محتوى | بعد نشر الهدف (مسودة) |
| 227 | `/ar/tools/project-cost-calculator` | موجودة | `/ar/blog/erp-crm-system-cost-small-business` | تكلفة ERP/CRM بالتفصيل | ERP/CRM cost explained | شرح بعد الأداة | — |
| 228 | `/ar/tools/project-cost-calculator` | موجودة | `/ar/blog/website-development-cost-egypt-gulf` | تكلفة المواقع | website cost | شرح | — |
| 229 | `/ar/tools/project-cost-calculator` | موجودة | `/ar/blog/mobile-app-development-cost-egypt-gulf` | تكلفة التطبيقات | app cost | شرح | — |
| 230 | `/ar/contact` | موجودة | `/ar/blog/prepare-your-requirements-before-contacting-a-software-company` | جهّز متطلباتك قبل المكالمة | prepare before the call | يرفع جودة الطلبات | بعد نشر الهدف (مسودة) |

---

## 5) الروابط الداخلة لكل مقال (من الجدول نفسه)

ده نفس جدول قسم 4 بس من ناحية الهدف. استخدمه يوم النشر: المصادر اللي «منشورة» هي اللي نعدّلها في نفس اليوم (قاعدة 6.1). كل المقالات (غير `ksa-build-…` المدموج) واصلها **رابطين أو أكتر**. السكريبت بيتأكد من ده.

| المقال | الحالة | عدد الروابط الداخلة المقترحة (من مقالات/صفحات) | المصادر |
|---|---|---|---|
| `website-or-mobile-app-or-custom-software` | منشور | 2 | `website-development-cost-egypt-gulf`, `/ar/services/web-development` |
| `build-app-for-gulf-market-saudi-uae-kuwait` | منشور | 6 | `mobile-app-development-cost-egypt-gulf`, `arabic-rtl-ux-mistakes`, `ksa-custom-or-ready-erp-for-small-business-in-saudi`, `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits`, `ksa-e-invoicing-fatoorah-small-business-guide`, `/ar/services/mobile-app-development` |
| `erp-crm-system-cost-small-business` | منشور | 9 | `how-to-choose-a-software-development-company`, `what-is-erp-simple-explanation`, `difference-between-erp-and-crm`, `ksa-custom-or-ready-erp-for-small-business-in-saudi`, `start-with-one-module-instead-of-a-huge-system`, `/ar`, `/ar/services/custom-software-development`, `/ar/services/erp-system-development`, `/ar/tools/project-cost-calculator` |
| `website-development-cost-egypt-gulf` | منشور | 2 | `/ar/services/web-development`, `/ar/tools/project-cost-calculator` |
| `mobile-app-development-cost-egypt-gulf` | منشور | 3 | `flutter-vs-react-native`, `/ar/services/mobile-app-development`, `/ar/tools/project-cost-calculator` |
| `arabic-rtl-ux-mistakes` | منشور | 3 | `build-app-for-gulf-market-saudi-uae-kuwait`, `/ar/services/web-development`, `/ar/services/ui-ux-design-branding` |
| `flutter-vs-react-native` | منشور | 2 | `mobile-app-development-cost-egypt-gulf`, `/ar/services/mobile-app-development` |
| `how-to-choose-a-software-development-company` | منشور | 2 | `prepare-your-requirements-before-contacting-a-software-company`, `/ar/services/custom-software-development` |
| `organize-whatsapp-website-sheet-orders` | منشور | 4 | `store-inventory-not-accurate-causes-and-fix`, `connect-store-inventory-whatsapp-in-one-system`, `7-signs-your-store-outgrew-spreadsheets`, `/ar/services/system-integration` |
| `store-inventory-not-accurate-causes-and-fix` | مجدول 21/12 | 6 | `organize-whatsapp-website-sheet-orders`, `connect-store-inventory-whatsapp-in-one-system`, `order-tracking-and-returns-management-for-online-stores`, `unify-online-and-branch-sales`, `monthly-stocktake-takes-days-how-to-make-it-easier`, `/ar/services/erp-system-development` |
| `connect-store-inventory-whatsapp-in-one-system` | مسودة | 10 | `website-development-cost-egypt-gulf`, `organize-whatsapp-website-sheet-orders`, `store-inventory-not-accurate-causes-and-fix`, `7-signs-your-store-outgrew-spreadsheets`, `whatsapp-order-status-bot-what-it-does-and-its-limits`, `order-tracking-and-returns-management-for-online-stores`, `unify-online-and-branch-sales`, `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom`, `what-is-api-and-system-integration-simple-explanation`, `/ar/services/system-integration` |
| `7-signs-your-store-outgrew-spreadsheets` | مسودة | 3 | `website-or-mobile-app-or-custom-software`, `organize-whatsapp-website-sheet-orders`, `move-data-from-spreadsheets-to-new-system` |
| `whatsapp-order-status-bot-what-it-does-and-its-limits` | مسودة | 6 | `organize-whatsapp-website-sheet-orders`, `connect-store-inventory-whatsapp-in-one-system`, `order-tracking-and-returns-management-for-online-stores`, `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits`, `automation-for-small-business-how-to-start`, `/ar/services/system-integration` |
| `whatsapp-customers-getting-lost-follow-up` | مسودة | 4 | `quotations-sales-follow-up-in-one-system`, `crm-for-small-service-company`, `ai-customer-conversation-summary-inside-crm`, `/ar/services/crm-system-development` |
| `what-is-erp-simple-explanation` | مسودة | 4 | `erp-crm-system-cost-small-business`, `difference-between-erp-and-crm`, `system-permissions-who-sees-what`, `/ar/services/erp-system-development` |
| `difference-between-erp-and-crm` | مسودة | 3 | `erp-crm-system-cost-small-business`, `what-is-erp-simple-explanation`, `crm-for-small-service-company` |
| `ksa-custom-or-ready-erp-for-small-business-in-saudi` | مسودة | 6 | `build-app-for-gulf-market-saudi-uae-kuwait`, `erp-crm-system-cost-small-business`, `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom`, `ksa-custom-crm-for-service-company`, `ksa-e-invoicing-fatoorah-small-business-guide`, `/ar/services/erp-system-development` |
| `quotations-sales-follow-up-in-one-system` | مسودة | 4 | `whatsapp-customers-getting-lost-follow-up`, `crm-for-small-service-company`, `scheduling-visits-and-appointments-for-service-company`, `/ar/services/crm-system-development` |
| `crm-for-small-service-company` | مسودة | 6 | `whatsapp-customers-getting-lost-follow-up`, `difference-between-erp-and-crm`, `quotations-sales-follow-up-in-one-system`, `scheduling-visits-and-appointments-for-service-company`, `ai-customer-conversation-summary-inside-crm`, `/ar/services/crm-system-development` |
| `academy-schedule-and-classes-management` | مسودة | 5 | `teacher-accounts-and-payouts-for-online-academies`, `academy-subscription-renewal-and-teacher-accounts`, `student-attendance-and-fee-collection-without-paper`, `/ar/services/academy-management-system`, `/ar/projects/etqan-tutor` |
| `teacher-accounts-and-payouts-for-online-academies` | مسودة | 2 | `academy-schedule-and-classes-management`, `/ar/services/academy-management-system` |
| `academy-subscription-renewal-and-teacher-accounts` | مسودة | 3 | `academy-schedule-and-classes-management`, `teacher-accounts-and-payouts-for-online-academies`, `student-attendance-and-fee-collection-without-paper` |
| `order-tracking-and-returns-management-for-online-stores` | مسودة | 3 | `connect-store-inventory-whatsapp-in-one-system`, `whatsapp-order-status-bot-what-it-does-and-its-limits`, `/ar/services/system-integration` |
| `unify-online-and-branch-sales` | مسودة | 3 | `connect-store-inventory-whatsapp-in-one-system`, `monthly-stocktake-takes-days-how-to-make-it-easier`, `link-expenses-and-accounting-to-sales` |
| `monthly-stocktake-takes-days-how-to-make-it-easier` | مسودة | 2 | `store-inventory-not-accurate-causes-and-fix`, `unify-online-and-branch-sales` |
| `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | مسودة | 5 | `build-app-for-gulf-market-saudi-uae-kuwait`, `connect-store-inventory-whatsapp-in-one-system`, `ksa-custom-or-ready-erp-for-small-business-in-saudi`, `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits`, `/ar/services/system-integration` |
| `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` | مسودة | 3 | `whatsapp-order-status-bot-what-it-does-and-its-limits`, `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom`, `ksa-custom-crm-for-service-company` |
| `what-is-api-and-system-integration-simple-explanation` | مسودة | 3 | `connect-store-inventory-whatsapp-in-one-system`, `e-invoicing-egypt-and-custom-business-system`, `/ar/services/system-integration` |
| `prepare-your-requirements-before-contacting-a-software-company` | مسودة | 4 | `how-to-choose-a-software-development-company`, `start-with-one-module-instead-of-a-huge-system`, `/ar/services/custom-software-development`, `/ar/contact` |
| `start-with-one-module-instead-of-a-huge-system` | مسودة | 5 | `erp-crm-system-cost-small-business`, `prepare-your-requirements-before-contacting-a-software-company`, `automation-for-small-business-how-to-start`, `how-to-know-your-new-system-succeeded`, `/ar/services/erp-system-development` |
| `scheduling-visits-and-appointments-for-service-company` | مسودة | 3 | `quotations-sales-follow-up-in-one-system`, `crm-for-small-service-company`, `/ar/services/crm-system-development` |
| `daily-dashboard-numbers-business-owner-should-see` | مسودة | 2 | `link-expenses-and-accounting-to-sales`, `how-to-know-your-new-system-succeeded` |
| `ai-customer-conversation-summary-inside-crm` | مسودة | 3 | `whatsapp-customers-getting-lost-follow-up`, `crm-for-small-service-company`, `/ar/services/crm-system-development` |
| `ksa-custom-crm-for-service-company` | مسودة | 3 | `ksa-custom-or-ready-erp-for-small-business-in-saudi`, `crm-for-small-service-company`, `/ar/services/crm-system-development` |
| `student-attendance-and-fee-collection-without-paper` | مسودة | 4 | `academy-schedule-and-classes-management`, `academy-subscription-renewal-and-teacher-accounts`, `/ar/services/academy-management-system`, `/ar/projects/qalamy-academy` |
| `ksa-e-invoicing-fatoorah-small-business-guide` | مسودة | 3 | `build-app-for-gulf-market-saudi-uae-kuwait`, `ksa-custom-or-ready-erp-for-small-business-in-saudi`, `e-invoicing-egypt-and-custom-business-system` |
| `link-expenses-and-accounting-to-sales` | مسودة | 2 | `daily-dashboard-numbers-business-owner-should-see`, `e-invoicing-egypt-and-custom-business-system` |
| `automation-for-small-business-how-to-start` | مسودة | 3 | `whatsapp-order-status-bot-what-it-does-and-its-limits`, `what-is-api-and-system-integration-simple-explanation`, `/ar/services/custom-software-development` |
| `system-permissions-who-sees-what` | مسودة | 2 | `what-is-erp-simple-explanation`, `how-to-train-your-team-on-a-new-system` |
| `how-to-know-your-new-system-succeeded` | مسودة | 3 | `start-with-one-module-instead-of-a-huge-system`, `daily-dashboard-numbers-business-owner-should-see`, `how-to-train-your-team-on-a-new-system` |
| `how-to-train-your-team-on-a-new-system` | مسودة | 3 | `system-permissions-who-sees-what`, `how-to-know-your-new-system-succeeded`, `move-data-from-spreadsheets-to-new-system` |
| `move-data-from-spreadsheets-to-new-system` | مسودة | 2 | `7-signs-your-store-outgrew-spreadsheets`, `how-to-train-your-team-on-a-new-system` |
| `e-invoicing-egypt-and-custom-business-system` | مسودة | 3 | `what-is-api-and-system-integration-simple-explanation`, `ksa-e-invoicing-fatoorah-small-business-guide`, `/ar/services/system-integration` |

---

## 6) قواعد لكل مقال جديد

### 6.1 يوم النشر (checklist)

1. **رابطين داخلين على الأقل من مقالات منشورة قبل كده**، يتضافوا في **نفس يوم النشر**. أولهم من الـpillar بتاع المحور، والتاني من مقال داعم قريب. الأماكن المقترحة لكل مقال في جدول 5.
2. **رابط واحد لصفحة الخدمة المناسبة** جوه النص، في المكان اللي القارئ بيبقى فيه جاهز للخطوة الجاية (بعد شرح الحل). وده **غير** رابط التواصل.
3. **رابط للـpillar** من أول ثلث المقال (المقال الداعم بس).
4. **رابط أو اتنين لمقالات قريبة** في نفس الرحلة، لو منشورة.
5. **وسوم (tags):** وسم المحور (مثلًا `erp`، `crm`، `store-integration`، `etqan-tutor`، `buying-guide`)، ووسم السوق لو سعودي (`saudi`). بلوك «مقالات ذات صلة» بيعتمد عليهم (6.3).
6. **روابط relative** (`/ar/...`)، و**ولا رابط لمسودة**. نتأكد قبل النشر إن كل رابط بيرجع 200.
7. **لو المقال بلغة واحدة:** إصلاح hreflang (تقرير 12 §4.1) لازم يكون اتعمل، والروابط من النسخة التانية **ما تتحطش**.
8. **بعد النشر:** revalidate لـ`/blog` والـsitemap والمقالات اللي اتعدلت (09: الكاش ممكن يأخر لحد ساعة)، وبعدين نتأكد من وجود الروابط في HTML الحي.

### 6.2 حدود

- 3 لـ8 روابط داخلية جوه النص لمقال طوله 1,500–2,500 كلمة. **ما نزودش على 10.**
- رابط واحد بس لنفس الهدف في المقال، غير الـbreadcrumb والبلوكات الثابتة.
- رابط التواصل في الآخر بس (CTA)، مش في كل قسم.
- صفحة الخدمة ما تربطش بأكتر من 6 مقالات في «مقالات ذات صلة».

### 6.3 بلوك «مقالات ذات صلة» (تعديل في الكود)

`app/[locale]/blog/[slug]/page.tsx`، داخل `related`:
1. الأولوية للمقالات اللي **معاها وسم المحور نفسه**، وبعدها اللي معاها وسوم مشتركة أكتر.
2. **السوق:** مقال سعودي يقترح سعودي الأول (وسم `saudi`)، والمصري ما يقترحش سعودي إلا لو مفيش غيره.
3. **مكان ثابت للـpillar:** لو المقال داعم والـpillar منشور، يبقى أول اقتراح.
4. لو مفيش ولا مقال بوسم مشترك، نعرض الـpillar بتاع المحور، مش الأحدث.
5. نزود فوق البلوك **كارت خدمة** واحد (عنوان الخدمة + سطر + رابط) نختاره من وسم المحور. ده بيضمن رابط لصفحة الفلوس حتى لو الكاتب نسيه.
   - التنفيذ من غير backend جديد: جدول صغير في الكود `TAG_TO_SERVICE = { erp: "erp-system-development", crm: "crm-system-development", "store-integration": "system-integration", "etqan-tutor": "academy-management-system", "buying-guide": "custom-software-development" }`، ولما الخدمة مش موجودة نستخدم البديل. أو نضيف حقل `related_service` في موديل `BlogPost` (`backend/apps/blog/models.py`)، وده يحتاج migration.

### 6.4 «مقالات ذات صلة» في صفحة الخدمة (تعديل في الكود)

`app/[locale]/services/[slug]/page.tsx`: نضيف `getPosts(locale)` للـ`Promise.all` ونعمل filter بوسم بيساوي `service.slug`، أو بنفس الجدول اللي في 6.3 بالعكس. نعرض لحد 6 مقالات (الـpillar الأول) قبل الـFAQ. ونستخدم نفس الفكرة في `projects/[slug]/page.tsx` لصفحات etqan-tutor وqalamy-academy.

---

## 7) قواعد نص الرابط (Anchor text)

1. **عربي طبيعي جوه الجملة**، بلهجة المقال: مصري في المصري («إزاي تجهّز متطلباتك»)، وسعودي في السعودي («إيش يرفع تكلفة النظام»)، وفصحى مبسطة في صفحات الخدمات.
2. **ما نكررش الكلمة المفتاحية بالحرف.** أقصى حد: anchor واحد من كل 4 روابط لنفس الهدف يبقى قريب من الكلمة المستهدفة (زي «تكلفة نظام ERP»). والباقي يوصف المحتوى («إيه اللي بيرفع السعر»، «تبدأ بوحدة واحدة»).
3. **ممنوع:** «اضغط هنا»، «هنا»، «المزيد»، والـURL الخام، و«أفضل شركة برمجة في مصر» كـanchor لصفحة إتقان.
4. **الـanchor لصفحة الخدمة يوصف الخدمة، مش البراند:** «سيستم مخزون ومبيعات مخصص» أحسن من «خدمات إتقان».
5. **«ذكاء اصطناعي» في الـanchor** بس لما الهدف مقال عن ميزة AI بعينها (مثلًا تلخيص المحادثات). ما نستخدمهاش كـanchor لصفحات الخدمات (قرار 17 ديسمبر).
6. **لكل مقال anchor إنجليزي لوحده** (العمود الإنجليزي في الجدول)، مش ترجمة حرفية للعربي.
7. **ما نحطش روابط في العناوين (H2/H3)**، ونحطها في جملة فيها السياق.
8. **بين السوقين:** الـanchor يقول السوق صراحةً («لو منشأتك في السعودية»، «منظومة الفاتورة في مصر») عشان القارئ ومحرك البحث يفهموا إن الصفحتين مختلفتين.

---

## 8) القوايم والفوتر والـBreadcrumb

| المكان | الوضع الحالي | التوصية | الملف |
|---|---|---|---|
| Nav › Services | dropdown فيه كل الخدمات، بترتيب الـAPI | لما ERP وCRM وINT وTUT يتعملوا، يتحطوا **الأول** في الترتيب من الـdashboard، والوصف القصير يبقى بالعربي (`short_description_ar`) | `lib/nav.ts` (من غير تعديل كود) + dashboard |
| Nav › Blog | بيظهر لو فيه ≥3 مقالات ✔ | يفضل زي ما هو | — |
| الرئيسية › What We Do | كروت من غير روابط | كل كارت يبقى `<Link>` لـ`/services/<slug>`، ونزود كارت ERP/CRM وكارت الربط (09 P1) | `components/WhatWeDo.tsx` + `app/[locale]/page.tsx` |
| الرئيسية › FeaturedProduct | `href=/projects` | يروح لـTUT ⏳ (مؤقتًا `/projects/etqan-tutor`) | `app/[locale]/page.tsx` سطر 63 |
| الرئيسية › مقالات | مفيش | قسم «أدلة لأصحاب الشركات»: 3 pillars ثابتين (ERP-cost، connect-store، crm-for-small-service لما يتنشر)، **مش** آخر 3 مقالات | `app/[locale]/page.tsx` + component جديد |
| الفوتر | Company، Services، Contact | نزود عمود «أدلة» فيه 4–5 روابط ثابتة: الـpillars + الحاسبة. ما نحطش كل المقالات | `components/Footer.tsx` |
| Breadcrumb المقال | Home › Blog › المقال | **يفضل زي ما هو دلوقتي.** صفحات الوسوم canonical لـ`/blog` ومش indexable (09)، فما ينفعش تبقى مستوى في الـbreadcrumb. **المرحلة التانية:** لما محور يبقى فيه ≥5 مقالات منشورة، نعمل صفحة موضوع indexable (مثلًا `/ar/blog/topics/erp`) فيها مقدمة حقيقية، وتبقى Home › Blog › الموضوع › المقال | `components/detail/Breadcrumbs.tsx` + `blog/[slug]/page.tsx` |
| Breadcrumb الخدمة | Home › Services › الخدمة، والعنصر الأخير إنجليزي في `/ar` | بيتحل مع ملا `title_ar` (09 §7.1) | dashboard |
| روابط سياقية فوق المقال | مفيش | سطر صغير تحت العنوان في المقالات الداعمة: «جزء من دليل: <اسم الـpillar>» برابط | `blog/[slug]/page.tsx` (من وسم المحور) |
| صفحة التواصل | مفيهاش مقالات | رابط واحد: «جهّز متطلباتك قبل المكالمة» (بعد ما المقال يتنشر) | `app/[locale]/contact/page.tsx` |

---

## 9) روابط معتمدة على صفحات لسه ما اتعملتش

| الصفحة الناقصة | عدد الروابط اللي داخلة لها من المقالات في الجدول | البديل المؤقت | تتعمل امتى (من 05) |
|---|---|---|---|
| ERP `/services/erp-system-development` | 15 | CS | الأولى |
| INT `/services/system-integration` | 10 | CS | الرابعة (بعد Tutor و«سيستم لشركتك» اللي اتدمجت في CS)، **لكن عليها أكتر روابط بعد ERP، فننصح نقدّمها** |
| CRM `/services/crm-system-development` | 8 | CS | مع ERP |
| TUT `/services/academy-management-system` | 4 | `/projects/etqan-tutor` | التانية |
| صفحة السعودية | 0 (متأجلة) | — | بشروط تقرير 12 §9 |
| صفحات موضوعات المدونة | 0 (مرحلة تانية) | — | لما يبقى فيه ≥5 مقالات في المحور |

**العملية:** لما الصفحة تتعمل، نعمل بحث واستبدال في `body`/`body_ar` بتاع المقالات (من الـdashboard، أو بسكريبت إدارة على الـbackend) من البديل للـURL الجديد، **بس في الصفوف اللي عليها ⏳**. ما نغيرش كل روابط CS.

---

## 10) الافتراضات

- المقالات هتتنشر بترتيب المحاور: الأساس المصري الأول (A وC وB وD)، وبعدها السعودي (F).
- `ksa-build-your-system-step-by-step-one-unit-at-a-time` هيتدمج ومش هيتنشر (12 §7، 03b).
- `academy-subscription-renewal-and-teacher-accounts` يتخصص في التجديد بس (03b)، وعشان كده الـanchor بتاعه «تجديد الاشتراكات».
- أسماء الـslugs للخدمات الجديدة مقترحة. لو اتغيرت، نغيّر عمود الهدف بس.
- الـslugs السعودية في الجدول هي الحالية. لو اتطبّق اقتراح إعادة التسمية الاختياري في 12 §7، نحدّث الجدول.

## 11) القيود

- أرقام الروابط الداخلة في 02 بتعدّ الـnav والفوتر والمرتجلة، فهي مش «روابط تحريرية» صافية.
- ما اتعملش crawl كامل جديد بعد نشر `organize-whatsapp-website-sheet-orders`. قرينا 3 صفحات حية بس.
- مفيش بيانات Search Console، فترتيب أولوية الروابط مبني على القيمة التجارية والمجموعات (05)، مش على الزيارات.
- الجدول ما بيغطيش روابط الأدوات لبعضها ولا صفحات الشروط والخصوصية.

## 12) الثقة

| البند | الثقة |
|---|---|
| وصف الرسم الحالي (الرئيسية، المسودات، ERP=3) | عالية (02 + articles.json + HTML حي) |
| هيكل المحاور والـpillars | متوسطة-عالية (05 + 03b) |
| الـanchors | متوسطة (اقتراح تحريري، محتاج مراجعة لهجة) |
| تعديلات الكود | عالية (من قراءة الكود، من غير تشغيل) |

## 13) الخطوات الجاية

1. **(محتوى، النهارده/بكرة)** قبل نشر `store-inventory-not-accurate-causes-and-fix` بكرة 08:00Z: نضيف فيه روابط لـ`organize-whatsapp-…` المنشور والبديل المؤقت لـERP (CS)، ونضيف في `organize-whatsapp-…` رابط ليه يوم النشر (صفوف الجدول).
2. **(محتوى)** نضيف للمقالات المنشورة التسعة الصفوف اللي هدفها **موجود** (من غير ⏳ ولا «بعد نشر»)، وأولهم `erp-crm-system-cost-small-business` و`how-to-choose-…`.
3. **(مطوّر)** 6.3 و6.4 وصفوف جدول 8 (WhatWeDo، وFeaturedProduct، وقسم الأدلة، وعمود الفوتر).
4. **(dashboard)** إنشاء ERP وCRM وINT وTUT (عربي + إنجليزي)، وبعدها تنفيذ قسم 9.
5. **(قياس)** بعد كل دفعة نشر: crawl بنفس سكريبت 09 ومقارنة `internal_links_in_count`. الهدف إن كل pillar يوصله ≥8 روابط تحريرية، وكل صفحة خدمة ≥10.
