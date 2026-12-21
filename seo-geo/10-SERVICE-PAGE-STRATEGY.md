# 10 — استراتيجية صفحات الخدمات (إتقان / ETQAN++)

- **تاريخ البيانات:** 2026-12-20
- **النطاق:** تقييم صفحات الخدمات الأربع الحالية (بالعربية والإنجليزية)، واقتراح بنية الخدمات، ومواصفات كل صفحة مقترحة. **تخطيط فقط، لم يتغير شيء في الموقع.**
- **المدخلات:** قراءة مباشرة لـ`/services` و`/services/*` و`/ar/services/*` في 2026-12-20، ملفات 02 و03 و04 و07 و09، وملف `01-COMPANY-AND-MARKET-ANALYSIS.md`. ملفا 05 و06 لم يكونا متاحين، فاعتمدنا على عمودي `top_ranking_domains` و`ranking_feasibility` في ملف 04، وعلى فحوص Autocomplete سريعة موثقة في ملف 01 (القسم 10).
- **عن الأرقام:** كل `monthly_volume` في ملف 04 = `pending Keyword Planner`. "إشارة طلب" هنا تعني ظهوراً في Autocomplete (`AC strong` = ظهرت في أعلى 3 اقتراحات). لا أحجام ولا ترتيب ولا نتائج عملاء مخترعة.

---

## 0. الخلاصة

**البنية المقترحة (10 صفحات بدل 4، بلا صفحات متقاربة رقيقة):**

| الأولوية | الصفحة | الرابط (EN / AR) | الحالة |
|---|---|---|---|
| **P0** | أنظمة ERP مخصصة (إدارة الأعمال، يشمل المخزون والحسابات كأقسام) | `/services/erp-system-development` · `/ar/services/erp-system-development` | جديدة |
| **P0** | CRM مخصص (متابعة العملاء والعروض والواتساب) | `/services/crm-development` · `/ar/services/crm-development` | جديدة |
| **P0** | برمجة أنظمة مخصصة للشركات (صفحة المظلة) | `/services/custom-software-development` · `/ar/...` | **إعادة كتابة، نفس الرابط** |
| **P0** | صفحة الخدمات الرئيسية | `/services` · `/ar/services` | إعادة كتابة |
| **P1** | ربط المتجر والمخزون والواتساب (نظام عمليات المتجر) | `/services/store-inventory-whatsapp-integration` · `/ar/...` | جديدة |
| **P1** | منتج Etqan Tutor (برنامج إدارة الأكاديميات) | `/products/etqan-tutor` · `/ar/products/etqan-tutor` | جديدة (تحتاج route) |
| **P2** | ربط الأنظمة وAPI والأتمتة (يدمج API Development + Business Process Automation) | `/services/api-integration-automation` · `/ar/...` | جديدة |
| **P2** | تطوير تطبيقات ومنصات الويب (يدمج Web Application Development) | `/services/web-development` · `/ar/...` | **إعادة كتابة، نفس الرابط** |
| **P2** | تطبيقات الموبايل | `/services/mobile-app-development` · `/ar/...` | تحديث، نفس الرابط |
| **P3** | تطوير SaaS وMVP | `/services/saas-mvp-development` · `/ar/...` | جديدة، بعد P0–P2 |
| **P3** | UI/UX والهوية | `/services/ui-ux-design-branding` · `/ar/...` | تحديث خفيف (خدمة داعمة) |

**لا صفحة مستقلة** لـ"دمج الذكاء الاصطناعي في الأنظمة" الآن: يصبح قسماً داخل CRM والربط والأتمتة (القسم 2).

**Redirects مطلوبة:** `/services/erp` (حالياً 404 حسب ملف 09) ← 301 إلى `/services/erp-system-development`، و`/services/crm` ← 301 إلى `/services/crm-development` (والمثلها في `/ar`). لا تغيير في أي رابط حالي.

---

## 1. تقييم الصفحات الأربع الحالية

الصفحات كلها مبنية على نفس القالب: H1 = اسم الخدمة، سطر وصف، ثلاثة بنود "What's included" بلا شرح، "Related work"، "How We Work" (نفس النص في كل الصفحات)، نموذج تواصل.

| الصفحة | الكلمات (main، فحص 2026-12-20) | المشاكل | الحكم |
|---|---|---|---|
| `/services/custom-software-development` (EN) | 441 | H1 "Custom Software"؛ title "Custom Software \| ETQAN" (23 حرفاً)؛ "ERP & CRM / Integrations / Cloud & DevOps" عناوين فقط؛ "Related work" يعرض Agentopia وLMFoundry (منتجات AI، خبرة فريق) بجانب Etqan Tutor وDS Mate؛ "How We Work" يقول "we identify where AI can create real value" | **إعادة كتابة كاملة** كصفحة مظلة؛ إخراج ERP وCRM لصفحات مستقلة |
| `/ar/services/custom-software-development` | 421 | **title وmeta وH1 وschema `Service` بالإنجليزية** ("Custom Software \| ETQAN")؛ وصف المشاريع إنجليزي؛ الحقول `*_ar` فارغة في الـAPI (ملف 09) | **P0 فوري:** ملء الحقول العربية بنص عربي أصلي، لا ترجمة |
| `/services/web-development` (EN) | 507 | title "Web Development \| ETQAN"؛ بلا ذكر لمصر؛ "Next.js & React / E-commerce / CMS" بلا شرح؛ أقوى "Related work" (Original Software، Etqan Tutor، Qalamy) | إعادة كتابة كـ"تطبيقات ومنصات ويب" |
| `/ar/services/web-development` | ~ نفس | نفس مشكلة العربية | P0 لغة |
| `/services/mobile-app-development` (EN) | ~480 (ملف 07) | "Mobile Apps \| ETQAN" (19 حرفاً)؛ المشروعان Tazakka وHawadeet خبرة فريق | تحديث وإضافة FAQ |
| `/ar/services/mobile-app-development` | 372 | عنوان وH1 إنجليزي "Mobile Apps" | P0 لغة |
| `/services/ui-ux-design-branding` (EN) | 362 | الأقصر؛ لا كلمة بحث | تحديث خفيف |
| `/ar/services/ui-ux-design-branding` | ~ نفس | عنوان إنجليزي | P0 لغة |
| `/services` و`/ar/services` | 266 (AR) | H1 عربي جيد، لكن الكروت الأربعة بأسماء ووصف إنجليزي في النسخة العربية؛ meta قصيرة (81 و103 حرفاً) | إعادة كتابة كمحور يوجّه حسب المشكلة |

**مشاكل مشتركة:** لا FAQ (الـ`faqs` API = 0)، لا `long_description`، لا خطوات تنفيذ ولا مدد، لا "لمن تناسب ولمن لا تناسب"، لا تقنيات محددة، نموذج تواصل يبدأ بـ"Have an AI product idea"، وقائمة "What do you need?" فيها 4 خدمات فقط ولن تشمل ERP/CRM. درجة الاقتباس في ملف 07: 32–35 من 100.

---

## 2. التحقق من الخدمات المرشحة

المقياس: **مرتفع / متوسط / منخفض**. الأدلة من ملف 04 (الفئة وعدد العبارات وأعلى `lead_potential` وأعلى `ranking_feasibility`) ومن فحوص Autocomplete السريعة.

