# REVIEW-B: مراجعة تحريرية وSEO تانية (أشد من الأولى) لـ12 مسودة

**تاريخ المراجعة:** 20 ديسمبر 2026
**المصدر:** `SEO/seo-geo/data/articles.json` (ملحوظة: الملف فيه **36** مقال مش 44؛ الـ44 في 03b بتشمل المنشور + المجدول).
**الطريقة:** كل جملة عربي وإنجليزي اتقرت. الحسابات اتعادت يدويًا. الحقائق اتراجعت على مصادر رسمية أو ثانوية موثوقة (اللينكات تحت كل مقال). الكلمات اتقارنت بـ`04-KEYWORD-RESEARCH.csv`. الروابط اتقارنت بـ`data/linkmap_table.md` وبحالة الصفحات الحية (curl، 20/12/2026).

**حالة أهداف الروابط (اتأكدت بـcurl):**
- `/ar/services/custom-software-development` = 200 ✔
- `/ar/services/erp-system-development` = **404** (فلازم fallback للـcustom-software-development زي ما الـlinkmap بيقول)
- `/ar/projects/etqan-tutor` = 200 ✔، `/ar/projects/qalamy-academy` = 200 ✔، `/ar/contact` و`/contact` = 200 ✔
- المقالات الحية (9): organize-whatsapp-website-sheet-orders، website-or-mobile-app-or-custom-software، build-app-for-gulf-market-saudi-uae-kuwait، erp-crm-system-cost-small-business، website-development-cost-egypt-gulf، mobile-app-development-cost-egypt-gulf، arabic-rtl-ux-mistakes، flutter-vs-react-native، how-to-choose-a-software-development-company. أي رابط لمسودة تانية = «بعد نشر الهدف».

**مسح القواعد على الـ12 كلهم (grep + قراءة):**
- شَرطة طويلة (—) في العربي: **صفر** ✔
- أسعار أو عملات: **صفر** ✔ (كلمة «ميزانيتك» في مقال الموديول من غير رقم، مقبولة)
- أسماء DS Mate / UNA / مشروع أخبار: **صفر** ✔
- **ادعاء Demo جاهز: في 8 من 12** (00، 01، 02، 03، 04، 06، 08) + مقال 01 بيذكر «AI Copilot». **P0.**
- **ادعاء توافق مع الفاتورة الإلكترونية: في 00 و05** (05 فيه 3 مرات عربي و3 إنجليزي). **P0.**
- أفعل تفضيل تسويقي: «أرخص مرتجع» في 06 (مش عن إتقان، لكن بيلمس القاعدة حرفيًا، P2).
- ادعاء عملاء في السعودية/الخليج: **صفر** ✔
- «AI بيحل محل فريقك»: **صفر**، ومقال 01 بيقول العكس صراحة ✔

**ملاحظة عامة على الـmeta:** مفيش ولا metaTitle فيه «| إتقان» (مفيش تكرار براند) ✔. لكن لو الموقع بيضيف « | ETQAN» (8 حروف)، فـ3 عناوين إنجليزي هتعدّي 60: ksa (56→64)، order-tracking (55→63)، start-with-one-module (46→54 تمام). ومفيش metaDesc عدّى 155 غير **ksa EN = 158**.

**ملاحظة قالب (تتصلح في الـ12 مرة واحدة):** جملة «ميزات AI جوه النظام، من غير ما الـ AI يبقى هو الوعد الرئيسي» (ونسختها الإنجليزي «without AI being the main promise») بتكشف تعليمات داخلية للقارئ. تتشال وتتحط مكانها: «وميزات ذكاء اصطناعي جوه النظام لما يكون ليها فايدة واضحة في شغلك.» / EN: «and AI features inside the system where they clearly help your work.»

---

## 1) what-is-erp-simple-explanation

- **السوق:** eg | **الحكم:** publish-after-fixes | **الأولوية:** P0 (Demo + ادعاء فاتورة) | **الدرجة:** 72/100، شرح واضح وجدول كويس، لكن فيه خطأ حسابي وادعاءين ممنوعين والتعريف متأخر عن أول 60 كلمة. | **ترتيب النشر:** 1

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | rule | «لو نظامك محتاج يتوافق مع الفاتورة الإلكترونية في مصر، بنبنيه متوافق معها، وتفاصيل القانون بتتاخد من المصدر الرسمي. وعندنا Demo لمتجر مع مخزون وبوت واتساب لحالة الأوردر، تقدر تشوفه قبل أي قرار.» | ادعاء توافق غير مؤكد + ادعاء Demo | «ولو شغلك محتاج يتعامل مع منظومة الفاتورة الإلكترونية في مصر، بنراجع معاك المطلوب من الموقع الرسمي لمصلحة الضرائب قبل ما نحدد أي حاجة. وأسهل بداية إنك تحكيلنا مشكلتك، ونقولك بصراحة هل محتاج نظام ولا الشيت لسه كفاية.» | قواعد البريف |
| 2 | rule (EN) | "If your system needs to be compatible with e-invoicing in Egypt, we build it to be compatible, and the legal details come from the official source. We also have a ready demo of a store with inventory and a WhatsApp order-status bot you can see before deciding anything." | نفس الادعاءين | "If your business has to work with Egypt's e-invoicing system, we review the requirements with you from the Egyptian Tax Authority's official site before deciding anything. The easiest start is to tell us your problem, and we will tell you honestly whether you need a system or a spreadsheet is still enough." | — |
| 3 | math | «حد ممكن يقبل أوردر رابع على 15 قطعة وهو مفتكر إن فاضل 25.» | لو الأوردر التالت ما اتسجلش، الظاهر 50−12−18 = **20** مش 25. ومفيش أي تركيبة بتطلّع 25 | «حد ممكن يقبل أوردر رابع على 15 قطعة وهو فاكر إن فاضل 20، والحقيقة إن الباقي 10 بس، يعني 5 قطع هتتباع وهي مش موجودة.» | إعادة الحساب |
| 4 | math (EN) | "a fourth order for 15 units could be accepted on the belief that 25 remain." | نفس الخطأ | "a fourth order for 15 units could be accepted on the belief that 20 remain, when only 10 do, so 5 units are sold that do not exist." | — |
| 5 | link | «لو عايز تقارن بينهم بتفصيل أكتر، اقرا [مقال اختيار شركة تطوير البرمجيات](/ar/blog/how-to-choose-a-software-development-company).» | نص الرابط بيوعد بمقارنة جاهز/مخصص والمقال الهدف عن اختيار شركة. والـlinkmap (صف 69) بيحدد مقال التكلفة | «لو عايز تقارن بينهم بتفصيل أكتر، اقرا [إمتى الجاهز يكفي وإيه اللي بيحدد تكلفة نظام ERP](/ar/blog/erp-crm-system-cost-small-business).» | linkmap صف 69؛ 03b قسم 4 |
| 6 | SEO/GEO | أول فقرتين («لو سمعت كلمة ERP في اجتماع...» و«في المقال ده هنشرح...») | التعريف بيبدأ بعد ~70 كلمة. GEO محتاج إجابة مباشرة في أول 40–60 كلمة | يستبدلوا الفقرتين: «**ERP هو سيستم واحد بيجمع شغل شركتك: المبيعات والمخزون والمشتريات والحسابات، في مكان واحد بدل ما كل قسم يشتغل في شيت أو برنامج لوحده.** الاسم اختصار Enterprise Resource Planning، يعني «تخطيط موارد المؤسسة». هنا هتعرف بيحل مشكلة إيه، وإمتى شركتك الصغيرة تحتاجه، وإمتى الشيت يفضل كفاية.» | 04: «ايه هو erp» و«ما هو erp» AC strong |
| 7 | language | «ميزات AI جوه النظام، من غير ما الـ AI يبقى هو الوعد الرئيسي.» | جملة تعليمات داخلية ظاهرة للقارئ | «ميزات ذكاء اصطناعي جوه النظام لما يكون ليها فايدة واضحة في شغلك.» | — |
| 8 | link | «الـ ERP بيجمع شغل الشركة الداخلي زي المخزون والحسابات. الـ CRM بيركز على العملاء والمتابعة معاهم.» | FAQ بيجاوب سؤال ليه مقال كامل؛ فرصة رابط | يتضاف في الآخر: «والفرق بالتفصيل في [مقال الفرق بين ERP وCRM](/ar/blog/difference-between-erp-and-crm).» (بعد نشره) | linkmap صف 68 |
| 9 | SEO/overlap | قسم «## جاهز ولا مخصص؟» كله | 03b قسم 4: القسم ده متكرر في 4 مقالات | يفضل سطرين بس + الرابط في بند 5 | 03b |
| 10 | meta | title: «ERP يعني إيه؟ شرح بسيط» | الصيغة «يعني إيه ERP» مش موجودة في 04؛ الموجود «ايه هو erp» و«ايه هو سيستم erp» | انظر تحت | 04 |

### الحقائق اللي اتراجعت
- ERP = Enterprise Resource Planning = «تخطيط موارد المؤسسة»: **صح** (تعريف عام معروف).
- المثال: 12+18+10 = 40، 50−40 = 10 ✔. الـ«25» ✗ (بند 3).
- مفيش ادعاء قانوني غير جملة الفاتورة (اتشالت).

### الكلمة والنية
- kw الحالي «يعني إيه ERP» **مش موجود في 04**. البديل المدعوم: **«ايه هو erp» / «ما هو erp» / «ايه هو سيستم erp»** (AC strong، lead 2، feasibility 3، نية معلوماتية). النية متطابقة مع المحتوى.
- **Title/H1 AR:** «إيه هو ERP؟ يعني إيه سيستم ERP بشرح بسيط»
- **metaTitle AR (43):** «إيه هو ERP؟ شرح سيستم ERP ببساطة للشركات»
- **metaDesc AR:** «إيه هو ERP؟ سيستم واحد بيجمع المبيعات والمخزون والحسابات. اعرف بيحل إيه، وإمتى شركتك الصغيرة تحتاجه، وإمتى الشيت يكفي، بأمثلة بسيطة.»
- EN ممتاز كما هو.

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback لـerp-system-development 404) | تطوير نظام ERP مخصص | custom ERP development |
| هنا → `/ar/blog/erp-crm-system-cost-small-business` (حي) | إمتى الجاهز يكفي وإيه اللي بيحدد تكلفة نظام ERP | what drives ERP cost |
| هنا → `/ar/blog/system-permissions-who-sees-what` (في صف «كل واحد له دور وصلاحية» بالجدول) | صلاحيات المستخدمين في النظام | user permissions |
| هنا → `/ar/blog/start-with-one-module-instead-of-a-huge-system` (FAQ «ممكن أبدأ بموديول واحد؟») | ابدأ بموديول واحد بدل نظام ضخم | start with one module |
| `erp-crm-system-cost-small-business` (حي) → هنا | يعني إيه نظام ERP أصلًا | what an ERP system is |

---

## 2) whatsapp-customers-getting-lost-follow-up

