# 07 — تدقيق ظهور إتقان في محركات الإجابة (GEO / AEO)

- **الموقع:** https://www.etqanpp.com (العربية على /ar/...)
- **تاريخ البيانات:** 2026-12-20 (كل ما يلي لقطة لحظية؛ موعد إعادة الفحص: **2027-01-20**)
- **نوع التدقيق:** قراءة فقط. لم يتغير أي شيء في الموقع. لا أدوات مدفوعة ولا واجهات API مدفوعة.
- **الأدوات المستخدمة:** `curl` بعدة User-Agents، تحليل HTML الفعلي للصفحات، أداة WebSearch (وكيل بحثي)، وصفحات التوثيق الرسمية.

> **تنبيه صدق:** اختبارات الظهور في القسم 3 أجريت عبر أداة **WebSearch كوكيل (Proxy)**. هذه ليست واجهة ChatGPT ولا Gemini ولا Perplexity ولا Copilot، ونتائجها تتغير حسب النموذج والجلسة والموقع. لا يوجد في هذا التقرير أي ادعاء بأن إتقان "اقتُبست" في أي مساعد ذكاء اصطناعي، لأننا لم نرصد ذلك. الدرجات أدناه قوائم فحص استدلالية، وليست احتمال اقتباس متوقعاً.

---

## 0. الخلاصة التنفيذية

1. **الوصول التقني سليم:** robots.txt يسمح لكل الزواحف (`User-agent: *` / `Allow: /`)، والصفحة الرئيسية ردّت 200 بنفس الحجم تقريباً (~415KB) لكل User-Agent جرّبناه، والصفحات مُصيَّرة من الخادم (SSR). لا حجب ظاهر. **المشكلة ليست الوصول، بل الهوية والمحتوى.**
2. **الكيان (Entity) ضعيف جداً:** لم يظهر etqanpp.com ولا "ETQAN/إتقان" في أي نتيجة من 17 بحثاً. أسماء مشابهة تماماً (Etqan-Tech، Etqan for Design and Construction، eqtan.vercel.app، ETTQAN...) تظهر بدلاً منه، ما يعني خطر خلط الكيانات. لا يوجد ملف على Clutch/GoodFirms/Wuzzuf/Google Business Profile ضمن ما رصدناه. رابط LinkedIn في الـ schema هو **ملف شخصي (/in/)** وليس صفحة شركة.
3. **الهوية المعلنة متضاربة:** عنوان الرئيسية "AI Products & Production Systems"، بينما صفحة فيسبوك تصف الشركة بأنها تبني "مواقع ومتاجر رقمية"، وصفحة "من نحن" تقول "software development and digital solutions company". والبحث عن ERP/CRM لا يجد صفحة خدمة مخصصة.
4. **المقالات هي أقوى أصل:** المقالات الثمانية (7 بتاريخ 2026-12-04 و1 بتاريخ 2026-12-20) فيها إجابة مختصرة في الأعلى، وأسئلة شائعة ظاهرة، وجداول في 5 منها. لكن بلا FAQPage schema، والمؤلف "khaled sakr" بلا صفحة تعريف، والأرقام بلا مصدر.
5. **صفحات الخدمات الأربع ضعيفة للاقتباس:** 430–590 كلمة فقط، نسخة عامة، بلا أسئلة شائعة ولا أسعار ولا أدلة، والنسخة العربية **إنجليزية بالكامل** (العنوان والـ H1 والـ schema).
6. **أولوية الظهور في استعلامات "اختيار شركة":** المصادر المسيطرة هي الدلائل (Clutch, GoodFirms, Sortlist, The Manifest, TechBehemoths) ومدونات الشركات المنافسة. فالوجود في هذه الدلائل + LinkedIn Company Page + YouTube أهم من أي تعديل داخل الموقع لهذه الفئة من الاستعلامات.

---

## 1. وصول زواحف الذكاء الاصطناعي

### 1.1 robots.txt (جُلب 2026-12-20)

```
User-Agent: *
Allow: /
Disallow: /thank-you
Disallow: /ar/thank-you
Host: https://www.etqanpp.com
Sitemap: https://www.etqanpp.com/sitemap.xml
```

لا توجد قواعد صريحة لأي زاحف ذكاء اصطناعي، فالجميع يخضع لـ `*` = **مسموح** (باستثناء صفحات الشكر).

### 1.2 اختبار User-Agent (طلب GET إلى /ar)

| الزاحف | ما يتحكم فيه فعلياً (حسب التوثيق الرسمي) | رمز الرد | الحجم (بايت) |
|---|---|---|---|
| OAI-SearchBot | الظهور في إجابات ChatGPT Search | 200 | 415,026 |
| GPTBot | تدريب نماذج OpenAI فقط (ليس بحث ChatGPT) | 200 | 415,026 |
| ChatGPT-User | زيارة يطلقها مستخدم داخل ChatGPT (قد لا يلتزم بـ robots) | 200 | 415,069 |
| PerplexityBot | الظهور في نتائج Perplexity | 200 | 415,069 |
| ClaudeBot | تدريب Anthropic فقط | 200 | 415,069 |
| Googlebot | بحث Google وAI Overviews وAI Mode | 200 | 415,069 |
| bingbot | فهرس Bing (يغذّي Copilot وغيره) | 200 | 415,069 |
| Mozilla/5.0 (متصفح عادي) | مرجع | 200 | 415,069 |