| المرشح | القدرة | إشارة الطلب | المنافسة (من يتصدر) | نية مستقلة؟ | إثبات متاح | إمكانية التحويل | القرار |
|---|---|---|---|---|---|---|---|
| **Custom Software Development** | مرتفع | مرتفع: "شركة برمجة"، "عمل سيستم لشركة" (AC strong، lead 5)، "تطوير برمجيات مخصصة" (فحص سريع ✓) | الدلائل (yellowpages، Clutch) | نعم: "أريد شركة تبني لي نظاماً" بلا تحديد نوعه | Etqan Tutor، Original Software، DS Mate (فريق) | مرتفع | **صفحة مظلة، نفس الرابط** |
| **Custom ERP / إدارة الأعمال** | مرتفع (حسب صاحب العمل) | مرتفع: 24 عبارة ERP عامة + 23 مصر + 26 سعودية؛ "برمجة erp" و"تصميم نظام erp" ✓ | frappe/Oracle/SCNSoft (عامة)، Qoyod/Daftra (السعودية) | نعم: SERP مختلفة عن CRM | ضعيف: لا ERP لعميل منشور؛ Etqan Tutor فيه فوترة ورواتب وتقارير | مرتفع (lead 5) | **صفحة مستقلة P0** |
| — برنامج مخازن وحسابات مخصص | مرتفع | مرتفع: 36 عبارة ("برنامج مخازن"، "عمل سيستم مخازن"، "برمجة نظام محاسبي" ✓) | برامج جاهزة (dexef، alafdl) | جزئياً: النية الغالبة "برنامج جاهز"؛ النية المخصصة ("عمل/تصميم سيستم مخازن") تتداخل مع ERP | لا شيء منشور | متوسط | **قسم داخل ERP الآن**؛ صفحة فرعية P2 فقط بعد دراسة حالة مخزون |
| **Custom CRM** | مرتفع | مرتفع: 20 عبارة عامة + "برنامج متابعة العملاء" (lead 5، جدوى 3) + "تصميم crm" ✓ | SaaS (Zoho، Bigin، ClickUp، SleekFlow) | نعم: متابعة عملاء/مبيعات، لا مخزون وحسابات | لا شيء منشور | مرتفع | **صفحة مستقلة P0** |
| **Store–Inventory–WhatsApp Integration** | مرتفع | مرتفع: "سيستم اوردرات" (lead 5، جدوى 4)، "ربط سلة مع مخازن" و"ربط مخازن مع زد" (lead 5، جدوى 4)، "ربط api سلة" ✓، "واتساب api" (lead 5) | مراكز مساعدة سلة/زد، وسطاء WhatsApp | نعم: مشكلة تاجر محددة | Original Software (متجر)، DS Mate (تكاملات متاجر، خبرة فريق) | **مرتفع جداً** | **صفحة مستقلة P1** |
| **Business Process Automation** | متوسط–مرتفع | متوسط: "أتمتة العمليات" و"أتمتة الشركات" AC strong لكن SERP ملتبسة (جدوى 2) | tasrieit، bytestechnolab، Sortlist | ضعيفة وحدها: تتداخل مع الربط والـAPI | DS Mate (فريق) | متوسط | **تُدمج مع API في صفحة واحدة P2** |
| **API Development & Integration** | مرتفع | منخفض بالعربية للبيع ("ربط api" معلوماتية غالباً)؛ "api integration services" عالمية (جدوى 1)؛ "api development company egypt" بلا اقتراحات | شركات عالمية | تتداخل مع الأتمتة والربط | DS Mate (فريق) | متوسط | **تُدمج مع الأتمتة P2** |
| **AI Integration into existing systems** | متوسط (بوتات، تلخيص محادثات) | منخفض: "ai integration company egypt" و"ربط الذكاء الاصطناعي بالنظام" بلا اقتراحات؛ "شركات الذكاء الاصطناعي في مصر" lead 2، جدوى 1 | أخبار ودلائل | لا: يخالف قرار التموضع كعنوان | Agentopia/LMFoundry خبرة فريق فقط | منخفض | **لا صفحة؛ قسم "الذكاء الاصطناعي داخل النظام" في CRM والأتمتة + مقال** |
| **SaaS / MVP Development** | مرتفع | متوسط بالإنجليزية ("mvp development" AC strong، جدوى 1)؛ منخفض بالعربية ("برمجة منصة saas" بلا اقتراحات) | شركات عالمية | نعم (مؤسسون) | **Etqan Tutor** (SaaS متعدد المستأجرين) | متوسط | **صفحة P3**، تبدأ بالإنجليزية، مع نسخة عربية للسعودية |
| **Web Application Development** | مرتفع | متوسط: "عمل منصة الكترونية" (AC strong، lead 4)، "تطوير تطبيقات ويب" ✓ | منافسة عالية | تتداخل مع `/services/web-development` | Original Software، Etqan Tutor، Qalamy | متوسط | **تُدمج في `/services/web-development`** |
| **Etqan Tutor product page** | مرتفع (منتج حي) | مرتفع: 35 عبارة، معظمها AC strong، lead 4–5، **جدوى 4** (نتائج ضعيفة) | Daftra، A1ERP، Jibble، ClickUp (ليست متخصصة) | نعم: نية شراء منتج، تختلف عن دراسة الحالة | الأقوى في الموقع | مرتفع | **صفحة منتج P1** |

**قاعدة الدمج المطبّقة:** صفحة مستقلة فقط إذا (1) كانت نتائج البحث لعباراتها مختلفة عن صفحة أخرى، و(2) كان عندنا ما يكفي لكتابة 1,000 كلمة مفيدة بلا تكرار. ERP وCRM نجحا في الشرطين (نطاقات متصدرة مختلفة: frappe/Oracle مقابل Zoho/Bigin). API والأتمتة لم ينجحا منفردين.

---

## 3. قواعد مشتركة لكل صفحات الخدمات

1. **عربي أصلي، لا ترجمة.** النسخة العربية تُكتب بالعربية أولاً بمفردات مصرية مفهومة خليجياً ("نظام" في العناوين، و"سيستم" داخل النص وFAQ حيث يبحث المصري). مقاطع سعودية قصيرة (سلة، زد، فاتورة، منشأة) داخل الصفحة نفسها بدل صفحات مكررة لكل بلد.
2. **الطول:** 1,000–1,600 كلمة في المحتوى الأساسي (ملف 09 اقترح 800–1,500)، بلا حشو.
3. **أول 60 كلمة = إجابة مباشرة** (لمن، ماذا، أين) قابلة للاقتباس في محركات الإجابة (ملف 07).
4. **بلا أرقام أسعار.** بدل ذلك: "ما الذي يحدد التكلفة" + رابط لحاسبة التكلفة ومقال التكلفة. لا مقارنة أسعار مع موردين عالميين. (ملاحظة: حاسبة التكلفة ومقالات التكلفة الحالية تعرض نطاقات؛ القرار بشأنها خارج هذا الملف ويحتاج تأكيد صاحب العمل لأن قيد "لا أرقام أسعار" قد ينطبق عليها.)
5. **قسم "متى لا نناسبك"** في كل صفحة (مثلاً: "لو برنامج جاهز يغطي 90% من شغلك، استخدمه"). هذا يرفع الثقة ويطابق المقالات الحالية.
6. **الإثبات:** لا يُعرض مشروع "Team experience" إلا بعلامته الواضحة. لا Agentopia ولا LMFoundry في صفحات ERP/CRM/المتجر.
7. **"How We Work"** يُستبدل بخطوات خاصة بكل خدمة (اكتشاف → نطاق موديول واحد → تصميم → بناء على مراحل → نقل البيانات → تدريب → دعم)، ويُحذف منه "where AI can create real value".
8. **FAQ:** 6–8 أسئلة حقيقية لكل صفحة من عبارات ملف 04 (مثلاً "ايه الفرق بين erp و crm"). تُعرض نصاً ظاهراً + `FAQPage` (لن يظهر rich result منذ 2023 لغير الجهات الحكومية/الصحية، لكنه مفيد للفهم ومحركات الإجابة، حسب ملف 09).
9. **Schema لكل صفحة خدمة:** `Service` (name وdescription وserviceType باللغة الصحيحة، `provider` → `#organization`، `areaServed`: Egypt وSaudi Arabia كـ`Country`، `availableLanguage`: ar وen) + `FAQPage` + `BreadcrumbList` (العنصر الأخير بلغة الصفحة). لا `offers` بأسعار.
10. **CTA ثابت:** زر أساسي "اطلب جلسة تحديد نطاق" (نموذج)، وزر ثانوي واتساب برسالة مسبقة تذكر الخدمة. ويُضاف ERP وCRM وربط المتجر وEtqan Tutor إلى قائمة "What do you need?" في النموذج.
11. **الـmeta:** title حتى ~60 حرفاً، description حتى ~155 حرفاً، ولاحقة البراند في العربية "إتقان" لا "ETQAN" (ملف 09 قسم 7.2).

