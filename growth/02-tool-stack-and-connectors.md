# 02 — أدوات النمو والربط (Tool Stack & Connectors) لإتقان

> **تاريخ المراجعة:** 2026-12-21 · **النطاق:** بحث بس، ما اتعملش أي تسجيل ولا اشتراك في أي أداة.
> **الشركة:** إتقان (etqanpp.com)، فريق من 2 لـ 10 أفراد، بنعمل أنظمة ERP/CRM مخصوصة. البيع B2B، مصر الأول وبعدها السعودية والخليج.
> **تنبيه مهم:** الأسعار والحدود دي جاية من صفحات الشركات ومن مقالات مقارنة. كتير منها مكتوب بإيد منافسين أو مسوقين بالعمولة، والأرقام بتتغير كل كام شهر. أي رقم مكتوب جنبه **(تحقق)** معناه إن المصادر مختلفة عليه، فراجعه في صفحة الأسعار الرسمية قبل ما تدفع.

---

## 1) الخلاصة في سطور

- **ابدأوا بالمجاني:** GSC و Bing و GA4 و Clarity و Ahrefs Free و Looker Studio و Screaming Frog (النسخة المجانية) و HubSpot Free CRM و n8n (استضافة ذاتية) و Hunter أو Apollo المجاني للتجربة و ZeroBounce المجاني (100 فحص في الشهر).
- **لو التجربة نجحت، الترقية حوالي 120 لـ 290 دولار في الشهر:** Apollo Basic، وأداة إرسال واحدة (Instantly أو Smartlead)، ورصيد ZeroBounce، ومن غير إلزام Sales Navigator و Otterly Lite.
- **مش هنستخدمها دلوقتي:** Cognism (عقد سنوي بآلاف الدولارات)، Klaviyo (معمول للمتاجر الإلكترونية)، Profound (للشركات الكبيرة بس)، Similarweb المدفوع، Lemlist و Pipedrive و Zapier و NeverBounce (كلهم بيكرروا أدوات تانية في القائمة).
- **أكبر خطر قانوني:** اللائحة التنفيذية لقانون حماية البيانات المصري 151/2020 طلعت (قرار 816 لسنة 2025)، ومهلة توفيق الأوضاع خلصت في **1 نوفمبر 2026**. التسويق الإلكتروني المباشر محتاج **موافقة مسبقة** ومعاها **ترخيص أو تصريح منفصل**. يعني الـ cold email بكميات كبيرة في مصر **مخاطرة قانونية حقيقية**، ولازم نسأل محامي قبل ما نشغّل أي حملة.

---

## 2) الوضع الحالي اللي اتعمل فعلاً

| الخدمة | الحالة |
|---|---|
| Google Search Console | **متحقق منه** (Domain property) |
| Bing Webmaster Tools | **متحقق منه** |
| GA4 + Google Tag Manager | فيه Property، وكود التاج `GTM-TR382Z9V` |
| Microsoft Clarity | فيه مشروع |
| Ahrefs | المشروع **اتعمله import من GSC النهارده** |
| Similarweb | التسجيل **وقف عند خطوة رقم الموبايل الاحتياطي (recovery phone)** |
| Klaviyo | التسجيل **وقف عند خطوة عنوان الشركة**، وتوصيتنا إننا **ما نكملش** (السبب تحت) |

---

## 3) الـ Connectors الموجودة في بيئة Claude دي

**ملحوظة:** مش معنى إن الـ connector "موجود" إنه "متوصل". الموجود هنا هو اللي ظاهر في الجلسة:

| Connector | الحالة الحقيقية |
|---|---|
| `marketing:ahrefs` | موجود، بس **محتاج تفويض من `/mcp`**. ولازم كمان خطة Ahrefs مدفوعة (Lite أو أعلى)، لأن الـ MCP مش متاح للخطة المجانية |
| `marketing:similarweb` | موجود، بس **محتاج تفويض من `/mcp`**. وبيحتاج API key ورصيد بيانات مدفوع |
| `marketing:klaviyo` | موجود، بس **محتاج تفويض من `/mcp`**، ومش هنستخدمه |
| `sales:apollo` | موجود، بس **محتاج تفويض من `/mcp`** |
| `sales:clay` | موجود، بس **محتاج تفويض من `/mcp`** |
| `sales:hubspot` | موجود، بس **محتاج تفويض من `/mcp`** |
| `sales:lusha` | موجود، بس **محتاج تفويض من `/mcp`** |
| Supermetrics | **متوصل** في الجلسة. فيه Google Ads Keyword Planner، ومصدر بيانات لـ GSC و GA4 عن طريق `data_query`. ملحوظة: نسخة الـ plugin منه (`marketing:supermetrics`) لسه محتاجة تفويض |
| Gmail / Google Drive / Google Calendar / Notion | **متوصلين** |

