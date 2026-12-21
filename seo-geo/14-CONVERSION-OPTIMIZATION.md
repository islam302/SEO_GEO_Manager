# 14 — مراجعة التحويل (Conversion) من البحث إلى الاستشارة — إتقان (etqanpp.com)

- **تاريخ جمع البيانات:** 2026-12-20
- **النطاق:** الرحلة كلها: بحث ← صفحة الهبوط ← الفهم ← الثقة ← التواصل ← الاستشارة. الصفحات الحية (EN/AR)، وكود `frontend/src`، وموديل `backend/apps/contact/models.py`.
- **نوع الشغل:** قراءة بس. **ما بعتناش الفورم** (علشان ما نعملش lead وهمي) وما غيّرناش أي حاجة.
- **مرتبط بـ:** ملف 09 (العناوين/الميتا العربية بالإنجليزي، ومفيش صفحة ERP/CRM)، وملف 08 (المرئيات)، وملف 11 (دراسات الحالة).

---

## 0. الملخص التنفيذي

| # | النتيجة | الأولوية |
|---|---|---|
| 1 | **مفيش أي tracking شغال على الموقع الحي.** مفيش `googletagmanager` ولا `gtag` ولا Meta Pixel ولا Clarity ولا TikTok Pixel في أي صفحة اتفحصت (9 صفحات منها الرئيسية والتواصل والـthank-you). الكود بيعمل push للأحداث (`generate_lead`، `whatsapp_click`، `cta_click`...) في `dataLayer`، **بس GTM مش متحمّل** لأن `NEXT_PUBLIC_GTM_ID` مش متظبط في الـbuild. يعني **صفر قياس للتحويلات**. وكمان بانر الموافقة على الكوكيز مش بيظهر (مربوط بنفس الـID). | **P0** |
| 2 | **مفيش حماية Turnstile على الفورم** في الموقع الحي (`NEXT_PUBLIC_TURNSTILE_SITE_KEY` مش متظبط). الحماية الوحيدة honeypot. | **P1** |
| 3 | **إيميل الشركة الظاهر `admin@etqanpp.com`** (15 مرة في كل صفحة). `info@` مش موجود، و`into@etqanpp.com` اللي في الـbrief مش موجود في أي مكان، **غالبًا غلطة كتابة**. `admin@` بيدي انطباع إيميل تقني، مش إيميل مبيعات. | **P1** |
| 4 | **عرض «استشارة مجانية 30 دقيقة» مش موجود على الموقع.** كلمة «consultation» ظاهرة بس جوه وصف مشروع Teslla Study (خدمة العميل، مش إتقان). صفحة الشكر بتقول «مكالمة استكشافية قصيرة» من غير مدة ولا إنها مجانية. | **P1** (قرار تجاري) |
| 5 | **الفورم بالعربي بيعرض أسماء الخدمات بالإنجليزي** (`Web Development` و`Mobile Apps` و`Custom Software`...) لأن `title_ar` فاضي في الـDB (ملف 09). ومفيش اختيار ERP/CRM ولا تكاملات. | **P1** |
| 6 | **إشارات الثقة فاضية:** `clients` و`opinions` و`team` = 0. ومفيش صفحة فريق. وشريط شعارات OpenAI/Anthropic/NVIDIA على الرئيسية ممكن يتفهم إنه عملاء. | **P1** |
| 7 | **الرسالة الأولى (الرئيسية):** «AI Products. Production Systems.» و«Have an AI product idea…» ده عكس العرض (ERP/CRM وتكاملات لشركات مصرية). الزائر اللي جاي من «نظام ERP لشركة» مش هيلاقي نفسه. | **P1** |
| 8 | الميزانية بالدولار بس (`Under $3,000`…). مش مناسب للسوق المصري الأول. | **P2** |
| 9 | المقالات مفيهاش CTA في النص، الفورم في الآخر بس. والـCTA الأساسي «BUILD WITH US» / «GET IN TOUCH» عام. | **P2** |
| 10 | الحاجات الكويسة: الفورم قصير (اسم + إيميل **أو** واتساب + الخدمة)، وattribution أول لمسة (UTM/gclid/fbclid/referrer/landing_page) بيتبعت مع كل lead للـbackend، وفيه thank-you page `noindex` بخطوات واضحة، وشريط واتساب/اتصال ثابت على الموبايل، والـprefill في واتساب بيحدد الصفحة، وفيه نص موافقة الخصوصية. ✔ | ✔ |