---

## 4. مواصفات الصفحات

> الكلمات: **AR-EG** = مصر، **AR-SA** = السعودية، **EN**. كل الكلمات من ملف 04 ما لم يُكتب "فحص سريع". الأحجام غير معروفة.

### 4.1 [P0] أنظمة ERP مخصصة

- **URL:** `/services/erp-system-development` و`/ar/services/erp-system-development` (جديدة). Redirect 301: `/services/erp` و`/ar/services/erp`.
- **الكلمات:**
  - AR-EG أساسية: `نظام erp` / `برنامج erp للشركات`. ثانوية: `برمجة erp` (فحص سريع)، `تصميم نظام erp` (فحص سريع)، `برنامج erp عربي`، `برنامج erp للمخازن`، `عمل سيستم مخازن`، `برمجة نظام محاسبي` (فحص سريع)، `ربط المخزون بالمبيعات والمشتريات`، `شركات erp في مصر`.
  - AR-SA: `برنامج erp في السعودية`، `شركات erp في السعودية`، `نظام erp سعودي` (صيغة "برنامج erp سعودي")، `نظام تخطيط موارد المؤسسات` (فحص سريع، غالباً معلوماتية).
  - EN: `custom erp development` (أساسية)، `custom erp software`، `erp development services`، `erp software egypt`، `erp system egypt`.
  - **لا تُستهدف هنا:** `افضل برنامج erp`، `سعر erp`، `اودو مصر`، `odoo partner` (مقالات مقارنة/تكلفة فقط).
- **H1:** AR: `برمجة نظام ERP مخصص لشركتك` · EN: `Custom ERP System Development for Growing Businesses`
- **Title / Meta:**
  - AR title: `برمجة نظام ERP مخصص للشركات في مصر والسعودية | إتقان`
  - AR meta: `نظام ERP مبني على طريقة شغلك: مبيعات ومخزون ومشتريات وحسابات وصلاحيات في مكان واحد. نبدأ بموديول واحد ونتوسع. شركة برمجة في مصر.`
  - EN title: `Custom ERP Development Company in Egypt | ETQAN`
  - EN meta: `A custom ERP built around how you work: sales, inventory, purchasing, accounts and permissions in one system. Start with one module, grow from there.`
- **مخطط الأقسام:**
  1. **الإجابة المباشرة (40–60 كلمة):** ما هو، لمن، أين.
  2. **لمن هذه الخدمة:** شركات تجارية وتوزيع، متاجر لها مخزن، شركات خدمات لها مشتريات ومصاريف، منشآت سعودية صغيرة ومتوسطة.
  3. **المشكلة:** بيانات في شيتات متفرقة، مخزون لا يطابق المبيعات، جرد يأخذ أياماً، صاحب العمل لا يرى أرقام اليوم.
  4. **ما الذي يشمله (موديولات):** مبيعات وعروض أسعار، **مخزون ومخازن متعددة**، مشتريات وموردين، **حسابات ومصاريف وخزينة** (قسم واضح يخدم عبارات "برنامج حسابات ومخازن")، موارد بشرية بسيطة، صلاحيات، داشبورد يومي، تقارير.
  5. **كيف نبني (هندسياً):** اكتشاف وتوثيق العمليات → اختيار الموديول الأول → نموذج أولي قابل للضغط → بناء على مراحل قصيرة → اختبار ببيانات حقيقية → نقل البيانات من الشيتات → تدريب → دعم.
  6. **التقنيات:** Next.js وReact للواجهات، Django أو Node.js للخادم، PostgreSQL، استضافة سحابية، نسخ احتياطي، سجل عمليات (audit log). (مذكورة في `/about` وEtqan Tutor.)
  7. **التكاملات:** المتجر الإلكتروني (Shopify، WooCommerce، سلة، زد)، الواتساب، بوابات الدفع، **الفوترة الإلكترونية: ETA في مصر وZATCA "فاتورة" في السعودية** (تُكتب كـ"قابل للربط حسب حالتك" إلا إذا نُفّذت فعلاً؛ لا "معتمد").
  8. **لماذا مخصص (ومتى لا):** مقارنة وظيفية مخصص / جاهز / Odoo بلا أسعار؛ وفقرة "متى ننصحك بالجاهز".
  9. **الحدود:** ليس بديلاً عن محاسب قانوني؛ لا يغطي متطلبات صناعية معقدة (MRP كامل) من البداية؛ الامتثال الضريبي مسؤولية مشتركة.
  10. **التنفيذ:** ماذا نحتاج منك (شخص مسؤول، بيانات، وقت للاختبار)، ما الذي يحدد المدة والتكلفة (عدد الموديولات، التكاملات، نقل البيانات، عدد الفروع)، رابط حاسبة التكلفة.
  11. **FAQ** (من ملف 04): ايه هو erp؟ الفرق بين erp وcrm؟ مخصص ولا جاهز؟ هل أقدر أبدأ بالمخزون بس؟ هل يتربط بالفاتورة الإلكترونية؟ البيانات ملك مين؟ ينفع أونلاين ومن الموبايل؟
  12. **الخطوة التالية:** CTA.
- **الإثبات:** لا توجد دراسة حالة ERP منشورة. **مؤقتاً:** Etqan Tutor كدليل على بناء نظام إدارة كامل (اشتراكات، فواتير، رواتب، تقارير، صلاحيات لأربع بوابات) مع شرح صريح أنه منتج تعليمي. **مطلوب:** دراسة حالة ERP/مخزون لعميل حقيقي بإذنه.
- **روابط داخلة:** الرئيسية (كارت "What We Do")، `/services`، صفحة المظلة، صفحة CRM، صفحة ربط المتجر، `/tools/project-cost-calculator`، المقالات في القسم 5.
- **روابط خارجة:** CRM، ربط المتجر، مقال `erp-crm-system-cost-small-business`، مسودة `what-is-erp-simple-explanation`، `difference-between-erp-and-crm`، `ksa-custom-or-ready-erp-for-small-business-in-saudi`، `start-with-one-module-instead-of-a-huge-system`، حاسبة التكلفة، `/contact`.
- **Schema:** `Service` (serviceType: "ERP system development")، `FAQPage`، `BreadcrumbList` (الرئيسية › الخدمات › أنظمة ERP).
- **CTA:** "احجز جلسة لتحديد أول موديول" + واتساب: "عايز أعرف نظام ERP مناسب لشغلي".

### 4.2 [P0] CRM مخصص

- **URL:** `/services/crm-development` و`/ar/services/crm-development` (جديدة). Redirect 301: `/services/crm`.
- **الكلمات:**
  - AR-EG أساسية: `برنامج متابعة العملاء` (lead 5، جدوى 3). ثانوية: `برنامج ادارة العملاء crm`، `نظام crm عربي`، `تصميم crm` (فحص سريع)، `برنامج عروض اسعار`، `crm واتساب`، `واتساب crm`، `شركات crm في مصر`، `ازاي اعمل crm`.
  - AR-SA: `نظام crm في السعودية` (من `crm system in saudi arabia`)، `crm مخصص` (من `custom crm saudi arabia`، lead 5)، `نظام إدارة علاقات العملاء` (فحص سريع).
  - EN: `custom crm development` (أساسية)، `custom crm development company`، `crm egypt`، `whatsapp crm integration`، `custom crm saudi arabia`.
  - **لا تُستهدف:** `افضل crm`، `سعر برنامج crm`، `zoho crm egypt` (مقالات).