> التفويض من `/mcp` لازم صاحب الحساب يعمله بنفسه. Claude مش بيقدر يبدأ OAuth لوحده، ومش هيطلب منكم أي كود أو token.

---

## 4) تقييم كل أداة

**الحكم:** 🟢 *استخدم دلوقتي (مجاني)* · 🟡 *جرّب بعدين* · 🔴 *مش محتاجينها*

### أ) بيانات العملاء المحتملين (Prospect data)

**Apollo.io**
- **بيعمل إيه:** قاعدة بيانات أشخاص وشركات، فيها إيميلات وأرقام، ومعاها sequences إرسال و CRM خفيف.
- **المجاني:** المصادر مختلفة. فيه اللي بيقول 900 رصيد في السنة (حوالي 75 في الشهر)، وفيه صفحات قديمة بتقول أكتر من كده بكتير **(تحقق)**.
- **سعر البداية:** Basic بـ 49 دولار للمقعد في الشهر لو الدفع سنوي، وحوالي 59 لـ 65 دولار لو شهري. رقم الموبايل بيستهلك 8 أرصدة.
- **API:** موجود. **MCP:** فيه رسمي من Apollo، ورابطه `https://mcp.apollo.io/mcp` (OAuth)، وموجود في دليل Claude من فبراير 2026.
- **تغطية مصر والخليج:** أضعف بشكل واضح من أمريكا وأوروبا. المراجعات بتقول إن أرقام الموبايل في الشرق الأوسط كتير منها ناقص، والمسميات الوظيفية قديمة. ما لقيناش أي اختبار منشور على مصر بالتحديد.
- **الامتثال:** الأداة بتجمع بيانات شخصية لناس ما وافقوش. في مصر والسعودية ده محتاج أساس قانوني، ومحتاج موافقة قبل أي تسويق (شوف قسم 6).
- **بيكرر:** Lusha و Hunter و Cognism، والإرسال بتاعها بيكرر Instantly.
- **الحكم:** 🟢 **ابدأوا بالمجاني للاختبار**، وبعدها 🟡 Basic لو التغطية طلعت كويسة.

**LinkedIn Sales Navigator**
- **بيعمل إيه:** بحث متقدم في LinkedIn، وقوائم leads، و50 InMail في الشهر.
- **المجاني:** مفيش، فيه تجربة مجانية بس. **السعر:** Core بـ 119.99 دولار في الشهر، أو 1,079.88 في السنة (حوالي 90 في الشهر).
- **API / MCP:** مفيش API عام للبيانات، ومفيش MCP رسمي.
- **تغطية مصر والخليج:** **الأحسن نسبياً** لصناع القرار في مصر والسعودية، لأن البيانات جاية من المستخدمين نفسهم.
- **الامتثال:** شروط LinkedIn **بتمنع** أي برنامج أو extension بيعمل scraping أو بيأتمت النشاط (بند 8.2)، والحسابات اللي بتخالف ممكن تتقفل. يعني استخدام يدوي بس، من غير PhantomBuster ولا extensions لسحب البيانات.
- **الحكم:** 🟡 **جرّبوه بعدين**، في الأسبوع 3، تجربة شهر واحد لشخص واحد بس.