- **السوق:** eg | **الحكم:** publish-after-fixes | **الأولوية:** P0 (Demo + AI Copilot) | **الدرجة:** 74/100، عملي ومثال صحيح، لكن Demo ممنوع وكلمات خليجية وناقصه أدوات واتساب بيزنس المجانية. | **ترتيب النشر:** 2

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | rule | «عندنا Demo لـ CRM مصغر مع AI Copilot، تقدر تشوف الفكرة فيه قبل ما تقرر أي حاجة. تفاصيل التنفيذ بتتحدد حسب شغلك.» | Demo غير متاح | «لو حابب، احكيلنا فريقك بيتابع العملاء إزاي دلوقتي، ونقترح معاك أبسط شكل للمتابعة، سواء شيت منظم أو CRM مربوط بالواتساب.» | البريف |
| 2 | rule (EN) | "We have a ready demo of a mini CRM with an AI Copilot, so you can see the idea before deciding anything. Implementation details depend on your business." | نفس | "If you like, tell us how your team follows up customers today, and we will suggest the simplest setup with you, whether an organized spreadsheet or a CRM connected to WhatsApp." | — |
| 3 | language | «لما كل موظف بيرد من جواله» | «جوال» خليجي في مقال مصري | «لما كل موظف بيرد من موبايله» | 03b قسم 5؛ 12 قسم 6 |
| 4 | language | «حدد مين بيرد خارج وقت الدوام» | «الدوام» خليجي | «حدد مين بيرد بعد مواعيد الشغل» | نفس |
| 5 | language | «ممكن العميل يردوا عليه تلاتة من غير ما حد يعرف إن الموضوع اتقفل.» | تركيب مكسور | «ممكن تلاتة موظفين يردوا على نفس العميل من غير ما حد فيهم يعرف إن الموضوع اتقفل.» | — |
| 6 | consistency | «استفسار جديد، تم إرسال عرض، بيفكر، تم الاتفاق، خسرناه.» | 5 مراحل هنا و6 في الجدول (ناقص «تم الرد») | «استفسار جديد، تم الرد، تم إرسال عرض، بيفكر، تم الاتفاق، خسرناه.» (والإنجليزي: "new inquiry, replied, quote sent, thinking, agreed, lost.") | الجدول في نفس المقال |
| 7 | SEO/GEO (قسم ناقص) | بعد قسم «إزاي تتابع عملائك بطريقة منظمة؟» | 03b طلب البدء بأدوات واتساب بيزنس المجانية؛ ده بيخدم القارئ قبل الـCRM وبيدي معلومة قابلة للاقتباس | قسم جديد: «## إيه اللي تقدر تعمله من تطبيق واتساب بيزنس نفسه؟ **تطبيق واتساب بيزنس المجاني فيه أدوات بتساعد في البداية: التصنيفات (Labels) عشان تعلّم كل محادثة بمرحلتها، والردود السريعة للأسئلة المتكررة، ورسالة الترحيب ورسالة الغياب.** الأدوات دي بتنظم المحادثات على موبايل واحد، لكنها مش بتعمل سجل مشترك لأكتر من موظف ولا بتفكرك بموعد المتابعة، وهنا الـCRM بيكمّل.» | whatsappbusiness.com (Automation 101، Business app features) |
| 8 | language | «ميزات ذكاء اصطناعي جوه النظام، من غير ما الـ AI يبقى هو الوعد الرئيسي.» | تعليمات داخلية ظاهرة | «ميزات ذكاء اصطناعي جوه النظام لما يكون ليها فايدة واضحة، زي تلخيص المحادثة الطويلة.» | — |
| 9 | link | «ولما العدد يزيد، فكر في CRM مخصص.» (الخلاصة) | مفيش أي رابط داخلي | «ولما العدد يزيد، فكر في [CRM مخصص لشركة الخدمات الصغيرة](/ar/blog/crm-for-small-service-company).» | linkmap صف 64 |
| 10 | language (EN) | "**Thinking:** They asked for time" | سليم؛ لكن «سؤاله عن احتياجه بالتفصيل» في الجدول العربي مبهم | AR: «اسأله عن احتياجه بالتفصيل» | — |

### الحقائق اللي اتراجعت
- المثال: 9−4 = 5؛ 5+10 = 15؛ 15/25 = 60% «أكتر من النص» ✔.
- أدوات واتساب بيزنس (Labels، Quick replies، Greeting/Away): **صح** حسب صفحات واتساب بيزنس الرسمية: https://whatsappbusiness.com/resources/resource-library/automation-101-whatsapp-business-app/ و https://whatsappbusiness.com/products/business-app-features/ . أعداد الحدود (50 رد سريع، 20 تصنيف) من مدونات طرف تالت **unverifiable**، فما تتكتبش.
- «اللي يرد أسرع غالبًا هو اللي يكسبه»: رأي عام، مقبول بصيغة «غالبًا»، مش رقم.

### الكلمة والنية
- kw «متابعة العملاء على الواتساب» **مش في 04**. المدعوم: **«برنامج متابعة العملاء»** (AC strong، lead 5، feasibility 3) و**«crm واتساب» / «واتساب crm»** (AC strong، lead 5).
- **Title/H1 AR:** «عملاء الواتساب بيضيعوا؟ إزاي تنظم متابعة العملاء وإمتى تحتاج CRM واتساب»
- **metaTitle AR (42):** «متابعة عملاء الواتساب: إمتى تحتاج CRM واتساب»
- H2 «CRM يعني إيه؟ وإمتى تحتاجه؟» يتعدل: «إمتى تحتاج برنامج متابعة العملاء (CRM)؟»

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback لـcrm-system-development) | نظام متابعة عملاء (CRM) مخصص | a custom CRM |
| هنا → `/ar/blog/crm-for-small-service-company` | CRM لشركة خدمات صغيرة | CRM for a small service company |
| هنا → `/ar/blog/quotations-sales-follow-up-in-one-system` (عند «مفيش متابعة بعد العرض») | متابعة عروض الأسعار | following up quotations |
| هنا → `/ar/blog/ai-customer-conversation-summary-inside-crm` (FAQ الذكاء الاصطناعي) | تلخيص محادثات العملاء جوه الـCRM | summarizing customer chats inside a CRM |
| `organize-whatsapp-website-sheet-orders` (حي) → هنا | لو المشكلة في متابعة العملاء مش الأوردرات | if the problem is customer follow-up |

---

## 3) academy-subscription-renewal-and-teacher-accounts

- **السوق:** eg (tutor) | **الحكم:** publish-after-fixes + تضييق الزاوية للتجديد بس | **الأولوية:** P0 (Demo) | **الدرجة:** 66/100، مفيد لمدير الأكاديمية، لكن نص المقال عن حساب المدرسين ومتداخل مع teacher-accounts-and-payouts، وفيه أخطاء لغوية. | **ترتيب النشر:** 7

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | rule | «عندنا Demo جاهز لـ Etqan Tutor تقدر تشوف الفكرة فيه قبل ما تقرر أي حاجة. ولو أكاديميتك محتاجة حاجات تتجاوز اللي فوق، التفاصيل بتتحدد معاك على حسب شغلك.» | Demo غير متاح | «لو عايز تعرف هل Etqan Tutor مناسب لأكاديميتك، احكيلنا عدد الطلاب والمجموعات ونظام الاشتراك عندك، ونقولك بصراحة إيه اللي بيغطيه وإيه اللي لأ.» | البريف |
| 2 | rule (EN) | "We have a ready demo of Etqan Tutor so you can see the idea before deciding anything. If your academy needs more than the above, details are defined with you based on your work." | نفس | "If you want to know whether Etqan Tutor fits your academy, tell us your number of students and groups and how subscriptions work, and we will tell you honestly what it covers and what it does not." | — |
| 3 | language | «وبتقول الخطوة المطلوبة وبتجيب قبل الانتهاء مش بعده.» | «بتجيب» غلط (المقصود الرسالة بتوصل) | «وبتقول الخطوة المطلوبة وبتوصل قبل الانتهاء مش بعده.» | — |
| 4 | language | «اكتب في المكان نفسه الحصة اللي اتعلمت لكل مدرس في الشهر.» | «اتعلمت» معناها غلط | «سجّل في نفس المكان كل حصة اتدرّست لكل مدرس خلال الشهر.» | — |
| 5 | language | «لا تعرف بعد شهر إن الطالب دفع ولا لأ.» | فصحى وسط مصري | «بعد شهر مش هتعرف الطالب دفع ولا لأ.» | — |
| 6 | language | «متجدد، بيفكر، لن يجدد، لسه ما اتكلمناش.» | «لن» فصحى | «متجدد، بيفكر، مش هيجدد، لسه ما اتكلمناش.» | — |
| 7 | language | «حكيلنا نشاطك وحجم الطلاب والمدرسين» | خطأ إملائي | «احكيلنا عن نشاطك وعدد الطلاب والمدرسين» | — |
| 8 | language | «تجديد الاشتراكات وحسابات المدرسين مش مشكلة ذكاء، هي مشكلة تنظيم.» / EN "is not an intelligence problem" | تعبير غريب | «تجديد الاشتراكات مش مشكلة صعبة، هي مشكلة تنظيم.» / "Renewals are not a hard problem; they are an organization problem." | — |
| 9 | overlap | قسمي «## إزاي تنظم حسابات المدرسين؟» و«## إزاي تحسب حصص المدرس من غير خلاف؟» | متداخلين مع teacher-accounts-and-payouts-for-online-academies (03b قسم 4: «مقال 21 يتخصص في التجديد بس») | يتشالوا ويتحط مكانهم: «## وحساب حصص المدرسين؟ **التجديد مرتبط بالحصص، لأن الحصة الملغية لازم تتحسب صح للطالب وللمدرس.** سجّل كل حصة بحالتها (اتنفذت، اتلغت، اتعوضت)، والتفاصيل في [حسابات المدرسين ومستحقاتهم في الأكاديمية](/ar/blog/teacher-accounts-and-payouts-for-online-academies).» | 03b قسم 4 |
| 10 | fact/product | «إدارة المواعيد.» / "Appointment management." | المنتج بيدير جدول الحصص مش «مواعيد» عامة | «إدارة جدول الحصص.» / "Class scheduling." | البريف (schedules) |
| 11 | meta/SEO | title «تجديد اشتراكات الطلاب وحسابات المدرسين» | بيستهدف كلمتين وبينافس مقال المدرسين | انظر تحت | 04 |

### الحقائق اللي اتراجعت
- 15×3 = 45؛ 45×2 = 90 ✔. 28−3 = 25 ✔.
- ميزات Etqan Tutor (مواعيد/اشتراكات/حسابات مدرسين/إشعار تجديد): **متطابقة مع البريف**. الجملة الصادقة «حساب مستحقات المدرسين تلقائيًا مش من اللي بنعلنه حاليًا» تفضل كما هي ✔.

