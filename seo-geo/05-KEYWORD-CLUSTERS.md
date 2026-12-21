# 05 — مجموعات الكلمات المفتاحية (Keyword Clusters)

- **تاريخ البيانات:** 2026-12-20
- **المصدر الأساسي:** `04-KEYWORD-RESEARCH.csv` (496 عبارة مكتشفة فعلاً، 360 عربي و136 إنجليزي)
- **السوق:** مصر أولاً، ثم السعودية/الخليج (حتى 50/50)
- **التموضع المعتمد:** شركة برمجيات مصرية متخصصة في أنظمة الإدارة والعملاء (ERP/CRM) والربط والأتمتة. الذكاء الاصطناعي ميزة داخل النظام، وليس عنوان الشركة.

## طريقة التجميع

جمعنا العبارات حسب **نية الباحث** وحسب **تشابه نتائج البحث** (لو نتيجتين بيظهر فيهم نفس نوع الصفحات، يبقوا في مجموعة واحدة وصفحة واحدة تخدمهم). ما فيش أرقام بحث ولا صعوبة: كل الأعمدة دي "pending Keyword Planner". قوة الطلب وصفية ومبنية على اقتراحات جوجل التلقائية (Autocomplete) وعدد الصيغ اللي ظهرت.

مقياس الأولوية = قيمة العميل المحتمل (1-5) × إمكانية الترتيب (1-5)، والاتنين موجودين لكل عبارة في الـ CSV.

## ملخص المجموعات حسب الأولوية

| # | المجموعة | السوق | النية | الصفحة الأساسية (Pillar) | الحالة | الأولوية |
|---|---|---|---|---|---|---|
| C1 | سيستم لشركتك (لغة "سيستم/اوردرات") | eg | solution-aware / transactional | صفحة هبوط جديدة: "عايز سيستم لشركتك؟" | **فجوة** | عالية جداً |
| C2 | أسعار واختيار ERP/CRM في مصر | eg | commercial investigation / vendor-selection | مقال حي: `erp-crm-system-cost-small-business` + صفحة خدمة ERP/CRM جديدة | جزئي | عالية جداً |
| C7 | برنامج إدارة سنتر / أكاديمية (Etqan Tutor) | eg (+sa) | solution-aware | صفحة منتج Etqan Tutor بالعربي | **فجوة** (المشروع موجود في /projects فقط) | عالية جداً |
| C5 | ربط واتساب بالسيستم | eg + sa | solution-aware | صفحة خدمة جديدة: "ربط واتساب بالسيستم" | **فجوة** | عالية |
| C6 | مخزون المتجر والربط (شوبيفاي / سلة / زد) | eg + sa | problem-aware / solution-aware | مقال `connect-store-inventory-whatsapp-in-one-system` (مسودة) + قسم داخل خدمة الربط | مسودات | عالية |
| C4 | متابعة العملاء / CRM مخصص | eg + sa | problem-aware | مسودة `crm-for-small-service-company` | مسودات | عالية |
| C10 | تكلفة التطوير | eg (+sa) | commercial investigation | مقالات حية: `mobile-app-development-cost-egypt-gulf`، `website-development-cost-egypt-gulf` | موجود | متوسطة-عالية |
| C9 | شركة برمجة في السعودية | sa | vendor-selection | صفحة هبوط السعودية (جديدة) + مقال حي `build-app-for-gulf-market-saudi-uae-kuwait` | جزئي | متوسطة |
| C3 | شرح ERP/CRM | eg | informational | مسودات `what-is-erp-simple-explanation`، `difference-between-erp-and-crm` | مسودات | متوسطة |
| C8 | شركة برمجة في مصر | eg | vendor-selection | صفحة الرئيسية العربية + مقال حي `how-to-choose-a-software-development-company` + الأدلة | جزئي | متوسطة (الكسب من الأدلة لا الترتيب) |
| C11 | أتمتة الشغل | eg | solution-aware | مسودة `automation-for-small-business-how-to-start` | مسودة | متوسطة |
| C12 | الفاتورة الإلكترونية | eg + sa | informational | مسودات `e-invoicing-egypt-…`، `ksa-e-invoicing-fatoorah-…` | مسودات | منخفضة-متوسطة |
| C15 | قطاعات شركات الخدمات | eg | solution-aware | مسودات `scheduling-visits-…`، `quotations-sales-follow-up-…` | مسودات | منخفضة-متوسطة |
| C13 | MVP / SaaS (إنجليزي) | intl + sa | transactional | صفحة خدمة MVP & SaaS (جديدة) | **فجوة** | منخفضة الآن |
| C14 | عبارات "ذكاء اصطناعي" العامة | eg + sa | mixed | لا صفحة مستقلة؛ قسم "ميزات ذكية" داخل الخدمات | قرار: لا نستهدفها | منخفضة |