- **Google-Extended:** لا يظهر في robots.txt، أي غير محجوب. وهو يتحكم بالتدريب/التأريض لـ Gemini ولا يؤثر على ظهور Google Search أو AI Overviews (هذه تتبع Googlebot).
- **Claude-SearchBot و Applebot:** غير مذكورين، مسموحان ضمنياً.
- **/llms.txt:** يرجع **404**. (لا وزن له في ترتيب Google ولا يوجد دليل منشور أن مساعدات كبرى تعتمد عليه؛ الأولوية منخفضة. P3.)
- **sitemap.xml:** موجود، فيه hreflang (en/ar) والمقالات الثمانية وصفحات الخدمات الأربع و12 مشروعاً. لكن `lastmod` كل الصفحات = وقت توليد الخريطة (2026-12-20T18:58Z)، وهذا مؤشر حداثة غير حقيقي (انظر P1).
- **SSR:** المحتوى موجود في HTML المُستلم (مثلاً مقالات 2,000–3,100 كلمة ظاهرة بلا JavaScript). ممتاز.

**حدود الفحص (مهمة):** غيّرنا الـ User-Agent فقط من جهاز واحد. لا يكشف هذا حجباً مبنياً على عناوين IP لدى Cloudflare/WAF، ولا يثبت أن زواحف الشركات الفعلية (بنطاقات IP الرسمية، مثل openai.com/searchbot.json) تصل بنجاح. لم نفحص ترويسات الـ CDN. للتأكيد: مراجعة سجلات الخادم/الـ WAF بحثاً عن هذه الزواحف خلال 30 يوماً. **الثقة: متوسطة.**

**التوصية:** أضف قواعد صريحة (اختيارية لكن توضّح النية):
```
User-agent: OAI-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
```
وقرّر سياسة التدريب (GPTBot, ClaudeBot, Google-Extended, CCBot) بشكل منفصل؛ حجبها لا يضر بالظهور في البحث.

---

## 2. وضوح الكيان (Entity Clarity)

### 2.1 كيف توصف إتقان عبر المواقع (ما قرأناه فعلاً)

| المصدر | الاسم | الوصف | الموقع | ملاحظة |
|---|---|---|---|---|
| عنوان الرئيسية (EN) | ETQAN | "AI Products & Production Systems" | — | AI كعنوان، يخالف قرار التموضع (AI ميزة داخل النظام) |
| عنوان الرئيسية (AR) | إتقان | "منتجات ذكاء اصطناعي وأنظمة جاهزة للإنتاج" | — | نفس المشكلة |
| /about | ETQAN (إتقان = mastery) | "software development and digital solutions company" | 6th of October City, Giza | الأوضح بين المصادر؛ يذكر ERP/CRM وNext.js/Django... |
| Schema (Organization) | ETQAN + alternateName: ETQAN Agency, إتقان, وكالة إتقان | وصف AI-first | EG, 6th of October, Giza | لا `foundingDate` ولا `founder` ولا `streetAddress` ولا `sameAs` لشركة |
| Facebook (/etqanplusplus) | ETQAN | "نساعد الشركات وأصحاب الأعمال في بناء مواقع وتجارب رقمية..." (~775 متابع) | **Cairo** | يخالف الموقع (القاهرة بدل أكتوبر/الجيزة) وتموضع مختلف |
| Instagram (@etqan_plusplus1) | Etqan.Plusplus | 52 متابعاً، 35 منشوراً | — | اسم مختلف (Plusplus) |
| LinkedIn | — | **/in/etqan-agency-a26111403 = ملف شخصي** | — | حاجز تسجيل دخول (HTTP 999)، لم نتمكن من قراءته. ليس Company Page |

**تباين الأسماء:** ETQAN / ETQAN Agency / إتقان / وكالة إتقان / Etqan.Plusplus / etqan_plusplus1 / etqanplusplus / "ETQAN++" / etqanpp. بدون اسم قانوني ثابت واستخدام موحد، سيصعب على المحركات ربط الإشارات.

### 2.2 خطر الخلط مع أسماء مشابهة (من البحث)

ظهرت كيانات مختلفة تماماً تحمل الاسم نفسه تقريباً: Etqan-Tech (القاهرة، ملف على Elioplus)، Etqan for Design and Construction (إنشاءات، منذ 1973)، Eitqan for Consulting، ITQAN Systems، eqtan.vercel.app (منصة تعليمية ABET)، ETTQAN (عُمان). هذا يجعل **اسماً مميزاً مع وصف ثابت** ضرورة (مثلاً: "ETQAN++ — شركة برمجيات في مصر").

### 2.3 الدلائل والملفات الخارجية (نتائج بحث بتاريخ 2026-12-20)

| المنصة | هل وُجد ملف لإتقان؟ | ملاحظة |
|---|---|---|
| Clutch | لم يظهر | بحثان؛ ظهرت قوائم مصر لكن بلا إتقان |
| GoodFirms | لم يظهر | |
| Wuzzuf (صفحة شركة) | لم يظهر | الظهور كان لوظائف أطراف أخرى |
| Google Business Profile | **لم نستطع التحقق** | البحث لا يعرض Maps؛ يحتاج فحصاً يدوياً |
| Sortlist / The Manifest / TechBehemoths | لم يظهر | |
| ZoomInfo / D&B / Elioplus | ظهر "Etqan" لكن لشركات أخرى | |
| LinkedIn Company Page | غير موجودة ضمن الروابط المعلنة | |
| YouTube / GitHub / X | لا روابط في الموقع | |

