# خريطة ربط المقالات بمشاريع إتقان

- **التاريخ:** 2026-12-21
- **الهدف:** كل مقال الموضوع بتاعه قريب فعلًا من مشروع حقيقي يكسب جملة إثبات واحدة فيها لينك لصفحة المشروع، بالعربي في `body_ar` وبالإنجليزي في `body`. كده القارئ ومحركات الـAI يربطوا الموضوع بشغل حقيقي إتقان عملته.
- **الحالة:** ملفات بس. محدش لمس الموقع ولا الـAPI ولا الـdashboard.
- **الملفات:**
  - `patches-articles-proof.json`: فيه 40 patch، 2 لكل مقال (عربي وإنجليزي) في 20 مقال.
  - `faqs-projects.json`: فيه 3 أسئلة شائعة جديدة.
  - `validate_patches.py`: سكريبت تحقق، بيقرا بس وما بيكتبش.

## المصادر والقواعد اللي اتبعناها

- كل معلومة جاية من `/api/projects/<slug>/` على الموقع الحي، ومفيش أي رقم أو عميل أو نتيجة متألفة.
- المشاريع اللي `ownership: team` (Tazakka وHawadeet وTeslla Study وAgentopia) اتكتبت بصيغة «بناها مؤسسنا / فريقنا»، ومع Tazakka وHawadeet اتكتب صراحة «قبل تأسيس إتقان». المشاريع اللي `ownership: etqan` (Etqan Tutor وQalamy وOriginal Software) اتكتبت بصيغة «بنيناه».
- ممنوع نذكر ds-mate أو ds-mate-tutorial أو islamportfolio، والسكريبت بيرفضهم.
- مفيش شرطة طويلة، ولا أسعار، ولا «أفضل/best»، ولا demo، ولا أي كلام إن الكود ملك العميل.
- اللهجة ماشية مع المقال: المقالات المصرية بالعامية المصرية، والمقالات المنشورة بالفصحى، ومقالات السعودية باللهجة الخليجية.
- اللينك بنفس لغة الحقل: `/ar/projects/...` في `body_ar` و`/projects/...` في `body`.
- AI بيتذكر بس في مقال الـAI، وعلى إنه قدرة جوه النظام (Agentopia: شغل الـAI بيتراجع قبل ما يتحسب).

## المقالات اللي اتربطت (20)

### منشورة: اتقارنت بالنص الحي على الـAPI

| المقال | المشروع | مكان الإضافة | ليه |
|---|---|---|---|
| organize-whatsapp-website-sheet-orders | Original Software | قبل الـCTA في الخلاصة | المقال عن جمع الأوردرات في مكان واحد، والمتجر بيدير الدفع والتسليم من لوحة تحكم واحدة |
| website-or-mobile-app-or-custom-software | Etqan Tutor | آخر فقرة PWA في قسم 4 | Etqan Tutor بيشتغل على الويب وبيتثبت على الموبايل والكمبيوتر من غير متجر تطبيقات، وده بالظبط «الحل الوسط» اللي المقال بيشرحه |
| build-app-for-gulf-market-saudi-uae-kuwait | Original Software | قبل فقرة الحاسبة في الخاتمة | المقال عن تكييف اللغة ووسائل الدفع مع السوق، والمتجر عربي أولًا مع إنجليزي وكردي ودفع محلي (Zain Cash وFIB). اتكتب صراحة إنه في العراق مش في الخليج |
| erp-crm-system-cost-small-business | Etqan Tutor | قبل فقرة «الخطوات التالية» | مثال على نظام أعمال كامل: اشتراكات وحضور وفواتير ورواتب في منصة واحدة |
| website-development-cost-egypt-gulf | Teslla Study | جوه فقرة الخاتمة قبل «فريق يبني مواقع عربية وثنائية اللغة» | المقال فيه أصلًا Original Software، فضفنا مثال موقع ثنائي اللغة (عربي/إنجليزي) يدعم الاتجاهين |
| mobile-app-development-cost-egypt-gulf | Hawadeet + Tazakka | قبل لينك صفحة خدمة الموبايل | مقال تكلفة الموبايل ما كانش فيه أي إثبات. التطبيقين React Native ومنشورين على المتاجر، مع «قبل تأسيس إتقان» |
| flutter-vs-react-native | Hawadeet | لينك على الاسم الموجود أصلًا | Hawadeet كان مذكور من غير لينك، فبقى لينك بس من غير إضافة نص |