### الكلمة والنية
- kw «اشتراكات الطلاب» **مش في 04**. المدعوم: **«برنامج ادارة اشتراكات»** (AC strong، lead 4، feasibility 4، SERP ضعيف).
- **Title/H1 AR:** «تجديد اشتراكات الطلاب في الأكاديمية: إزاي تتابعه من غير ما طالب يضيع»
- **metaTitle AR (43):** «تجديد اشتراكات الطلاب: برنامج إدارة اشتراكات ولا شيت؟»
- **Title EN:** "Renewing Student Subscriptions in Your Academy Without Losing Students"
- slug (اختياري ومجاني لأنه مسودة): `student-subscription-renewal-academy`.
- FAQ يتضاف: «### إمتى أحتاج برنامج إدارة اشتراكات بدل الشيت؟»

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/projects/etqan-tutor` (fallback لـacademy-management-system) | متابعة الاشتراكات في Etqan Tutor | renewals in Etqan Tutor |
| هنا → `/ar/blog/academy-schedule-and-classes-management` | إدارة جدول السنتر | managing the centre timetable |
| هنا → `/ar/blog/student-attendance-and-fee-collection-without-paper` | تحصيل المصاريف من غير ورق | paperless fee collection |
| هنا → `/ar/blog/teacher-accounts-and-payouts-for-online-academies` | حسابات المدرسين ومستحقاتهم | teacher accounts and payouts |

---

## 4) monthly-stocktake-takes-days-how-to-make-it-easier

- **السوق:** eg | **الحكم:** publish-after-fixes | **الأولوية:** P0 (Demo مرتين + تناقض منطقي) | **الدرجة:** 70/100، خطة الجرد عملية جدًا، لكن قسم الأسباب مكرر من مقال المخزون والرابط الوحيد غلط. | **ترتيب النشر:** 5

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | rule | «وعندنا Demo جاهز لمتجر ومخزون وبوت واتساب لحالة الأوردر تقدر تشوف فيه الفكرة. وتفاصيل شغلك بتتحدد معاك.» | Demo | «وتفاصيل شغلك بتتحدد معاك بعد ما نفهم المخزن عندك ماشي إزاي.» | البريف |
| 2 | rule | FAQ «### ممكن أشوف مثال قبل ما أقرر؟ عندنا Demo جاهز لمتجر ومخزون وبوت واتساب لحالة الأوردر، تقدر تشوف الفكرة فيه.» | Demo + FAQ مالوش قيمة بحثية | «### هل الجرد الدوري معناه إني أعد كل حاجة كل أسبوع؟ لأ. الجرد الدوري (Cycle Count) معناه إنك تعد جزء محدد كل أسبوع، بحيث كل منتج يتعد مرة على الأقل في الدورة، والمنتجات السريعة تتعد أكتر.» | — |
| 3 | rule (EN) | "We have a ready demo of a store, inventory and a WhatsApp bot for order status where you can see the idea." + FAQ "Can I see an example before deciding?" | نفس | "The details of your work are defined with you once we understand how your warehouse runs." + FAQ: "Does a cycle count mean counting everything every week? No. A cycle count means counting a defined part each week, so every product is counted at least once per cycle and fast movers more often." | — |
| 4 | logic | «- **توقيف البيع أثناء الجرد:** الحركة بتتغير وقت العد، فالنتيجة بتبقى مش مضبوطة.» | السبب المكتوب حجة **مع** إيقاف البيع مش ضده، ومتناقض مع نصيحة «سجّل الأوردرات اللي بتيجي أثناء العد في ورقة منفصلة» | «- **البيع أثناء العد من غير فصل حركته:** لو بعت من منطقة لسه بتتعد وما سجلتش الأوردر ده لوحده، الرقم المعدود هيطلع غلط. سجّل أوردرات وقت العد في ورقة منفصلة زي ما شرحنا فوق، بدل ما توقف البيع.» | 03b قسم 5 |
| 5 | logic (EN) | "- **Stopping sales during the count:** movement changes while you count, so the result is inaccurate." | نفس | "- **Selling during the count without separating those movements:** if you sell from a zone still being counted and do not log that order separately, the counted number will be wrong. Log orders during the count on a separate sheet, as above, instead of stopping sales." | — |
| 6 | translation (EN) | "was the missing item moved?" | الأصل «اتباع» = sold | "was the missing item sold?" | — |
| 7 | link | «وتقدر تراجع [دليل اختيار شركة تطوير برمجيات](/ar/blog/how-to-choose-a-software-development-company) لو بتفكر تبني نظام خاص بيك.» | الرابط الوحيد مش مرتبط بالموضوع؛ الـlinkmap (113–115) بيحدد غيره | «ولو عايز تفهم ليه الأرقام بتبعد عن الرف من الأساس، اقرا [أسباب فرق الجرد وإزاي تصلحها](/ar/blog/store-inventory-not-accurate-causes-and-fix).» | linkmap صف 114 |
| 8 | overlap | قسم «## من أين بتيجي الفروقات؟» بقايمته الخمسة | نفس قايمة أسباب مقال store-inventory (03b: «المخزون للأسباب، والجرد للإجراء») | «## الفروقات بتيجي منين؟ **باختصار: من حركة ما اتسجلتش، أو اتسجلت متأخر، أو اتسجلت غلط**، زي مرتجع ما دخلش المخزون أو منتج بأكتر من اسم. الأسباب بالتفصيل في [ليه المخزون مش مظبوط](/ar/blog/store-inventory-not-accurate-causes-and-fix)، وهنا هنركز على الجرد نفسه.» | 03b قسم 4 |
| 9 | language | «ممكن يقلل الحمل كتير، لكن ما يلغيه تمامًا.» | تركيب ناقص | «ممكن يقلل الحمل كتير، لكنه مش بيلغي الجرد الكامل تمامًا.» | — |
| 10 | language | «**الأسبوع الثاني:**» / «**الأسبوع الثالث:**» / «ابدأ بأكتر ثلاث منتجات» / «تقدر تعمل ثلاث حاجات» | فصحى وسط مصري | «التاني» / «التالت» / «تلات منتجات» / «تلات حاجات» | — |
| 11 | language | «العاد» (مرتين) | غير شائعة | «اللي بيعد» | — |

### الحقائق اللي اتراجعت
- 400×3 = 1200 دقيقة = 20 ساعة ✔؛ 400×0.12 = 48 ✔؛ 48×10 = 480 = 8 ساعات ✔؛ 20+8 = 28 ✔؛ 3% = 12، 12×10 = 120 ✔.
- مفيش ادعاءات قانونية.

### الكلمة والنية
- kw «جرد المخزون» مش بالحرف في 04. المدعوم: **«برنامج جرد مخازن»** (AC strong، lead 3). النية: إجرائية + بداية تجارية.
- **Title/H1 AR:** «جرد المخزن آخر الشهر بياخد أيام؟ إزاي تخلي جرد المخزون أسهل»
- **metaTitle AR (42):** «جرد المخزون آخر الشهر: إزاي تخليه ساعات مش أيام»
- يتضاف مصطلح «الجرد الدوري (Cycle Count)» في H2 «إزاي تقسّم الجرد على أسابيع الشهر؟» عشان GEO.

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback) | سيستم مخازن بيسهّل الجرد | an inventory system that eases stocktakes |
| هنا → `/ar/blog/store-inventory-not-accurate-causes-and-fix` | أسباب فرق الجرد | causes of stock variance |
| هنا → `/ar/blog/unify-online-and-branch-sales` (عند «البيع من أكتر من قناة») | توحيد مخزون الفرع والأونلاين | unifying branch and online stock |
| `store-inventory-not-accurate-causes-and-fix` → هنا | إزاي الجرد ياخد ساعات مش أيام | make stocktaking faster |

---

## 5) student-attendance-and-fee-collection-without-paper

- **السوق:** eg (tutor) | **الحكم:** publish-after-fixes + تقصير | **الأولوية:** P0 (Demo مرتين) + خطأ حسابي | **الدرجة:** 68/100، أقوى كلمة في الدفعة (برنامج حضور وغياب الطلاب)، لكن طويل ومكرر (16 H2) وفيه قسمين بنفس الموضوع. | **ترتيب النشر:** 3

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | rule | «عندنا Demo جاهز لـ Etqan Tutor تقدر تشوف الفكرة فيه قبل ما تقرر، وتفاصيل أكاديميتك بتتحدد معاك.» | Demo | «احكيلنا عدد الطلاب والمجموعات عندك وطريقة التحصيل الحالية، ونقولك بصراحة Etqan Tutor بيغطي احتياجك ولا لأ.» | البريف |
| 2 | rule | FAQ «### ممكن أشوف مثال قبل ما أقرر؟ عندنا Demo جاهز لـ Etqan Tutor تقدر تشوف الفكرة فيه.» | Demo | «### إيه الفرق بين برنامج حضور وغياب الطلاب والشيت؟ الشيت بيسجل الحضور، لكن البرنامج بيربط الحضور بالدفع وبالاشتراك في ملف الطالب، فتعرف مين حضر ولسه ما دفعش من غير ما تقارن بإيدك.» | 04 |
| 3 | rule (EN) | "We have a ready demo of Etqan Tutor so you can see the idea before deciding..." + FAQ "Can I see an example before deciding?" | نفس | "Tell us your number of students and groups and how you collect fees today, and we will tell you honestly whether Etqan Tutor covers your need." + FAQ "What is the difference between an attendance app and a spreadsheet? A spreadsheet records attendance; an attendance system links attendance to payment and subscription in the student's file, so you see who attended but has not paid without comparing by hand." | — |
| 4 | math | «المجموع 400 + 100 = 500 دقيقة، يعني حوالي 8 ساعات ونصف شغل آخر الشهر» | 500 دقيقة = 8 ساعات و20 دقيقة (8.33) مش 8.5 | «المجموع 400 + 100 = 500 دقيقة، يعني 8 ساعات و20 دقيقة شغل آخر الشهر» | إعادة الحساب؛ 03b |
| 5 | math (EN) | "about 8 and a half hours of month-end work" | نفس | "8 hours and 20 minutes of month-end work" | — |
| 6 | language | «لكن آخر الشهر الورق بيتتراكم» | خطأ إملائي | «لكن آخر الشهر الورق بيتراكم» | — |
| 7 | language | «أعطِ ولي الأمر إثبات واضح للدفع.» | فصحى | «ادّي ولي الأمر إثبات واضح للدفع.» | — |
| 8 | language/rule-leak | «ولا تحط مبالغ مخترعة في الرسالة النموذجية، استخدم أرقامك الحقيقية وقت الإرسال.» | تعليمات كتابة داخلية ظاهرة للقارئ | «واكتب المبلغ الحقيقي لكل طالب وقت الإرسال.» (EN: "Fill in each student's real amount when sending.") | — |
| 9 | language | «المهم إن كل ولي أمر يعرف إيه اللي هيحصل ومتى» / «اللي مش في بال المسؤول بيتنسي» | فصحى + إملاء | «...إيه اللي هيحصل وإمتى» / «...بيتنسى» | — |
| 10 | structure | «## إزاي تنظم تحصيل المصاريف؟» و«## إزاي تنظم متابعة المصاريف؟» | قسمين بنفس الموضوع | يتدمجوا تحت «## إزاي تنظم تحصيل المصاريف ومتابعتها؟»: البنود الأربعة الأولى + الجدول الزمني (قبل الموعد/يوم الموعد/بعده/بعد فترة أطول) | — |
| 11 | overlap | «## إزاي تعرف إن النظام الجديد ناجح؟» | نفس موضوع how-to-know-your-new-system-succeeded | يتشال القسم، وسطر في «المراجعة الشهرية»: «ولو عايز تقيس هل التنظيم الجديد نجح فعلًا، شوف [إزاي تعرف إن نظامك الجديد نجح](/ar/blog/how-to-know-your-new-system-succeeded).» | — |
| 12 | GEO | الإجابة المباشرة | أول جملة «الورق في الأكاديمية بيبقى لطيف...» مش إجابة | فقرة أولى: «**أسهل طريقة تنظم بيها حضور الطلاب وتحصيل المصاريف إنك تسجلهم الاتنين في ملف واحد لكل طالب، في يوم الحصة ويوم الدفع، بدل دفتر حضور مع المدرس وكشف مدفوعات مع المسؤول.** ده ممكن يتعمل في شيت منظم لأكاديمية صغيرة، أو في برنامج حضور وغياب لما العدد يكبر.» | 04 |

### الحقائق اللي اتراجعت
- 80×5 = 400 ✔، 10×10 = 100 ✔، 500 دقيقة = 8.33 ساعة (النص قال 8.5 ✗).
- «Etqan Tutor بيغطي تسجيل الحضور وتحصيل المصاريف»: **متطابق مع البريف** (attendance, fees).

### الكلمة والنية
- kw الحالي «حضور وغياب الطلاب» قريب جدًا من **«برنامج حضور وغياب الطلاب»** (AC strong، شوهد 6 مرات، lead 4، feasibility 4: SERP ضعيف). دي أقوى فرصة ترتيب في الـ12.
- **Title/H1 AR:** «حضور وغياب الطلاب وتحصيل المصاريف من غير ورق: إمتى تحتاج برنامج؟»
- **metaTitle AR (48):** «برنامج حضور وغياب الطلاب وتحصيل المصاريف بدون ورق»
- **metaDesc AR:** «إزاي تنظم حضور وغياب الطلاب وتحصيل المصاريف في ملف واحد لكل طالب؟ خطوات بسيطة، مثال بالأرقام، وإمتى تحتاج برنامج بدل الدفتر.»
- يتضاف H2: «إمتى تحتاج برنامج حضور وغياب الطلاب بدل الدفتر؟» (يستبدل «إمتى تحتاج تغير طريقة تسجيل الحضور؟»).

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/projects/etqan-tutor` (fallback) | الحضور والمصاريف في Etqan Tutor | attendance and fees in Etqan Tutor |
| هنا → `/ar/blog/academy-schedule-and-classes-management` | إدارة جدول السنتر | managing the timetable |
| هنا → `/ar/projects/qalamy-academy` (200 ✔) | أكاديمية قلمي | Qalamy Academy |
| هنا → `/ar/blog/academy-subscription-renewal-and-teacher-accounts` | تجديد اشتراكات الطلاب | student renewals |