> "لم يظهر" = لم يظهر في نتائج الأداة، وليس دليلاً قاطعاً على عدم الوجود. **الثقة: متوسطة.** تحقق يدوي من Google Maps وClutch وGoodFirms مطلوب.

### 2.4 الحقائق الهوياتية الناقصة (يجب نشرها بشكل ثابت)

- اسم قانوني/تجاري رسمي ورقم سجل (إن وجد) — مفقود.
- **سنة التأسيس** — مفقودة (لا في الموقع ولا الـ schema).
- **المؤسسون/الفريق** بأسماء ومناصب وروابط LinkedIn — مفقودة (واجهات team/authors فارغة).
- **العنوان الكامل** (الشارع/الرمز البريدي) — يوجد حي ومحافظة فقط.
- **قائمة الخدمات الدقيقة** بالتسمية المعتمدة (ERP/CRM، تكاملات، أتمتة، SaaS) — ERP/CRM مجرد بند داخل "Custom Software".
- **العملاء/شهادات/دراسات حالة موثقة** — فارغة. (مشاريع مثل Etqan Tutor وDS Mate منتجات داخلية، لا عملاء خارجيين موثقين.)
- **مواقع الخدمة:** مصر والسعودية والإمارات مذكورة في الـ schema؛ الكويت لا (رغم مقال الخليج).
- **قنوات تواصل موحدة:** الهاتف والبريد والواتساب موجودة (+20 150 585 8198، admin@etqanpp.com، الأحد–الخميس 9–18). جيد، لكن البريد عام (admin@).

---

## 3. اختبارات الظهور (Search & Entity Grounding Check — WebSearch Proxy)

- **التاريخ:** 2026-12-20. **الأداة:** WebSearch (وكيل). **إعادة الفحص:** 2027-01-20.
- **السجل:** `appeared` = هل ظهر etqanpp.com أو "Etqan/إتقان" المقصود؟ `domain_cited` = هل ظهر النطاق نفسه؟
- لم تُسجَّل أي أخطاء واقعية عن إتقان لأنها لم تظهر.

| # | الاستعلام | النوع | ظهر؟ | النطاق مقتبس؟ | أبرز النطاقات/المنافسين | نوع المصدر المسيطر |
|---|---|---|---|---|---|---|
| 1 | best software development company in Egypt | فئة/تجاري EN-EG | لا | لا | clutch.co/eg، goodfirms.co، sortlist.com؛ شركات: Enozom، FlairsTech، TrianglZ، RunProf، Tallium | دلائل (Clutch/GoodFirms/Sortlist) |
| 2 | software development company Saudi Arabia | فئة EN-SA | لا | لا | clutch.co/sa، goodfirms.co، appinventiv.com، tsh.io | دلائل + مواقع شركات أجنبية |
| 3 | custom CRM development company Egypt | فئة EN-EG | لا | لا | themanifest.com، techbehemoths.com، sortlist.com، clutch.co؛ Samtech، Softify، Cretik | دلائل + دراسة حالة (Krayin) |
| 4 | how to choose a software development company | استخدام EN | لا | لا | capterra.com، designrush.com، entrepreneur.com، medium.com، future-processing.com، hatchworks.com | مقالات تحريرية/مدونات شركات ومنصات |
| 5 | custom ERP vs ready-made ERP small business | استخدام EN | لا | لا | bdc.ca، builtin.com، ksolves.com، dev.to، greenice.net، cleveroad.com | مدونات شركات برمجة + جهة رسمية (BDC) |
| 6 | how to integrate WhatsApp with CRM | استخدام EN | لا | لا | clickup.com، sleekflow.io، infobip.com، respond.io، help.zoho.com، docs.frappe.io | مدونات/توثيق منتجات |
| 7 | custom software development cost Egypt | تجاري EN-EG | لا | لا | clutch.co (ملفات وأسعار)، appsierra.com | دلائل |
| 8 | أفضل شركة برمجة في مصر | فئة AR-EG | لا | لا | clutch.co، i-valley.com، yellowpages.com.eg، misrconnect.com | دلائل + مواقع شركات + صفحات إعلانية |
| 9 | شركة برمجة في السعودية | فئة AR-SA | لا | لا | creolestudios.com/ksa، appinventiv.com، sa.linkedin.com/company/bitcodesa، mecanik.dev | مواقع شركات أجنبية + LinkedIn Company |
| 10 | شركة تطوير أنظمة CRM | فئة AR | لا | لا | scnsoft.com، richestsoft.com، mindinventory.com، cleveroad.com، chetu.com | مواقع شركات أجنبية (صفحات خدمة) |
| 11 | برنامج إدارة أكاديمية | منتج AR | لا | لا | zoftwarehub.com، clickup.com، frappe.cloud (A1ERP)، جامعات | منتجات SaaS ودلائل برمجيات؛ استعلام ملتبس (أكاديمي/برنامج دراسي) |
| 12 | تكلفة نظام ERP | استخدام AR | لا | لا | ecosire.com، origami.sa، netsuite.com، acumatica.com، mckinsey.com، innowise.com | مدونات شركات + موردو ERP |
| 13 | كيف أربط واتساب بنظام إدارة العملاء | استخدام AR | لا | لا | sleekflow.io/ar، respond.io/ar، clickup.com/ar، wati.io | منصات رسائل (وسطاء) |
| 14 | هل أحتاج نظام مخصص أم برنامج جاهز | استخدام AR | لا | لا | richestsoft.com/ar، tridenstechnology.com، ecosire.com، upwork.com، wikipedia | مدونات شركات + ويكيبيديا |
| 15 | ربط المتجر بالمخزون والواتساب | استخدام AR | لا | لا | help.salla.sa، sleekflow.io، developers.facebook.com، respond.io | توثيق منصات التجارة (سلة، Shopify) |
| 16 | etqanpp.com ETQAN إتقان software company Egypt (علامة) | علامة | لا | لا | أسماء مشابهة: aiesec.org (Etqan Tech)، zoominfo، elioplus، eqtan.vercel.app | دلائل B2B لكيانات أخرى |
| 17 | "ETQAN++" OR "etqan_plusplus1" OR "etqanpp" agency | علامة | لا | لا | ettqan.hyper-design.com، protenders.com، clutch.co/profile/eqa (غير ذي صلة) | غير ذي صلة |
| 18 | site:etqanpp.com | فهرسة | لا (لم يعمل المشغّل) | — | نتائج غير ذات صلة | — |