### مش منشورة (مجدولة أو مسودة): `verify_live: true`

الـ`old` فيها هو أول جزء من جملة الـCTA في الخلاصة لحد `[تتواصل مع إتقان]` أو `[get in touch with Etqan]`، وجملة الإثبات بتتحط فقرة لوحدها قبلها. اخترنا الجزء ده لأنه قصير وغالبًا ما اتغيرش، ومن غير الـURL علشان لو اللينك اتغير لـ`/ar/contact` الـpatch يفضل شغال.

| المقال | المشروع | ليه |
|---|---|---|
| 7-signs-your-store-outgrew-spreadsheets | Original Software | متجر بيتدار كله من لوحة تحكم واحدة لما الشغل يكبر |
| what-is-erp-simple-explanation | Etqan Tutor | مثال بسيط لـ«نظام واحد بيجمع شغل الأقسام» |
| academy-schedule-and-classes-management | Etqan Tutor + Qalamy | الاشتراك بيولّد الحصص والحضور بيتسجل، وفيه أكاديمية حقيقية شغالة عليه |
| what-is-api-and-system-integration-simple-explanation | Original Software | ربط الدفع المحلي (Zain Cash وFIB وفيزا وماستركارد) مثال ملموس على الربط |
| teacher-accounts-and-payouts-for-online-academies | Etqan Tutor | رواتب المدرسين وحضورهم وبوابة المدرس |
| difference-between-erp-and-crm | Etqan Tutor | بيوضح الجانبين: جوه الأكاديمية (حضور ورواتب) ومع الأسر (فواتير وتقارير) |
| student-attendance-and-fee-collection-without-paper | Etqan Tutor + Qalamy | الحضور وفواتير الأسر في مكان واحد |
| system-permissions-who-sees-what | Etqan Tutor | أربع بوابات منفصلة: الإدارة والمدرس وولي الأمر والطالب |
| connect-store-inventory-whatsapp-in-one-system | Original Software | جانب المتجر بس (دفع محلي وتسليم رقمي ولوحة تحكم). ما ادعيناش إن فيه ربط واتساب أو مخزون |
| academy-subscription-renewal-and-teacher-accounts | Etqan Tutor | الاشتراك بيولّد الحصص، والرواتب والفواتير في نفس النظام |
| ai-customer-conversation-summary-inside-crm | Agentopia | نفس مبدأ المقال: الـAI مساعد، وشغله بيتراجع قبل ما يتحسب |
| automation-for-small-business-how-to-start | Etqan Tutor | مثال أتمتة بسيط: الحصص بتتولد من الاشتراك من غير ما حد يكتبها |
| ksa-custom-or-ready-erp-for-small-business-in-saudi | Etqan Tutor | إتقان عندها الطريقين: منتج جاهز للأكاديميات وأنظمة مخصصة |

## المقالات اللي ما اتربطتش (24) وليه