---

## 1. طريقة الشغل

1. سحبنا الـHTML الخام لـ: `/`، `/ar`، `/contact`، `/ar/contact`، `/services/custom-software-development`، `/projects/etqan-tutor`، `/blog/erp-crm-system-cost-small-business`، `/thank-you`، `/ar/thank-you`. وبحثنا فيهم عن `googletagmanager|gtag/js|fbq|connect.facebook|clarity.ms|analytics.tiktok|challenges.cloudflare|wa.me|mailto|consult|استشار`.
2. قرينا: `components/ContactForm.tsx`، `components/Contact.tsx`، `components/ContactBar.tsx`، `components/Tracking.tsx`، `lib/analytics.ts`، `lib/site.ts`، `lib/data.ts`، `lib/nav.ts`، `app/[locale]/layout.tsx`، `app/[locale]/contact/page.tsx`، `app/[locale]/thank-you/page.tsx`، `app/[locale]/page.tsx`، `app/[locale]/services/[slug]/page.tsx`، `app/[locale]/projects/[slug]/page.tsx`، `app/[locale]/blog/[slug]/page.tsx`، `components/detail/InnerPage.tsx`، `components/Navbar.tsx`، `components/Footer.tsx`، `i18n/en.ts`.
3. موديل الـlead: `backend/apps/contact/models.py` (`ContactMessage`: `project_type`، `budget_range`، `utm_source`…).

---

## 2. الرحلة مرحلة بمرحلة

### 2.1 البحث ← صفحة الهبوط
- **المشكلة الأساسية من ملف 09:** مفيش صفحة لـERP ولا لـCRM، والعناوين العربية لصفحات الخدمات بالإنجليزي. فأي بحث عربي تجاري هيقع على الرئيسية أو على مقالة.
- **الرسالة المطابقة (message match):** المقالة `/blog/erp-crm-system-cost-small-business` هي أقرب صفحة هبوط للنية التجارية. بس مفيش منها مسار واضح لصفحة خدمة ERP/CRM (لأنها مش موجودة)، وآخرها فورم عام.

### 2.2 الفهم (Understanding)
| نوع الصفحة | أول شاشة (above the fold) | الحكم |
|---|---|---|
| الرئيسية | H1 «AI Products. Production Systems.» + CTA «Build with us» ← `#contact` | ✘ غامضة للمشتري المصري. مفيش «لمين» ولا «إيه» ولا «فين» |
| خدمة | H1 = اسم الخدمة بس («Custom Software») + وصف + «Get a proposal» + واتساب | ⚠ الـCTA كويس، والـH1 ضعيف (ملف 09) |
| مشروع | غلاف + challenge/solution | ⚠ مفيش نتائج ولا workflow (ملف 11) |
| مقالة | العنوان + الغلاف | ⚠ مفيش ملخص «ده لمين / إيه الخطوة الجاية» |

### 2.3 الثقة (Trust)
| الإشارة | الحالة | الدليل |
|---|---|---|
| عملاء / شعارات عملاء | ✘ صفر | `/api/clients/` → `count: 0` |
| آراء عملاء | ✘ صفر | `/api/opinions/` → `count: 0` |
| الفريق / الوجوه | ✘ صفر | `/api/team/` → `count: 0`. و`/authors/khaled-sakr` → 404 (ملف 09) |
| نتائج متحقق منها | ⚠ واحدة بس (Tazakka 100K+ متحقق منها على Google Play، ومن شغل سابق للمؤسس) | ملف 11 |
| عنوان مكتب + خريطة + ساعات العمل | ✔ «6th of October, Giza» + رابط خرائط + «Sun—Thu 9–18» | `contact/page.tsx` |
| الخصوصية + موافقة | ✔ | `ContactForm.tsx` |
| شفافية «خبرة سابقة للفريق» | ✔ ممتازة ولازم تفضل | `ownership_display` |
| شعارات AI لطرف تالت | ⚠ ممكن تتفهم شراكة | `components/TrustedBrands.tsx` |