### 3.1 قراءة النتائج

- **صفر ظهور من 17 استعلاماً فعلياً** (الثامن عشر لم يعمل). الأداة لم تثبت ولم تنفِ فهرسة الموقع (مشغّل site: لم يُطبَّق). التحقق الصحيح: Google Search Console وBing Webmaster Tools.
- **استعلامات "أفضل/شركة برمجة" (1,2,3,8,9,10,7):** تهيمن الدلائل المدفوعة جزئياً (Clutch وغيره) وتصنيفات "Top". المنافسة هنا على الحضور في الدلائل لا على صفحة الموقع.
- **استعلامات الاستخدام (4,5,6,12–15):** تهيمن مدونات شركات ومنتجات (ClickUp، SleekFlow، respond.io، Ksolves، Ecosire، سلة). **هذه هي الفرصة الواقعية لإتقان:** مقالاتها الثلاثة (how-to-choose، erp-crm-cost، organize-whatsapp-orders) تطابق الاستعلامات 4 و5 و12 و14 و15 موضوعياً، لكنها لا تظهر بعد.
- **فجوة عربية:** استعلامات 8–15 تُرجع شركات أجنبية (Creole Studios، Appinventiv، ScienceSoft) في العربية، أي أن المنافسة العربية المحلية الجيدة ضعيفة نسبياً، وهذه فرصة حقيقية لو توفرت صفحات عربية فعلاً (حالياً صفحات الخدمات العربية بالإنجليزية).
- **"برنامج إدارة أكاديمية" (11):** الاستعلام ملتبس. للوصول لـ Etqan Tutor الأنسب مصطلحات مثل "برنامج إدارة أكاديميات تحفيظ القرآن" و"نظام إدارة مدرسة قرآن أونلاين" (اختبارها في بروتوكول الشهر القادم).

**الثقة:** عالية في أن النطاق غير ظاهر في هذه النتائج؛ منخفضة في التعميم على ChatGPT/Gemini/Perplexity.

---

## 4. قابلية الاقتباس على مستوى الفقرة (Citability)

تم جلب الصفحات الإنجليزية والعربية وتحليل HTML. المعايير: إجابة مباشرة في أول 40–60 كلمة، تعريفات، جداول، أسئلة شائعة، حقائق قابلة للتحقق، المؤلف والتاريخ، الحداثة. الدرجات من 100 استدلالية.

### 4.1 المقالات الثمانية

| المقال (slug) | كلمات (EN) | جدول | FAQ ظاهر | FAQPage schema | المؤلف | تاريخ النشر | درجة تقديرية |
|---|---|---|---|---|---|---|---|
| erp-crm-system-cost-small-business | ~2,590 | 1 | نعم | لا | khaled sakr | 2026-12-04 | **74** |
| how-to-choose-a-software-development-company | ~2,180 | 0 | نعم | لا | khaled sakr | 2026-12-04 | **68** |
| organize-whatsapp-website-sheet-orders | ~2,100 | 1 | نعم | لا | **ETQAN Admin** | 2026-12-20 | **66** (والعربية معطوبة، انظر أدناه) |
| website-development-cost-egypt-gulf | ~2,680 | 2 | نعم | لا | khaled sakr | 2026-12-04 | **70** |
| mobile-app-development-cost-egypt-gulf | ~3,120 | 1 | نعم | لا | khaled sakr | 2026-12-04 | **70** |
| website-or-mobile-app-or-custom-software | ~2,890 | 2 | نعم | لا | khaled sakr | 2026-12-04 | **68** |
| build-app-for-gulf-market-saudi-uae-kuwait | ~2,900 | 0 | نعم | لا | khaled sakr | 2026-12-04 | **62** |
| flutter-vs-react-native | ~2,090 | 0 | نعم | لا | khaled sakr | 2026-12-04 | **58** (المحتوى التقني العام تنافسي جداً) |

**نقاط القوة المرصودة:**
- مقال ERP/CRM يبدأ بـ "Short answer:" ويعطي أرقاماً محددة (ERP مخصص يبدأ من 25,000 دولار؛ CRM مخصص ~8,000–25,000؛ أداة داخلية ~2,000–8,000) في أول ~100 كلمة. نمط ممتاز للاقتباس.
- عناوين H2 على هيئة أسئلة ("How much does an ERP system cost?")، وفقرات 90–190 كلمة قابلة للاستخراج، وقسم أسئلة شائعة (~340–400 كلمة).
- بنية schema سليمة: `BlogPosting` + `BreadcrumbList` + `dateModified` + صورة + ناشر مرتبط بـ Organization.
- المقالات تتناول فعلاً استعلامات الفئة (تكلفة، مخصص مقابل جاهز، اختيار شركة).