---

## C1 — "سيستم لشركتك" (أعلى فرصة غير مخدومة)

- **العبارات الأساسية:** عمل سيستم لشركة، ازاي اعمل سيستم لشركة، سيستم اوردرات، سيستم تسجيل اوردرات، برنامج اوردرات، برنامج تسجيل اوردرات، عمل سيستم مخازن، تصميم نظام مخازن، سيستم مبيعات اونلاين، برنامج ادارة شركات، برنامج ادارة شركات الشحن والتوصيل، برنامج للشركات الصغيرة.
- **الدليل:** كلها ظهرت في الاقتراحات التلقائية بصيغة مصرية ("ازاي"، "سيستم"، "اوردرات"). المنافسين اللي قرينا صفحاتهم (Jad Digital، DEXEF، دفترة) بيكتبوا "نظام/برنامج"، ومحدش منهم بيستخدم لغة "سيستم" و"اوردرات" اللي صاحب البيزنس المصري بيكتبها.
- **الصفحة الأساسية:** صفحة هبوط عربية: "عايز سيستم لشركتك؟" — المشكلة، إيه اللي بيتعمل في المرحلة الأولى، نطاق سعري بالجنيه، مدة، أمثلة، زرار واتساب.
- **الصفحات الداعمة (مسودات موجودة):** `organize-whatsapp-website-sheet-orders`، `7-signs-your-store-outgrew-spreadsheets`، `start-with-one-module-instead-of-a-huge-system`، `prepare-your-requirements-before-contacting-a-software-company`، `move-data-from-spreadsheets-to-new-system`، `ksa-build-your-system-step-by-step-one-unit-at-a-time` (نسخة السعودية).
- **صفحة خدمة مرتبطة:** `/ar/services/custom-software-development`.
- **تحذير:** "عمل برنامج بالذكاء الاصطناعي" و"تصميم برنامج بالذكاء الاصطناعي" نية "اعملها بنفسك"، فما نستهدفهاش كعميل. ممكن مقال واحد: "ليه السيستم اللي اتعمل بأداة ذكاء اصطناعي بيقف أول ما الشغل يكبر".

## C2 — أسعار واختيار ERP/CRM في مصر

- **العبارات:** سعر برنامج crm في مصر، erp system price in egypt، تكلفة نظام erp، سعر erp، سعر برنامج erp، افضل برنامج erp في مصر، شركات erp في مصر، افضل شركات crm في مصر، شركات crm في مصر، crm egypt، erp system egypt، تكلفة سيستم اودو، سعر برنامج odoo في مصر، بديل اودو.
- **تشابه النتائج:** نتائج البحث فيها أدلة (Clutch/GoodFirms) وشركاء أودو ومقالات تكلفة عالمية بالدولار. **ما لقيناش صفحة واحدة فيها أسعار بالجنيه المصري لنظام مخصص.** دي فجوة محتوى واضحة.
- **الصفحة الأساسية:** المقال الحي `erp-crm-system-cost-small-business` (يتحدث بنطاقات بالجنيه + "إيه اللي بيرفع السعر").
- **صفحات جديدة مطلوبة:**
  1. صفحة خدمة **"تطوير نظام ERP/CRM مخصص"** (مش موجودة حالياً، الخدمات الحالية: ويب، موبايل، برمجيات مخصصة، UI/UX).
  2. صفحة مقارنة: **"نظام مخصص ولا أودو ولا برنامج جاهز؟ (للشركات الصغيرة في مصر)"** تذكر أودو ودفترة بإنصاف.