- **H1:** AR: `برمجة نظام CRM مخصص لمتابعة عملائك ومبيعاتك` · EN: `Custom CRM Development: Follow Up Every Lead and Deal`
- **Title / Meta:**
  - AR title: `برمجة CRM مخصص لمتابعة العملاء والواتساب | إتقان`
  - AR meta: `نظام CRM مبني على طريقة بيعك: العملاء والعروض والمتابعة ورسائل الواتساب في مكان واحد، بالعربي. لشركات الخدمات والمتاجر في مصر والسعودية.`
  - EN title: `Custom CRM Development in Egypt & Saudi Arabia | ETQAN`
  - EN meta: `A custom CRM built around your sales process: leads, quotations, follow-ups and WhatsApp conversations in one Arabic-first system.`
- **مخطط الأقسام:**
  1. إجابة مباشرة.
  2. **لمن:** شركات خدمات (صيانة، مقاولات، عيادات)، فرق مبيعات صغيرة، متاجر تبيع عبر الواتساب.
  3. **المشكلة:** عملاء يضيعون في الواتساب، عروض أسعار بلا متابعة، لا أحد يعرف حالة كل عميل.
  4. **ما الذي يشمله:** سجل عملاء، مراحل البيع (pipeline)، عروض أسعار، مهام ومتابعات وتذكيرات، جدولة زيارات ومواعيد، **ربط الواتساب** (عبر WhatsApp Business Platform من خلال مزوّد)، صلاحيات، تقارير.
  5. **الذكاء الاصطناعي داخل النظام (قسم قصير):** تلخيص محادثة العميل، اقتراح الخطوة التالية، تصنيف الرسائل. مع جملة صريحة: الموظف يراجع ويقرر. (يغطي نية "AI integration" بلا صفحة مستقلة.)
  6. **كيف نبني:** نفس منهج ERP مع ورشة لرسم رحلة البيع.
  7. **التقنيات والتكاملات:** واتساب، البريد، نماذج الموقع، المتجر، ERP لو موجود.
  8. **لماذا مخصص (ومتى لا):** متى يكفي CRM جاهز؛ متى يحتاج العمل مخصصاً (عربي كامل، مراحل خاصة، ربط بنظام داخلي). بلا أسعار.
  9. **الحدود:** رسائل الواتساب الجماعية تخضع لسياسات Meta وتكلفة المزوّد؛ البوت لا يحل محل موظف المبيعات.
  10. **التنفيذ** + **FAQ** (ايه هو crm؟ الفرق بين erp وcrm؟ ينفع أربط الواتساب؟ ينفع أنقل عملائي من Excel؟ مين يشوف إيه؟) + CTA.
- **الإثبات:** لا يوجد CRM منشور. مؤقتاً: DS Mate (أدوار مستخدمين وسجل عمليات، خبرة فريق، بعلامتها) + مسودات المقالات. **مطلوب:** دراسة حالة CRM أو عرض توضيحي (demo) بلقطات حقيقية من النظام.
- **روابط داخلة:** الرئيسية، `/services`، المظلة، ERP، ربط المتجر، الأتمتة، المقالات في القسم 5.
- **روابط خارجة:** ERP، ربط المتجر، `crm-for-small-service-company`، `whatsapp-customers-getting-lost-follow-up`، `quotations-sales-follow-up-in-one-system`، `ai-customer-conversation-summary-inside-crm`، `ksa-custom-crm-for-service-company`، `/contact`.
- **Schema:** `Service` (serviceType: "CRM development")، `FAQPage`، `BreadcrumbList`.
- **CTA:** "ارسم معنا رحلة البيع في جلسة واحدة" + واتساب.

### 4.3 [P0] برمجة أنظمة مخصصة للشركات (المظلة، إعادة كتابة)

- **URL:** يبقى `/services/custom-software-development` و`/ar/services/custom-software-development`. لا redirect.
- **دورها:** الصفحة التي تخدم "أريد سيستم لشركتي" و"شركة برمجة"، وتوجّه إلى ERP وCRM وربط المتجر والأتمتة. لا تكرر تفاصيلها.
- **الكلمات:**
  - AR-EG أساسية: `عمل سيستم لشركة` (lead 5، جدوى 4). ثانوية: `ازاي اعمل سيستم لشركة`، `تطوير برمجيات مخصصة` (فحص سريع)، `شركة برمجيات`، `شركة تطوير برمجيات`، `برنامج للشركات الصغيرة`، `بديل اكسل`، `سيستم شركة`.
  - AR-SA: `شركة تطوير برمجيات في السعودية`، `كيف اعمل سيستم`.
  - EN: `custom software development company egypt` (أساسية)، `software house egypt`، `custom software for small business`، `software development company in egypt`.
- **H1:** AR: `برمجة أنظمة مخصصة للشركات: سيستم مبني على طريقة شغلك` · EN: `Custom Software Development for Businesses in Egypt and the Gulf`
- **Title / Meta:**
  - AR title: `برمجة سيستم مخصص لشركتك في مصر والخليج | إتقان`
  - AR meta: `عايز سيستم لشركتك؟ نبني أنظمة إدارة مخصصة: ERP وCRM وربط المتجر والمخزون والواتساب. نحدد النطاق معك ونبدأ بموديول واحد.`
  - EN title: `Custom Software Development Company in Egypt | ETQAN`
  - EN meta: `Custom business systems for SMEs in Egypt and Saudi Arabia: ERP, CRM, store and WhatsApp integrations and automation. Scoped with you, built in phases.`
- **مخطط الأقسام:** إجابة مباشرة → لمن → "علامات إنك محتاج سيستم" (من مقال `7-signs-your-store-outgrew-spreadsheets`) → **ما الذي نبنيه** (4 كروت تربط ERP، CRM، ربط المتجر، الأتمتة، + Etqan Tutor) → طريقتنا من الفكرة إلى التشغيل (خطوات + ما نحتاجه منك) → التقنيات → مخصص أم جاهز (جدول وظيفي بلا أسعار) → الحدود → ما الذي يحدد التكلفة والمدة + الحاسبة + اختبار "موقع أم تطبيق أم نظام" → FAQ → CTA.
- **الإثبات:** Etqan Tutor، Original Software، DS Mate (فريق). **إزالة** Agentopia وLMFoundry من "Related work" هنا.
- **روابط داخلة:** الرئيسية (H1/أول كارت)، `/services`، `/about`، كل صفحات الخدمات، `how-to-choose-a-software-development-company`، `website-or-mobile-app-or-custom-software`، `prepare-your-requirements-before-contacting-a-software-company`.
- **روابط خارجة:** ERP، CRM، ربط المتجر، الأتمتة، Etqan Tutor، حاسبة التكلفة، `/tools/website-or-app-quiz`، `/projects`.
- **Schema:** `Service` (serviceType: "Custom software development")، `FAQPage`، `BreadcrumbList`. (يمكن `hasOfferCatalog` يسرد الخدمات الفرعية بلا أسعار.)
- **CTA:** "احكي لنا عن شغلك وسنقترح أول خطوة" + واتساب.

### 4.4 [P0] صفحة الخدمات الرئيسية `/services`