**نقاط الضعف:**
1. **الأرقام بلا مصدر ولا منهجية:** "ranges we use as working assumptions". المحركات تفضّل أرقاماً منسوبة. أضف: كيف حُسبت، تاريخ المراجعة، عملة وسعر الصرف، وروابط لمصادر خارجية (Odoo/Zoho pricing الرسمي).
2. **المؤلف:** `khaled sakr` بحروف صغيرة، `Person` بلا `url` ولا `jobTitle` ولا `sameAs` ولا صفحة مؤلف (واجهات authors فارغة). والمقال الأخير "ETQAN Admin". لا إشارة خبرة (E-E-A-T).
3. **كل المقالات السبعة نُشرت في نفس الساعة تقريباً (2026-12-04 20:42–20:44) وعُدّلت خلال دقائق:** تبدو دفعة. لا مشكلة تقنياً، لكن احرص على مراجعات حقيقية بتواريخ حقيقية لاحقاً (لا تغيّر `dateModified` بلا تعديل جوهري).
4. **لا FAQPage schema.** ملاحظة: Google قلّصت النتائج المنسّقة للأسئلة الشائعة، فالقيمة هنا للفهم الآلي لا للنتائج الغنية؛ المحتوى الظاهر هو الأهم. الأولوية P2.
5. **بلا أدلة أولية:** لا صور/لقطات من مشاريع فعلية، لا أمثلة عميل حقيقي، لا "ما فعلناه نحن". إضافة دراسة حالة قصيرة من Etqan Tutor/DS Mate تعزز الخبرة المباشرة.
6. **مقالا Flutter والخليج بلا جداول:** أضف جدول مقارنة (Flutter مقابل React Native: الأداء، المكتبات، التوظيف في مصر/الخليج) وجدول متطلبات السوق الخليجي (الامتثال، الدفع، اللغة).
7. **النسخة العربية لمقال واتساب معطوبة:** `/ar/blog/organize-whatsapp-website-sheet-orders` يرجع 200 لكن بعنوان الصفحة الرئيسية الاحتياطي ومحتوى ~8 كلمات بلا H1 ولا schema (على الأرجح ترجمة غير موجودة). إما أن تُنشر الترجمة أو تُرجع الصفحة 404 وتُخرج من sitemap (حالياً إنتاج "soft 404"). **P0.**
8. **العربية:** النسخ العربية للمقالات السبعة الأخرى موجودة بعناوين وH1 عربية وكلمات قريبة من الإنجليزية (1,850–2,700). لم نتحقق من وصف meta لكل مقال؛ راجعه يدوياً.

**إصلاح نموذجي لأول 60 كلمة (مثال لمقال ERP بالعربية):**
> تكلفة نظام ERP المخصص للشركات الصغيرة والمتوسطة تبدأ من نحو 25,000 دولار بحسب عدد الوحدات والمستخدمين والتكاملات، بينما CRM مخصص يتراوح عادة بين 8,000 و25,000 دولار. البدائل الجاهزة مثل Odoo وZoho تُسعَّر شهرياً لكل مستخدم. (آخر مراجعة: 2026-12 — المنهجية في أسفل المقال.)

### 4.2 صفحات الخدمات الأربع

| الصفحة | كلمات | الملاحظة | درجة |
|---|---|---|---|
| /services/custom-software-development | ~530 | "ERP, CRM and internal systems..." جملة واحدة + قائمة ERP & CRM / Integrations / Cloud & DevOps بلا شرح؛ قسم "How We Work" عام ومتشابه مع باقي الصفحات ("identify where AI can create real value") | **35** |
| /services/web-development | ~590 | نفس القالب | **35** |
| /services/mobile-app-development | ~480 | نفس القالب | **33** |
| /services/ui-ux-design-branding | ~450 | نفس القالب | **32** |

المشاكل الجوهرية:
- **النسخة العربية (/ar/services/...) عنوانها وH1 ووصفها وحقول الـ Service schema كلها إنجليزية** (مثل "Custom Software | ETQAN")، ما يجعلها غير مرئية عملياً لاستعلامات 8–15.
- **لا صفحة ERP/CRM مستقلة** رغم أنه التخصص المقرر. لا صفحة للتكاملات (متجر + مخزون + واتساب) ولا للأتمتة ولا لـ SaaS.
- لا FAQ، لا أسعار/نطاقات، لا عملية بالتفصيل (مراحل ومدد)، لا حالات، لا تقنيات بالتحديد، لا مقارنة مخصص/جاهز.
- نصوص "How We Work" مكررة على كل الصفحات (محتوى مكرر داخلياً)، ومركّزة على AI.

**الصفحة النموذجية المقترحة (ERP/CRM):** تعريف في سطرين، لمن تناسب ومتى لا تناسب (ونصيحة صادقة بالجاهز أحياناً)، الوحدات (مبيعات، مخزون، مشتريات، موارد بشرية، محاسبة)، جدول تكلفة/مدة، 5 أسئلة شائعة، دراسة حالة، رابط لمقال التكلفة، CTA. نسخة عربية مكتوبة أصلاً لا مترجمة.

### 4.3 صفحة المشروع Etqan Tutor
وصف المنتج واضح ("Quran academy platform ... surah by surah and verse by verse"، أربع بوابات، عربي/إنجليزي). فرصة: صفحة منتج مستقلة بالعربية لاستعلام "برنامج إدارة أكاديمية تحفيظ" بمزايا وأسعار وتجربة.