**Clay**
- **بيعمل إيه:** جداول enrichment بتسحب من مزودين بيانات كتير مع بعض (waterfall)، ومعاها AI.
- **المجاني:** حوالي 100 data credit و500 action في الشهر **(تحقق)**. **سعر البداية:** Launch من حوالي 185 دولار في الشهر (الخطط اتغيرت في مارس 2026).
- **API:** موجود. **MCP:** فيه connector رسمي في دليل Claude ([claude.com/marketplace/connectors/clay](https://claude.com/marketplace/connectors/clay)).
- **تغطية مصر والخليج:** على قد المزودين اللي بيسحب منهم، يعني نفس ضعف Apollo بالظبط.
- **بيكرر:** Apollo و Lusha و Hunter مع بعض.
- **الحكم:** 🔴 **مش دلوقتي**، أغلى من حجمنا. نرجعله لو وصلنا لأكتر من 1,000 lead في الشهر.

**Lusha**
- **بيعمل إيه:** إيميلات وأرقام موبايل، ومعاها extension.
- **المجاني:** حوالي 40 رصيد في الشهر **(تحقق)**، والمصادر اتراوحت بين 40 و70. **السعر:** Pro بحوالي 52 لـ 70 دولار في الشهر.
- **API:** في الخطط المدفوعة بس. **MCP:** فيه رسمي، وموجود في دليل Claude، وLusha بتقول إنه شغال حتى على الخطة المجانية.
- **تغطية مصر والخليج:** فيه مراجعة على TrustRadius بتقول إن بيانات Lusha في الشرق الأوسط أحسن من Apollo، بس ده رأي مستخدم واحد. وLusha نفسها بتقول إن قوتها في الأسواق اللي بتتكلم إنجليزي.
- **الحكم:** 🟡 **نستخدم المجاني كمصدر مقارنة تاني** في الاختبار (أسبوع 1 و2)، ومن غير ترقية.

**Cognism**
- **بيعمل إيه:** بيانات B2B قوية في أوروبا، وأرقام متحقق منها بالتليفون (Diamond).
- **السعر:** مش منشور. متوسط العقد السنوي حوالي 36 ألف دولار حسب Vendr، والحد الأدنى بيتقال إنه حوالي 16.5 ألف دولار في السنة، وعقد 12 شهر.
- **مصر والخليج:** ما لقيناش أي دليل على تغطية مصر أو السعودية.
- **الحكم:** 🔴 **مش محتاجينها**، أكبر من ميزانيتنا وما لهاش دليل تغطية في السوق بتاعنا.

**Hunter.io**
- **بيعمل إيه:** بيلاقي إيميلات الشركة من الدومين، وبيتحقق منها، وفيه حملات بسيطة.
- **المجاني:** 50 رصيد في الشهر، والتحقق بنص رصيد **(تحقق)**. **سعر البداية:** Starter بـ 49 دولار شهري، أو حوالي 34 لو سنوي.
- **API:** موجود. **MCP:** فيه Remote MCP رسمي (الريبو القديم اتقفل، والتعليمات في `hunter.io/api-documentation#mcp`).
- **مصر والخليج:** بيشتغل على الدومين. يعني مفيد للشركات المصرية والسعودية اللي عندها موقع وإيميلات على الدومين بتاعها، وضعيف مع اللي بيستخدموا Gmail.
- **الحكم:** 🟢 **المجاني دلوقتي** لما نلاقي شركة وعايزين إيميل حد فيها.

### ب) التحقق من الإيميلات

**ZeroBounce**
- **المجاني:** 100 فحص في الشهر، بشرط التسجيل بإيميل دومين شركة. **الدفع حسب الاستخدام:** حوالي 39 دولار لكل 2,000 فحص (يعني 0.0195 للإيميل)، والاشتراك 10 آلاف فحص بـ 99 دولار في الشهر.
- **API:** موجود. **MCP:** فيه رسمي (`@zerobounce/mcp` على npm و GitHub).
- **الحكم:** 🟢 **دلوقتي**، وأي إيميل لازم يتفحص قبل ما نبعتله.

**NeverBounce**
- حوالي 8 دولار لكل 1,000 فحص، والرصيد بيخلص بعد 12 شهر. والمجاني تجربة بس (والمصادر مختلفة بين 100 و1,000 فحص).
- **بيكرر:** ZeroBounce. **الحكم:** 🔴 **مش محتاجينه** (أرخص بشوية لما الكمية تكبر، ممكن نرجعله بعدين).

### ج) الإرسال (Cold email)

| الأداة | سعر البداية تقريباً | MCP | ملاحظة |
|---|---|---|---|
| **Instantly** | 30 لـ 47 دولار في الشهر (حسب الدفع شهري أو سنوي) **(تحقق)** | فيه `mcp.instantly.ai` بـ API key، وحالته الرسمية مش واضحة | سعر ثابت مهما زاد عدد المستخدمين، وفيه warmup |
| **Smartlead** | 39 دولار في الشهر | فيه `mcp.smartlead.ai/mcp` حسب Smartlead نفسها | سعر ثابت |
| **Lemlist** | 55 لـ 79 دولار، **لكل مستخدم** | فيه `app.lemlist.com/mcp` (OAuth) | بيغلى بسرعة كل ما الفريق يكبر |

- **الحكم:** 🟡 **Instantly أو Smartlead، واحدة بس، في الأسبوع 3**، وبعد مراجعة قانونية. 🔴 Lemlist بيكرر نفس الشغل وأغلى.
- **مهم:** ابعتوا من **دومين فرعي أو دومين تاني** (مثلاً `etqan-erp.com`)، مش من `etqanpp.com` نفسه، عشان سمعة الدومين الأساسي ما تتأثرش. وظبطوا SPF و DKIM و DMARC.

### د) الـ CRM

**HubSpot Free CRM**
- **المجاني:** CRM مجاني، وفيه forms وإيميل تسويقي محدود **(تحقق الحدود الحالية)**. والـ connectors الخاصة بالـ AI متاحة لحد مستخدمين اتنين في الخطة المجانية.
- **API:** موجود. **MCP:** فيه رسمي، واتعلن GA في 13 أبريل 2026 على `mcp.hubspot.com`، والمكالمات بتتحسب من حدود الـ API العادية.
- **الحكم:** 🟢 **دلوقتي**، ده هيبقى "مصدر الحقيقة" لكل lead.

**Pipedrive**
- **السعر:** Lite حوالي 14 دولار سنوي أو 24 شهري، و Growth حوالي 39 أو 49. **مفيش خطة مجانية**، فيه تجربة 14 يوم بس.
- **MCP:** فيه رسمي من 30 يونيو 2026 (`mcp.pipedrive.ai/mcp`)، وموجود في دليل Claude.
- **الحكم:** 🔴 **بيكرر HubSpot Free**. نفكر فيه بس لو الـ pipeline بقى معقد وHubSpot المدفوع غالي علينا.

### هـ) الأتمتة

| الأداة | المجاني | MCP | الحكم |
|---|---|---|---|
| **n8n** | Community Edition مجانية لو استضفناها بنفسنا، والـ Cloud Starter حوالي 20 لـ 24 يورو في الشهر لـ 2,500 تنفيذ **(تحقق)** | فيه **Instance-level MCP** وفيه **MCP Server Trigger node** ([docs.n8n.io](https://docs.n8n.io/advanced-ai/accessing-n8n-mcp-server/)) | 🟢 **دلوقتي**، لأننا فريق تقني ونقدر نستضيفه بنفسنا |
| **Make** | 1,000 credit في الشهر، و2 scenarios شغالين | فيه رسمي (`mcp.make.com`) | 🟡 بديل لو ما عايزينش نستضيف n8n |
| **Zapier** | 100 task في الشهر، وكل مكالمة MCP بتاخد 2 task | فيه رسمي (`mcp.zapier.com`) | 🔴 بيكرر n8n، والمجاني بتاعه صغير |

### و) الإيميل التسويقي

**Klaviyo**
- **المجاني:** 250 profile و500 إيميل في الشهر. **المدفوع:** من 20 دولار.
- **MCP:** فيه رسمي (`mcp.klaviyo.com/mcp`)، بس لأصحاب صلاحية Owner أو Admin أو Manager.
- **هل يناسبنا؟** **لأ.** Klaviyo معمول للمتاجر الإلكترونية (Shopify وبيانات الطلبات والمنتجات). إحنا B2B بدورة بيع طويلة، والأنسب لنا nurture من HubSpot أو n8n مع Gmail.
- **الحكم:** 🔴 **مش محتاجينه، وما تكملوش التسجيل اللي واقف عند عنوان الشركة.**

### ز) SEO والتحليلات

**Ahrefs Free (اسمه كان Ahrefs Webmaster Tools)**
- **المجاني:** مواقع متحقق منها بلا حدود، و Site Audit بـ 5,000 crawl credit في الشهر لكل مشروع، و Site Explorer لحد 1,000 صف، و Web Analytics لحد مليون event.
- **Brand Radar (متابعة ظهور البراند في الـ AI):** **مدفوع ومش داخل في المجاني**، ومذكور إنه من حوالي 199 دولار في الشهر **(تحقق)**.
- **MCP:** رسمي (`api.ahrefs.com/mcp/mcp`)، بس **من خطة Lite وأعلى**. يعني الـ connector اللي في البيئة مش هيفيدنا على الخطة المجانية.
- **الحكم:** 🟢 **دلوقتي**، والمشروع خلاص اتعمله import من GSC.

**Similarweb**
- **المجاني:** بيانات تقريبية ومحدودة. **الـ MCP:** رسمي (`mcp.similarweb.com`)، بس محتاج API key ورصيد بيانات مدفوع. وفيه مصدر واحد (منافس) بيقول إن الباقات اللي بتشتغلها بنفسك اتشال منها الـ API في أكتوبر 2026 **(تحقق)**.
- **مصر والخليج:** بيانات المواقع الصغيرة المصرية غالباً هتبقى "غير كافية".
- **الحكم:** 🔴 **مش محتاجينه دلوقتي.** لو حد كمّل التسجيل عشان يشوف المنافسين، ما يدفعش. (التسجيل واقف عند رقم الموبايل الاحتياطي، والقرار ده لصاحب الحساب.)

**Screaming Frog**
- المجاني بيكرول لحد 500 URL، وده كفاية لموقعنا. والرخصة £199 في السنة. مفيش MCP رسمي.
- **الحكم:** 🟢 **دلوقتي**، مرة في الشهر.

**Looker Studio**
- مجاني، وفيه connectors أصلية لـ GSC و GA4 و Sheets. **MCP:** ما لقيناش MCP رسمي من Google ليه، والبديل إننا نسحب البيانات من Supermetrics المتوصل.
- **الحكم:** 🟢 **دلوقتي**، لوحة أسبوعية واحدة.

**Google Business Profile: هل نقدر نستخدمه من غير مكتب مفتوح للعملاء؟**
- شروط Google: لازم يكون عندك **مكان العملاء يقدروا يزوروه**، أو **بتروح للعملاء بنفسك**. ولو بتروح للعملاء ومعندكش محل عليه لافتة، يبقى مسموحلك بـ **profile واحد كـ service-area business وتخفي العنوان**.
- العنوان الافتراضي أو صندوق البريد **مش مقبول**، إلا لو المكتب فيه موظفين طول ساعات العمل.
- **عملياً لإتقان:** لو فعلاً بنروح لمقرات العملاء (جمع متطلبات، تركيب، تدريب)، نقدر نعمل profile كـ service-area ونخفي العنوان ونحدد المحافظات اللي بنخدمها. أما لو الشغل كله أونلاين، فإحنا **مش مؤهلين**، والـ profile ممكن يتوقف.
- **الحكم:** 🟡 **قرار صاحب الشركة.** لو الزيارات حقيقية، نعمله ونكتب العنوان بالظبط زي ما هو في السجل التجاري (NAP).

### ح) متابعة الظهور في محركات الـ AI (GEO)

| الأداة | سعر البداية | الحكم |
|---|---|---|
| **Otterly.AI** | Lite بـ 29 دولار في الشهر لـ 15 prompt | 🟡 **جرّبوه في الأسبوع 4** على 10 أسئلة بالعربي والإنجليزي |
| **Peec AI** | من حوالي 95 دولار، والتسعير اتغير لليورو وبقى حسب الدولة من أغسطس 2026 **(تحقق)** | 🟡 بعدين، لو Otterly ما كفاش |
| **Profound** | Enterprise بس (الخطط الصغيرة اتشالت في سبتمبر 2026) | 🔴 مش محتاجينه |
| **Ahrefs Brand Radar** | مدفوع | 🔴 دلوقتي |
| **البديل المجاني** | Google Sheet فيه 20 سؤال، بنسألهم كل أسبوع يدوياً في ChatGPT و Gemini و Perplexity و Copilot، ونسجل هل إتقان ظهرت أو اتذكرت | 🟢 **دلوقتي** |

---

## 5) جدول الربط (Connection Matrix)

| Service | Browser access | Native integration | API | MCP/Connector | Verified status | Next step |
|---|---|---|---|---|---|---|
| Google Search Console | نعم | GA4، Looker Studio، Ahrefs | نعم | عن طريق Supermetrics (متوصل) | ✅ متحقق (Domain property) | نربطه بـ GA4 ونعمل لوحة Looker |
| Bing Webmaster Tools | نعم | import من GSC | نعم | مفيش في البيئة | ✅ متحقق | نتأكد إن الـ sitemap اتبعت، ونفعّل IndexNow |
| GA4 + GTM (`GTM-TR382Z9V`) | نعم | GSC، Looker، Ads | نعم | عن طريق Supermetrics (متوصل) | ✅ موجود (لازم نتأكد إن البيانات بتوصل) | نعرّف conversions: form_submit و whatsapp_click و call_click |
| Microsoft Clarity | نعم | GA4 | محدود | مفيش | ✅ مشروع موجود | نربطه بـ GA4، ونراجع التسجيلات كل أسبوع |
| Ahrefs (Free) | نعم | GSC import | Lite وأعلى بس | `marketing:ahrefs`، موجود ومحتاج `/mcp`، ومش بيشتغل على المجاني | ✅ المشروع اتعمله import النهارده | أول Site Audit، ونصلّح الأخطاء الحرجة |
| Similarweb | نعم | — | مدفوع | `marketing:similarweb`، موجود ومحتاج `/mcp` | ⏸️ واقف عند رقم الموبايل الاحتياطي | نسيبه، ولو اتكمّل يبقى مجاني بس |
| Klaviyo | نعم | Shopify وغيره | نعم | `marketing:klaviyo`، موجود ومحتاج `/mcp` | ⏸️ واقف عند عنوان الشركة | **ما نكملش** |
| Apollo.io | نعم | HubSpot، Gmail | نعم | `sales:apollo`، موجود ومحتاج `/mcp`، ورسمي `mcp.apollo.io` | ❌ لسه ما اتسجلش | تسجيل مجاني بإيميل الشركة في الأسبوع 1 |
| Clay | نعم | كتير | نعم | `sales:clay`، موجود ومحتاج `/mcp` | ❌ | مش دلوقتي |
| Lusha | نعم | HubSpot، extension | مدفوع | `sales:lusha`، موجود ومحتاج `/mcp` | ❌ | مجاني للمقارنة في الأسبوع 1 |
| HubSpot Free CRM | نعم | Gmail، Calendar، forms | نعم | `sales:hubspot`، موجود ومحتاج `/mcp`، ورسمي `mcp.hubspot.com` | ❌ | ننشئه في الأسبوع 1، ونعمل pipeline من 6 مراحل |
| LinkedIn Sales Navigator | نعم | CRM sync (مدفوع) | لأ | مفيش | ❌ | تجربة في الأسبوع 3، استخدام يدوي بس |
| Hunter.io | نعم | HubSpot، Sheets | نعم | Remote MCP رسمي، ومش موجود في البيئة | ❌ | مجاني في الأسبوع 1 |
| ZeroBounce | نعم | HubSpot، Zapier | نعم | MCP رسمي `@zerobounce/mcp`، ومش موجود في البيئة | ❌ | مجاني (100 في الشهر) في الأسبوع 1 |
| Instantly / Smartlead | نعم | HubSpot | نعم | فيه MCP، ومش موجود في البيئة | ❌ | الأسبوع 3، بعد مراجعة المحامي، ومن دومين منفصل |
| n8n | نعم | 400+ node | نعم | Instance-level MCP ومعاه MCP Trigger | ❌ | استضافة ذاتية على VPS أو Docker |
| Looker Studio | نعم | GSC، GA4، Sheets | محدود | مفيش رسمي، والبديل Supermetrics | ❌ | لوحة أسبوعية |
| Screaming Frog | تطبيق ديسكتوب | GSC، GA4 API | لأ | مفيش | ❌ | crawl شهري (≤500 URL) |
| Google Business Profile | نعم | Maps | نعم | مفيش | ❌ | قرار المؤهلية الأول (قسم 4-ز) |
| Otterly.AI | نعم | — | محدود | مفيش | ❌ | تجربة في الأسبوع 4 |
| Supermetrics | — | GSC، GA4، Ads KP | — | ✅ **متوصل** | ✅ متوصل في الجلسة | نستخدمه في Keyword Planner وتقارير GSC |
| Gmail / Drive / Calendar / Notion | — | — | — | ✅ **متوصلين** | ✅ | Gmail للمتابعة اليدوية، وNotion للوحة المحتوى |

---

## 6) الامتثال القانوني (لازم يتقرا قبل أي إرسال)

> ده ملخص من مكاتب محاماة، **مش استشارة قانونية**. لازم محامي مصري يراجعه قبل أول حملة.

1. **مصر، القانون 151/2020 ولائحته (قرار وزير الاتصالات 816 لسنة 2025):**
   - اللائحة طلعت في 1 نوفمبر 2025، ومهلة توفيق الأوضاع **خلصت في 1 نوفمبر 2026**.
   - **التسويق الإلكتروني المباشر** محتاج **موافقة مسبقة**، وتعريف واضح بالمرسل، وطريقة إلغاء اشتراك سهلة ومجانية، ومعاهم **ترخيص أو تصريح منفصل** من مركز حماية البيانات.
   - شروط الموافقة بقت أشد: لازم تكون موثقة وبالعربي، وفيه سجلات لازم نحتفظ بيها.
   - **معنى كده لينا:** الـ cold email بكميات لأفراد في مصر مخاطرة. الأأمن إننا نعتمد على: SEO والمحتوى، والـ inbound، والتواصل اليدوي الشخصي على LinkedIn، والترشيحات، والفعاليات، وكام رسالة قليلة 1:1 لإيميلات الوظيفة (زي `info@` و `sales@`) بعد ما المحامي يراجع.
2. **السعودية، نظام حماية البيانات الشخصية (SDAIA):**
   - **موافقة مسبقة (opt-in)** للتسويق بالإيميل والـ SMS والتليفون، وإلغاء اشتراك بنفس سهولة الاشتراك، والإرسال يقف فوراً لما حد يلغي.
   - فيه **مسودة تعديلات للائحة (أكتوبر 2026)** بتعيد تعريف "التسويق"، ولسه ما اتأكدش إنها اعتمدت.
3. **LinkedIn:** ممنوع أي scraping أو أتمتة أو extensions بتتحكم في الحساب. الأدوات اللي بتسحب "إيميلات من LinkedIn" مخاطرة على الحساب نفسه.
4. **قواعد عملية:** نسجل في HubSpot مصدر كل lead وأساس التواصل معاه. أي رسالة فيها اسم إتقان وعنوانها وطريقة إلغاء. ما نشتريش قوايم جاهزة.

---

## 7) أصغر Stack فعّال

### المرحلة صفر، مجاني (من النهارده)
GSC، Bing، GA4 مع GTM، Clarity، Ahrefs Free، Screaming Frog Free، Looker Studio، HubSpot Free CRM، n8n (استضافة ذاتية)، Apollo Free، Hunter Free، Lusha Free (للمقارنة بس)، ZeroBounce Free، Gmail (المتوصل)، ومتابعة GEO يدوية في Sheet.
**التكلفة:** 0 دولار (غير VPS لـ n8n، وده حوالي 5 لـ 10 دولار لو مش عندنا سيرفر).

### المرحلة الأولى، لو الاختبار نجح

| البند | شهرياً تقريباً |
|---|---|
| Apollo Basic (مقعد واحد) | 49 لـ 65 دولار |
| Instantly **أو** Smartlead | 30 لـ 47 دولار |
| ZeroBounce (حسب الاستخدام) | 20 لـ 40 دولار |
| دومين إرسال منفصل مع 2-3 Google Workspace mailboxes | 15 لـ 25 دولار |
| **الإجمالي الأساسي** | **حوالي 115 لـ 175 دولار** |
| اختياري: Sales Navigator Core | 90 لـ 120 دولار |
| اختياري: Otterly Lite | 29 دولار |
| **الإجمالي مع الاختياري** | **حوالي 235 لـ 325 دولار** |

---

## 8) خطة اختبار 4 أسابيع

**الهدف:** نقيس 3 حاجات: (1) **تغطية بيانات مصر والخليج**، (2) **دقة الإيميلات**، (3) **تكلفة الـ lead المؤهل**.

**قبل ما نبدأ:**
- نعمل **قائمة مرجعية من 40 شركة**: 25 مصرية و15 سعودية أو خليجية، من القطاعات المستهدفة (توزيع، تصنيع، مقاولات، تجزئة، تعليم خاص).
- نعرف صانع القرار في كل شركة **يدوياً من LinkedIn والموقع**، وده هيبقى "الإجابة الصح" اللي بنقارن بيها.
- **تعريف الـ lead المؤهل (SQL):** شركة جوه الـ ICP، والشخص صاحب قرار أو مؤثر، ورد بإيجابية أو طلب مكالمة أو demo.

| الأسبوع | الشغل | المقاييس |
|---|---|---|
| **1: الإعداد والتغطية** | نعمل HubSpot Free مع pipeline (New → Contacted → Replied → Meeting → Proposal → Won/Lost). ندوّر على الـ 40 شركة في Apollo Free و Lusha Free و Hunter Free. نوصل n8n بـ HubSpot و Gmail. نفعّل conversions في GA4. نعمل أول Site Audit في Ahrefs | **نسبة التغطية** لكل أداة ولكل دولة (هل لقت الشخص الصح؟ هل فيه إيميل؟ هل فيه موبايل؟) |
| **2: دقة الإيميلات** | كل الإيميلات اللي لقيناها تتفحص في ZeroBounce (100 مجاني). نقارن الـ valid والـ catch-all والـ invalid لكل مصدر. نجرب 10 أسئلة GEO يدوياً | **الدقة** = valid ÷ اللي اتلقى، لكل أداة ولكل دولة. **النسبة المستهدفة: 85% أو أكتر valid** |
| **3: تواصل صغير ومنضبط** | *بعد مراجعة المحامي:* 40 لـ 60 رسالة 1:1 مكتوبة بإيد حد، ومعاها تجربة Sales Navigator لشخص واحد ورسايل connection يدوية. ومن غير أداة إرسال جماعي، أو تجربة Instantly/Smartlead من دومين منفصل مع warmup بس | **bounce < 3%**، **reply rate**، **positive replies** |
| **4: الحساب والقرار** | نحسب التكلفة الكاملة (أدوات + ساعات شغل الفريق × تكلفة الساعة). نجرب Otterly Lite على 15 prompt. نكتب قرار الترقية | **تكلفة الـ SQL** = (اشتراكات + ساعات الشغل) ÷ عدد الـ SQL. ومقارنة **Apollo مقابل Lusha مقابل Hunter** في مصر لوحدها والخليج لوحده |

**قواعد القرار في آخر الأسبوع 4:**
- لو Apollo لقى **60% أو أكتر** من صناع القرار في مصر، والدقة **85% أو أكتر**، نشترك Basic. ولو أقل من كده، نعتمد على Hunter و ZeroBounce ومعاهم البحث اليدوي.
- لو السعودية والخليج كانوا أضعف بشكل واضح، يبقى Sales Navigator (يدوي) أهم من أي قاعدة بيانات هناك.
- لو تكلفة الـ SQL من التواصل البارد طلعت **أعلى من تكلفته من SEO والـ inbound**، نحط الميزانية في المحتوى والـ SEO بدل الأدوات.

---

## 9) المصادر

- Apollo: [ZoomInfo pricing analysis](https://pipeline.zoominfo.com/sales/apollo-pricing) · [Enrich Labs](https://www.enrichlabs.ai/blog/apollo-pricing) · [Apollo MCP docs](https://docs.apollo.io/docs/apollo-mcp) · [Apollo × Claude announcement](https://www.apollo.io/newsroom/announcements/apollo-delivers-gtm-outbound-execution-to-claude)
- Sales Navigator: [LinkedIn compare plans](https://business.linkedin.com/sell/sales-navigator/compare-plans) · ToS: [Prohibited software](https://www.linkedin.com/help/linkedin/answer/a1341387) · [Automated activity](https://www.linkedin.com/help/linkedin/answer/90586)
- Clay: [Landbase](https://landbase.com/blog/clay-pricing) · [Claude connector](https://claude.com/marketplace/connectors/clay) · [Clay University](https://university.clay.com/docs/using-clay-in-claude)
- Lusha: [Activepieces](https://www.activepieces.com/blog/lusha-pricing-plans-credits-costs-in-2026) · [Lusha data coverage](https://docs.lusha.com/data-coverage) · [TrustRadius Apollo vs Lusha](https://www.trustradius.com/compare-products/apollo-vs-lusha) · [Saleshandy](https://www.saleshandy.com/blog/lusha-vs-apollo/)
- Cognism: [Vendr](https://vendr.com/marketplace/cognism) · [Zeliq](https://www.zeliq.com/blog/cognism-pricing)
- Hunter: [hunter.io/pricing](https://hunter.io/pricing) · [Dupple](https://dupple.com/learn/hunter-io-pricing) · [Hunter MCP listing](https://mcpservers.org/servers/hunter-io/hunter-mcp)
- ZeroBounce / NeverBounce: [zerobounce.net/pricing](https://www.zerobounce.net/pricing) · [ZeroBounce MCP](https://www.zerobounce.net/docs/api-integrations/zerobounce-mcp-server) · [G2 NeverBounce](https://www.g2.com/products/neverbounce-2024-08-23/pricing)
- Instantly / Smartlead / Lemlist: [Rework comparison](https://resources.rework.com/tools/sales-engagement/instantly-vs-lemlist-vs-smartlead) · [Reply.io Instantly MCP](https://reply.io/blog/instantly-mcp/) · [Reply.io Lemlist MCP](https://reply.io/blog/lemlist-mcp/) · [Smartlead MCP](https://www.smartlead.ai/blog/what-is-cold-email-mcp-server)
- HubSpot: [Remote MCP GA changelog](https://developers.hubspot.com/changelog/remote-hubspot-mcp-server-is-now-generally-available)
- Pipedrive: [Toolradar pricing](https://toolradar.com/tools/pipedrive/pricing.md) · [Pipedrive MCP launch](https://www.pipedrive.com/en/newsroom/pipedrive-launches-native-mcp-server-bringing-crm-workflows-directly-into-ai-assistants)
- n8n / Make / Zapier: [n8n MCP docs](https://docs.n8n.io/advanced-ai/accessing-n8n-mcp-server/) · [n8n MCP Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-langchain.mcpTrigger/) · [Make MCP](https://developers.make.com/mcp-server/) · [Make pricing](https://www.make.com/en/pricing) · [Zapier MCP](https://zapier.com/mcp) · [Zapier free plan tasks](https://help.zapier.com/hc/en-us/articles/32337438839565)
- Klaviyo: [klaviyo.com/pricing](https://www.klaviyo.com/pricing) · [Klaviyo MCP docs](https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server)
- Ahrefs: [Ahrefs Free](https://ahrefs.com/free) · [Ahrefs pricing](https://ahrefs.com/pricing) · [Ahrefs MCP](https://docs.ahrefs.com/mcp/docs/introduction)
- Similarweb: [Similarweb MCP docs](https://developers.similarweb.com/docs/similarweb-mcp) · [ContextBolt (competitor claim)](https://contextbolt.com/blog/similarweb-mcp-pricing/)
- Screaming Frog: [pricing](https://www.screamingfrog.co.uk/seo-spider/pricing/)
- Google Business Profile: [Guidelines](https://support.google.com/business/answer/3038177?hl=en) · [Service areas](https://support.google.com/business/answer/9157481?hl=en)
- GEO tools: [Rework Profound alternatives](https://resources.rework.com/tools/aeo-ai-visibility/best-profound-alternatives) · [G2 Peec vs Profound vs Otterly](https://www.g2.com/compare/peec-ai-vs-profound-vs-otterlyai)
- Egypt PDPL: [CMS](https://cms.law/en/are/legal-updates/egypt-s-pdpl-executive-regulations-issued-one-year-compliance-countdown-begins) · [Al Tamimi](https://www.tamimi.com/our-knowledge/publications/general/Articles/from-policy-to-practice-egypt-issues-executive-regulations-of-the-personal-data-protection-law/) · [Clyde & Co](https://www.clydeco.com/en/insights/2026/01/egypt-regulatory-update-on-data-privacy) · [Kennedys](https://www.kennedyslaw.com/en/thought-leadership/article/2026/egypt-s-personal-data-protection-law-the-compliance-countdown-has-begun)
- Saudi PDPL: [Baker McKenzie](https://resourcehub.bakermckenzie.com/en/resources/global-data-and-cyber-handbook/emea/saudi-arabia/topics/cookies-online-tracking-and-direct-marketing) · [Clyde & Co draft amendments 2026](https://www.clydeco.com/zh/insights/2026/10/sdaia-publishes-draft-amendments-to-the-pdpl) · [Akin Gump](https://www.akingump.com/en/insights/alerts/saudi-data-and-ai-authority-proposes-amendments-to-implementing-regulations-of-the-pdpl-10-key-proposed-changes)