| المقال | السبب |
|---|---|
| how-to-choose-a-software-development-company | فيه أصلًا لينكات لـOriginal Software وTazakka |
| arabic-rtl-ux-mistakes | خاتمته فيها أصلًا Original Software وهو المثال المناسب |
| store-inventory-not-accurate-causes-and-fix | مفيش مشروع مسموح فيه مخزون فعلي متعدد القنوات (Original Software تراخيص رقمية) |
| whatsapp-order-status-bot-what-it-does-and-its-limits | مفيش مشروع فيه بوت واتساب |
| ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits | نفس السبب |
| quotations-sales-follow-up-in-one-system | مفيش مشروع CRM أو عروض أسعار مسموح نذكره |
| crm-for-small-service-company | نفس السبب |
| ksa-custom-crm-for-service-company | نفس السبب |
| whatsapp-customers-getting-lost-follow-up | نفس السبب |
| scheduling-visits-and-appointments-for-service-company | جدولة زيارات ميدانية لشركة خدمات، وحصص الأكاديمية مش نفس الحالة |
| order-tracking-and-returns-management-for-online-stores | مفيش معلومة منشورة عن المرتجعات أو حالات الأوردر في Original Software |
| unify-online-and-branch-sales | مفيش مشروع فيه فروع |
| monthly-stocktake-takes-days-how-to-make-it-easier | مفيش مشروع جرد |
| link-expenses-and-accounting-to-sales | مفيش مشروع محاسبة أو مصروفات |
| e-invoicing-egypt-and-custom-business-system | فواتير الأسر في Etqan Tutor مش فاتورة إلكترونية حكومية، والربط هيلخبط القارئ |
| ksa-e-invoicing-fatoorah-small-business-guide | نفس السبب |
| ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom | مفيش مشروع مربوط بسلة أو زد |
| daily-dashboard-numbers-business-owner-should-see | مفيش معلومة منشورة عن مؤشرات أو داشبورد أرقام في أي مشروع |
| how-to-know-your-new-system-succeeded | مفيش نتائج قبل وبعد منشورة لأي نظام، ومينفعش نخترع |
| prepare-your-requirements-before-contacting-a-software-company | مقال عام عن التحضير، ومفيش مشروع بيضيف إثبات حقيقي |
| start-with-one-module-instead-of-a-huge-system | مفيش معلومة منشورة إن أي مشروع اتبنى موديول موديول |
| ksa-build-your-system-step-by-step-one-unit-at-a-time | نفس السبب |
| how-to-train-your-team-on-a-new-system | مفيش معلومة منشورة عن تدريب فرق العملاء |
| move-data-from-spreadsheets-to-new-system | مفيش معلومة منشورة عن نقل بيانات في أي مشروع |

## توزيع اللينكات على المشاريع

| المشروع | عدد المقالات |
|---|---|
| Etqan Tutor | 11 (منها 2 مع Qalamy) |
| Original Software | 5 |
| Hawadeet | 2 |
| Qalamy Academy | 2 |
| Tazakka | 1 |
| Teslla Study | 1 |
| Agentopia | 1 |
| LMFoundry | 0، لأن مقال AI واحد كفاية بمثال واحد |

## الأسئلة الشائعة الجديدة (`faqs-projects.json`)

| order | service | السؤال |
|---|---|---|
| 130 | `null` (عامة) | ما أمثلة على أنظمة بنتها إتقان؟ |
| 140 | `null` (عامة) | هل توجد أكاديمية تعمل فعلًا على Etqan Tutor؟ |
| 30 | `web-development` | هل بنت إتقان متجرًا إلكترونيًا؟ |

- أول جملة في كل إجابة معلومة كاملة لوحدها ينفع تتنقل زي ما هي (من 23 لـ29 كلمة).
- مفيش أرقام ولا عملات ولا best/أفضل ولا demo ولا شرطة طويلة.
- سؤال «هل لدى إتقان نظام جاهز للأكاديميات؟» موجود أصلًا تقريبًا في `geo/faqs.json` (order 110 «ما هو Etqan Tutor؟»)، فبدل ما نكرره عملنا سؤال Qalamy، وده بيدي إثبات بأكاديمية حقيقية.
- **تنبيه:** `Faqs.tsx` بيعرض الإجابة نص عادي (`whitespace-pre-line`)، فلو حطينا markdown هيظهر `[...](...)` زي ما هو. علشان كده اللينكات مكتوبة URL كاملة نص عادي: تبان للقارئ ولمحركات الـAI وجوه الـFAQPage schema، بس مش هتبقى clickable. لو عايزينها clickable محتاجين تعديل صغير في `Faqs.tsx` يحول الـURLs للينكات (والـschema يفضل نص).

## إزاي نطبق

1. شغّل `python -I validate_patches.py`. لازم يطلع `OK`.
2. المقالات المنشورة (14 patch) اتقارنت بالنص الحي النهارده، وتتطبق على طول من الـdashboard أو بسكريبت PATCH على `body` و`body_ar`.
3. المقالات اللي فيها `verify_live: true` (26 patch): أول ما المقال يتنشر، أو قبل ما تحفظه من الـdashboard، شغّل السكريبت تاني. هو بيقارن تلقائي بالنسخة الحية لو المقال بقى public. لو `old` مش موجود، ابحث عن أول جملة الـCTA في الخلاصة وحط جملة الإثبات فقرة قبلها.
4. بعد التطبيق، اعمل ping لـIndexNow للمقالات اللي اتعدلت (`indexnow_ping`).