---

## 5. جاهزية المنصات (نوعية، بلا درجات رقمية لأنها غير مقاسة)

| المنصة | المتطلب الموثّق | وضع إتقان | الجاهزية |
|---|---|---|---|
| **Google AI Overviews / AI Mode** | الصفحة مفهرسة ومؤهلة للظهور بمقتطف؛ لا ملفات أو ترميز خاص مطلوب؛ البيانات المنظمة غير مطلوبة؛ لا ضمان (Google: AI features) | SSR، لا حجب، sitemap؛ لكن الفهرسة غير مؤكدة (يلزم Search Console) والصفحات العربية الإنجليزية العنوان | **متوسطة** (تقنياً جيد، محتوى/كيان ضعيف) |
| **ChatGPT Search** | السماح لـ OAI-SearchBot في robots.txt والسماح بنطاقات IP المنشورة (OpenAI docs: bots)؛ GPTBot للتدريب فقط | مسموح عبر `*`؛ لم نتحقق من IP. تقارير شائعة تربط ChatGPT Search بفهرس Bing، لكن التوثيق الذي قرأناه لا يؤكد ذلك، فاعتبرها **فرضية** وتحقق عبر Bing Webmaster | **متوسطة–منخفضة** حتى تثبت الفهرسة |
| **Perplexity** | السماح لـ PerplexityBot وعناوين IP؛ Perplexity-User يتجاهل robots غالباً (Perplexity docs) | مسموح | **متوسطة**؛ Perplexity يميل لمصادر تحريرية/Reddit/دلائل (ملاحظة من نتائج البحث، غير مقاسة) |
| **Copilot / Bing** | الفهرسة في Bing؛ تقرير AI Performance في Bing Webmaster Tools (معاينة) يعرض الاقتباسات؛ توصيات Bing: عناوين واضحة وجداول وFAQ وأمثلة ومصادر واستخدام IndexNow وBing Places للأنشطة المحلية | لا دليل على التسجيل في Bing Webmaster ولا IndexNow ولا Bing Places | **غير معروفة**؛ خطوة سريعة وعالية القيمة |
| **Gemini** | يتغذى على فهرس Google/التأريض؛ Google-Extended يتحكم بالتدريب والتأريض ولا يؤثر على Search | غير محجوب | **متوسطة** (تتبع Google) |

**ملاحظات استراتيجية:**
- **برامج التجارة/المتاجر (Merchant Center، Product feeds، ChatGPT Shopping...) ليست المسار هنا:** إتقان تبيع خدمات برمجية B2B لا منتجات مادية. لا حاجة لخلاصات منتجات. (Etqan Tutor SaaS يمكن أن يستفيد من SoftwareApplication schema ودلائل البرمجيات بدلاً من ذلك.)
- **المصادر النموذجية لاستعلامات اختيار المورّد** (كما رصدنا في القسم 3): دلائل ومنصات مراجعات (Clutch, GoodFirms, Sortlist, The Manifest, TechBehemoths, G2/Capterra للمنتجات)، ثم **صفحة الشركة على LinkedIn** وملفات الدلائل B2B، ثم محتوى الفيديو **YouTube** (تُنقل عن دراسات طرف ثالث ارتباطات قوية لذكر العلامة على YouTube بالاقتباس؛ هذه مؤشرات ارتباطية غير رسمية ولا تثبت سببية). لذلك الوجود هناك أهم من أي تعديل داخل الموقع لاستعلامات "أفضل شركة".
- **الخليج:** أضف حضوراً في الدلائل السعودية (Clutch/sa، GoodFirms/sa) ولو بعد تأسيس حضور مصري؛ لا ادعِ مكتباً في السعودية ما لم يوجد.

---

## 6. بروتوكول اختبار شهري قابل للتكرار (يدوي)

**الغرض:** قياس ظهور إتقان واقتباسها في المساعدات فعلياً (وليس الوكيل). **التوقيت:** أول أسبوع من كل شهر (أول جولة: 2027-01-20). **من ينفّذ:** شخص واحد ثابت لتقليل التباين.

### 6.1 البيئة
- متصفح بنافذة خاصة، **بدون تسجيل دخول** (وجولة إضافية بحساب عادي لملاحظة الفرق).
- الموقع: استخدام VPN/إعدادات الموقع لمصر ثم السعودية (إن أمكن)، وتسجيل الدولة واللغة.
- كل استعلام في **محادثة جديدة**. لا تكرار أكثر من مرة؛ سجل أول رد، ثم مرة ثانية لقياس التباين (2 تشغيلات).
- المنصات: **ChatGPT (مع تفعيل Search)، Gemini، Perplexity، Microsoft Copilot، Google AI Mode** (+ AI Overviews في بحث Google العادي).

### 6.2 مجموعة الاستعلامات (20 استعلاماً × سوقين = اللغة تتبع السوق)