---

## 6) e-invoicing-egypt-and-custom-business-system

- **السوق:** eg | **الحكم:** **rewrite** | **الأولوية:** P0 | **الدرجة:** 40/100، فيه ادعاء توافق ممنوع 6 مرات، وفي نفس الوقت مافيهوش ولا معلومة رسمية واحدة، فمش هيقدر ينافس الأدلة الرسمية. | **ترتيب النشر:** 9 (بعد إعادة الكتابة)

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | rule | «أنظمتنا متوافقة مع الفاتورة الإلكترونية، وتفاصيل القانون والشروط بتتاخد من المصدر الرسمي، وده في مصر فقط. ولو عندك بيانات مشتتة وعايز تنظمها قبل أي حاجة، نقدر نتكلم عن شغلك الأول.» | ادعاء توافق غير مؤكد | «إحنا ما بنعلنش حاليًا عن ربط جاهز أو معتمد مع منظومة الفاتورة الإلكترونية. اللي نقدر نساعد فيه إننا ننظم بيانات الأصناف والعملاء والفواتير جوه نظامك بحيث تبقى جاهزة، ونراجع معاك المطلوب الرسمي لنشاطك قبل أي تنفيذ.» | البريف؛ 03b |
| 2 | rule | FAQ «### هل الأنظمة المخصصة بتتوافق مع الفاتورة الإلكترونية؟ أنظمة إتقان متوافقة مع الفاتورة الإلكترونية، والتفاصيل بتتحدد حسب المطلوب الرسمي لنشاطك.» | نفس | «### ينفع النظام المخصص يتربط بمنظومة الفاتورة الإلكترونية؟ تقنيًا أيوه، المنظومة بتستقبل الفواتير من الأنظمة عن طريق الربط البرمجي، لكن ده محتاج تسجيل النشاط في المنظومة، وتوقيع إلكتروني، وأكواد أصناف معتمدة. إحنا ما بنعلنش حاليًا عن ربط جاهز، والمطلوب لكل نشاط بيتحدد من المصدر الرسمي.» | Microsoft Learn / Odoo docs عن تكامل ETA |
| 3 | rule | FAQ «### هل ده ينفع خارج مصر؟ المقالة والتوافق المذكور هنا خاصين بمصر فقط.» | بيكرر «التوافق» | «### هل ده ينفع خارج مصر؟ المقال ده عن منظومة مصر بس. لو منشأتك في السعودية، اقرا [دليل الفوترة الإلكترونية (فاتورة) للمنشآت الصغيرة](/ar/blog/ksa-e-invoicing-fatoorah-small-business-guide).» | linkmap صف 180 |
| 4 | rule (EN) | "Our systems are compatible with e-invoicing, and the details of the law and conditions are taken from the official source, in Egypt only." + FAQ "Etqan systems are compatible with e-invoicing..." + "The article and the compatibility mentioned here are for Egypt only." | نفس (3 مرات) | "We do not currently announce a ready or certified integration with Egypt's e-invoicing system. What we can do is organize your item, customer and invoice data inside your system so it is ready, and review the official requirements for your business before building anything." (+ FAQ بنفس معنى بندي 2 و3) | — |
| 5 | fact | «مش هنذكر هنا أرقام أو مواعيد أو شروط قانونية، لأن دي بتتغير، والمرجع الوحيد ليها هو الموقع الرسمي لمصلحة الضرائب المصرية (هيئة الضرائب).» | (أ) «هيئة الضرائب» تسمية ملتبسة؛ الاسم «مصلحة الضرائب المصرية». (ب) رفض ذكر أي حقيقة بيقتل قيمة GEO | «في المقال ده هنشرح المنظومة بشكل مبسط بمعلومات راجعناها في ديسمبر 2026. المواعيد والشروط بتتحدث، فالمرجع النهائي دايمًا الموقع الرسمي لمصلحة الضرائب المصرية (eta.gov.eg)، واسأل محاسبك في اللي يخص نشاطك.» | — |
| 6 | fact | «بياناتها بتتبعت بصيغة محددة للجهة الرسمية، وبتوصل نسخة منها للعميل.» | تبسيط مخل: الفاتورة بتتوقّع إلكترونيًا وبتتراجع من المنظومة قبل ما تبقى صالحة | «بياناتها بتتبعت بصيغة رقمية محددة (JSON أو XML) وموقّعة إلكترونيًا لمنظومة مصلحة الضرائب، والمنظومة بتراجعها فورًا (الحقول الإلزامية، الرقم الضريبي، أكواد الأصناف) وممكن ترفضها لو فيها غلط.» | Edicom؛ Avalara؛ Microsoft Learn |
| 7 | fact (قسم ناقص) | — | مفيش ذكر للإيصال الإلكتروني B2C ولا لأكواد GS1/EGS | قسم جديد بعد التعريف: «## الفاتورة الإلكترونية والإيصال الإلكتروني: إيه الفرق؟» + الجدول الجاهز تحت الجدول ده (بند 7أ). وتحته: «**أكواد الأصناف:** كل صنف في الفاتورة لازم يتسجل بكود معتمد، يا GS1 (كود عالمي) يا EGS (كود مصري مجاني). استخدام كود داخلي من المخزن من غير تسجيل من أشهر أسباب رفض الفواتير.» | انظر الحقائق تحت |
| 8 | fact | «1. **وحّد أسماء وأكواد الأصناف:** كود واحد لكل صنف.» | ناقصه إن الكود لازم يكون معتمد | «1. **وحّد أسماء وأكواد الأصناف وسجّلها في المنظومة:** كود واحد لكل صنف، ومربوط بكود معتمد (GS1 أو EGS).» | GS1 Egypt |
| 9 | meta/SEO | title «الفاتورة الإلكترونية والنظام المخصص» | مفيهوش «مصر» ولا الكلمة المستهدفة | انظر تحت | 04 |
| 10a | link-map | anchor في linkmap صف 177: «ربط السيستم بمنظومة الفاتورة الإلكترونية» → system-integration | الـanchor نفسه بيلمّح لقدرة ربط مش معلنة | «نظام مخصص بينظم بيانات الأصناف والفواتير» → `/ar/services/custom-software-development` | قواعد البريف |

**بند 7أ: الجدول الجاهز للصق في المقال:**

| | الفاتورة الإلكترونية | الإيصال الإلكتروني |
|---|---|---|
| لمين | بيع لشركة أو جهة (B2B/B2G) | بيع للمستهلك الفرد (B2C) |
| بدأت إمتى | منظومة إلزامية من 2020 على مراحل | تجريبي من 2022، وبيتوسع على مراحل |
| شكلها | مستند موقّع إلكترونيًا والمنظومة بتراجعه | إيصال من نقطة البيع فيه QR |

### الحقائق اللي اتراجعت
| الحقيقة | الحالة | المصدر |
|---|---|---|
| المنظومة إلزامية بقرار وزاري 188/2020 وبدأت بكبار الممولين (134 شركة، قرار 386/2020) من نوفمبر 2020 على مراحل | **verified (مصادر ثانوية متسقة)**؛ يُفضل تأكيده من eta.gov.eg | https://www.cleartax.com/eg/en/e-invoicing-egypt ؛ https://edicomgroup.com/electronic-invoicing/egypt |
| تاريخ إلزام «كل» المسجلين في B2B | **unverifiable**: المصادر مختلفة (يناير 2022 مقابل أبريل 2022) فما يتكتبش تاريخ | Edicom؛ Avalara |
| الفاتورة موقّعة إلكترونيًا وبصيغة JSON/XML وبيتعملها validation فوري | **verified (ثانوي)** | https://edicomgroup.com/blog/key-facts-egypt-electronic-invoicing-system ؛ https://learn.microsoft.com/en-us/dynamics365/finance/localizations/emea-egy-e-invoices |
| أكواد الأصناف GS1 أو EGS، والكود الداخلي غير المسجل بيترفض | **verified** | https://gs1eg.org/en/tools/eta-free-egs/ ؛ https://www.deloitte.com/middle-east/en/services/tax/perspectives/importing-requirements-for-e-invoices-gs1-codes-and-prohibited-goods.html |
| مدة اعتماد كود EGS (24 ساعة ولا 15 يوم) | **unverifiable** (تضارب) فما تتكتبش | GS1 Egypt مقابل Daftra |
| الإيصال الإلكتروني B2C: تجريبي أبريل 2022، مراحل لحد 2025 (قرار 281/2025، 15 سبتمبر 2025)، QR، إرسال خلال 24 ساعة | **verified (ثانوي)**؛ أرقام المراحل نفسها متضاربة، فيتكتب «على مراحل» بس | https://kpmg.com/us/en/taxnewsflash/news/2025/07/tnf-egypt-new-taxpayers-required-to-comply-with-mandate-to-issue-electronic-receipts-for-b2c-transactions.html ؛ https://www.comarch.com/trade-and-services/data-management/legal-regulation-changes/egypt-expands-e-receipt-requirements-for-b2c-transactions-from-september-2025/ |
| بوابة المطورين الرسمية | موجودة: https://sdk.invoicing.eta.gov.eg | — |
| الحساب: 40×4 = 160، 26×160 = 4160 دقيقة ≈ 69.3 ساعة؛ 10×4 = 40 | ✔ | — |