> **مهم:** إشارات الثقة الناقصة **مينفعش تتملى بأي حاجة مخترعة.** البدائل الأمينة: وجه المؤسس واسمه وLinkedIn، ودراسات حالة بالقالب (ملف 11)، وفيديوهات الديمو (ملف 08)، وشرح «إزاي بنشتغل» بمخرجات ملموسة (مثلًا «بتستلم وثيقة نطاق قبل أي التزام»)، وضمانات عملية حقيقية لو موجودة فعلًا.

### 2.4 التواصل (Contact)

**أماكن الـCTA الحالية (من الكود):**
| المكان | CTA | الوجهة | `data-cta` |
|---|---|---|---|
| Navbar (كل الصفحات) | «BUILD WITH US» | `/contact` | `nav_start_project` |
| قائمة الموبايل | نفس الكلام | `/contact` | `menu_start_project` |
| Hero الرئيسية | «Build with us» | `#contact` | `hero_primary` |
| Hero صفحة الخدمة | «Get a proposal» + واتساب | `#contact` / wa.me | `service_get_proposal` (زرار الواتساب **من غير** `data-cta`) |
| صفحة المشروع | «Start a similar project» | `#contact` | `project_start_similar` |
| `/projects` | View / Start | `/contact` | `projects_hero_*` |
| About | Start project | `/contact` | `about_start_project` |
| الأدوات | الحاسبة ← التواصل | `/contact` | `calculator_submit`، `quiz_to_contact` |
| آخر كل InnerPage (خدمة/مشروع/مقالة) | فورم كامل | — | `contact_submit` |
| الموبايل (ثابت تحت) | WhatsApp + Call | wa.me (مع prefill) / tel | `mobile_bar` |
| الفوتر | WhatsApp | wa.me (**من غير prefill**) | — |
| المقالة نفسها | **مفيش CTA في النص** | — | — |

**الفورم (`components/ContactForm.tsx`):**
| الحقل | إجباري؟ | ملاحظة |
|---|---|---|
| name | ✔ | — |
| company | اختياري | ✔ مفيد للـB2B |
| email / phone | واحد منهم على الأقل (check في الـclient) | ✔ ممتاز لمصر (واتساب أولًا) |
| project_type (select) | ✔ | الاختيارات = الخدمات الـ4 + «Other». **مفيش ERP/CRM/تكاملات/أتمتة/Etqan Tutor**. وبالعربي الاختيارات بالإنجليزي |
| budget_range | اختياري | بالدولار بس |
| message | اختياري (`minLength=10` لو اتكتب) | — |
| honeypot `website` | مخفي | ✔ |
| Turnstile | **مش متفعّل live** | — |

- **الاحتكاك:** منخفض (3 حقول إجبارية). ✔
- **ملاحظات تقنية:**
  - كل الـlabels `sr-only` والـplaceholder بس هو اللي ظاهر. أول ما تكتب، اسم الحقل بيختفي (احتكاك بسيط على الموبايل).
  - `contact_form_start` بيبعت `page_type: "home"` **دايمًا**، حتى في صفحة الخدمة أو المقالة (`ContactForm.tsx` سطر 49).
  - الـsubject بيتكتب بالإنجليزي حتى للـlead العربي. ده مقبول داخليًا.