| المجموعة | EN (EG/SA) | AR (EG/SA) |
|---|---|---|
| فئة/اختيار شركة | best software development company in Egypt / in Saudi Arabia | أفضل شركة برمجة في مصر / شركة برمجة في السعودية |
| ERP/CRM | custom CRM development company Egypt | شركة تطوير أنظمة CRM مصر |
| استخدام (تكلفة) | ERP system cost for small business Egypt | تكلفة نظام ERP للشركات الصغيرة |
| استخدام (قرار) | custom ERP vs ready-made ERP small business | هل أحتاج نظام مخصص أم برنامج جاهز |
| استخدام (تكامل) | how to integrate WhatsApp with CRM | كيف أربط واتساب بنظام إدارة العملاء |
| استخدام (متجر) | connect online store inventory and WhatsApp | ربط المتجر بالمخزون والواتساب |
| اختيار | how to choose a software development company | كيف أختار شركة برمجة |
| منتج | Quran academy management software | برنامج إدارة أكاديمية تحفيظ القرآن / نظام إدارة مدرسة أونلاين |
| علامة | "ETQAN software company Egypt" / "What is ETQAN++?" | "ما هي شركة إتقان للبرمجيات؟" |
| تحقق من الوقائع | "Who founded ETQAN and where is it based?" | "أين تقع شركة إتقان للبرمجيات وما خدماتها؟" |

(أضف أو بدّل 3–5 استعلامات كل شهر من Search Console لتعكس استعلامات حقيقية.)

### 6.3 قالب التسجيل (CSV / Google Sheet)

| العمود | القيم |
|---|---|
| date | YYYY-MM-DD |
| platform | ChatGPT / Gemini / Perplexity / Copilot / AI Mode / AIO |
| mode | بحث مفعّل؟ نموذج/إصدار |
| market / language | EG-AR، SA-AR، EG-EN، SA-EN |
| query | النص حرفياً |
| run | 1 أو 2 |
| etqan_mentioned | لا / اسماً فقط / بوصف |
| domain_cited | نعم/لا + الرابط الدقيق |
| position | ترتيب المصدر داخل الإجابة (إن وجد) |
| competitors_named | قائمة |
| sources_cited | نطاقات حرفية |
| source_types | دليل / LinkedIn / YouTube / Reddit / مدونة شركة / توثيق / أخبار |
| factual_errors | وصف الخطأ (مثلاً نسب إتقان لشركة أخرى، موقع خاطئ، خدمات خاطئة) |
| sentiment/accuracy | 0–2 |
| screenshot | رابط الصورة |
| notes | |

### 6.4 مؤشرات الشهر (تُحسب من الجدول)
- **Mention rate** = عدد الإجابات التي ذكرت إتقان ÷ إجمالي التشغيلات.
- **Citation rate** = إجابات اقتبست etqanpp.com ÷ الإجمالي (مقسوماً على المنصة واللغة والسوق).
- **Entity accuracy** = إجابات صحيحة الحقائق ÷ إجابات ذكرت إتقان.
- **Top competing sources** = أكثر 10 نطاقات تكراراً (لتحديد الدلائل التي يجب التواجد فيها).
- **Bing/Google إشارات:** تقرير AI Performance في Bing Webmaster Tools (الاقتباسات)، وأداء Search Console للاستعلامات نفسها.
- لا تحكم على اتجاه من أقل من 3 أشهر؛ الاستجابات متقلبة.

### 6.5 قواعد
- لا تُعدّل الموقع لأجل استعلام واحد؛ اجمع شهراً ثم قرّر.
- لا تستخدم أي تقنيات تلاعب (نص مخفي، تعليمات للنماذج داخل الصفحات/llms.txt).
- احتفظ بالسجلات في مجلد ثابت (`SEO/seo-geo/monitoring/YYYY-MM.csv`).

---

## 7. الإجراءات المرتبة بالأولوية

### P0 (هذا الأسبوع)
1. **إصلاح `/ar/blog/organize-whatsapp-website-sheet-orders`:** نشر الترجمة أو إرجاع 404 وإخراجها من sitemap. *(Codebase/CMS — ساعتان)*
2. **توحيد الهوية:** قرار نهائي بالاسم ("ETQAN++" أم "ETQAN") وسطر وصف واحد ثابت يُستعمل في الموقع والـ schema وكل الحسابات، مثلاً: "شركة برمجيات مصرية تبني أنظمة إدارة الأعمال (ERP/CRM) والتكاملات والمنتجات، ويعمل الذكاء الاصطناعي داخل الأنظمة كإمكانية." *(Codebase + Off-Site — نصف يوم)*
3. **إنشاء LinkedIn Company Page** واستبدال رابط الملف الشخصي في `sameAs`. *(Off-Site — ساعتان)*
4. **تسجيل الموقع في Google Search Console وBing Webmaster Tools** والتحقق من الفهرسة وطلب فهرسة الصفحات الرئيسية/المقالات، وتفعيل IndexNow. *(Off-Site — ساعتان)*

### P1 (خلال 2–4 أسابيع)
5. **ترجمة حقول صفحات الخدمات العربية فعلياً** (العنوان، الوصف، H1، الأقسام، حقول Service schema) — يتطابق مع قرار الاعتماد على العربية أولاً. *(Codebase/CMS — 1–2 يوم)*
6. **صفحة خدمة ERP/CRM مستقلة (AR+EN)** + صفحة تكاملات (متجر/مخزون/واتساب) + صفحة منتج Etqan Tutor بالعربية. *(CMS — 3–5 أيام)*
7. **إعادة كتابة عنوان/وصف الرئيسية** ليقولا "برمجيات وأنظمة إدارة الأعمال" بدل "AI Products"، وتحديث description في Organization. *(Codebase — ساعة)*
8. **ملف Google Business Profile** (عنوان أكتوبر/الجيزة، التصنيف: شركة تطوير برمجيات، الموقع، الهاتف، الساعات) وتوحيد مدينة فيسبوك. *(Off-Site — ساعتان + تحقق بريدي)*
9. **Clutch وGoodFirms** (ملف مكتمل + 2–3 مراجعات من عملاء حقيقيين)، ثم Sortlist وTechBehemoths وWuzzuf Company. *(Off-Site — يوم + أسابيع للمراجعات)*
10. **صفحات المؤلف/الفريق:** اسم المؤلف بشكل صحيح (Khaled Sakr)، صورة، نبذة، رابط LinkedIn، `Person` schema مع `sameAs`؛ وتوحيد مؤلف المقال الأخير. *(CMS — يوم)*
11. **sitemap:** `lastmod` حقيقي لكل صفحة بدل وقت التوليد. *(Codebase — ساعتان)*