### الكلمة والنية
- kw «الفاتورة الإلكترونية للشركات الصغيرة» **مش في 04**. المدعوم: **«الفاتورة الالكترونية مصر»** (AC medium) و«برنامج فاتورة الكترونية» (AC strong)، لكن feasibility = 1 (SERP رسمي/مزودين). يعني المقال ده لازم يكسب بالدقة والمصادر مش بالكلمة.
- **Title/H1 AR:** «الفاتورة الإلكترونية في مصر: إزاي تجهز بيانات نظامك قبل الربط بمنظومة الضرائب»
- **metaTitle AR (49):** «الفاتورة الإلكترونية في مصر: جهّز بيانات نظامك صح»
- **metaDesc AR (≤155):** «الفاتورة الإلكترونية في مصر ببساطة: الفرق بينها وبين الإيصال الإلكتروني، أكواد الأصناف GS1 وEGS، وأسباب رفض الفواتير، وإزاي تجهز بيانات نظامك.»
- **Title EN:** "E-Invoicing in Egypt: Preparing Your System's Data for the ETA"

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` | نظام مخصص بينظم بيانات الأصناف والفواتير | a custom system that organizes item and invoice data |
| هنا → `/ar/blog/what-is-api-and-system-integration-simple-explanation` | يعني إيه API وربط الأنظمة | what an API is |
| هنا → `/ar/blog/move-data-from-spreadsheets-to-new-system` (عند «نظّف بيانات العملاء») | نقل بياناتك من الشيتات | moving data from spreadsheets |
| هنا → `/ar/blog/link-expenses-and-accounting-to-sales` | ربط الحسابات بالمبيعات | linking accounts to sales |
| هنا → `/ar/blog/ksa-e-invoicing-fatoorah-small-business-guide` | لو منشأتك في السعودية: فاتورة | if you operate in Saudi Arabia: Fatoorah |

---

## 7) order-tracking-and-returns-management-for-online-stores

- **السوق:** eg | **الحكم:** publish-after-fixes | **الأولوية:** P0 (Demo مرتين) | **الدرجة:** 70/100، هيكل حالات ومرتجع ممتاز، لكن ناقصه أهم واقع مصري (الدفع عند الاستلام ورفض الاستلام) وقانون حماية المستهلك. | **ترتيب النشر:** 6

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | rule | «وعندنا Demo جاهز لمتجر ومخزون وبوت واتساب لحالة الأوردر، تقدر تشوف فيه الفكرة. وتفاصيل متجرك بتتحدد معاك.» | Demo | «ولو عايز العميل يعرف حالة أوردره من غير ما يسأل، بنربط الحالة دي بالواتساب، وتفاصيل متجرك بتتحدد معاك.» | البريف |
| 2 | rule | FAQ «### ممكن أشوف مثال قبل ما أقرر؟ عندنا Demo جاهز لمتجر ومخزون وبوت واتساب لحالة الأوردر.» | Demo | «### أسجل أوردر الدفع عند الاستلام اللي العميل رفض يستلمه إزاي؟ سجّله كحالة منفصلة «رفض الاستلام» مش «مرتجع» عادي، لأن المنتج راجع من شركة الشحن مش من العميل، ومفيش فلوس اتدفعت ترجع. وراجع أسبابه كل شهر زي المرتجعات بالظبط.» | 03b قسم 6 (فجوة COD) |
| 3 | rule (EN) | "We have a ready demo of a store, inventory and a WhatsApp bot for order status, where you can see the idea." + FAQ "Can I see an example before deciding? We have a ready demo..." | نفس | "If you want customers to know their order status without asking, we connect that status to WhatsApp, and your store's details are defined with you." + FAQ "How do I record a cash-on-delivery order the customer refused? Record it as a separate 'refused delivery' status, not an ordinary return: the item comes back from the courier, not the customer, and no money needs refunding. Review the reasons monthly like returns." | — |
| 4 | SEO/fact (Egypt) | «- **ملغي أو مرتجع:** اتقفل بشكل مختلف.» | قايمة الحالات ناقصها أكتر حالة بتتكرر في مصر | «- **رفض الاستلام:** العميل ما استلمش، والشحنة راجعة من شركة الشحن.\n- **ملغي أو مرتجع:** اتقفل بشكل مختلف.» | 03b قسم 6 |
| 5 | fact (قسم ناقص) | بعد «## وإيه المقصود بإدارة المرتجعات؟» | مفيش أي إشارة قانونية لسياسة الإرجاع | «وفي مصر، قانون حماية المستهلك رقم 181 لسنة 2018 بيدي المستهلك حق الاستبدال أو الإرجاع خلال مدة محددة من الاستلام، وفيه قواعد خاصة بالبيع عن بعد. عشان كده سياسة المرتجع في متجرك لازم تتراجع على نص القانون، مش على عادة السوق.» (من غير ذكر عدد أيام، لأن المصادر متضاربة في حالة البيع أونلاين) | انظر الحقائق |
| 6 | rule (P2) | «**أرخص مرتجع هو اللي ما يحصلش.**» / "**The cheapest return is the one that never happens.**" | صيغة «أرخص» بتلمس قاعدة الأفعل حرفيًا | «**كل مرتجع بتمنعه من الأول بيوفر عليك وقت وشحن ومخزون.**» / "**Every return you prevent saves you time, shipping and stock.**" | قواعد البريف |
| 7 | language | «- **مرتجع لا يدخل المخزون:** أو يدخل غلط.» | فصحى | «- **مرتجع ما بيدخلش المخزون:** أو بيدخل غلط.» | — |
| 8 | language | «**حدد مسؤول عن كل حالة:** مين بيغير الحالة ومتى.» | فصحى | «...مين بيغير الحالة وإمتى.» | — |
| 9 | language (EN) | "2. **The receipt:** the product reaches the warehouse" | «receipt» ملتبسة (إيصال) | "2. **Receiving:** the product reaches the warehouse" | — |
| 10 | meta | metaTitleEn «Order Tracking and Returns Management for Online Stores» (55) | + « \| ETQAN» = 63 > 60 | «Order Tracking and Returns for Online Stores» (44) | — |

### الحقائق اللي اتراجعت
- 50×0.08 = 4 ✔؛ 4×10 = 40 ✔؛ 40×26 = 1040 ✔؛ ÷60 ≈ 17.3 ✔.
- قانون حماية المستهلك 181/2018 ساري من 14/12/2018، والمادة 17 فيها حق الإرجاع خلال 14 يوم (للبيع العادي) و30 يوم للمعيب: **verified جزئيًا (ثانوي)**. مدة البيع عن بعد (3 أيام مقابل 7 أيام) **unverifiable / متضاربة**، فما تتكتبش أرقام. المصادر: https://www.wipo.int/wipolex/ar/legislation/details/19866 ؛ https://english.ahram.org.eg/NewsContent/50/0/409645/AlAhram-Weekly/0/INTERVIEW-Safeguarding-consumer-rights-in-Egypt.aspx ؛ https://www.ftc.gov/system/files/documents/public_events/316871/egyptamalehsan.pdf

### الكلمة والنية
- kw «متابعة حالة الأوردر» **مش في 04**. المدعوم: **«سيستم اوردرات» / «برنامج تسجيل اوردرات»** (AC strong، lead 5، feasibility 4). نية المقال معلوماتية-تشغيلية؛ الكلمة المدعومة تجارية، فتتحط كثانوية في H2 والـmeta.
- **Title/H1 AR:** «متابعة حالة الأوردر والمرتجعات في المتجر الإلكتروني: سيستم أوردرات من غير لخبطة»
- **metaTitle AR (46):** «متابعة حالة الأوردر والمرتجعات: سيستم أوردرات منظم»
- H2 يتضاف: «إمتى تحتاج سيستم أوردرات بدل الشيت؟»

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback لـsystem-integration) | ربط حالة الأوردر بسيستم المتجر | linking order status to your store system |
| هنا → `/ar/blog/whatsapp-order-status-bot-what-it-does-and-its-limits` (FAQ «هل العميل يقدر يتابع أوردره بنفسه؟») | بوت حالة الطلب على الواتساب وحدوده | a WhatsApp order-status bot and its limits |
| هنا → `/ar/blog/store-inventory-not-accurate-causes-and-fix` | المرتجع وأثره على دقة المخزون | returns and stock accuracy |
| هنا → `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر والمخزون والواتساب | store, inventory and WhatsApp integration |

---

## 8) system-permissions-who-sees-what