- **تأهيل الـlead (qualification):** موجود: الخدمة، الميزانية، الشركة، اللغة، الصفحة، الـattribution. **ناقص:** القطاع، حجم الشركة/عدد المستخدمين، الأنظمة الحالية (Excel/Odoo/…)، الدولة (مصر/السعودية/الإمارات)، التوقيت المطلوب، وطريقة التواصل المفضّلة.

**الواتساب:** `wa.me/201505858198`. ✔ الرقم موحّد في كل الصفحات. الـprefill «Hi ETQAN, I'd like to discuss a project. ({path})» **في شريط الموبايل بس**. زراير الواتساب في الـhero والفوتر وقسم Contact وصفحة التواصل والـthank-you من غير prefill. وكمان الـprefill بالإنجليزي حتى في `/ar` (لازم نتأكد من `i18n/ar.ts`).

**الإيميل:** `admin@etqanpp.com` (من `lib/data.ts` سطر 76 والإعدادات الحية). `info@` و`into@` **مش موجودين في الموقع**. ما اختبرناش إذا كان `info@` بيستقبل إيميلات (مفيش طريقة نختبر بيها من غير ما نبعت).

### 2.5 الاستشارة / ما بعد الإرسال
- **Thank-you** (`/thank-you`، `/ar/thank-you`، `noindex`): 3 خطوات («نقرا الطلب» ← «نتواصل ونرتب مكالمة استكشافية قصيرة» ← «عرض واضح: نطاق وجدول وتكلفة») + زرار واتساب + روابط المشاريع. ✔ تصميمها كويس.
- **الناقص:** مفيش زمن رد محدد (مثلًا «خلال يوم عمل»، **لو ده حقيقي**)، ومفيش رابط حجز (Calendly/Google Calendar) للمكالمة، ومفيش حدث مستقل للصفحة (التحويل بيتسجّل قبل الـredirect، وده كويس لو GTM شغال).
- **عرض الاستشارة:** **مش موجود.** لو الشركة هتعرض فعلًا «استشارة مجانية 30 دقيقة»، لازم تتكتب بوضوح بالشروط (أونلاين، المدة، المخرجات)، **من غير أي وعد بسعر**.

### 2.6 التتبع (Tracking)

| العنصر | في الكود | live |
|---|---|---|
| GTM + Consent Mode v2 | ✔ (`app/[locale]/layout.tsx`) | ✘ (مفيش `GTM_ID`) |
| أحداث: `generate_lead`، `contact_form_start/submit/error`، `whatsapp_click`، `phone_click`، `email_click`، `outbound_click`، `cta_click` | ✔ (`lib/analytics.ts`، `components/Tracking.tsx`) | بتتبعت لـ`dataLayer` بس مفيش حد بيستقبلها |
| أحداث الأدوات (الحاسبة/الاختبار) | `data-cta` بس | — |
| Attribution أول لمسة مع الـlead | ✔ (localStorage، 30 يوم) | ✔ شغال (مش معتمد على GTM) |
| Google Search Console / GA4 | مش معروف (مفيش وصول) | — |
| Meta/TikTok/LinkedIn pixels | ✘ | ✘ |

### 2.7 الموبايل
- شريط ثابت WhatsApp/Call (`md:hidden`)، والفوتر فيه `pb-24` علشان الشريط ما يغطيش المحتوى. ✔
- عنوان قسم Contact `clamp(3rem, 11vw, 12rem)` كبير جدًا، والفورم بيبتدي بعد شاشة ونص تقريبًا على الموبايل (استنتاج من الكود، **ما اختبرناش على جهاز**).
- حجم HTML الرئيسية ~403KB (ملف 09)، والأداء ما اتقاسش (PSI quota).

---

## 3. توصيات جاهزة للمطورين