- **مسودات مرتبطة:** `difference-between-erp-and-crm`، `ksa-custom-or-ready-erp-for-small-business-in-saudi` (نسخة السعودية).
- **ملاحظة:** عبارات "شريك أودو" (odoo partner egypt، اودو بارتنر مصر) نية تنقّل لشركاء أودو. إتقان مش شريك، فما نستهدفهاش.

## C3 — شرح ERP/CRM (أعلى القمع)

- **العبارات:** الفرق بين erp و crm، ايه هو erp، ايه هو سيستم erp، ما هو crm، ايه هو سيستم crm، كيف يعمل erp، شكل برنامج erp، واجهة برنامج erp، ازاي اعمل crm.
- **الصفحات:** المسودات `what-is-erp-simple-explanation`، `difference-between-erp-and-crm`، `system-permissions-who-sees-what`.
- **ملاحظة:** "شكل برنامج erp" و"واجهة برنامج erp" معناها إن الناس عايزة تشوف شاشات. نحط لقطات شاشة حقيقية من مشاريع إتقان (بعد إخفاء البيانات). ده كمان بيساعد في الظهور في إجابات الذكاء الاصطناعي.

## C4 — متابعة العملاء / CRM مخصص

- **العبارات:** برنامج متابعة العملاء، برنامج ادارة العملاء، برنامج ادارة العملاء crm، نظام crm عربي، برنامج crm عربي، تكلفة crm، custom crm saudi arabia، custom crm development.
- **النتائج:** بيسيطر عليها SaaS عالمي (Zoho/Bigin، ClickUp، SleekFlow) ومقالات وكالات أجنبية بعربي مترجم. ما فيش نتيجة مصرية.
- **الصفحات:** المسودات `crm-for-small-service-company`، `whatsapp-customers-getting-lost-follow-up`، `quotations-sales-follow-up-in-one-system`، `ksa-custom-crm-for-service-company`، `ai-customer-conversation-summary-inside-crm` (الذكاء الاصطناعي كميزة).
- **صفحة الخدمة:** نفس صفحة ERP/CRM الجديدة في C2.

## C5 — ربط واتساب بالسيستم

- **العبارات:** واتساب api في مصر، واتساب api السعودية، واتساب بزنس api، whatsapp business api pricing egypt، whatsapp crm integration، crm واتساب، واتساب crm، اتمتة واتساب، رد آلي واتساب أعمال، ربط واتساب بالذكاء الاصطناعي.
- **النتائج:** كلها مدونات مزودي واتساب (LetsBot، ChatDaddy، FreJun، Infobip، SleekFlow، Wati) وتطبيقات متجر سلة. **ما فيش شركة مصرية بتقدم "اربط واتساب بنظامك أنت".**
- **الصفحة الأساسية:** صفحة خدمة جديدة **"ربط واتساب بالسيستم"**: ربط مع الأوردرات/المخزون/CRM، رسائل حالة الطلب، تحويل للموظف، تكلفة الرسائل (نشرح نموذج تسعير Meta بدون أرقام مخترعة).
- **مسودات مرتبطة:** `whatsapp-order-status-bot-what-it-does-and-its-limits`، `connect-store-inventory-whatsapp-in-one-system`، `ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits`.
- **استبعاد:** "ربط واتساب" لوحدها نية استهلاكية (ربط جهازين)، ونستخدمها كـ negative في الإعلانات.

## C6 — مخزون المتجر والربط

- **مصر:** ربط المخزون بالمبيعات والمشتريات، برنامج مخزون، سيستم مخازن ومبيعات، ربط شوبيفاي، ربط كاشير شوبيفاي، برنامج متجر الكتروني.
- **السعودية:** ربط سلة مع مخازن، ربط مخازن مع زد، ربط زد مع اودو، ربط سلة مع دفترة، salla integration، zid integration، ربط المتجر بشركات الشحن.
- **النتائج:** مراكز مساعدة سلة وزد، ومدونات قيود ودفترة، ومقارنات (almaal.org). المنافس الحقيقي هنا تطبيقات جاهزة في متجر تطبيقات سلة.
- **الصفحات:** المسودات `store-inventory-not-accurate-causes-and-fix`، `unify-online-and-branch-sales`، `order-tracking-and-returns-management-for-online-stores`، `monthly-stocktake-takes-days-how-to-make-it-easier`، `link-expenses-and-accounting-to-sales`، `ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom`.
- **الزاوية:** "التطبيق الجاهز يكفيك إمتى، والنظام المخصص تحتاجه إمتى" (تعدد قنوات وفروع ومخازن).