- **URL:** بلا تغيير.
- **AR title:** `خدمات برمجة الأنظمة والمواقع والتطبيقات للشركات | إتقان` · **AR meta:** `أنظمة ERP وCRM مخصصة، ربط المتجر والمخزون والواتساب، أتمتة، مواقع وتطبيقات، ومنتج Etqan Tutor للأكاديميات. شركة برمجة في مصر تخدم مصر والسعودية.`
- **EN title:** `Software Development Services: ERP, CRM, Integrations | ETQAN` · **EN meta:** `Custom ERP and CRM systems, store–inventory–WhatsApp integrations, automation, web and mobile apps, and Etqan Tutor for academies. Based in Egypt.`
- **H1 مقترح:** AR `خدماتنا: أنظمة إدارة ومواقع وتطبيقات للشركات` · EN `Software Development Services for Growing Businesses`
- **البنية:** مجموعتان: "أنظمة إدارة الأعمال" (المظلة، ERP، CRM، ربط المتجر، الأتمتة، SaaS لاحقاً) و"منتجات وواجهات" (ويب، موبايل، UI/UX، Etqan Tutor)، ثم كتلة "ابدأ من المشكلة" (الأوردرات تضيع → ربط المتجر؛ العملاء يضيعون → CRM؛ المخزون غلط → ERP؛ أكاديمية → Etqan Tutor).
- **Schema:** `CollectionPage` أو `WebPage` + `ItemList` للخدمات + `BreadcrumbList`.

### 4.5 [P1] ربط المتجر والمخزون والواتساب

- **URL:** `/services/store-inventory-whatsapp-integration` و`/ar/...` (جديدة).
- **الكلمات:**
  - AR-EG أساسية: `سيستم اوردرات` (lead 5، جدوى 4). ثانوية: `برنامج تسجيل اوردرات`، `ربط المخزون بالمبيعات والمشتريات`، `سيستم مخازن ومبيعات`، `واتساب api في مصر`، `ربط واتساب api` (فحص سريع)، `ربط شوبيفاي`، `سيستم مبيعات اونلاين`، `توحيد مبيعات الأونلاين والفرع` (من عنوان المسودة).
  - AR-SA: `ربط سلة مع مخازن` (lead 5، جدوى 4)، `ربط مخازن مع زد` (lead 5، جدوى 4)، `ربط api سلة` (فحص سريع)، `salla api integration`، `اتمتة الواتساب`، `ربط المتجر بشركات الشحن`.
  - EN: `whatsapp api integration` (أساسية EN)، `salla integration`، `zid integration`، `whatsapp crm integration`.
- **H1:** AR: `ربط متجرك بالمخزون والواتساب في نظام واحد` · EN: `Connect Your Store, Inventory and WhatsApp in One System`
- **Title / Meta:**
  - AR title: `ربط المتجر بالمخزون والواتساب: سيستم أوردرات موحد | إتقان`
  - AR meta: `أوردرات الموقع والواتساب والفرع في سيستم واحد، مخزون يتحدث تلقائياً، ورسائل حالة الطلب على الواتساب. Shopify وWooCommerce وسلة وزد.`
  - EN title: `Store, Inventory & WhatsApp Integration | ETQAN`
  - EN meta: `One system for website, WhatsApp and branch orders: live stock sync, order-status messages on WhatsApp, and integrations with Shopify, WooCommerce, Salla and Zid.`
- **مخطط الأقسام:**
  1. إجابة مباشرة.
  2. **لمن:** متاجر مصرية تبيع من الموقع والواتساب والسوشيال وفرع؛ متاجر سعودية على سلة/زد لها مخزن أو أكثر.
  3. **المشكلة:** أوردرات منسوخة يدوياً، بيع منتج نفد، "فين أوردري؟"، مرتجعات بلا تتبع، جرد يأخذ أياماً.
  4. **ما الذي يشمله:** تجميع الأوردرات من كل القنوات، مزامنة المخزون، حالة الطلب والمرتجعات، ربط شركات الشحن، رسائل الواتساب التلقائية (تأكيد الطلب، الحالة)، داشبورد يومي، ربط بالحسابات أو ERP.
  5. **مقطع سعودي:** "ربط سلة أو زد: تطبيق جاهز من متجر التطبيقات أم ربط مخصص؟" (ملخص من مسودة `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` + رابط).
  6. **كيف نبني:** حصر القنوات → تحديد "مصدر الحقيقة" للمخزون → ربط القنوات عبر الـAPI الرسمية → اختبار بأوردرات حقيقية → تشغيل تدريجي.
  7. **التقنيات والتكاملات:** واجهات Shopify وWooCommerce وسلة وزد الرسمية، WhatsApp Business Platform عبر مزوّد، webhooks، طوابير مهام.
  8. **بوت الواتساب: ما يفعله وحدوده** (من مسودتي البوت المصرية والسعودية).
  9. **لماذا مخصص (ومتى لا):** لو متجر واحد ومخزن واحد، تطبيق جاهز قد يكفي.
  10. **الحدود:** إتقان ليست مزوّد WhatsApp API؛ تكلفة الرسائل حسب Meta والمزوّد؛ حدود API المنصات.
  11. **FAQ** + CTA.
- **الإثبات:** DS Mate (ربط متاجر Shopify وAmazon وeBay وغيرها بالموردين وأتمتة الطلبات، **خبرة فريق** قبل التأسيس، عميل في المملكة المتحدة)، Original Software (متجر). **مطلوب:** حالة لمتجر مصري أو سعودي.
- **روابط داخلة:** الرئيسية، `/services`، المظلة، ERP، CRM، المقالات في القسم 5.
- **روابط خارجة:** ERP، CRM، الأتمتة، `connect-store-inventory-whatsapp-in-one-system`، `organize-whatsapp-website-sheet-orders`، `store-inventory-not-accurate-causes-and-fix`، `/projects/ds-mate`، `/projects/original-software`.
- **Schema:** `Service` (serviceType: "E-commerce systems integration")، `FAQPage`، `BreadcrumbList`.
- **CTA:** "قول لنا قنوات البيع عندك ونرسم لك شكل الربط" + واتساب.

### 4.6 [P1] منتج Etqan Tutor

- **URL:** `/products/etqan-tutor` و`/ar/products/etqan-tutor` (جديدة؛ **تحتاج route جديداً في الكود** لأن الخدمات تُدار من الـdashboard والمنتجات لا). تبقى `/projects/etqan-tutor` كدراسة حالة وتربط للصفحة الجديدة. بديل مؤقت بلا كود: إنشاءها كخدمة `/services/academy-management-software` ثم 301 إلى `/products/etqan-tutor` عند جاهزية الـroute. **قرار مطلوب:** هل يبقى الموقع التسويقي على `etqanpp.com` أم على `tutor.etqanpp.com`؟ التوصية: صفحة البيع على الدومين الرئيسي لتجميع السلطة، والتطبيق على الـsubdomain.
- **الكلمات:**
  - AR-EG أساسية: `برنامج إدارة أكاديمية تحفيظ قرآن` (صياغة من `برنامج لإدارة حلقات تحفيظ القرآن الكريم` AC strong و`برنامج إدارة مدرسة تحفيظ القرآن الكريم`). ثانوية: `برنامج ادارة اشتراكات`، `برنامج حضور وغياب الطلاب`، `برنامج حصص اونلاين`، `برنامج جدول حصص المعلمين`، `منصة تعليمية جاهزة`، `برنامج ادارة مركز تدريب`.
  - **مشروطة بتأكيد القدرة:** `برنامج إدارة سنتر دروس`، `سيستم سنتر تعليمي`، `برنامج تسجيل حضور الطلاب بالباركود` (السناتر الحضورية).
  - AR-SA: `انشاء منصة تعليمية في السعودية`، `برنامج إدارة حلقات التحفيظ`.
  - EN: `academy management software egypt` (seed)، `online quran academy management software` (لم تُفحص؛ تُختبر).