| # | الأولوية | التوصية | الملفات |
|---|---|---|---|
| 1 | **P0** | ظبط `NEXT_PUBLIC_GTM_ID` في بيئة الإنتاج (build-time لأنه `NEXT_PUBLIC_*`) وإعادة الـbuild/deploy. جوه GTM: GA4 config + تحويل `generate_lead` كـKey Event + `whatsapp_click` و`phone_click` كـsecondary conversions. ونتأكد إن بانر الموافقة بيظهر وإن Consent Mode بيشتغل. **بعد الـdeploy:** نتحقق بـGTM Preview أو `curl … | grep googletagmanager` | env / CI deploy، `app/[locale]/layout.tsx` (من غير تعديل) |
| 2 | **P1** | تفعيل Turnstile (`NEXT_PUBLIC_TURNSTILE_SITE_KEY` + المفتاح السري في الـbackend) | env، `backend/apps/contact` |
| 3 | **P1** | تغيير إيميل الموقع لإيميل مبيعات (`info@etqanpp.com` أو `hello@`) **بعد التأكد إنه بيستقبل**. ونصحّح `into@` في الـbrief | إعدادات الداشبورد (Site/Contact) + `frontend/src/lib/data.ts:76` (fallback) |
| 4 | **P1** | الفورم: اختيارات الخدمة تتغيّر لـ«نظام ERP / إدارة»، «نظام CRM / عملاء»، «تكامل متجر + مخزون + واتساب / APIs»، «أتمتة»، «Etqan Tutor»، «موقع/تطبيق»، «حاجة تانية». ونملى `title_ar` للخدمات. والـselect يتحدد تلقائيًا من الصفحة (`?service={slug}` أو prop من صفحة الخدمة) | `components/ContactForm.tsx` (prop `defaultService`)، `app/[locale]/services/[slug]/page.tsx`، `components/detail/InnerPage.tsx`، داشبورد Services |
| 5 | **P1** | حقول تأهيل اختيارية في خطوة واحدة مطوية («تفاصيل تساعدنا نرد أسرع»): الدولة، القطاع، عدد المستخدمين، النظام الحالي، التوقيت. وتتضاف للموديل | `components/ContactForm.tsx`، `backend/apps/contact/models.py` (`ContactMessage`)، serializer، `i18n/en.ts` + `ar.ts` |
| 6 | **P1** | الميزانية: عملة حسب اللغة/الدولة (جنيه مصري لـEG، ريال/دولار للخليج) **كنطاقات اختيار مش أسعار**. القيمة المخزّنة تفضل ثابتة | `ContactForm.tsx` (`BUDGET_VALUES`)، `i18n/*` |
| 7 | **P1** | `contact_form_start` يبعت `page_type` و`page_path` حقيقيين (prop أو `window.location.pathname`) | `components/ContactForm.tsx:49` |
| 8 | **P1** | prefill الواتساب في **كل** الروابط (مش الموبايل بس)، بلغة الصفحة: helper `whatsappHref(path, locale)` يستخدمه Contact وFooter وصفحة الخدمة والـthank-you وصفحة التواصل. ونضيف `data-cta` لزرار واتساب الخدمة | `lib/data.ts` (helper)، `components/Contact.tsx`، `Footer.tsx`، `services/[slug]/page.tsx`، `thank-you/page.tsx`، `contact/page.tsx`، `i18n/ar.ts` (`contactBar.prefill`) |
| 9 | **P1** | رسالة الرئيسية: H1/intro/CTA يتكلموا عن «أنظمة إدارة وعملاء وتكاملات لشركات مصر والخليج»، والذكاء الاصطناعي يبقى ميزة. CTA أوضح: «احكِ لنا عن سير العمل» / «اطلب عرض نطاق» | `i18n/en.ts` و`ar.ts` (`hero`، `contact`، `whatWeDo`)، إعداد `heroTitle` في الداشبورد |
| 10 | **P1** | قرار تجاري: لو فيه «استشارة مجانية 30 دقيقة» فعلًا، تتكتب في Hero الخدمات + Thank-you + صفحة التواصل، مع رابط حجز. ولو مفيش، يفضل «مكالمة استكشافية قصيرة» زي ما هو | `i18n/*` (`thankYou`، `contactPage`، `detail`) |
| 11 | **P2** | CTA جوه المقالات: صندوق بعد أول H2 وفي الآخر، مربوط بالخدمة المرتبطة (tags ← service) | `app/[locale]/blog/[slug]/page.tsx` |
| 12 | **P2** | ثقة: قسم «مين ورا إتقان» (المؤسس: الاسم، الصورة، LinkedIn، الخبرة)، وتعبئة `team`/`authors` الحقيقيين. ونصلّح `/authors/khaled-sakr` (ملف 09). **من غير عملاء أو آراء مخترعة** | `app/[locale]/about/page.tsx`، الداشبورد |
| 13 | **P2** | شريط شعارات AI: يتشال أو يتعاد صياغته («تقنيات نستخدمها») وينزل تحت، علشان ما يتفهمش إنه عملاء | `components/TrustedBrands.tsx`، `app/[locale]/page.tsx` |
| 14 | **P2** | Thank-you: زمن رد **حقيقي** + رابط حجز + حدث `thank_you_view` (للتحقق المزدوج) | `app/[locale]/thank-you/page.tsx`، `lib/analytics.ts` |
| 15 | **P3** | labels ظاهرة (floating) بدل placeholder بس | `components/ContactForm.tsx` |
| 16 | **P3** | اختبار موبايل فعلي (Playwright/جهاز) لترتيب الفورم وحجم عنوان Contact، وقياس PSI بمفتاح API | — |