- **السوق:** eg | **الحكم:** publish-after-fixes | **الأولوية:** P2 (مفيش خرق قواعد) | **الدرجة:** 73/100، نظيف من الادعاءات وعملي، لكن فيه فصحى كتير ومفيهوش القانون المصري لحماية البيانات اللي بقى ملزم. | **ترتيب النشر:** 10

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | fact/GEO (إضافة) | «- **بيانات العملاء الشخصية:** أرقام تليفون وعناوين.» | فرصة قانونية حقيقية وقابلة للاقتباس | «- **بيانات العملاء الشخصية:** أرقام تليفون وعناوين. وفي مصر، قانون حماية البيانات الشخصية رقم 151 لسنة 2020 ولايحته التنفيذية اللي صدرت في نوفمبر 2025 بيحطوا التزامات على أي نشاط بيجمع بيانات شخصية ويعالجها، فتقليل مين يشوف البيانات دي جزء من الالتزام مش رفاهية. والتفاصيل القانونية اسأل فيها مستشار قانوني.» | انظر الحقائق |
| 2 | GEO | «**ابدأ من الأدوار مش من الأشخاص.**» | ناقص المصطلح المعروف | «**ابدأ من الأدوار مش من الأشخاص، وطبّق مبدأ «أقل صلاحية لازمة» (Least Privilege): كل دور ياخد اللي شغله محتاجه بس.**» | مبدأ أمني معروف |
| 3 | language | «2. **لكل دور اكتب ما يحتاج أن يشوفه:** اللي يخص شغله فقط.» | فصحى مكسورة | «2. **قدام كل دور اكتب هو محتاج يشوف إيه:** اللي يخص شغله بس.» | — |
| 4 | language | «4. **اجعل الحذف والاعتماد لشخص أو اثنين بس:** المسؤولين.» | فصحى | «4. **خلّي الحذف والاعتماد في إيد شخص أو اتنين بس:** المسؤولين.» | — |
| 5 | language | «- **موظف ساب الشغل وحسابه مازال مفتوح:** وده خطر حقيقي.» | فصحى | «- **موظف ساب الشغل وحسابه لسه مفتوح:** وده خطر حقيقي.» | — |
| 6 | language | «- **إعطاء الكل صلاحية كاملة عشان البساطة:**» / «- **نسيان غلق حساب موظف غادر:** باب مفتوح بلا سبب.» | فصحى | «- **إنك تدي الكل صلاحية كاملة عشان تسهّل:**» / «- **نسيان قفل حساب موظف ساب الشغل:** باب مفتوح من غير سبب.» | — |
| 7 | language | «### كم دور أحتاج في النظام؟» / «شخص أو اثنين مسؤولين في الإدارة» / «حسابه لازم يتقفل في نفس اليوم، ومراجعة ما كان يقدر يشوفه.» | فصحى | «### محتاج كام دور في النظام؟» / «شخص أو اتنين مسؤولين في الإدارة» / «حسابه لازم يتقفل في نفس اليوم، وتراجع كان بيقدر يشوف إيه.» | — |
| 8 | language | «موظف المخزن مش محتاج يشوف رواتب الفريق» | «رواتب» مقابل «مرتبات» تحت في نفس المقال | «...مرتبات الفريق» | — |
| 9 | language (EN) | "it blocks their work and pushes them around the rules." | تعبير غلط | "it blocks their work and pushes them to work around the rules." | — |
| 10 | meta/SEO | title «الصلاحيات: مين يشوف إيه في النظام» | الكلمة المستهدفة «صلاحيات المستخدمين» مش في العنوان | انظر تحت | — |

### الحقائق اللي اتراجعت
- قانون 151/2020: اللايحة التنفيذية صدرت بقرار وزاري 816 لسنة 2025 بتاريخ 1 نوفمبر 2025، ومهلة توفيق الأوضاع سنة (انتهت 1/11/2026): **verified (مصادر مكاتب محاماة متعددة)**: https://cms.law/en/are/legal-updates/egypt-s-pdpl-executive-regulations-issued-one-year-compliance-countdown-begins ؛ https://www.bakermckenzie.com/en/insight/publications/2026/01/egypt-important-data-protection-update ؛ https://www.clydeco.com/en/insights/2026/01/egypt-regulatory-update-on-data-privacy . رقم القرار ورد «81» في مصدر واحد، فالمقترح ما يذكرش رقم القرار.
- الجدول «خمس أدوار» = 5 صفوف ✔.

### الكلمة والنية
- kw «صلاحيات المستخدمين في النظام» **مش في 04** (مفيش بيانات بحث للموضوع ده خالص). مقال دعم (P3 في 03b) بيخدم الروابط والـGEO أكتر من الترافيك. ما فيش بديل مدعوم.
- **Title/H1 AR:** «صلاحيات المستخدمين في النظام: مين يشوف إيه ومين يعدل إيه؟»
- **metaTitle AR (46):** «صلاحيات المستخدمين في النظام: مين يشوف إيه؟»
- **Title EN:** "User Permissions in a Business System: Who Sees and Edits What"

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback) | صلاحيات مضبوطة في نظام ERP مخصص | role permissions in a custom ERP |
| هنا → `/ar/blog/what-is-erp-simple-explanation` | يعني إيه ERP | what ERP is |
| هنا → `/ar/blog/how-to-train-your-team-on-a-new-system` (عند «اشرحله إزاي بيشوف اللي يخصه») | تدريب الفريق على السيستم | training your team |
| `what-is-erp-simple-explanation` → هنا | صلاحيات المستخدمين في النظام | user permissions |

---

## 9) unify-online-and-branch-sales

- **السوق:** eg | **الحكم:** publish-after-fixes | **الأولوية:** P0 (Demo مرتين) | **الدرجة:** 71/100، فكرة «مصدر واحد للمخزون» مشروحة كويس ومثال صحيح، لكن فيه فصحى كتير وFAQ مالوش لازمة. | **ترتيب النشر:** 4

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | rule | «وعندنا Demo جاهز لمتجر ومخزون وبوت واتساب لحالة الأوردر، تقدر تشوف فيه الفكرة. وتفاصيل شغلك بتتحدد معاك.» | Demo | «وطريقة الربط بتتحدد حسب المنصة اللي متجرك عليها ونظام الكاشير في الفرع، وده بنراجعه معاك قبل أي حاجة.» | البريف |
| 2 | rule | FAQ «### ممكن أشوف مثال؟ عندنا Demo جاهز لمتجر ومخزون وبوت واتساب لحالة الأوردر.» | Demo | «### أبدأ الربط بأنهي منتجات؟ بعشرة منتجات من اللي بتتباع كتير في القناتين، لأن أي فرق فيهم هيظهر بسرعة.» | — |
| 3 | rule (EN) | "We have a ready demo of a store..." (القسم + FAQ "Can I see an example?") | نفس | "How the link works depends on your store platform and the branch's cashier system, which we review with you first." + FAQ "Which products do I start linking with? Ten products that sell often in both channels, because any gap in them shows quickly." | — |
| 4 | claim | «### هل نظامكم يربط المتجر والمخزون؟ نعم، بنربط الأنظمة بالمتاجر والمخزون والواتساب، والتفاصيل بتتحدد معاك.» | «نعم» فصحى؛ والجملة عامة بزيادة | «### بتربطوا المتجر بالمخزون؟ أيوه، ربط المتجر بالمخزون والواتساب جزء أساسي من شغلنا، والطريقة بتتحدد حسب المنصة اللي متجرك عليها.» | قدرة أساسية في البريف |
| 5 | language | «المشكلة مش إن عندك قناتين، المشكلة إن كل قناة ما تعرف الثانية.» | فصحى/خليجي | «...المشكلة إن كل قناة مش عارفة التانية بتعمل إيه.» | — |
| 6 | language | «## ما معنى توحيد المبيعات؟» | فصحى | «## يعني إيه توحيد المبيعات؟» | — |
| 7 | language | «الفرع باع 4 قطع في النهاردة وما حدثش المتجر» | «في النهاردة» غلط | «الفرع باع 4 قطع النهاردة ومحدش حدّث المتجر» | — |
| 8 | language | «6. **جرب على منتجات قليلة أولًا:** ثم وسع.» / الخلاصة «ثم ربط القنوات به.» | فصحى | «6. **جرّب على منتجات قليلة الأول:** وبعدين وسّع.» / «وبعدين تربط القنوات بيه.» | — |
| 9 | language | «- **أكواد مختلفة لنفس المنتج:** الربط ما هيقدر يعرفه.» / «من أكثر من قناة» / «يشتري من الاثنين» / «من أي قناة جاءت» | فصحى/مكسور | «الربط مش هيعرف إنه نفس المنتج.» / «من أكتر من قناة» / «من الاتنين» / «من أي قناة جت» | — |
| 10 | language | «يعني كام باعت الأونلاين، وكام باع الفرع» | تذكير/تأنيث مش متسق | «يعني الأونلاين باع كام، والفرع باع كام» | — |

### الحقائق اللي اتراجعت
- 12−4 = 8 ✔؛ 10−8 = 2 ✔.
- مفيش ادعاءات منصات بالاسم ✔.

### الكلمة والنية
- kw «توحيد مبيعات الأونلاين والفرع» **مش في 04** (مكتوب كاسم موضوع). المدعوم: **«سيستم مخازن ومبيعات»** (AC strong)، «سيستم مبيعات اونلاين» (medium، lead 4)، «ربط كاشير شوبيفاي» (medium). الأقرب للنية: «سيستم مخازن ومبيعات» + «ربط الكاشير بالمتجر الإلكتروني».
- **Title/H1 AR:** «توحيد مبيعات الأونلاين والفرع: مخزون واحد للمتجر والكاشير»
- **metaTitle AR (55):** «توحيد مبيعات الأونلاين والفرع في سيستم مخازن ومبيعات واحد»
- H2 يتضاف: «إزاي تربط الكاشير في الفرع بالمتجر الإلكتروني؟» (يستبدل «المصدر الأساسي للمخزون: مين بيكتب ومين بيقرأ؟» أو يكون عنوان فرعي تحته).

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback) | سيستم مخزون واحد للفرع والأونلاين | one stock system for branch and online |
| هنا → `/ar/blog/connect-store-inventory-whatsapp-in-one-system` | ربط المتجر بالمخزون | store-inventory integration |
| هنا → `/ar/blog/store-inventory-not-accurate-causes-and-fix` | ليه أرقام المخزون بتختلف | why stock numbers drift |
| هنا → `/ar/blog/monthly-stocktake-takes-days-how-to-make-it-easier` (عند «اليوم الأول: جرد فعلي») | جرد أسرع | faster stocktakes |

---

## 10) ksa-custom-or-ready-erp-for-small-business-in-saudi