- **H1:** AR: `Etqan Tutor: برنامج إدارة أكاديميات القرآن والتعليم أونلاين` · EN: `Etqan Tutor — Management Software for Online Quran and Learning Academies`
- **Title / Meta:**
  - AR title: `Etqan Tutor | برنامج إدارة أكاديميات تحفيظ القرآن أونلاين`
  - AR meta: `اشتراكات تولّد الحصص، حضور الطلاب والمدرسين، فواتير العائلات ورواتب المدرسين، ومتابعة الحفظ بالسورة والآية. أربع بوابات بالعربي والإنجليزي.`
  - EN title: `Etqan Tutor — Online Quran Academy Management Software`
  - EN meta: `Subscriptions that generate sessions, attendance, family invoicing, teacher payroll and surah-by-surah progress tracking, with office, teacher, parent and student portals.`
- **مخطط الأقسام:** إجابة مباشرة → لمن (أكاديميات قرآن ولغة عربية أونلاين، ثم مراكز تعليم بعد التأكيد) → المشكلة (جداول وحضور ومدفوعات وأولياء أمور) → **المزايا** (من صفحة المشروع حرفياً: اشتراكات وحصص تعويضية وتجريبية، حضور وتنبيهات الغياب، فواتير عائلية وStripe وPayPal ومحفظة، رواتب المدرسين من الحصص، مستويات مربوطة بالسور والآيات، واجبات وتقارير شهرية وشهادات) → البوابات الأربع → لقطات شاشة → **قصة Qalamy Academy** (أكاديمية تعمل على المنتج؛ بلا أرقام إلا بإذن) → الأمان والبيانات (قاعدة بيانات منفصلة لكل أكاديمية، PWA) → التخصيص (ماذا يمكن تعديله) → الحدود (لا تطبيق في المتاجر، الدفع عبر Stripe/PayPal فقط إلا إذا أُضيف غيرها) → طريقة البدء (عرض توضيحي، إعداد، نقل الطلاب) → FAQ → CTA. **بلا جدول أسعار** حسب القيد.
- **الإثبات:** المنتج الحي + Qalamy Academy. **مطلوب:** شهادة من Qalamy بإذنها.
- **روابط داخلة:** الرئيسية (كارت منتج)، `/services`، المظلة، `/projects/etqan-tutor`، `/projects/qalamy-academy`، مقالات الأكاديميات في القسم 5.
- **روابط خارجة:** `/projects/qalamy-academy`، الموقع الحي، `/contact` أو نموذج "اطلب عرضاً توضيحياً".
- **Schema:** `SoftwareApplication` (applicationCategory: "EducationalApplication"، operatingSystem: "Web, PWA"، `inLanguage`: ar، en؛ **بلا `offers` بسعر**؛ لا `aggregateRating` بلا تقييمات حقيقية) + `FAQPage` + `BreadcrumbList`.
- **CTA:** "اطلب عرضاً توضيحياً لأكاديميتك" + واتساب.

### 4.7 [P2] ربط الأنظمة وAPI والأتمتة

- **URL:** `/services/api-integration-automation` و`/ar/...` (جديدة).
- **الكلمات:**
  - AR-EG أساسية: `أتمتة العمليات الإدارية` (AC strong، lead 4). ثانوية: `أتمتة الشركات`، `اتمتة خدمة العملاء`، `ربط الانظمة` و`تكامل الانظمة` (فحص سريع)، `برمجة api` (فحص سريع)، `ربط api`.
  - AR-SA: `اتمتة الواتساب`، `business process automation services saudi arabia` (seed)، `شركة تكامل الانظمة` (فحص سريع).
  - EN: `api integration services`، `custom api integration services`، `business process automation services`، `erp integration`.
- **H1:** AR: `ربط أنظمتك وأتمتة الشغل المتكرر` · EN: `API Integration and Business Process Automation`
- **Title / Meta:**
  - AR title: `ربط الأنظمة وAPI وأتمتة العمليات للشركات | إتقان`
  - AR meta: `نربط برامجك ببعض عبر الـAPI ونأتمت المهام المتكررة: إدخال البيانات، التقارير، الإشعارات، ومتابعة العملاء. بدون ما تغير كل أدواتك.`
  - EN title: `API Integration & Business Process Automation | ETQAN`
  - EN meta: `We connect the tools you already use through APIs and automate repetitive work: data entry, reports, notifications and follow-ups, without replacing everything.`
- **مخطط الأقسام:** إجابة → لمن (شركة تستخدم 3–4 أدوات منفصلة) → المشكلة (نسخ ولصق، أخطاء، تأخير) → ما الذي يشمله (ربط API، بناء API لنظامك، webhooks، أتمتة سير العمل، تقارير تلقائية، **الذكاء الاصطناعي داخل الأتمتة**: تصنيف رسائل، تلخيص، استخراج بيانات من مستندات، مع مراجعة بشرية) → كيف نبني (حصر المهام → اختيار أعلى مهمة توفيراً → ربط → مراقبة وسجل أخطاء) → التقنيات → متى تكفي أدوات جاهزة مثل Zapier/Make (وظيفياً بلا أسعار) → الحدود (API الطرف الآخر قد يتغير أو يكون محدوداً) → FAQ → CTA.
- **الإثبات:** DS Mate (APIs خارجية ومسارات بيانات معقدة، خبرة فريق). **مطلوب:** حالة أتمتة لعميل.
- **روابط داخلة:** المظلة، CRM، ربط المتجر، `what-is-api-and-system-integration-simple-explanation`، `automation-for-small-business-how-to-start`.
- **روابط خارجة:** CRM، ربط المتجر، ERP، المقالات أعلاه، `ai-customer-conversation-summary-inside-crm`.
- **Schema:** `Service` (serviceType: "System integration and automation")، `FAQPage`، `BreadcrumbList`.
- **CTA:** "اختار مهمة واحدة متكررة ونقترح لك أتمتتها".

### 4.8 [P2] تطوير تطبيقات ومنصات الويب (إعادة كتابة)

- **URL:** يبقى `/services/web-development`.
- **الكلمات:** AR-EG: `عمل منصة الكترونية` (أساسية)، `انشاء منصة الكترونية`، `تطوير تطبيقات ويب` (فحص سريع)، `شركة تصميم مواقع في مصر`؛ AR-SA: `شركة تصميم مواقع الكترونية في السعودية`؛ EN: `web development company egypt` (أساسية)، `website development company in egypt`.
- **H1:** AR: `تطوير مواقع ومنصات ويب للشركات` · EN: `Web Development: Websites, Web Apps and Platforms`
- **Title / Meta:**
  - AR: `تطوير مواقع ومنصات ويب للشركات في مصر | إتقان` / `مواقع شركات ومتاجر ومنصات ويب ولوحات تحكم سريعة وعربية أولاً، مبنية على Next.js، وجاهزة لمحركات البحث وسهلة الإدارة لفريقك.`
  - EN: `Web Development Company in Egypt: Sites & Web Apps | ETQAN` / `Fast, Arabic-first websites, online stores, web apps and dashboards built on Next.js, SEO-ready and easy for your team to manage.`
- **الأقسام:** إجابة → أنواع (موقع شركة، متجر، منصة/تطبيق ويب، لوحة تحكم/بوابة عملاء) → عربي أولاً وRTL → الأداء والـSEO → CMS → التقنيات → الحدود → ما يحدد التكلفة + رابط `website-development-cost-egypt-gulf` → FAQ → CTA. إن كانت الحاجة نظام إدارة → رابط للمظلة.
- **الإثبات:** Original Software، Etqan Tutor، Qalamy، موقع إتقان نفسه.
- **روابط خارجة/داخلة:** `website-development-cost-egypt-gulf`، `website-or-mobile-app-or-custom-software`، `arabic-rtl-ux-mistakes`، UI/UX، المظلة.
- **Schema:** `Service` + `FAQPage` + `BreadcrumbList`. **CTA:** "اطلب عرضاً لموقعك أو منصتك".

### 4.9 [P2] تطبيقات الموبايل (تحديث)