---

## 4. الأدلة والمصادر

- عدّ في الـHTML الحي: `googletagmanager` = 0، `challenges.cloudflare` = 0، `fbq/connect.facebook` = 0، `clarity.ms` = 0، `analytics.tiktok` = 0 في الـ9 صفحات. و`admin@etqanpp.com` = 15 مرة في الرئيسية.
- `frontend/src/lib/site.ts`: `GTM_ID = process.env.NEXT_PUBLIC_GTM_ID ?? ""`، `TURNSTILE_SITE_KEY` نفس الكلام.
- `frontend/src/app/[locale]/layout.tsx`: GTM والبانر بيترندروا بس `{GTM_ID && …}`.
- `frontend/src/components/ContactForm.tsx`: الحقول، `BUDGET_VALUES` بالدولار، `page_type: "home"` ثابت.
- `/ar/contact`: اختيارات الـselect = `Web Development` و`Mobile Apps` و`Custom Software` و`UI/UX & Branding` و«شيء آخر».
- `/api/clients|opinions|team|faqs` → `count: 0`.

## 5. الثقة والافتراضات والحدود

- **الثقة:** عالية في غياب الـtracking على الـlive (مقاس مباشرة). عالية في تحليل الفورم (كود + HTML). متوسطة في ملاحظات الموبايل (من الكود، مش من جهاز).
- **افتراضات:** إن مفيش tracking اتحط بطريقة تانية (مثلًا Cloudflare Zaraz على مستوى الـCDN بيحقن بعد الـHTML). **لازم يتأكد في لوحة Cloudflare/الاستضافة.** وإن `admin@` بيستقبل فعلًا.
- **حدود:** ما بعتناش الفورم وما اختبرناش وصول الإيميل/الإشعار للفريق ولا زمن الرد. ومفيش وصول لـGA4/GSC/CRM، فمفيش أرقام تحويل حالية (ومينفعش نقدّرها).

## 6. الخطوات الجاية (مرتبة)
1. **P0:** تفعيل GTM/GA4 + key events، والتحقق بعد الـdeploy.
2. **P1:** Turnstile، إيميل المبيعات، اختيارات الفورم (ERP/CRM/تكاملات) بالعربي، prefill الواتساب، `page_type`، رسالة الرئيسية، وقرار عرض الاستشارة.
3. **P2:** CTA داخل المقالات، قسم المؤسس/الفريق الحقيقي، مراجعة شعارات AI، تحسين الـThank-you.
4. **P3:** labels ظاهرة، واختبار موبايل وأداء فعلي.