- **السوق:** ksa | **الحكم:** **rewrite** (حوالين فاتورة وسلة وزد) + دمج `ksa-build-your-system-step-by-step-one-unit-at-a-time` فيه | **الأولوية:** P1 | **الدرجة:** 58/100، صادق ومفيهوش خرق قواعد، لكن مالوش سياق سعودي حقيقي، ومكرر مع مقال التكلفة، وبيقول للقارئ السعودي إننا مركزين على مصر. | **ترتيب النشر:** 11

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | commercial | «نركز حاليًا على السوق المصري أولًا، ونحن ما نعلن حاليًا عن توافق مع متطلبات الفوترة الإلكترونية السعودية، ولا عن تكامل جاهز مع منصات متاجر معينة.» | بيقتل الهدف التجاري للمقال (ليدز)، و«ونحن ما نعلن» خليط فصحى وعامية | «نبني أنظمة مخصصة ونربطها بالمتجر والواتساب والمخزون. وما نعلن حاليًا عن توافق جاهز مع متطلبات فاتورة ولا عن ربط جاهز مع منصة متاجر بعينها، فإذا كان نظامك لازم يرتبط بمنصة فاتورة، نحدد المطلوب معك من مصادر الهيئة الرسمية قبل أي التزام.» | 03b؛ قواعد البريف (صدق بدون ادعاء) |
| 2 | fact (قسم ناقص) | — | أهم شرط سعودي غايب | قسم جديد بعد الجواب المختصر: «## الفوترة الإلكترونية (فاتورة): شرط قبل أي اختيار **أي نظام فواتير في السعودية لازم يلتزم بمتطلبات هيئة الزكاة والضريبة والجمارك. المرحلة الأولى (الإصدار) بدأت في 4 ديسمبر 2021، والمرحلة الثانية (الربط والتكامل مع منصة فاتورة) بدأت في 1 يناير 2023 على موجات، والهيئة تبلغ كل موجة قبل موعدها بستة أشهر على الأقل.** فقبل ما تختار جاهز أو مخصص، اسأل: هل النظام يدعم متطلبات المرحلة الثانية لموجتك؟ وارجع لموقع الهيئة zatca.gov.sa لمعرفة موجتك.» | zatca.gov.sa (انظر الحقائق) |
| 3 | math/units | «والباقي كم ساعة يوميًا يأخذ يدويًا؟» / EN "And how many hours a day does the rest take by hand?" | المثال بالأسبوع | «والباقي كم ساعة في الأسبوع يأخذ يدويًا؟» / "how many hours a week" | 03b |
| 4 | math | «فالمجموع 3 × 2 = 6 ساعات في الأسبوع، يعني 6 × 4 = 24 ساعة في الشهر.» | الشهر مش 4 أسابيع بالظبط | «...يعني تقريبًا 6 × 4 = 24 ساعة في الشهر، على اعتبار الشهر 4 أسابيع.» | — |
| 5 | rule (توضيحي) | «- **تعبت من الحلول المؤقتة:** النظام الجاهز يغطي 7 من 10 والباقي تسويه بيدك.» | رقم مكتوب كحقيقة قبل ما يتعلّم كمثال | «- **تعبت من الحلول المؤقتة:** مثلًا لو النظام الجاهز يغطي 7 من 10 من متطلباتك والباقي تسويه بيدك.» | — |
| 6 | link/merge | «الأحسن تبدأ بجزء وتوسّع بعدين. وهذا نشرحه في مقال لاحق عن البدء بوحدة وحدة.» | وعد بمقال هيتدمج (12 قسم 7: ksa-build ما يتنشرش) | «الأحسن تبدأ بوحدة واحدة تحل أكثر مشكلة تتعبك، وتوسّع بعد ما تثبت. ويكون النظام مصمم من البداية بحيث الوحدات الجاية تستخدم نفس بيانات المنتجات والعملاء.» + قسم قصير مدموج من ksa-build | 12-INTERNATIONAL قسم 7 |
| 7 | language | «- **كلاهما:** يحتاج تدريب للفريق وتجهيز للبيانات.» | فصحى | «- **الاثنين:** يحتاجون تدريب للفريق وتجهيز للبيانات.» | — |
| 8 | meta | metaDescEn (158) | > 155 | «Ready-made or custom ERP for a small business in Saudi Arabia? When each fits, Fatoorah e-invoicing, Salla and Zid, with a worked example.» (138) | — |
| 9 | meta | metaTitleEn (56) | + « \| ETQAN» = 64 | «Custom vs Ready-Made ERP in Saudi Arabia» (40) | — |
| 10 | overlap | أقسام «وش التكاليف الخفية في الخيارين؟» و«كيف تقيّم الشركة اللي بتبني لك نظام مخصص؟» | مكررة مع المقال الحي erp-crm-system-cost-small-business | تتقصر لسطرين + رابط: «والتفاصيل في [وش يرفع تكلفة نظام ERP](/ar/blog/erp-crm-system-cost-small-business).» | 03b |

### الحقائق اللي اتراجعت
| الحقيقة | الحالة | المصدر |
|---|---|---|
| المرحلة الأولى (الإصدار) 4 ديسمبر 2021 | **verified (رسمي)** | https://zatca.gov.sa/en/MediaCenter/News/Pages/E-Invoicing-Phase-2-ntegration.aspx |
| المرحلة الثانية على موجات من 1 يناير 2023، والإبلاغ قبل 6 أشهر | **verified (رسمي)** | نفس الرابط + https://zatca.gov.sa/en/MediaCenter/News/Pages/Phase2-Wave2-Integration-Criteria.aspx |
| حدود إيرادات الموجة الأولى (مليار مقابل 3 مليار) | **unverifiable** (تضارب) + فيها عملة، فما تتكتبش | Crowe مقابل Invopop |
| الحساب: 7/10 = 70% ✔، 3×2 = 6 ✔، 6×4 = 24 (تقريب) | ✔ مع ملاحظة | — |

### الكلمة والنية
- kw «ERP مخصص ولا جاهز» **مش في 04**. المدعوم سعوديًا: **«برنامج erp في السعودية» / «برامج erp في السعودية»** (AC strong، lead 4، feasibility 2). نية تجارية مقارنة. فيه custom erp saudi (intl).
- **Title/H1 AR:** «نظام ERP جاهز ولا مخصص لمنشأتك الصغيرة في السعودية؟ فاتورة وسلة وزد»
- **metaTitle AR (46):** «برنامج ERP في السعودية: جاهز ولا مخصص لمنشأتك؟»
- slug حسب 12-INTERNATIONAL: `custom-vs-ready-erp-saudi-arabia`.
- لهجة: سعودي مقبول؛ يراجعه متحدث سعودي قبل النشر (12 قسم 6).

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback) | تطوير نظام ERP مخصص لمنشأتك | custom ERP development |
| هنا → `/ar/blog/ksa-e-invoicing-fatoorah-small-business-guide` | الفوترة الإلكترونية (فاتورة) للمنشآت الصغيرة | Fatoorah for small businesses |
| هنا → `/ar/blog/ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom` | ربط سلة وزد بالمخزون | Salla/Zid inventory integration |
| هنا → `/ar/blog/erp-crm-system-cost-small-business` (حي) | وش يرفع تكلفة نظام ERP | what drives ERP cost |
| هنا → `/ar/blog/build-app-for-gulf-market-saudi-uae-kuwait` (حي) | متطلبات السوق الخليجي | Gulf market requirements |
| `erp-crm-system-cost-small-business` (حي) → هنا | لو منشأتك في السعودية | if your business is in Saudi Arabia |

---

## 11) start-with-one-module-instead-of-a-huge-system

- **السوق:** eg | **الحكم:** publish-after-fixes | **الأولوية:** P2 | **الدرجة:** 76/100، أنضف مقال في الدفعة (مفيش ادعاءات، المثال صحيح، المنطق سليم)، لكن الكلمة مخترعة ومفيش روابط. | **ترتيب النشر:** 8

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | language | «### هل البدء بموديول واحد معناه إن النظام ناقص؟\n\nلا. النظام بيتصمم...» | «لا» فصحى في FAQ مصري | «لأ. النظام بيتصمم...» | — |
| 2 | language | «- **تصميم الموديول بمعزل عن اللي جاي:** فيصعب ربطه بعدين.» | فصحى | «- **تصميم الموديول من غير ما تفكر في اللي جاي:** فربطه بعدين بيبقى صعب.» | — |
| 3 | language | «اجتمع مع اتنين أو تلاتة ممن هيستخدموا الموديول» | «ممن» فصحى | «اقعد مع اتنين أو تلاتة من اللي هيستخدموا الموديول» | — |
| 4 | language | «قبل ما تبدأ في الثاني.» | فصحى | «قبل ما تبدأ في التاني.» | — |
| 5 | language | «اشرك الناس اللي هيستخدموه فعلًا» | إملاء | «شارك الناس اللي هيستخدموه فعلًا في القرار» | — |
| 6 | link | «ولما تكلم أي شركة، ابدأ بالورقة دي، مش بقايمة ميزات.» | مفيش رابط للمقال المكمّل | «ولما تكلم أي شركة، ابدأ بالورقة دي، مش بقايمة ميزات. والطريقة بالتفصيل في [إزاي تجهز متطلبات المرحلة الأولى](/ar/blog/prepare-your-requirements-before-contacting-a-software-company).» | linkmap صف 134 |
| 7 | link | «سجل الأرقام دي أسبوعين قبل التسليم، وبعد التسليم بشهر قارنها.» | مكان طبيعي لرابط | يتضاف: «وشرحنا الطريقة في [إزاي تعرف إن السيستم نجح](/ar/blog/how-to-know-your-new-system-succeeded).» | linkmap صف 135 |
| 8 | overlap (EN) | النسخة الإنجليزي كلها | 12-INTERNATIONAL: تشابه 38% مع ksa-build EN → لو الاتنين اتنشروا إنجليزي = cannibalization | ksa-build ما يتنشرش (يتدمج في مقال 10)، فالإنجليزي هنا يفضل هو الوحيد | 12 قسم 2/7 |

### الحقائق اللي اتراجعت
- 2×26 = 52، 1×26 = 26، 0.5×26 = 13، المجموع 91 ✔؛ 52/91 = 0.571 ≈ 57% ✔.
- notes «عرض الشريك الأول (فكرة فقط)»: مش مستخدم في النص ✔ (ما يتكتبش عرض أو سعر).

### الكلمة والنية
- kw «نظام مخصص بالتدريج» **مش في 04** (03b قسم 5 صنّفها «اسم موضوع مش جملة بحث»). مفيش بديل في 04 بنفس النية؛ أقرب كلمات تجارية «عمل سيستم مخازن» و«تكلفة نظام erp» بتخص مقالات تانية. **القرار:** يفضل المقال كدعم لمقال التكلفة (لتقليل التكلفة) من غير تغيير الكلمة، ويتراقب في Search Console بعد النشر.
- العنوان والـmeta سليمين وأطوالهم مناسبة. اقتراح بسيط للـH1: «ابدأ بموديول واحد بدل نظام ضخم: إزاي تبني نظامك على مراحل» (يدخل «على مراحل» اللي هي صيغة بحث أطبع).

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback) | نظام ERP بيتبني على مراحل | an ERP built in phases |
| هنا → `/ar/blog/erp-crm-system-cost-small-business` (حي) | تكلفة نظام ERP | ERP cost |
| هنا → `/ar/blog/prepare-your-requirements-before-contacting-a-software-company` | تجهيز متطلبات المرحلة الأولى | preparing phase-one requirements |
| هنا → `/ar/blog/how-to-know-your-new-system-succeeded` | تعرف إزاي إن السيستم نجح | how to tell the system worked |
| `erp-crm-system-cost-small-business` (حي) → هنا | تبدأ بموديول واحد بدل نظام ضخم | start with one module |

---

## 12) how-to-know-your-new-system-succeeded

- **السوق:** eg | **الحكم:** publish-after-fixes (متأخر كدعم بعد الشراء) | **الأولوية:** P3 | **الدرجة:** 65/100، الفكرة سليمة وصادقة («ما نضمن نتائج»)، لكن العامية مخلوطة بفصحى وخليجي في كل قسم، والكلمة مخترعة. | **ترتيب النشر:** 12

### لازم يتصلح