## C7 — برنامج إدارة سنتر / أكاديمية (Etqan Tutor)

- **العبارات:** برنامج إدارة سنتر دروس، برنامج سنتر دروس، سيستم سنتر دروس، سيستم سنتر تعليمي، برنامج إدارة السناتر التعليمية، برنامج سناتر مصر، برنامج حضور وغياب الطلاب، برنامج تسجيل حضور الطلاب بالباركود، برنامج ادارة اشتراكات، برنامج لإدارة حلقات تحفيظ القرآن الكريم، برمجة منصة تعليمية، تكلفة منصة تعليمية، انشاء منصة تعليمية في مصر.
- **النتائج:** ضعيفة: صفحة واحدة من دفترة + أعمال مستقلين على مستقل + GitHub. وعبارات أكاديميات القرآن ما فيهاش غير طلبات مشاريع على مستقل، **ومفيش ولا منتج.** الطلب موجود والعرض شبه معدوم.
- **الصفحة الأساسية:** صفحة منتج عربية **"Etqan Tutor — برنامج إدارة السنتر والأكاديمية"**: الجداول، الاشتراكات، حسابات المدرسين، الحضور، المصروفات، طلب عرض تجريبي، والأسعار لو اتقرر نعرضها. حالياً موجود بس صفحة مشروع إنجليزي `/projects/etqan-tutor` و`/projects/qalamy-academy`.
- **مسودات مرتبطة:** `academy-schedule-and-classes-management`، `teacher-accounts-and-payouts-for-online-academies`، `student-attendance-and-fee-collection-without-paper`، `academy-subscription-renewal-and-teacher-accounts`.
- **صفحة فرعية مقترحة:** "برنامج إدارة أكاديمية قرآن أونلاين" (قلمي كدراسة حالة حقيقية).

## C8 — شركة برمجة في مصر

- **العبارات:** شركة برمجة في مصر، افضل شركة برمجة في مصر، شركات برمجة في القاهرة، شركة برمجة في مدينة نصر، software company in egypt، software house egypt، best software house in egypt، custom software development company egypt.
- **النتائج:** العربي = دليل Yellow Pages مصر فقط. الإنجليزي = Clutch وGoodFirms وTechBehemoths. **الطريق هنا إن إتقان يكون موجود جوه الأدلة دي، مش إنه يحاول يطلع فوقها.**
- **الصفحات:** الرئيسية العربية `/ar`، المقال الحي `how-to-choose-a-software-development-company`، صفحة Google Business Profile (6 أكتوبر/الجيزة).
- **عبارات المحافظات** (المنصورة، طنطا، بني سويف...): ما نعملش ليها صفحات مدن مزيفة. نذكر "نخدم كل مصر عن بعد" في صفحة واحدة.

## C9 — شركة برمجة في السعودية

- **العبارات:** شركة تطوير برمجيات في السعودية، شركة برمجة في الرياض، افضل شركة برمجة في الرياض، شركة برمجة جدة، شركات erp في السعودية، custom crm saudi arabia، software company in saudi arabia، mvp development company saudi arabia.
- **النتائج:** وكالات أجنبية عندها مواقع عربي كبيرة (Creole Studios، PerfectionGeeks، Appinventiv، ScienceSoft)، وشركات محلية (أوريجامي، Trust Soft، Beetech) وشركاء أودو. أوريجامي بالذات عنده مقال أسعار بالريال حديث.
- **الصفحات:** صفحة هبوط السعودية (جديدة) بلغة "منشأة / نظام / منصة"، المقال الحي `build-app-for-gulf-market-saudi-uae-kuwait`، ومسودات `ksa-*` الست.
- **قيد:** من غير عنوان أو سجل تجاري سعودي، نتائج "قريب مني/الخريطة" مش متاحة. نكسب بالمحتوى والأدلة (Clutch/sa).

## C10 — تكلفة التطوير