- **URL:** يبقى `/services/mobile-app-development`.
- **الكلمات:** AR-EG: `شركة برمجة تطبيقات في مصر` (أساسية)، `شركة تطوير تطبيقات`، `سعر عمل تطبيق في مصر` (للمقال)؛ AR-SA: `شركة برمجة تطبيقات في السعودية`، `شركة برمجة تطبيقات في الرياض` (بلا عنوان وهمي)؛ EN: `mobile app development company egypt`، `app development company saudi arabia`.
- **H1:** AR `برمجة تطبيقات موبايل iOS وAndroid` · EN `Mobile App Development for iOS and Android`
- **Title / Meta:**
  - AR: `شركة برمجة تطبيقات موبايل في مصر والسعودية | إتقان` / `تطبيقات iOS وAndroid بكود واحد (Flutter أو React Native)، عربية أولاً، مربوطة بنظامك ولوحة التحكم. من الفكرة إلى النشر في المتاجر.`
  - EN: `Mobile App Development Company in Egypt | ETQAN` / `iOS and Android apps from one codebase with Flutter or React Native, Arabic-first and connected to your back office, from idea to store launch.`
- **الأقسام:** إجابة → متى تحتاج تطبيقاً (وموقع/PWA كبديل) → Flutter أم React Native (رابط المقال) → ما يشمله → النشر في المتاجر → الحدود → FAQ → CTA.
- **الإثبات:** Tazakka وHawadeet **بعلامة "خبرة الفريق"**؛ رقم "60,000+" لا يُستخدم إلا بدليل (ملف 01).
- **روابط:** `mobile-app-development-cost-egypt-gulf`، `flutter-vs-react-native`، `build-app-for-gulf-market-saudi-uae-kuwait`.
- **Schema:** `Service` + `FAQPage` + `BreadcrumbList`.

### 4.10 [P3] تطوير SaaS وMVP

- **URL:** `/services/saas-mvp-development` و`/ar/...` (جديدة؛ بعد اكتمال P0–P2).
- **الكلمات:** EN أساسية: `mvp development services` ؛ ثانوية: `mvp development for startups`، `saas development company in saudi arabia`، `custom software product development`. AR: `برمجة منصة SaaS` / `بناء MVP` (لا إشارة Autocomplete؛ النسخة العربية موجّهة للمؤسسين السعوديين ولن تجذب بحثاً كبيراً).
- **H1:** EN `SaaS and MVP Development for Startups` · AR `بناء منصات SaaS ونسخ MVP للشركات الناشئة`
- **Title / Meta:** EN `SaaS & MVP Development Company in Egypt | ETQAN` / `Launch an MVP in focused phases and grow it into a multi-tenant SaaS: subscriptions, billing, roles and per-customer data isolation.` · AR `تطوير منصات SaaS وMVP للشركات الناشئة | إتقان` / `ابدأ بنسخة MVP مركّزة وطوّرها لمنصة SaaS متعددة العملاء: اشتراكات وفوترة وصلاحيات وفصل بيانات كل عميل.`
- **الأقسام:** إجابة → متى تحتاج MVP → النطاق الأدنى → البنية متعددة المستأجرين → الفوترة والاشتراكات → **Etqan Tutor كدراسة حالة SaaS** (قاعدة بيانات لكل أكاديمية، Stripe/PayPal) → الحدود → FAQ → CTA.
- **Schema:** `Service` + `FAQPage` + `BreadcrumbList`.

### 4.11 [P3] UI/UX والهوية (تحديث خفيف)

- **URL:** بلا تغيير. title AR: `تصميم واجهات UI/UX عربية وهوية بصرية | إتقان`؛ EN: `UI/UX Design & Branding for Arabic Products | ETQAN`. H1 AR: `تصميم واجهات وتجربة مستخدم عربية أولاً`. التركيز على RTL وأنظمة التصميم للوحات التحكم (يخدم ERP/CRM)، رابط `arabic-rtl-ux-mistakes`. **الإثبات:** Original Software، موقع إتقان. Schema: `Service` + `FAQPage` + `BreadcrumbList`.

---

## 5. أي المقالات تربط لأي صفحة

المصدر: قائمة المقالات في ملف 03 (live = منشورة، scheduled = مجدولة، draft = مسودة). الرابط من المقالة إلى الصفحة يكون في النص (anchor وصفي) لا في الفوتر فقط.

| الصفحة | المقالات التي تربط إليها (الحالة) |
|---|---|
| **ERP** | `erp-crm-system-cost-small-business` (live)، `what-is-erp-simple-explanation` (draft)، `difference-between-erp-and-crm` (draft)، `ksa-custom-or-ready-erp-for-small-business-in-saudi` (draft)، `ksa-build-your-system-step-by-step-one-unit-at-a-time` (draft)، `start-with-one-module-instead-of-a-huge-system` (draft)، `monthly-stocktake-takes-days-how-to-make-it-easier` (draft)، `link-expenses-and-accounting-to-sales` (draft)، `e-invoicing-egypt-and-custom-business-system` (draft)، `ksa-e-invoicing-fatoorah-small-business-guide` (draft)، `daily-dashboard-numbers-business-owner-should-see` (draft)، `system-permissions-who-sees-what` (draft) |
| **CRM** | `crm-for-small-service-company` (draft)، `ksa-custom-crm-for-service-company` (draft)، `whatsapp-customers-getting-lost-follow-up` (draft)، `quotations-sales-follow-up-in-one-system` (draft)، `scheduling-visits-and-appointments-for-service-company` (draft)، `ai-customer-conversation-summary-inside-crm` (draft)، `difference-between-erp-and-crm` (draft)، `erp-crm-system-cost-small-business` (live) |
| **ربط المتجر والمخزون والواتساب** | `organize-whatsapp-website-sheet-orders` (scheduled)، `store-inventory-not-accurate-causes-and-fix` (scheduled)، `connect-store-inventory-whatsapp-in-one-system` (draft)، `7-signs-your-store-outgrew-spreadsheets` (draft)، `whatsapp-order-status-bot-what-it-does-and-its-limits` (draft)، `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits` (draft)، `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` (draft)، `order-tracking-and-returns-management-for-online-stores` (draft)، `unify-online-and-branch-sales` (draft) |
| **ربط الأنظمة وAPI والأتمتة** | `what-is-api-and-system-integration-simple-explanation` (draft)، `automation-for-small-business-how-to-start` (draft)، `ai-customer-conversation-summary-inside-crm` (draft) |
| **المظلة (برمجة أنظمة مخصصة)** | `how-to-choose-a-software-development-company` (live)، `website-or-mobile-app-or-custom-software` (live)، `prepare-your-requirements-before-contacting-a-software-company` (draft)، `move-data-from-spreadsheets-to-new-system` (draft)، `how-to-train-your-team-on-a-new-system` (draft)، `how-to-know-your-new-system-succeeded` (draft)، `start-with-one-module-instead-of-a-huge-system` (draft) |
| **Etqan Tutor** | `academy-schedule-and-classes-management` (draft)، `teacher-accounts-and-payouts-for-online-academies` (draft)، `academy-subscription-renewal-and-teacher-accounts` (draft)، `student-attendance-and-fee-collection-without-paper` (draft) |
| **الويب** | `website-development-cost-egypt-gulf` (live)، `website-or-mobile-app-or-custom-software` (live)، `arabic-rtl-ux-mistakes` (live) |
| **الموبايل** | `mobile-app-development-cost-egypt-gulf` (live)، `flutter-vs-react-native` (live)، `build-app-for-gulf-market-saudi-uae-kuwait` (live) |
| **UI/UX** | `arabic-rtl-ux-mistakes` (live) |

**قاعدة:** كل مقالة تربط لصفحة خدمة **واحدة** أساسية (أعلى الجدول) + صفحة ثانوية واحدة كحد أقصى، حتى لا تتشتت الإشارة. المقالات المنشورة الآن (live) تُحدَّث روابطها فور نشر صفحات P0.