| # | النوع | النص الحالي | المشكلة | النص المقترح | مصدر/دليل |
|---|---|---|---|---|---|
| 1 | language | «فما فيه قرار يتبني عليها.» | خليجي | «فمفيش قرار بيتبني عليها.» | — |
| 2 | language | «لأنك بعد ما يبدأ ما تقدر ترجع تقيس اللي كان.» | خليجي | «لأنك بعد ما يبدأ مش هتقدر ترجع تقيس اللي كان.» | — |
| 3 | language | «1. **اختار مؤشرين أو ثلاثة بس:** ربطهم بالمشكلة الأصلية.» | فعل غلط + فصحى | «1. **اختار مؤشرين أو تلاتة بس:** مرتبطين بالمشكلة الأصلية.» | — |
| 4 | language | «3. **حدد متى هتقيس تاني:**» / «4. **اتفق من متى يقف الشيت القديم:**» | فصحى | «3. **حدد إمتى هتقيس تاني:**» / «4. **اتفق إمتى الشيت القديم يتقفل:**» | — |
| 5 | language | «لو بعد النظام قيستها ولقيتها 20 ساعة» | إملاء | «لو بعد النظام قِستها ولقيتها 20 ساعة» | — |
| 6 | language | «وما نضمن نتائج معينة مسبقًا.» | خليجي | «ومش بنضمن نتايج معينة مقدمًا.» | — |
| 7 | language | FAQ: «### متى أقيس نجاح النظام؟» / «وقبلها تكون قاست الوضع الحالي لتقارن.» / «### كم مؤشر أقيس؟» / «اثنين أو ثلاثة» / «### هل تضمنون نتائج معينة؟ لا، ... نفهم معك المشكلة» / «### ماذا لو الفريق رجع للشيتات؟» | فصحى/خليجي + «قاست» تأنيث غلط | «### إمتى أقيس نجاح النظام؟» / «وقبلها تكون قِست الوضع الحالي عشان تقارن.» / «### أقيس كام مؤشر؟» / «اتنين أو تلاتة» / «### بتضمنوا نتايج معينة؟ لأ، ... بنفهم معاك المشكلة» / «### طب لو الفريق رجع للشيتات؟» | — |
| 8 | language | «النظام هيفضل بيخدمك مش بيتنسي.» / «كل ثلاثة أشهر» | إملاء + فصحى | «...مش بيتنسى.» / «كل تلات شهور» | — |
| 9 | overlap | — | قسم «إزاي تعرف إن النظام الجديد ناجح؟» في مقال الحضور (5) بيكرر نفس الفكرة | يتشال من مقال 5 ويحيل هنا (بند 11 هناك) | — |
| 10 | link | «اكتب المشكلة الأصلية، واختار مؤشرين مرتبطين بيها» | مفيش روابط خالص | بعد «أمثلة على مؤشرات حسب نوع شغلك» يتضاف: «ولو عايز تعرف الأرقام اليومية اللي تتابعها بعد كده، شوف [الأرقام اليومية اللي صاحب الشغل لازم يشوفها](/ar/blog/daily-dashboard-numbers-business-owner-should-see).» | linkmap صف 167 |

### الحقائق اللي اتراجعت
- 52−20 = 32 ✔؛ 32/52 = 0.615 ≈ 62% ✔. والـ52 ساعة متسقة مع مثال مقال الموديول (تصميم ذكي، يفضل).

### الكلمة والنية
- kw «قياس نجاح نظام الشغل» **مش في 04** ومفيش بديل. جمهور بعد الشراء (03b: deprioritize). يفضل كدعم للروابط.
- **Title/H1 AR (اختياري):** «إزاي تعرف إن نظامك الجديد نجح؟ مؤشرات بسيطة قبل وبعد»
- الـmeta سليمة.

### روابط تتضاف
| من → إلى | anchor AR | anchor EN |
|---|---|---|
| هنا → `/ar/services/custom-software-development` (fallback) | تطوير نظام إدارة مخصص | custom management system development |
| هنا → `/ar/blog/daily-dashboard-numbers-business-owner-should-see` | الأرقام اليومية | daily numbers |
| هنا → `/ar/blog/how-to-train-your-team-on-a-new-system` (عند «المشكلة غالبًا في التدريب») | تدريب الفريق | team training |
| هنا → `/ar/blog/start-with-one-module-instead-of-a-huge-system` (في المثال) | البداية بموديول واحد | starting with one module |

---

## التداخل والتنافس (Cannibalization) على مستوى الـ36

| المجموعة | الحالة | القرار |
|---|---|---|
| monthly-stocktake + store-inventory-not-accurate (مجدول 21/12) | قايمة الأسباب متكررة تقريبًا | الجرد = إجراء؛ الأسباب تتقصر لسطرين + رابط (بند 8 في مقال 4) |
| academy-subscription-renewal + teacher-accounts-and-payouts | قسمين كاملين عن حساب حصص المدرسين + العنوان فيه «حسابات المدرسين» | التجديد بس، والعنوان يتغير (مقال 3) |
| student-attendance + how-to-know-your-new-system-succeeded | قسم «النظام الجديد ناجح» | يتشال من الحضور |
| what-is-erp + erp-crm-system-cost (حي) + ksa-custom-or-ready | قسم «جاهز ولا مخصص» مكرر | يتقصر في التعريفي ويحيل للتكلفة؛ السعودي يتكتب حوالين فاتورة/سلة/زد |
| start-with-one-module + ksa-build-your-system (EN 38% تطابق) | تنافس إنجليزي مباشر | ksa-build يتدمج في ksa-custom-or-ready وما يتنشرش |
| whatsapp-customers-getting-lost + crm-for-small-service-company + quotations | نفس الجمهور | الواتساب = أدوات وبداية؛ الـCRM = pillar؛ روابط بينهم |
| order-tracking + whatsapp-order-status-bot | سؤال «العميل يتابع أوردره» | order-tracking = الحالات والمرتجعات؛ البوت يحيل عليه |
| unify-online-and-branch + monthly-stocktake + connect-store-inventory | منطقة المخزون | unify = قنوات البيع؛ الجرد = العد؛ connect = pillar |

---

## الملخص

| # | slug | السوق | الحكم | الأولوية | الدرجة | ترتيب النشر | أهم مشكلة |
|---|---|---|---|---|---|---|---|
| 1 | what-is-erp-simple-explanation | eg | publish-after-fixes | P0 | 72 | 1 | Demo + ادعاء فاتورة + 25 بدل 20 |
| 2 | whatsapp-customers-getting-lost-follow-up | eg | publish-after-fixes | P0 | 74 | 2 | Demo «CRM مع AI Copilot» + «جواله/الدوام» |
| 3 | academy-subscription-renewal-and-teacher-accounts | eg | publish-after-fixes (تضييق) | P0 | 66 | 7 | Demo + تداخل مع مقال المدرسين |
| 4 | monthly-stocktake-takes-days-how-to-make-it-easier | eg | publish-after-fixes | P0 | 70 | 5 | Demo ×2 + تناقض «إيقاف البيع» |
| 5 | student-attendance-and-fee-collection-without-paper | eg | publish-after-fixes (تقصير) | P0 | 68 | 3 | Demo ×2 + «8 ونص» بدل 8:20 |
| 6 | e-invoicing-egypt-and-custom-business-system | eg | **rewrite** | P0 | 40 | 9 | «أنظمتنا متوافقة» ×6 + صفر معلومات رسمية |
| 7 | order-tracking-and-returns-management-for-online-stores | eg | publish-after-fixes | P0 | 70 | 6 | Demo ×2 + ناقصه رفض الاستلام (COD) |
| 8 | system-permissions-who-sees-what | eg | publish-after-fixes | P2 | 73 | 10 | فصحى + ناقصه قانون 151/2020 |
| 9 | unify-online-and-branch-sales | eg | publish-after-fixes | P0 | 71 | 4 | Demo ×2 + فصحى |
| 10 | ksa-custom-or-ready-erp-for-small-business-in-saudi | ksa | **rewrite** + دمج ksa-build | P1 | 58 | 11 | مفيش سياق سعودي + «مركزين على مصر» |
| 11 | start-with-one-module-instead-of-a-huge-system | eg | publish-after-fixes | P2 | 76 | 8 | فصحى بسيطة + مفيش روابط |
| 12 | how-to-know-your-new-system-succeeded | eg | publish-after-fixes (متأخر) | P3 | 65 | 12 | خليط فصحى وخليجي |

### أهم 5 تعديلات عاجلة
1. **e-invoicing-egypt:** شيل «أنظمتنا متوافقة مع الفاتورة الإلكترونية» من القسم والـFAQ (عربي وإنجليزي، 6 مرات)، وأضف المعلومات الرسمية المراجَعة: الفاتورة مقابل الإيصال، أكواد GS1/EGS، التوقيع الإلكتروني، مراجعة المنظومة الفورية. وغيّر anchor الـlinkmap صف 177.
2. **ادعاء الـDemo في 7 مقالات** (what-is-erp، whatsapp، academy-renewal، stocktake، attendance، order-tracking، unify): الجمل المقترحة جاهزة للصق فوق، ومعاها FAQ بديل لكل «ممكن أشوف مثال؟».
3. **what-is-erp:** شيل جملة «بنبنيه متوافق معها» وصحّح «فاضل 25» لـ«فاضل 20 والحقيقة 10» (عربي وإنجليزي).
4. **monthly-stocktake:** صحّح بند «توقيف البيع أثناء الجرد» المتناقض، وغيّر الرابط الوحيد من how-to-choose لمقال أسباب المخزون.
5. **student-attendance:** «8 ساعات ونصف» تبقى «8 ساعات و20 دقيقة»، وغيّر الكلمة لـ«برنامج حضور وغياب الطلاب» (أقوى فرصة ترتيب في الدفعة: AC strong ×6، SERP ضعيف).

### المصادر
- ETA/GS1: https://gs1eg.org/en/tools/eta-free-egs/ ، https://www.deloitte.com/middle-east/en/services/tax/perspectives/importing-requirements-for-e-invoices-gs1-codes-and-prohibited-goods.html ، https://learn.microsoft.com/en-us/dynamics365/finance/localizations/emea-egy-e-invoices ، https://edicomgroup.com/electronic-invoicing/egypt ، https://www.cleartax.com/eg/en/e-invoicing-egypt ، https://sdk.invoicing.eta.gov.eg
- الإيصال الإلكتروني: https://kpmg.com/us/en/taxnewsflash/news/2025/07/tnf-egypt-new-taxpayers-required-to-comply-with-mandate-to-issue-electronic-receipts-for-b2c-transactions.html ، https://www.comarch.com/trade-and-services/data-management/legal-regulation-changes/egypt-expands-e-receipt-requirements-for-b2c-transactions-from-september-2025/
- حماية المستهلك 181/2018: https://www.wipo.int/wipolex/ar/legislation/details/19866 ، https://english.ahram.org.eg/NewsContent/50/0/409645/AlAhram-Weekly/0/INTERVIEW-Safeguarding-consumer-rights-in-Egypt.aspx ، https://www.ftc.gov/system/files/documents/public_events/316871/egyptamalehsan.pdf
- حماية البيانات 151/2020: https://cms.law/en/are/legal-updates/egypt-s-pdpl-executive-regulations-issued-one-year-compliance-countdown-begins ، https://www.bakermckenzie.com/en/insight/publications/2026/01/egypt-important-data-protection-update ، https://www.clydeco.com/en/insights/2026/01/egypt-regulatory-update-on-data-privacy
- ZATCA: https://zatca.gov.sa/en/MediaCenter/News/Pages/E-Invoicing-Phase-2-ntegration.aspx ، https://zatca.gov.sa/en/MediaCenter/News/Pages/Phase2-Wave2-Integration-Criteria.aspx
- واتساب بيزنس: https://whatsappbusiness.com/resources/resource-library/automation-101-whatsapp-business-app/ ، https://whatsappbusiness.com/products/business-app-features/