- **العبارات:** تكلفة برمجة تطبيق، سعر عمل تطبيق في مصر، تكلفة تطبيق، سعر عمل موقع الكتروني، mobile app development cost in saudi arabia.
- **النتائج:** أدلة تكلفة خليجية وعالمية بالدولار والريال. **ما فيش صفحة مصرية بأسعار بالجنيه.**
- **الصفحات الحية:** `mobile-app-development-cost-egypt-gulf`، `website-development-cost-egypt-gulf`، `website-or-mobile-app-or-custom-software`، `flutter-vs-react-native`، `arabic-rtl-ux-mistakes`.
- **إجراء:** نضيف قسم "سعر عمل تطبيق في مصر" بعنوان H2 صريح.

## C11 — الأتمتة

- **العبارات:** اتمتة خدمة العملاء، أتمتة العمليات الإدارية، أتمتة الشركات، اتمتة الاعمال، business process automation services saudi arabia.
- **المسودات:** `automation-for-small-business-how-to-start`، `daily-dashboard-numbers-business-owner-should-see`، `how-to-know-your-new-system-succeeded`، `how-to-train-your-team-on-a-new-system`.
- **ملاحظة:** كلمة "أتمتة" لوحدها نتائجها أكاديمية وصناعية. نستخدمها دايماً مع كلمة تحدد المعنى (خدمة العملاء، الشركات الصغيرة، الأوردرات).

## C12 — الفاتورة الإلكترونية

- **مصر:** الفاتورة الالكترونية مصر، الفاتورة الالكترونية مصلحة الضرائب، برنامج فاتورة الكترونية.
- **السعودية:** الفوترة الالكترونية المرحلة الثانية، الفاتورة الالكترونية زاتكا، zatca e-invoicing phase 2.
- **الواقع:** المواقع الحكومية وبرامج المحاسبة بتسيطر. زاوية إتقان: "ربط النظام المخصص بمنظومة الفاتورة"، مش دليل امتثال.
- **المسودات:** `e-invoicing-egypt-and-custom-business-system`، `ksa-e-invoicing-fatoorah-small-business-guide`.

## C13 — MVP / SaaS (إنجليزي)

- mvp development services for startups، mvp development company saudi arabia، saas development company in saudi arabia، custom software product development.
- **فجوة:** ما فيش صفحة خدمة MVP. المؤسسين بيبحثوا بالإنجليزي، والنتائج كلها وكالات هندية عندها صفحات لكل مدينة. نأجلها لبعد C1/C2/C5/C7.

## C14 — عبارات "ذكاء اصطناعي" العامة (قرار: لا نستهدفها)

- شركة حلول ذكاء اصطناعي، شركات الذكاء الاصطناعي في مصر، ai development company، ai integration services.
- النتائج أخبار وأسهم ودراسات جدوى ووكالات عالمية، والباحثين أغلبهم مستثمرين أو طلاب أو بيدوروا على شغل. ده بيأكد قرار ١٧ ديسمبر: الذكاء الاصطناعي ميزة جوه النظام.

## C15 — قطاعات شركات الخدمات

- برنامج ادارة مكتب محاماة، برنامج ادارة صالونات، برنامج ادارة ورش صيانة السيارات، برنامج إدارة توصيل الطلبات، برنامج تحصيل الاقساط، برنامج حجز مواعيد.
- كل قطاع فيه SaaS جاهز. نستخدمها كأمثلة استخدام داخل صفحة CRM، ومش هنعمل صفحات هبوط ليها لحد ما يبقى عندنا دراسة حالة حقيقية في القطاع.
- **المسودات:** `scheduling-visits-and-appointments-for-service-company`، `quotations-sales-follow-up-in-one-system`.

---

## ربط المسودات الـ 36 بالمجموعات