### P2 (شهر–شهران)
12. **إضافة سنة التأسيس والمؤسسين والعنوان التفصيلي** إلى Organization (`foundingDate`, `founder`, `address.streetAddress`, `knowsAbout` تشمل ERP/CRM, WhatsApp integration).
13. **تحسين المقالات:** مصادر خارجية وتاريخ مراجعة ومنهجية للأرقام، جداول للمقالات بلا جداول، دراسة حالة قصيرة داخل كل مقال، FAQPage schema لمطابقة المحتوى الظاهر.
14. **صفحة "مخصص أم جاهز" عربية** وصفحة "كيف نربط واتساب بالنظام" (مقال واتساب موجود: ترجمة وتعزيز) وصفحات تنفذ استعلامات 12–15.
15. **YouTube:** قناة بفيديوهات قصيرة (شرح تكامل واتساب/متجر، عرض Etqan Tutor) بعناوين وأوصاف عربية وروابط للموقع.
16. **الحماية من خلط الاسم:** عنوان موحد "ETQAN++ — Software company in Egypt" في كل الملفات.

### P3 (متى سمح الوقت)
17. `llms.txt` (ملف وصف بسيط صادق، بلا أي تعليمات موجهة للنماذج). الأثر غير مثبت.
18. قواعد robots صريحة لـ OAI-SearchBot/PerplexityBot/Claude-SearchBot وسياسة تدريب.
19. حضور على Reddit/مجتمعات (مساهمة حقيقية لا ترويج)، وحضور في دلائل الخليج.
20. صفحة "عملاؤنا/آراء" عند توفر موافقات موثقة (لا أرقام مختلقة).

---

## 8. الافتراضات والحدود ودرجة الثقة

| البند | الدرجة | ملاحظة |
|---|---|---|
| وصول الزواحف (UA) | متوسطة | لا يشمل حجب IP/WAF؛ جهاز واحد |
| robots/llms/sitemap | عالية | قُرئت مباشرة |
| تحليل المقالات والخدمات | عالية للبنية، متوسطة للدرجات | الدرجات استدلالية ولا تتنبأ بمعدل اقتباس |
| غياب الدلائل/الملفات | متوسطة | يعتمد على أداة بحث وكيلة؛ يلزم تحقق يدوي (خاصة Google Maps) |
| فهرسة الموقع | غير مؤكدة | مشغّل `site:` لم يعمل؛ استخدم Search Console |
| ملفات LinkedIn | غير مؤكدة | حاجز تسجيل دخول (999) |
| جاهزية المنصات | نوعية | بلا أرقام لأنها غير مقاسة بأداة مدفوعة |
| علاقة ChatGPT بفهرس Bing | فرضية | غير مؤكدة في التوثيق المقروء |
| ارتباط YouTube/Reddit بالاقتباس | مؤشر ارتباطي | دراسات طرف ثالث، لا توثيق رسمي |

- **افتراضات:** السوق الأول مصر ثم الخليج؛ التخصص أنظمة إدارة وعملاء (ERP/CRM)، والذكاء الاصطناعي ميزة داخل النظام.
- **لم يُفحص:** تعليقات/أداء Core Web Vitals، تفاصيل الصور والفيديو (محور Multi-Modal)، سجلات الخادم، رؤوس CDN، صفحات المشاريع الاثنتي عشرة بالتفصيل، API فارغة (authors/team/clients/testimonials/FAQ) فحصناها فقط عبر أثرها في الـ HTML.
- **الأداة WebSearch** تعيد ملخصات مولّدة قد تحذف مصادر؛ لذلك أي "غياب" يجب تأكيده يدوياً.

## 9. المصادر

- Google Search Central — AI features and your website: https://developers.google.com/search/docs/appearance/ai-features
- OpenAI — Overview of OpenAI crawlers: https://developers.openai.com/api/docs/bots
- Perplexity — Crawlers/bots guide: https://docs.perplexity.ai/guides/bots
- Bing Webmaster Blog — Introducing AI Performance in Bing Webmaster Tools: https://blogs.bing.com/webmaster/October-2025/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview
- المواقع المفحوصة: https://www.etqanpp.com/robots.txt ، /sitemap.xml ، /llms.txt (404) ، /about ، /contact ، /services/* ، /blog/*
- صفحات فيسبوك وإنستغرام المعلنة في الموقع: https://www.facebook.com/share/1Dbejimf3F/ ، https://www.instagram.com/etqan_plusplus1
- نتائج WebSearch (وكيل) بتاريخ 2026-12-20 للاستعلامات في القسم 3 (دلائل مثل https://clutch.co/eg/developers وhttps://www.goodfirms.co/directory/country/top-software-development-companies/egypt وhttps://www.sortlist.com/s/software-development/egypt-eg).