---

## 6. خطة التنفيذ حسب الأولوية

| الأولوية | العمل | الاعتماديات | التحقق |
|---|---|---|---|
| **P0 (أسبوع 1)** | ملء الحقول العربية (`title_ar`، `short_description_ar`، `long_description_ar`، `features_ar`، `meta_*`) للخدمات الأربع الحالية بنص عربي أصلي | صلاحية الـdashboard | `curl` على `/ar/services/*` يُظهر title وH1 عربيين (ملف 09) |
| **P0 (أسبوع 1–3)** | نشر صفحتي ERP وCRM (EN+AR) + FAQ لكل منهما + redirects من `/services/erp` و`/services/crm` | كتابة المحتوى؛ إمكانية إضافة redirects (كود أو إعداد الاستضافة) | ظهورهما في sitemap؛ 301 صحيح |
| **P0 (أسبوع 2–3)** | إعادة كتابة المظلة `/services/custom-software-development` و`/services`؛ إزالة Agentopia/LMFoundry من "Related work" في صفحات الأنظمة؛ إضافة الخدمات الجديدة لقائمة النموذج | — | قراءة الصفحة الحية |
| **P0** | ربط كروت "What We Do" في الرئيسية بصفحات الخدمات (ملف 09 قسم 10) | تعديل مكوّن | عدد الروابط الداخلة لصفحات ERP/CRM |
| **P1 (أسبوع 3–6)** | صفحة ربط المتجر والمخزون والواتساب؛ صفحة Etqan Tutor (route جديد أو البديل المؤقت) | تأكيد قدرات Etqan Tutor (السناتر الحضورية) | — |
| **P1** | تحديث روابط المقالات المنشورة الست (live) لتشير للصفحات الجديدة؛ جدولة المسودات المرتبطة بـP0 أولاً | — | — |
| **P2 (شهر 2–3)** | صفحة API والأتمتة؛ إعادة كتابة الويب والموبايل؛ أول دراسة حالة ERP/CRM/متجر لعميل حقيقي | إذن عميل | — |
| **P2** | صفحة فرعية "برنامج مخازن وحسابات مخصص" **فقط** إذا توفرت دراسة حالة مخزون | دراسة الحالة | — |
| **P3 (بعد شهر 3)** | صفحة SaaS/MVP؛ تحديث UI/UX؛ مراجعة الحاجة لصفحة "الذكاء الاصطناعي داخل الأنظمة" إذا ظهر طلب في Search Console | بيانات GSC | — |

---

## 7. الأدلة والمصادر

- **قراءة مباشرة (2026-12-20):** https://www.etqanpp.com/services ، https://www.etqanpp.com/ar/services ، https://www.etqanpp.com/services/custom-software-development (441 كلمة)، https://www.etqanpp.com/ar/services/custom-software-development (421، title "Custom Software | ETQAN")، https://www.etqanpp.com/services/web-development (507)، https://www.etqanpp.com/ar/services/mobile-app-development (372، H1 "Mobile Apps")، https://www.etqanpp.com/services/ui-ux-design-branding (362)، https://www.etqanpp.com/projects/etqan-tutor ، https://www.etqanpp.com/projects/ds-mate ، https://www.etqanpp.com/projects/original-software ، https://www.etqanpp.com/about . عدد الكلمات للمحتوى داخل `main` بعد حذف header/nav/footer، ويشمل نص النموذج، فهو تقريبي.
- **ملفات المشروع:** `02-COMPLETE-WEBSITE-INVENTORY.csv` (titles وmeta وschema)، `03-EXISTING-CONTENT-AUDIT.csv` (المقالات وحالاتها)، `04-KEYWORD-RESEARCH.csv` (496 عبارة)، `07-GEO-AEO-VISIBILITY.md` (درجات الاقتباس 32–35 ونموذج صفحة ERP)، `09-TECHNICAL-SEO-AUDIT.md` (الحقول العربية الفارغة، `/services/erp` = 404، الـFAQ API = 0).
- **فحوص Autocomplete السريعة:** موثقة بالعبارات في `01-COMPANY-AND-MARKET-ANALYSIS.md` القسم 10.
- **إرشاد Google حول FAQ rich results:** مذكور في ملف 09 القسم 11 (منذ أغسطس 2023).

## 8. درجة الثقة

| البند | الثقة |
|---|---|
| تقييم الصفحات الأربع الحالية | **عالية** (قراءة حية + ملفا 02 و09) |
| قرارات الدمج (API+الأتمتة، الويب+تطبيقات الويب، AI كقسم) | **متوسطة–عالية** (مبنية على تداخل النية والنطاقات المتصدرة في ملف 04) |
| فصل ERP عن CRM | **متوسطة–عالية** (نطاقات متصدرة مختلفة؛ لم نُجرِ مقارنة SERP كاملة لكل عبارة) |
| ترتيب الأولويات | **متوسطة** (أحجام البحث غير معروفة؛ قد يتغير الترتيب بعد Keyword Planner) |
| الكلمات المشروطة للسناتر | **منخفضة** حتى يؤكد الفريق قدرات المنتج |

## 9. الافتراضات

1. الخدمات الجديدة يمكن إنشاؤها من الـdashboard بنفس قالب `/services/[slug]` (ملف 09 يذكر أن الـsitemap يضيفها تلقائياً)، أما `/products/*` فيحتاج route جديداً.
2. القالب الحالي يمكن توسيعه بأقسام `long_description` وFAQ (الصفحة تستدعي `getFaqs(slug)` أصلاً حسب ملف 09).
3. صاحب العمل يملك قدرة فعلية على بناء ERP وCRM وتكاملات سلة/زد/واتساب كما وصفها، رغم غياب دراسات حالة منشورة.
4. Redirects ممكنة في Next.js (`next.config`) أو على مستوى الاستضافة.

## 10. الحدود

- لا أحجام بحث ولا صعوبة ولا CPC (كلها معلّقة في ملف 04). لا ترتيب حالي ولا بيانات Search Console.
- ملفا 05 (العناقيد) و06 (المنافسين) لم يكونا متاحين؛ قد يغيّران تفاصيل الكلمات الثانوية.
- Autocomplete لم يختلف بين `gl=eg` و`gl=sa` في فحوصنا، فتقسيم AR-EG/AR-SA يعتمد على صياغة العبارة ووسم `market` في ملف 04.
- النصوص المقترحة (titles وmeta وH1) مسودات؛ أطوالها تقريبية وتحتاج قياساً في أداة SERP preview قبل النشر.

## 11. الخطوات التالية

1. **صاحب العمل:** اعتماد البنية في القسم 0، وتأكيد: قدرات Etqan Tutor للسناتر الحضورية، أي ربط فعلي مع ETA أو ZATCA، إمكانية نشر عميل واحد على الأقل، ومكان صفحة Etqan Tutor (الدومين الرئيسي أم subdomain)، وهل ينطبق قيد "لا أرقام أسعار" على حاسبة التكلفة ومقالات التكلفة.
2. **SEO:** سحب أحجام Keyword Planner للعبارات الأساسية في القسم 4 (مصر والسعودية) ومراجعة الأولويات؛ مطابقة الكلمات مع ملف 05 حين يصدر.
3. **محتوى:** كتابة صفحتي ERP وCRM بالعربية أولاً (1,000–1,600 كلمة + 6–8 أسئلة)، ثم الإنجليزية، وفق المخطط في 4.1 و4.2.
4. **تقني:** إضافة redirects `/services/erp` و`/services/crm`، وتصحيح `Service` schema في العربية، وإضافة الخدمات الجديدة لنموذج التواصل.
5. **قياس:** بعد النشر بـ4 أسابيع، فحص Search Console للصفحات الجديدة (impressions حسب الاستعلام)، وإعادة اختبارات ملف 07 في 2027-01-20.