| المجموعة | المسودات |
|---|---|
| C1 | organize-whatsapp-website-sheet-orders، 7-signs-your-store-outgrew-spreadsheets، start-with-one-module-instead-of-a-huge-system، prepare-your-requirements-before-contacting-a-software-company، move-data-from-spreadsheets-to-new-system، ksa-build-your-system-step-by-step-one-unit-at-a-time |
| C2/C3 | what-is-erp-simple-explanation، difference-between-erp-and-crm، system-permissions-who-sees-what، ksa-custom-or-ready-erp-for-small-business-in-saudi |
| C4 | crm-for-small-service-company، whatsapp-customers-getting-lost-follow-up، quotations-sales-follow-up-in-one-system، ksa-custom-crm-for-service-company، ai-customer-conversation-summary-inside-crm |
| C5 | whatsapp-order-status-bot-what-it-does-and-its-limits، ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits، what-is-api-and-system-integration-simple-explanation |
| C6 | store-inventory-not-accurate-causes-and-fix، connect-store-inventory-whatsapp-in-one-system، unify-online-and-branch-sales، order-tracking-and-returns-management-for-online-stores، monthly-stocktake-takes-days-how-to-make-it-easier، link-expenses-and-accounting-to-sales، ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom |
| C7 | academy-schedule-and-classes-management، teacher-accounts-and-payouts-for-online-academies، student-attendance-and-fee-collection-without-paper، academy-subscription-renewal-and-teacher-accounts |
| C11 | automation-for-small-business-how-to-start، daily-dashboard-numbers-business-owner-should-see، how-to-know-your-new-system-succeeded، how-to-train-your-team-on-a-new-system |
| C12 | e-invoicing-egypt-and-custom-business-system، ksa-e-invoicing-fatoorah-small-business-guide |
| C15 | scheduling-visits-and-appointments-for-service-company |

## الفجوات (صفحات ناقصة)

1. **صفحة خدمة ERP/CRM مخصص** (عربي + إنجليزي). مش موجودة، ودي أكبر فجوة مقارنة بالتموضع الجديد.
2. **صفحة خدمة "ربط واتساب بالسيستم"**.
3. **صفحة منتج Etqan Tutor بالعربي** مستهدفة "برنامج إدارة سنتر/أكاديمية".
4. **صفحة هبوط "عايز سيستم لشركتك؟"** بلغة مصرية.
5. **صفحة هبوط السعودية** بلغة "منشأة/نظام".
6. **صفحة مقارنة:** نظام مخصص مقابل أودو/دفترة.
7. **دراسة حالة ERP/CRM أو ربط.** المشاريع الحالية في `/projects` أغلبها منتجات ذكاء اصطناعي وتعليم وتطبيقات، وما فيهاش نظام إدارة لشركة.
8. **تعارض في الرسالة:** عنوان H1 في الصفحة الرئيسية الحية هو "AI Products. Production Systems."، وده عكس التموضع المعتمد.

## الثقة والافتراضات والقيود

- **الثقة:** متوسطة في وجود الطلب ونوع النية. منخفضة في حجم الطلب (ما فيش أرقام).
- **اقتراحات جوجل:** اتجمعت من خادم خارج مصر والسعودية. معامل `gl=eg/sa` غيّر النتائج في 21 من 72 عبارة بس في الجولة التانية، يعني الاقتراحات بتعتمد أكتر على مكان الـ IP. علشان كده عمود market مبني على **صياغة العبارة** (اسم مدينة، لهجة)، مش على الـ gl.
- **نتائج البحث:** من أداة بحث غير مثبتة على مصر أو السعودية، فاعتبرها تقريبية. ما ظهرتش فيها إعلانات ولا الخريطة ولا "أسئلة يطرحها الآخرون"، ولا ملخص AI، فما نقدرش نحكم على وجودهم.
- اتفحص بشكل مباشر حوالي 25 عبارة رئيسية بس. باقي العبارات واخدة "نتيجة رأس المجموعة (تقريبي)".

## الخطوات التالية

1. نطلع أرقام الحجم والتكلفة من Google Keyword Planner (مصر ثم السعودية) للمجموعات C1 وC2 وC5 وC7 أولاً.
2. نفحص النتائج من IP مصري (أو بـ VPN) لأعلى 20 عبارة، ونسجل الإعلانات والخريطة وPAA وملخص AI.
3. نبني صفحات الفجوات بالترتيب ده: ERP/CRM، ثم Etqan Tutor، ثم "سيستم لشركتك"، ثم واتساب.
4. نربط Search Console بعد النشر ونراجع العبارات الفعلية بعد 6-8 أسابيع.
