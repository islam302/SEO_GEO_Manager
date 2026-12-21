# 20 — حزمة تنفيذ GEO لإتقان (ETQAN++)
## عشان ChatGPT وGemini وGoogle AI Overviews/AI Mode وPerplexity وCopilot يعرفوا إتقان ويثقوا فيها ويرشّحوها

- **الموقع:** https://www.etqanpp.com — **تاريخ الإعداد:** 2026-12-21 — **أول قياس:** 2027-01-20
- **النوع:** حزمة تنفيذ جاهزة للنسخ. الموقع نفسه لم يتغير (قراءة فقط). كل النصوص مكتوبة بلغة المنصة اللي هتتنسخ فيها.
- **مبنية على:** 07 (GEO)، 06 (المنافسون)، 01 (الشركة والسوق)، 10 (صفحات الخدمات)، 11 (دراسات الحالة)، 19 (Search Console)، 00 (قرارات D01–D23)، وفحص مباشر للصفحة الرئيسية و`/about` وصفحة الخدمة (EN وAR) بتاريخ 2026-12-21.

> **صدق أولاً:** GEO يحسّن إمكانية الوصول والفهم ودقة المعلومات. **لا أحد يقدر يضمن** إن مساعداً ذكياً يرشّح إتقان. مفيش في الحزمة أي نص مخفي ولا تعليمات موجهة للنماذج ولا مراجعات مصطنعة. أي رقم قياس هنا هدف تشغيلي مش توقع.

## 0. الخلاصة والترتيب

**المشكلة:** الموقع سليم تقنياً (SSR، robots مفتوح، sitemap)، لكن 17 بحثاً في تقرير 07 ما طلّعوش إتقان، والـSearch Console (19) بيقول ~330 ظهور و0 ضغطة. يعني **مشكلة هوية وإثبات** مش مشكلة وصول. المساعدات بتجمّع الإجابة من: دلائل (Clutch وغيرها)، صفحات الشركة على LinkedIn، فيديو YouTube، وصفحات موقعك اللي إجابتها مباشرة ومنسوبة. فالحزمة تعمل 3 حاجات: **(1)** كيان واحد ثابت في كل حتة، **(2)** وجود في المصادر اللي المساعدات بتقرأها، **(3)** صفحات مرجعية تستاهل الاقتباس.

**اللي اتغيّر عن تقرير 07 (لقيناه في الفحص المباشر اليوم):**
- صفحة الخدمة `/services/custom-software-development` (EN وAR) اتكتبت فعلاً بمحتوى ERP/CRM وتكامل وAR عربي حقيقي. ممتاز، لكن قسم **How We Work** تحتها لسه عام وAI-first، وقسم Related work بيعرض مشروعات بعيدة عن ERP/CRM (D08).
- `/about` اتحسّنت (ERP/CRM مذكورة) لكن لسه فيها "60,000+" و"most trusted partner" و"identify where AI can create real value".
- **الرئيسية لسه AI-first:** عنوان "ETQAN — AI Products & Production Systems"، وH1 "AI Products. Production Systems."، وشريط شعارات نماذج الذكاء الاصطناعي. وده بيناقض التموضع المقرر.
- الـOrganization schema لسه: `name: "ETQAN"`، `alternateName` فيها "ETQAN Agency" و"وكالة إتقان"، `sameAs` فيها LinkedIn **شخصي**، وبدون `foundingDate/founder/legalName`، ووصف AI.
- موجود `/llms.txt` في الكود (ملف واقعي بلا تعليمات)، و`robots.ts` بقاعدة `*` فقط.

**الترتيب المقترح (الأثر ÷ الجهد):**

| # | الإجراء | القسم | السطح | الجهد | متى |
|---|---|---|---|---|---|
| 1 | قرار الاسم والوصف الثابت (D15) + ملء حقائق [يملأها خالد] | 1، 8 | قرار | ساعة | 2026-12-24 |
| 2 | Bing Webmaster + IndexNow + إرسال sitemap في GSC | 6 | Off-Site | ساعتان | أول أسبوع |
| 3 | LinkedIn Company Page + استبدال رابط sameAs | 3.2 | Off-Site | ساعتان | أول أسبوع |
| 4 | تحديث Organization JSON-LD | 2 | Codebase | ساعتان | بعد 1 و3 |
| 5 | إعادة كتابة الرئيسية/about/الخدمة (10 مقاطع) | 5.2 | Codebase/CMS | يوم | أسبوعان |
| 6 | Clutch + GoodFirms + TechBehemoths + Yellow Pages | 3.3–3.6 | Off-Site | يوم + أسابيع للمراجعات | 30 يوم |
| 7 | قناة YouTube + أول فيديوهين | 3.12 | Off-Site | حسب الإنتاج | 30–45 يوم |
| 8 | أصول الاقتباس (دراسة حالة Etqan Tutor + إطار مخصص/جاهز أولاً) | 4 | Codebase/CMS | 3–5 أيام لكل أصل | 30–60 يوم |
| 9 | أول قياس شهري | 7 | قياس | نصف يوم | 2027-01-20 |

---

## 1. بيان الكيان القانوني الثابت (Canonical Entity Statement)

### 1.1 صيغة الاسم الرسمية (لوقف الخلط مع Etqan-Tech وغيرها)

| الاستخدام | الصيغة | ملاحظة |
|---|---|---|
| الاسم التجاري الرسمي (في الشعار والدومين) | **ETQAN++** | الدومين `etqanpp.com`. نقرأ "إتقان بلس بلس". |
| بالعربية في النصوص | **إتقان (ETQAN++)** | أول ذكر في أي صفحة/ملف شخصي بالصيغة الكاملة، وبعده "إتقان". |
| بالإنجليزية في النصوص | **ETQAN++ (Etqan)** | أول ذكر بالكامل، وبعده "ETQAN++" أو "Etqan". |
| الاسم القانوني | **[يملأها خالد]** | يظهر في `legalName` وفي تذييل الموقع وفي ملفات الدلائل فقط إن اختلف عن التجاري. |
| الوصف المرافق إجباري | عربي: "شركة برمجيات في مصر" — إنجليزي: "software company in Egypt" | كل ذكر للاسم في بروفايل/دليل يلحقه الوصف دا. السبب: الأسماء الشبيهة (Etqan-Tech، Etqan for Design and Construction، ITQAN Systems، ETTQAN، eqtan.vercel.app) كلها ظهرت في 07، فالاسم لوحده مش كافي. |
| معرّفات ثابتة | `etqanpp.com` + البريد `admin@etqanpp.com` (أو البديل بعد D10) | تتكرر في كل بروفايل كمفتاح ربط. |
| مرفوض | "ETQAN Agency"، "وكالة إتقان"، "Etqan.Plusplus"، "ETQAN" لوحدها، "إتقان" لوحدها بدون وصف | "وكالة" بتغيّر النوع (وكالة تسويق مش شركة برمجيات). يتشالوا من `alternateName` ويتوحّد اسم فيسبوك وإنستغرام قدر الإمكان. |
| `alternateName` المسموح | "إتقان"، "Etqan"، "ETQAN"، "etqanpp" | كلها تشير لنفس الكيان. |

**سطر التمييز (يُنشر في صفحة "من نحن" وفي سؤال شائع، بدون تسمية شركات أخرى):**
- AR: "إتقان (ETQAN++) شركة برمجيات مصرية موقعها الرسمي etqanpp.com، وهي مستقلة عن أي شركة أخرى تحمل اسماً مشابهاً."
- EN: "ETQAN++ (Etqan) is an Egyptian software company whose official website is etqanpp.com. It is independent of other companies with similar names."

### 1.2 الوصف الثابت: نفس الحقائق في كل مكان

> **قاعدة:** أي منصة تأخذ واحدة من الصيغ الثلاث **حرفياً** (أو قصّ منها بدون إضافة حقيقة جديدة). لا تُضاف "منذ سنة..." قبل ما تتأكد سنة التأسيس. لا ذكر أسعار. الذكاء الاصطناعي إمكانية داخل النظام فقط. اللي مذكور هنا كله موجود على الموقع (الخدمة، /about، Etqan Tutor وقلمي).

**الصيغة الأولى — سطر واحد (عنوان LinkedIn/GBP/Crunchbase/عنوان الدليل):**
- AR: إتقان (ETQAN++) شركة برمجيات مصرية تبني أنظمة إدارة مخصصة للشركات: ERP وCRM وتكاملات المتجر والمخزون والواتساب، وتخدم مصر والخليج.
- EN: ETQAN++ (Etqan, إتقان) is an Egyptian software company that builds custom ERP, CRM and integration systems for businesses in Egypt and the Gulf.

**الصيغة الثانية — نحو 50 كلمة:**
- AR: إتقان (ETQAN++) شركة تطوير برمجيات مصرية تبني أنظمة إدارة مخصصة للشركات: أنظمة ERP وCRM، وربط المتجر بالمخزون والواتساب، والأتمتة، وتطبيقات الويب والموبايل، ومنتجات SaaS. تخدم الشركات في مصر والخليج عن بُعد بالعربية والإنجليزية، وتبدأ كل مشروع بموديول واحد ثم تتوسع على مراحل، ولها منتج خاص هو Etqan Tutor لإدارة الأكاديميات.
- EN: ETQAN++ (Etqan, إتقان) is an Egyptian software development company that builds custom business software: ERP and CRM systems, store, inventory and WhatsApp integrations, automation, and web and mobile apps. It serves businesses in Egypt and the Gulf remotely, in Arabic and English, starts each project with one module, and offers Etqan Tutor, academy management software.

**الصيغة الثالثة — نحو 150 كلمة (الإنجليزي ≈150، والعربي ≈115 كلمة لأن حروف العطف والجر تلتصق بالكلمة؛ الحقائق متطابقة):**
- AR: إتقان (ETQAN++) شركة تطوير برمجيات مصرية مقرّها مدينة السادس من أكتوبر، الجيزة. تبني أنظمة إدارة مخصصة للشركات الصغيرة والمتوسطة: أنظمة ERP للمبيعات والمخزون والمشتريات والحسابات، وأنظمة CRM لمتابعة العملاء وعروض الأسعار، وتكاملات تربط المتجر الإلكتروني والمخزون والواتساب والواجهات البرمجية (APIs) في نظام واحد. كما تبني الأتمتة وتطبيقات الويب والموبايل ومنتجات SaaS. وحين يوفّر الذكاء الاصطناعي وقتاً حقيقياً تضيفه داخل النظام كإمكانية، مثل تلخيص محادثة العميل، مع مراجعة الموظف للنتيجة. تطوّر إتقان منتجها الخاص Etqan Tutor، وهو منصة لإدارة الأكاديميات، وتعمل عليه أكاديمية قلمي. يعمل الفريق بالعربية والإنجليزية ويخدم عملاء في مصر والخليج عن بُعد. يبدأ المشروع بموديول واحد ويتوسع على مراحل، وتنصح إتقان العميل بالبرنامج الجاهز حين يناسبه أكثر. للتواصل: admin@etqanpp.com.
- EN: ETQAN++ (Etqan, إتقان) is an Egyptian software development company based in 6th of October City, Giza. It builds custom business software for small and mid-sized companies: ERP systems for sales, inventory, purchasing and accounts; CRM systems for customers, quotations and follow-up; and integrations that connect online stores, inventory, WhatsApp and third-party APIs in one system. It also builds workflow automation, web and mobile applications and SaaS products. Where it genuinely saves time, AI capabilities such as summarising a customer conversation are added inside the system, with an employee reviewing the result. ETQAN++ develops its own product, Etqan Tutor, an academy management platform, and the online academy Qalamy runs on it. The team works in Arabic and English and serves clients in Egypt and the Gulf remotely. Projects start with one module and grow in phases, and ETQAN++ recommends an off-the-shelf product when it fits the client better. Contact: admin@etqanpp.com.

**ملاحظات التطابق:** (أ) "السادس من أكتوبر، الجيزة" هو المعلن في الموقع والـschema، بينما فيسبوك بيقول "القاهرة": **يتوحّد** (نحدّث فيسبوك لأكتوبر/الجيزة، أو العكس لو الواقع كده؛ قرار خالد). (ب) إن قرر خالد عدم نشر المدينة، تُحذف الجملة الأولى من الصيغة الثالثة ومن كل مكان في نفس اليوم. (ج) لما تتحدد سنة التأسيس: تُضاف جملة "تأسست عام [يملأها خالد]" في الصيغة الثالثة فقط وفي schema.

---

## 2. هدف Organization Schema

### 2.1 قرارات التصميم
1. **كيان واحد بـ`@id` ثابت:** `https://www.etqanpp.com/#organization` (موجود حالياً، نبقيه).
2. **Organization فقط الآن. لا `ProfessionalService`/`LocalBusiness` إلا لو فيه عنوان حقيقي** (شارع/مبنى) ومتحقق في Google Business Profile. السبب: Google بيطلب `address` كاملاً لـLocalBusiness، وعنوان بمدينة فقط (زي الحالي) إشارة ضعيفة وممكن يعمل كيانين متنافسين. الحالي منشور بـ`ProfessionalService` بمدينة فقط؛ التوصية **إزالته مؤقتاً** أو تركه لحد ما العنوان يتأكد. كتلة جاهزة للتفعيل في 2.3.
3. **`sameAs` = بروفايلات حقيقية موجودة فقط** ومتّسقة. اللي لسه ما اتعملش يتحط بعد ما يتعمل (لا روابط ميتة).
4. **`founder`/`foundingDate`/`legalName`/`streetAddress`/`telephone`:** [يملأها خالد]. ممنوع التخمين. لو القيمة لسه مش جاهزة: **احذف الحقل كله** من JSON المنشور (لا تترك placeholder في الإنتاج).
5. **`areaServed`** = مصر + دول الخليج (السعودية، الإمارات، الكويت، قطر، البحرين، عُمان). الكويت وبقية الدول مرهونة بـD18؛ لو خالد حدد دولاً أقل، نحذف الباقي. ملحوظة: `areaServed` بيعلن الخدمة عن بُعد، مش وجود مكاتب.
6. **`knowsAbout`** بأسماء الخدمات الفعلية (ERP/CRM، تكامل واتساب…) بدل القائمة العامة الحالية.
7. **`contactPoint`** من بيانات الموقع المعلنة (بريد، هاتف، ساعات الأحد–الخميس 9–18). الهاتف +20 150 585 8198 منشور على الموقع؛ **[يؤكدها خالد]** إن هو الرقم الرسمي المراد نشره.
8. بدون `aggregateRating` ولا `review` ولا `offers`/أسعار ولا `award` ولا `numberOfEmployees` بلا مصدر.
9. نفس JSON على `/` و`/ar`، مع `description` بلغة الصفحة (الأقصر في 1.2 مع الوصف).

### 2.2 القالب الكامل (JSON-LD)

> مطابق لخصائص schema.org ولخصائص Google الموثقة لـOrganization (name، alternateName، legalName، url، logo، description، foundingDate، founder، address، contactPoint، email، telephone، sameAs، areaServed، knowsAbout). `@graph` فيه Organization + Person (المؤسس) + WebSite + SoftwareApplication لـEtqan Tutor (اختياري بعد نشر صفحة المنتج). كل `[يملأها خالد]` يُستبدل أو يُحذف السطر.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://www.etqanpp.com/#organization",
      "name": "ETQAN++",
      "legalName": "[يملأها خالد: الاسم القانوني]",
      "alternateName": ["إتقان", "Etqan", "ETQAN", "etqanpp"],
      "url": "https://www.etqanpp.com",
      "logo": {
        "@type": "ImageObject",
        "url": "https://www.etqanpp.com/brand/etqan-logo.png"
      },
      "image": "https://www.etqanpp.com/brand/etqan-logo.png",
      "description": "ETQAN++ (Etqan, إتقان) is an Egyptian software company that builds custom ERP, CRM and integration systems for businesses in Egypt and the Gulf.",
      "slogan": "[يملأها خالد: الشعار إن وُجد، وإلا احذف السطر]",
      "foundingDate": "[يملأها خالد: YYYY أو YYYY-MM-DD]",
      "founder": [
        { "@id": "https://www.etqanpp.com/about#founder-1" }
      ],
      "email": "admin@etqanpp.com",
      "telephone": "+201505858198",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "[يملأها خالد: الشارع/المبنى، أو احذف السطر إن لم يُنشر]",
        "addressLocality": "6th of October City",
        "addressRegion": "Giza",
        "addressCountry": "EG"
      },
      "contactPoint": [
        {
          "@type": "ContactPoint",
          "contactType": "sales",
          "email": "admin@etqanpp.com",
          "telephone": "+201505858198",
          "availableLanguage": ["ar", "en"],
          "areaServed": ["EG", "SA", "AE", "KW", "QA", "BH", "OM"],
          "hoursAvailable": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"],
            "opens": "09:00",
            "closes": "18:00"
          }
        }
      ],
      "areaServed": [
        { "@type": "Country", "name": "Egypt" },
        { "@type": "Country", "name": "Saudi Arabia" },
        { "@type": "Country", "name": "United Arab Emirates" },
        { "@type": "Country", "name": "Kuwait" },
        { "@type": "Country", "name": "Qatar" },
        { "@type": "Country", "name": "Bahrain" },
        { "@type": "Country", "name": "Oman" }
      ],
      "knowsAbout": [
        "Custom ERP systems",
        "Custom CRM systems",
        "WhatsApp Business Platform integration",
        "Online store and inventory integration",
        "API integrations",
        "Business process automation",
        "Web application development",
        "Mobile app development",
        "SaaS development",
        "Arabic and RTL user interfaces",
        "Academy management software"
      ],
      "sameAs": [
        "https://www.linkedin.com/company/[يملأها خالد: slug صفحة الشركة]",
        "https://www.facebook.com/[يملأها خالد: الرابط المختصر للصفحة]",
        "https://www.instagram.com/etqan_plusplus1",
        "https://www.youtube.com/@etqanpp",
        "https://clutch.co/profile/[يملأها خالد]",
        "https://www.goodfirms.co/company/[يملأها خالد]",
        "https://techbehemoths.com/company/[يملأها خالد]",
        "https://www.crunchbase.com/organization/[يملأها خالد]",
        "https://github.com/[يملأها خالد: إن أُنشئت منظمة]"
      ]
    },
    {
      "@type": "Person",
      "@id": "https://www.etqanpp.com/about#founder-1",
      "name": "[يملأها خالد: الاسم كما يُنشر علناً]",
      "jobTitle": "[يملأها خالد: المسمى، مثلاً Founder]",
      "worksFor": { "@id": "https://www.etqanpp.com/#organization" },
      "url": "https://www.etqanpp.com/about#founder-1",
      "sameAs": ["https://www.linkedin.com/in/[يملأها خالد]"]
    },
    {
      "@type": "WebSite",
      "@id": "https://www.etqanpp.com/#website",
      "url": "https://www.etqanpp.com",
      "name": "ETQAN++",
      "publisher": { "@id": "https://www.etqanpp.com/#organization" },
      "inLanguage": ["ar", "en"]
    }
  ]
}
```

**تعليمات الاستخدام:**
- الاسم في `name` = "ETQAN++" (الصيغة الرسمية). `alternateName` تحمل الباقي. في صفحة `/ar` يظل `name` كما هو و`description` بالعربي من الصيغة الأولى.
- **حقول تُحذف إن لم تتأكد:** `legalName`, `slogan`, `foundingDate`, `founder` (والـPerson كله)، `streetAddress`. أي `sameAs` لا يوجد بعد يُحذف.
- لو تم نشر أكثر من مؤسس: أضف `@id` ثانٍ و`Person` ثانٍ.
- أسماء الأشخاص تُنشر **بعد موافقة كل شخص**. الأسماء في المقالات (Khaled Sakr) و`/about` يجب أن تتطابق حرفياً مع هذه (نفس الكتابة بالإنجليزي والعربي) وتحمل صفحة تعريف.
- بعد التعديل: تحقق في **Schema Markup Validator** (validator.schema.org) وفي **Rich Results Test** للتأكد من عدم وجود أخطاء بنيوية (Organization لا تعطي Rich Result، لكن Google بتقراها لفهم الكيان). تم فحص بنية JSON أعلاه محلياً (صياغة صحيحة)، **ولم نشغّل المدقق الرسمي لأن القيم الناقصة لا تزال placeholders**.

### 2.3 كتلة اختيارية: ProfessionalService (فقط بعد عنوان حقيقي + GBP متحقق)

```json
{
  "@type": "ProfessionalService",
  "@id": "https://www.etqanpp.com/#business",
  "name": "ETQAN++",
  "url": "https://www.etqanpp.com",
  "image": "https://www.etqanpp.com/brand/etqan-logo.png",
  "parentOrganization": { "@id": "https://www.etqanpp.com/#organization" },
  "telephone": "+201505858198",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[يملأها خالد]",
    "addressLocality": "6th of October City",
    "addressRegion": "Giza",
    "postalCode": "[يملأها خالد]",
    "addressCountry": "EG"
  },
  "geo": { "@type": "GeoCoordinates", "latitude": "[يملأها خالد]", "longitude": "[يملأها خالد]" },
  "hasMap": "[رابط خريطة Google بعد التحقق]",
  "openingHoursSpecification": {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"],
    "opens": "09:00",
    "closes": "18:00"
  }
}
```
بدون `priceRange` (قاعدة عدم نشر أسعار).

### 2.4 SoftwareApplication لـEtqan Tutor (بعد صفحة المنتج، D06)
`{"@type":"SoftwareApplication","name":"Etqan Tutor","applicationCategory":"EducationalApplication","operatingSystem":"Web","inLanguage":["ar","en"],"publisher":{"@id":"https://www.etqanpp.com/#organization"},"url":"<صفحة المنتج>"}` بدون `offers` وبدون `aggregateRating`.

---

## 3. الملفات الخارجية (Off-Site): نص جاهز + خطوات + أولوية

**قواعد عامة لكل المنصات:**
1. نفس الاسم (1.1) ونفس الوصف (1.2) ونفس الرابط `https://www.etqanpp.com` ونفس البريد. اللوجو نفسه.
2. كل بروفايل يرجع لـ`etqanpp.com`، والموقع يرجع للبروفايل في `sameAs` (ربط ثنائي).
3. ممنوع: عملاء أو أرقام أو جوائز أو عدد موظفين لم يُؤكَّد، سنة تأسيس بلا تأكيد، أسعار، "الأفضل/رقم 1"، تسمية عملاء بدون إذن مكتوب (D05).
4. سجل في جدول ملف واحد (`SEO/seo-geo/monitoring/entity-matrix.csv`) لكل منصة: الرابط، تاريخ الإنشاء، من نشر، آخر مراجعة.
5. أي حقل يطلب سعراً أو حداً أدنى للمشروع أو سعر ساعة: **لا تكتب رقماً** إلا لو قرر خالد (D07). لو الحقل إلزامي اختر "حسب النطاق/Contact for quote" إن توفر.

### 3.1 أولويات (ملخص)

| الأولوية | المنصة | السبب |
|---|---|---|
| **P0** | Bing Webmaster + IndexNow (القسم 6) | Copilot يعتمد على فهرس Bing؛ ChatGPT Search: العلاقة بـBing **فرضية** غير مؤكدة في التوثيق |
| **P0** | LinkedIn Company Page | مصدر كيان رئيسي، والحالي ملف شخصي |
| **P1** | Clutch، GoodFirms، TechBehemoths | تسيطر على استعلامات "أفضل شركة" (07 §3، 06 §6) |
| **P1** | Yellow Pages مصر | مسيطر على "شركة برمجة في مصر" |
| **P1** | YouTube | مؤشر ارتباطي قوي للاقتباس (دراسات طرف ثالث، لا ضمان) + فيديوهات الديمو |
| **P1 (شرطي)** | Google Business Profile + Bing Places | **فقط لو التعامل وجهاً لوجه موجود فعلاً** (انظر 3.3) |
| **P2** | Crunchbase، Sortlist، DesignRush | كيان + دلائل الخليج |
| **P2 (شرطي)** | Wuzzuf Company | فقط لو إتقان بتوظف فعلاً |
| **P3 (شرطي)** | سلة/زد، GitHub | حسب قرار منتج/تقنية |

### 3.2 LinkedIn Company Page — P0 (Off-Site، ساعتان)

**الخطوات:**
1. من حساب شخصي لمالك الشركة: Work → Create a Company Page → Company. اسم الصفحة والـURL: `etqanpp` (لو محجوز: `etqan-plusplus`). النوع: Company، الحجم: اختر النطاق الصحيح [يملأها خالد]، الصناعة: **Software Development**، الموقع: etqanpp.com.
2. ارفع نفس اللوجو، وغلاف بنص "أنظمة ERP وCRM مخصصة | Custom ERP & CRM — Egypt & the Gulf" (تصميم فقط، بدون ادعاءات).
3. الصق النصوص بالأسفل. أضف الموقع: **6th of October City, Giza, Egypt** (المدينة فقط إن لم يُنشر العنوان).
4. اطلب من الفريق (خالد، إسلام) ربط وظائفهم بالصفحة (Experience → Company = ETQAN++).
5. غيّر رابط LinkedIn في الموقع (schema + التذييل) من `/in/etqan-agency-a26111403` إلى رابط الصفحة. الحساب الشخصي القديم لا يُحذف، لكن لا يُعرض كرابط الشركة.
6. أول 3 منشورات (من خطة المحتوى) بنفس اللغة: تعريف الشركة، فيديو الديمو الأول، رابط مقال.

**Tagline (حتى 120 حرفاً):**
- EN: `Custom ERP, CRM & WhatsApp/store integrations for businesses in Egypt and the Gulf`

**About (EN، الصيغة الثالثة — LinkedIn تقبل حتى 2000 حرف):** الصق الصيغة الثالثة بالإنجليزي من 1.2 حرفياً، ثم السطر: `Website: https://www.etqanpp.com — Arabic and English.`

**نسخة عربية (لو أضفت لغة ثانية للصفحة):** الصق الصيغة الثالثة بالعربي حرفياً.

**Specialties (EN):** `Custom ERP systems, Custom CRM systems, WhatsApp Business integration, Online store and inventory integration, API integrations, Business process automation, Web application development, Mobile app development, SaaS development, Arabic and RTL interfaces`

**ملاحظة:** لا تكتب "Since" ولا عدد موظفين دقيق إلا بعد التأكد.

### 3.3 Google Business Profile — P1 **شرطي** (Off-Site، ساعتان + تحقق)

**أولاً: هل إتقان مؤهلة؟** سياسة Google: الملف للأنشطة التي لها **تواصل شخصي مباشر مع العملاء** (مكتب يزوره العملاء، أو الفريق يزور العملاء). شركة برمجيات تعمل 100% عن بُعد قد **لا تكون مؤهلة** وقد يُوقف الملف. لذلك:
- **إن كانت إتقان تقابل عملاء في مكتب أو تزورهم في مواقعهم (اجتماعات توثيق العمليات/تدريب):** أنشئ الملف.
  - **بلا مكتب مفتوح للجمهور:** اختر **نشاط خدمة بنطاق جغرافي (Service-area business)** وأخفِ العنوان ("Don't show my address"). حدّد نطاق الخدمة: الجيزة، القاهرة (ومحافظات قريبة تصل لها فعلاً). **لا يمكن إضافة دول الخليج** (النطاق محدود بمنطقة قريبة من الموقع).
  - **بمكتب حقيقي يزوره العملاء:** اعرض العنوان وحدّده على الخريطة، وهنا يُفعَّل `ProfessionalService` (2.3).
- **إن كانت 100% عن بُعد:** لا تنشئ الملف. وتبقى الإشارات المحلية عبر Yellow Pages وBing Places(حسب نفس الشرط) والدلائل.
- **[يملأها خالد]:** هل نقابل العملاء وجهاً لوجه؟ المكتب مفتوح للزوار؟ العنوان؟

**الفئة (Category):** الأساسية: **Software company** (اختر الأقرب من قائمة Google وقت الإنشاء؛ القائمة تتغير). الثانوية (حتى 9، اختر ما يعبر فعلاً): Custom software developer/Computer consultant/Web designer/Mobile app development (تحقق من الأسماء المتاحة وقت التسجيل).
**الاسم:** "ETQAN++" (أو "ETQAN++ | إتقان" لو هكذا مكتوب في اللوجو واللافتة). ممنوع حشو كلمات مفتاحية في الاسم.
**الموقع:** `https://www.etqanpp.com/ar` (للسوق المصري) — **الهاتف:** [يؤكدها خالد] — **الساعات:** الأحد–الخميس 09:00–18:00.

**الوصف (حتى 750 حرفاً، AR):**
```
إتقان (ETQAN++) شركة تطوير برمجيات مصرية تبني أنظمة إدارة مخصصة للشركات: أنظمة ERP للمبيعات والمخزون والمشتريات والحسابات، وأنظمة CRM لمتابعة العملاء وعروض الأسعار، وربط المتجر الإلكتروني بالمخزون والواتساب، والأتمتة، وتطبيقات الويب والموبايل. نبدأ بموديول واحد ونتوسع على مراحل، ونعمل بالعربية والإنجليزية. لنا منتج خاص هو Etqan Tutor لإدارة الأكاديميات.
```
**الخدمات (Services):** أنظمة ERP مخصصة — أنظمة CRM مخصصة — ربط المتجر والمخزون والواتساب — ربط الأنظمة وأتمتة المهام — تطبيقات الويب — تطبيقات الموبايل — **بدون أسعار**.
**Posts/Updates:** رابط لمقال أو فيديو كل أسبوعين بعد التحقق.
**خطوات:** إنشاء → تحقق (فيديو/مكالمة/بريد حسب ما تعرضه Google؛ مع SAB غالباً فيديو يُظهر الأدوات/اللافتة/الموقع) → إضافة صور حقيقية (فريق، مكتب، لافتة إن وجد) → تفعيل الرسائل بحذر → رابط الدعوة للتقييم (قسم 3.15).
**تأكد:** نفس المدينة في فيسبوك وLinkedIn (أكتوبر/الجيزة) وإلا يتعارض.

### 3.4 Bing Places — P1 شرطي (نفس شرط GBP)
- من Bing Places for Business، استورد من GBP (بعد التحقق) أو أنشئ يدوياً. اتساق الاسم والهاتف والموقع والفئة. الوصف: نفس نص GBP. بدون تقييمات مصطنعة. لو إتقان SAB، أخفِ العنوان.
- **بعد Bing Webmaster** (القسم 6).

### 3.5 Clutch — P1 (Off-Site، يوم + أسابيع للمراجعات)
**الخطوات:** إنشاء حساب Provider → Create profile → استكمل الأقسام → اربط LinkedIn/المواقع → أضف 2–3 مشاريع **بإذن** → أرسل دعوات مراجعة من قسم Reviews (القسم 3.15) → Clutch يتواصل مع العميل ويوثق المراجعة بنفسه.
**الحقول (EN):**
- Tagline: `Custom ERP, CRM and integration software for businesses in Egypt and the Gulf`
- Summary (ابدأ بالصيغة الثانية EN ثم): `We start with the one module that solves the biggest bottleneck and grow in phases. We recommend ready-made software when it fits better.`
- Services/Focus: Custom Software Development، Web Development، Mobile App Development، (اختر ما ينطبق فقط). Focus percentages: **[يملأها خالد]** (تقدير صادق، مثل: custom software X%).
- Industries: E-commerce، Education (Etqan Tutor)، Business Services — **فقط الصناعات اللي اشتغلنا فيها فعلاً**.
- Team size/Founded/Min project size/Hourly rate: **[يملأها خالد]**؛ لو الحقول إلزامية للأسعار ولم يسمح خالد: اختر "Undisclosed/Contact" إن أُتيح.
- Location: Cairo/Giza حسب ما يسمح النموذج (اتساق مع 1.2) — الخليج: لو فيه خانة Service/Markets served اختر السعودية والإمارات.
- Portfolio: Etqan Tutor (بوصف قصير ورابط)، ويُضاف غيره بعد D05.
**ملحوظة:** ملفات Clutch (حسب 06) للمنافسين المصريين بلا تقييمات؛ **أول 3–5 مراجعات حقيقية** ميزة.

### 3.6 GoodFirms — P1 (ساعتان)
نفس حقول Clutch. Description (EN) = الصيغة الثانية + `Primary services: Custom Software Development, ERP and CRM development, Web Development, Mobile App Development.` Verify via company email/LinkedIn. Reviews: نفس العملية (3.15).

### 3.7 TechBehemoths — P1 (ساعتان)
Register company → Description EN = الصيغة الثانية → Services & Technologies (Next.js, React, Flutter, Django, Node.js, PostgreSQL مثلاً — مذكورة في صفحات الموقع) → Location: Egypt → Worldwide/Markets: Saudi Arabia, UAE (الخدمة عن بُعد). Portfolio: Etqan Tutor.

### 3.8 Sortlist وDesignRush (الخليج) — P2 (يوم)
- **Sortlist:** Agency profile، Tagline: `Custom ERP & CRM systems for businesses in Egypt and the Gulf`، About: الصيغة الثانية EN، Expertise: Software Development / Web / Mobile / Automation. **راجع شروط التكلفة والـleads المدفوعة قبل الاشتراك، ولا تدفع بدون قرار من خالد.**
- **DesignRush:** نفس الحقول. اختر قسم Software Development وWeb Development. **تجنب خطط "Featured/Sponsored" بدون موافقة صريحة.**
- هدفهم: كيان + مصادر اقتباس لاستعلامات السعودية/الخليج، لا مبيعات مباشرة بالضرورة.

### 3.9 Yellow Pages مصر — P1 (ساعة)
**الخطوات:** أضف نشاطك مجاناً (Add your business) → الفئة: برمجيات الحاسب الآلي / تطوير البرمجيات (اختر الأقرب) → الاسم: ETQAN++ (إتقان) → العنوان: السادس من أكتوبر، الجيزة [الشارع: يملأها خالد] → الهاتف [يؤكدها خالد] → الموقع.
**الوصف (AR، الصيغة الثانية):** الصق نص الـ50 كلمة العربي حرفياً.
**تحذير:** نفس الاسم والهاتف والعنوان المستخدمة في GBP وLinkedIn (NAP). لا حزم إعلانية مدفوعة بدون قرار.

### 3.10 Crunchbase — P2 (ساعة)
- Create organization → Name: `ETQAN++` → Website → LinkedIn → Description (EN): الصيغة الأولى + `Founded: [يملأها خالد]` (لا تكتب بدونها).
- Industries: Software, Enterprise Software, SaaS. Headquarters: 6th of October City, Egypt (مدينة فقط). Founders: **[يملأها خالد]** بعد الموافقة. لا تكتب Funding أو عدد موظفين أو إيرادات.

### 3.11 Wuzzuf Company — P2 شرطي
**متطلب:** حساب صاحب عمل وصفحة شركة، وعادة يتفعل وقت نشر وظيفة. لو إتقان مش بتوظف حالياً: تأجيل (لا قيمة).
نص الصفحة (AR): الصيغة الثانية العربية + `نبحث عن مهندسين ومصممين يعملون على أنظمة ERP وCRM وتكاملات الواتساب والمتاجر.` (**أضف الجملة فقط لو فيه وظيفة فعلية**). الموقع، المدينة: السادس من أكتوبر، الصناعة: Software Services/IT.

### 3.12 YouTube @etqanpp — P1

**Channel name:** `ETQAN++ | إتقان`
**Handle:** `@etqanpp` (موجود).
**About / الوصف (ثنائي اللغة، يبدأ بالعربي):**
```
إتقان (ETQAN++) شركة برمجيات مصرية تبني أنظمة إدارة مخصصة للشركات: ERP وCRM وربط المتجر بالمخزون والواتساب وأتمتة الشغل اليومي. هنا عروض حقيقية للأنظمة وشرح بسيط لقرارات الشركات الصغيرة والمتوسطة في مصر والخليج.
الموقع: https://www.etqanpp.com/ar
للتواصل: admin@etqanpp.com

ETQAN++ (Etqan) is an Egyptian software company that builds custom ERP, CRM and integration systems for businesses in Egypt and the Gulf. This channel shows real system demos and explains the decisions behind them.
Website: https://www.etqanpp.com
```
**روابط القناة:** الموقع، LinkedIn، فيسبوك. **بلد القناة:** Egypt. **كلمات القناة:** إتقان، ETQAN++، نظام ERP، نظام CRM، ربط واتساب، برمجة أنظمة، Etqan Tutor (حقل Keywords).
**قواعد:** كل فيديو فيه transcript حقيقي (ترجمة/تسميات مصححة)، فصول Chapters، رابط الصفحة المقابلة في أول سطرين من الوصف، تاريخ، ولا ادعاء نتيجة عميل. الديمو يُكتب بوضوح "عرض تجريبي من إتقان" (كما في 11).

**أول 5 فيديوهات (من الديموهات المخططة):**

| # | العنوان (AR) | وصف أول سطرين (AR) | الرابط الداخلي | ملاحظة |
|---|---|---|---|---|
| 1 | **نظام يربط المتجر بالمخزون والواتساب: عرض تجريبي من إتقان** | عرض تجريبي لنظام بيجمّع طلبات الموقع والواتساب في مكان واحد، ويحدّث المخزون مع كل بيع ويبعت للعميل حالة الطلب على الواتساب. (ديمو من إتقان، مش مشروع عميل.) | صفحة الخدمة / مقال الواتساب | يُنشر فقط عند جاهزية الديمو الفعلي (D13) |
| 2 | **Etqan Tutor: إدارة أكاديمية قرآن أونلاين من الاشتراك للفاتورة للراتب** | جولة في Etqan Tutor: اشتراكات بتولّد الحصص، حضور الطلاب والمدرسين، فواتير العائلات، ومتابعة الحفظ بالسورة والآية، وأربع بوابات (مكتب، مدرس، ولي أمر، طالب). | `/projects/etqan-tutor` ثم صفحة المنتج | من وصف المشروع المنشور فقط. بدون أرقام استخدام بلا دليل |
| 3 | **mini CRM: متابعة العملاء وعروض الأسعار في نظام واحد (عرض تجريبي)** | عرض تجريبي لـCRM بسيط: ملف لكل عميل، مراحل بيع، عروض أسعار، مهام وتذكيرات. والذكاء الاصطناعي ميزة جوه النظام (تلخيص محادثة) والموظف هو اللي يراجع. | صفحة CRM | ديمو صريح |
| 4 | **ERP مخصص ولا برنامج جاهز؟ 5 أسئلة تحسم القرار** | إطار بسيط من 5 أسئلة تساعدك تعرف هل شركتك محتاجة نظام مخصص ولا برنامج جاهز، ومتى نقول لك استخدم الجاهز. | صفحة إطار القرار (القسم 4) | نص الفيديو = نسخة مختصرة من الصفحة |
| 5 | **ازاي تنقل شغلك من Excel وواتساب لنظام واحد: خطوات المرحلة الأولى** | الخطوات اللي بنمشي بيها: جلسة فهم العمليات، نطاق المرحلة الأولى، واجهات تجربها قبل البرمجة، ثم نقل البيانات والتدريب. | صفحة ERP/CRM | بدون وعد مدة أو سعر |

كل فيديو: عنوان EN في الحقل الثاني (`Titles & descriptions → add language`) مثل: `Connecting a store to inventory and WhatsApp: demo by ETQAN++`.

### 3.13 GitHub Organization — P3 شرطي
**ذو صلة فقط لو في كود/أدوات عامة تنشرها** (مثلاً قوالب أو مكتبة صغيرة). لو لا: تجاهل.
**إن أُنشئت:** اسم `etqanpp`، Display name: `ETQAN++`، Description: `Custom ERP, CRM and integration software — Egypt & the Gulf`، Website: `https://www.etqanpp.com`، Location: `Egypt`، README الملف الشخصي = الصيغة الثانية EN. لا تنشر كوداً عميلاً أو أسراراً أو أسماء عملاء.

### 3.14 سلة وزد (متاجر التطبيقات) — P3 شرطي (قرار منتج)
**الواقع:** أول ما يحتاجه الإدراج هو **تطبيق فعلي** يعمل على واجهات المنصة.
- **المطلوب (تحقق من بوابة الشركاء وقت التقديم، لأن الشروط تتغير):** حساب شريك Partner على سلة (Salla Partners) أو زد، تطبيق مبني على الـAPI/OAuth الرسمي، صفحة تعريف بالتطبيق ونص عربي وإنجليزي، سياسة خصوصية وشروط، دعم فني، ثم مراجعة المنصة.
- **القرار:** لا يُنفَّذ قبل وجود منتج تكامل جاهز (ربط مخزون/واتساب) ومنطق تسعير يقرره خالد. حتى ذلك: اكتب فقط **صفحة وثائق** على الموقع "ربط سلة وزد بالمخزون والواتساب" (قسم 4.2).
- نص مبدئي (AR) عند الجاهزية: `تطبيق من إتقان يربط متجرك على سلة بالمخزون ويرسل حالة الطلب للعميل على الواتساب.` (لا يُنشر قبل تحقق الوظيفة).

### 3.15 عملية طلب مراجعات حقيقية (Clutch/GoodFirms/GBP/غيرها)

**المبادئ (ملزمة):**
1. **لا حوافز:** ممنوع خصم أو هدية أو مال أو وعد خدمة مقابل المراجعة.
2. **لا مراجعات مزيفة ولا مكتوبة بدلاً من العميل ولا من موظفين/أقارب.**
3. **اطلب من كل عملاء حقيقيين**، مش الراضين بس (ممنوع review gating).
4. **اكشف العلاقة**: العميل يعرف إنك أنت اللي طلبت. لا تعدّل نص المراجعة.
5. **الإذن:** لا اسم عميل ولا لقطة شاشة في الملف بدون موافقة مكتوبة (D05).
6. **التوقيت:** بعد تسليم مرحلة واستخدام فعلي (2–4 أسابيع)، ولا أكثر من تذكير واحد.
7. على Clutch/GoodFirms: ادع العميل عبر نموذج المنصة، والمنصة تتواصل معه وتتحقق منه.

**الخطوات:** (1) قائمة العملاء المؤهلين [يملأها خالد] بعد مرحلة تسليم حقيقية. (2) رسالة شخصية من مدير المشروع على واتساب/بريد. (3) رابط مباشر لصفحة المراجعة في المنصة. (4) تسجيل في الجدول: التاريخ، العميل، المنصة، حالة المراجعة. (5) رد مهذب على كل مراجعة (بما فيها السلبي) بدون جدال ولا حذف.

**نص الطلب (AR — واتساب/بريد):**
```
أهلاً [اسم العميل]،
شكراً لثقتكم في إتقان في مشروع [اسم المشروع]. لو عندك دقيقتين، يهمّنا رأيك الصريح في التجربة (إيجابي أو سلبي) على [اسم المنصة]، لأنه يساعد شركات تانية تقرر. مفيش أي مقابل ولا مشكلة لو حبّيت تعتذر، وتقدر تكتب اللي تشوفه بنفسك: [رابط المراجعة]
مدير المشروع: [الاسم]
```
**Request text (EN):**
```
Hi [Name],
Thank you for working with ETQAN++ on [project]. If you have two minutes, we would value your honest feedback (positive or negative) on [platform]. It helps other companies decide. There is no reward for a review and no pressure at all; please write whatever reflects your experience: [review link]
Project manager: [Name]
```

---

## 4. خطة أصول الاقتباس (Citation-Worthy Assets)

**معيار الاختيار:** صفحة بتجاوب سؤالاً حقيقياً بوضوح، محايدة (مش دعاية)، معتمدة على مصادر رسمية، فيها تعريفات وجداول، وبتتحدّث بتاريخ. المساعدات بتقتبس الصفحات اللي إجابتها مستقلة وسهلة الاستخراج. **بلا أرقام أسعار** (D07)؛ نتكلم عن "إيه اللي بيحدد التكلفة".

### 4.1 صفحة "إطار قرار: نظام مخصص ولا برنامج جاهز؟" (AR + EN، مرجع محايد) — الأولوية الأولى
- **الاستعلامات اللي بتخدمها:** هل أحتاج نظام مخصص أم برنامج جاهز؟ custom vs ready-made ERP (استعلامات 5 و14 في 07).
- **لماذا تُقتبس:** تتبّع سؤال قرار حقيقي، محايدة (تقول متى الجاهز أحسن)، جدول معايير، ونفس الصفحة تجاوب بسطرين في الأعلى.
- **المخطط:**
  1. إجابة مباشرة (40–60 كلمة): "الجاهز أنسب لو… والمخصص أنسب لو…".
  2. تعريفات: ERP، CRM، نظام مخصص، برنامج جاهز، تخصيص (Customization) مقابل تهيئة (Configuration).
  3. **جدول القرار** (صف لكل معيار: تميّز طريقة العمل، عدد التكاملات، الميزانية والتشغيل، سرعة البدء، الملكية والاعتماد على مورد، عدد المستخدمين، حساسية البيانات، التوسع).
  4. 7 أسئلة حاسمة بصيغة "لو إجابتك نعم… فـ…".
  5. "متى ننصحك بالجاهز" بصراحة (قسم يعزز الثقة).
  6. نموذج هجين (جاهز + تكامل مخصص).
  7. ما يحدد التكلفة والمدة بلا أرقام.
  8. أسئلة شائعة (5–7)، ومصادر خارجية رسمية (توثيق Odoo/Zoho/ERPNext الرسمي كمراجع للمفاهيم، لا لمقارنة أسعار).
  9. المؤلف (بيو) + تاريخ آخر مراجعة + منهجية قصيرة.
- **Schema:** `Article` + `FAQPage` (لو الأسئلة ظاهرة) + `BreadcrumbList`، `author` Person.

### 4.2 دليل "واتساب للأعمال (WhatsApp Business Platform) للمتاجر المصرية: الشرح الكامل" (AR أولاً + EN)
- **الاستعلامات:** كيف أربط واتساب بنظام إدارة العملاء؟ ربط المتجر بالمخزون والواتساب (6، 13، 15 في 07).
- **لماذا تُقتبس:** الاستعلام ده بيسيطر عليه توثيق مزودين بالإنجليزي؛ دليل **مصري عربي** بمصادر رسمية = فجوة (06 §7). منسوب لجهات رسمية.
- **المخطط:** (1) تعريف: الفرق بين تطبيق WhatsApp Business وWhatsApp Business Platform (API) ومزودي الحلول. (2) متى تكفي التطبيقات العادية ومتى تحتاج الـAPI. (3) مسار الربط خطوة بخطوة (حساب Meta Business، رقم، قوالب رسائل، موافقة العميل opt-in). (4) سيناريو متجر: تأكيد الطلب → حالة الشحن → المخزون. (5) حدود وقيود (قوالب، نافذة 24 ساعة…) **بصياغة مأخوذة من التوثيق الرسمي مع الرابط والتاريخ**. (6) خصوصية وموافقات. (7) الأخطاء الشائعة. (8) الأسئلة الشائعة. (9) الربط مع سلة/زد/Shopify/WooCommerce عبر واجهاتها الرسمية.
- **المصادر:** developers.facebook.com (WhatsApp Business Platform)، توثيق Salla (docs.salla.dev) وZid وShopify. **تحقق من كل رابط يوم النشر؛ لا تنقل أرقام أسعار أو حدود من الذاكرة، اربط بالصفحة الرسمية وسجّل "تاريخ الاطلاع".**
- **ملاحظة امتثال:** لا وعود "حظر مستحيل" ولا "تجاوز قيود واتساب".

### 4.3 قاموس مصطلحات ERP وCRM بالعربي (DefinedTermSet)
- **الاستعلامات:** ما هو ERP؟ ما معنى CRM؟ مصطلحات "سيستم، موديول، مخزون، فاتورة، فرصة بيع، pipeline، lead" بالعامية والفصحى.
- **لماذا يُقتبس:** تعريفات قصيرة مباشرة (30–50 كلمة)، كل مصطلح له رابط ثابت (#anchor)، وعربي بالمصطلح المصري والخليجي بجانبه الإنجليزي. المساعدات تحب التعريفات القابلة للاستخراج.
- **المخطط:** 40–60 مصطلحاً، لكل مصطلح: التعريف، مثال تشغيلي، اللفظ العامي، المرادف الإنجليزي، "انظر أيضاً". جدول ترتيب أبجدي، ومراجعة تاريخية.
- **Schema:** `DefinedTermSet` + `DefinedTerm` لكل مصطلح (name، description، inDefinedTermSet)، بدون ادعاءات.

### 4.4 دراسة حالة Etqan Tutor + صفحة المنتج (11 §3 رقم 1، و10 §4.6)
- **الاستعلامات:** برنامج إدارة أكاديمية تحفيظ القرآن، academy management software.
- **لماذا تُقتبس:** منتج حي حقيقي (Qalamy) ومواصفات محددة (اشتراكات تولّد الحصص، حضور، فواتير عائلية، رواتب مدرسين، متابعة بالسورة والآية، أربع بوابات)، بلا ادعاءات نتائج.
- **المخطط:** الإجابة المباشرة، لمن، المشكلة، المزايا، البوابات، لقطات، قصة Qalamy (بإذنها)، الأمان والبيانات، الحدود الصريحة (ما لا يفعله المنتج)، البدء، FAQ. **قالب 11 §4 بنية واحدة عربي/إنجليزي.**
- **المطلوب قبل النشر:** D02/D03/D05/D06 من خالد. لا أرقام استخدام بلا لقطة مؤرخة.
- **Schema:** `SoftwareApplication` (2.4) + `FAQPage` + `BreadcrumbList`.

### 4.5 "قائمة تجهيز قبل ما تنقل من Excel وواتساب لنظام" + نموذج مستند نطاق (Checklist/Template)
- **الاستعلامات:** كيف أبدأ مشروع نظام لشركتي؟ ما المعلومات التي أحتاجها قبل طلب عرض؟
- **لماذا تُقتبس:** صفحة عملية محايدة فيها قائمة قابلة للاقتباس (ترقيم) + جدول "المعلومة المطلوبة → ليه مهمة"، وتدعم الوعد الموجود في /about: "نطاق وجدول زمني وتكلفة واضحة قبل البدء". بدون أرقام.
- **المخطط:** (1) خطوات المرحلة الأولى. (2) 12 سؤالاً عن العمليات. (3) بيانات الاستيراد (أعمدة Excel المطلوبة). (4) الصلاحيات. (5) التقارير. (6) التكاملات (أنظمة، حسابات، API). (7) الهجرة والتدريب. (8) تنزيل نموذج مستند النطاق (PDF/Sheet).
- **Schema:** `HowTo` (لو الخطوات ظاهرة) أو `Article` فقط.

**معيار قبول كل أصل:** يمرّ على قائمة 5.1، وله مؤلف بصفحة تعريف، وتاريخ نشر وتاريخ مراجعة حقيقي، ورابط داخلي من الرئيسية وصفحة الخدمة، وأنه يُرسل عبر IndexNow ويُقدَّم في GSC عند النشر.

---

## 5. قواعد مستوى الفقرة + أهم 10 إعادة كتابة

### 5.1 قواعد لكل صفحة/مقال
1. **إجابة أولاً:** أول فقرة تحت كل H1/H2 (40–60 كلمة) تجاوب السؤال مباشرة، ثم التفصيل. بدون مقدمة إنشائية.
2. **H2/H3 على شكل سؤال** حقيقي يكتبه العميل ("هل أحتاج نظام مخصص أم جاهز؟").
3. **فقرة قابلة للاستخراج:** 80–170 كلمة تقريباً، تفهم لوحدها (فيها اسم الموضوع ولا تعتمد على "كما سبق"). هذا مبدأ مفيد وليس قاعدة ملزمة؛ Google نفسها لا تطلب تقطيع المحتوى.
4. **تعريف في سطر واحد** عند أول ظهور لأي مصطلح (ERP، CRM، API، موديول)، مع اللفظ الإنجليزي بين قوسين.
5. **جدول** لأي مقارنة أو قائمة معايير. العناوين واضحة، خلية لكل معلومة.
6. **حقائق مؤرخة ومنسوبة:** أي معلومة خارجية (سياسة واتساب، حدود API) = "حسب [المصدر الرسمي]، اطلعنا عليه بتاريخ YYYY-MM-DD" مع رابط. لا أرقام بلا مصدر. لا أرقام أسعار (D07).
7. **المؤلف:** اسم حقيقي واحد (نفس الكتابة في كل مكان: Khaled Sakr / خالد صقر [يؤكدها خالد])، صورة، جملة خبرة، رابط LinkedIn، صفحة تعريف `/authors/...`، و`Person` schema. ممنوع "ETQAN Admin" كمؤلف.
8. **التواريخ:** `datePublished` و`dateModified` حقيقيان ولا يتغير الثاني إلا بتعديل جوهري، مع سطر "آخر مراجعة: …" ظاهر.
9. **نبرة محايدة وصريحة:** اذكر متى لا نكون الاختيار الأفضل. لا "الأفضل/رقم 1/أرخص". لا ادعاء عميل أو نتيجة بلا إذن ودليل.
10. **الذكاء الاصطناعي** يُذكر كإمكانية داخل النظام فقط، مع "الموظف يراجع القرار". لا "AI-native".
11. **هوية ثابتة:** في أول فقرة أو آخر فقرة "نبذة عن الكاتب/الشركة" استخدم الصيغة الأولى (1.2) حرفياً.
12. **لغة أصلية:** كل صفحة عربية تُكتب عربية (لا ترجمة آلية)، وعنوان/وصف/H1/schema كلها بلغة الصفحة.
13. **روابط:** داخلي لصفحة الخدمة والمرجع المناسب، وخارجي لمصدر رسمي.
14. **لا تكرار:** نص "How We Work" ما يتكرر حرفياً في كل الصفحات.
15. **FAQ ظاهر** (5–7 أسئلة حقيقية من العملاء)؛ FAQPage schema اختياري ويطابق النص الظاهر.
16. **لا نص مخفي ولا تعليمات للنماذج** في الصفحات أو الـschema أو `llms.txt`.

### 5.2 أهم 10 إعادة كتابة على الصفحات الحية (الفحص بتاريخ 2026-12-21)

> النص الحالي مقتبس من الموقع الحي. المقترح بالعربي والإنجليزي. قيود: بلا أسعار، AI كإمكانية فقط، بدون ادعاءات غير مثبتة.

#### R1 — الرئيسية: العنوان والوصف (الأثر الأعلى)
- **الحالي (EN title):** `ETQAN — AI Products & Production Systems` — **meta:** `ETQAN builds AI-powered products and production-ready systems that solve real business problems — turning complex workflows into intelligent, reliable and scalable solutions.`
- **الحالي (AR title):** `إتقان — منتجات ذكاء اصطناعي وأنظمة جاهزة للإنتاج`
- **المقترح (EN title):** `ETQAN++ — Custom ERP, CRM & Business Software Company in Egypt`
- **meta (EN):** `ETQAN++ is an Egyptian software company that builds custom ERP and CRM systems and store, inventory and WhatsApp integrations for businesses in Egypt and the Gulf.`
- **المقترح (AR title):** `إتقان (ETQAN++) — شركة برمجة أنظمة ERP وCRM مخصصة في مصر والخليج`
- **meta (AR):** `إتقان شركة برمجيات مصرية تبني أنظمة ERP وCRM مخصصة وتربط متجرك بالمخزون والواتساب. نبدأ بموديول واحد ونتوسع على مراحل.`
- **السبب:** نفس نية البحث (ERP/CRM)، والاسم الكامل مع الوصف يفصلها عن الأسماء الشبيهة.

#### R2 — الرئيسية: H1 والفقرة الافتتاحية
- **الحالي (EN):** `AI Products.Production Systems.` / `We build AI-powered products and production-ready systems that solve real business problems. We turn complex workflows into intelligent, reliable, and scalable solutions designed for real-world adoption.`
- **الحالي (AR):** `منتجات ذكاء اصطناعي.أنظمة جاهزة للإنتاج.`
- **المقترح (EN H1):** `Custom business systems, built around how you work.`
- **المقترح (EN paragraph):** `ETQAN++ is an Egyptian software company that builds custom ERP and CRM systems, connects your online store to your inventory and WhatsApp, and automates repetitive work. We start with the one module that fixes your biggest bottleneck, add AI inside the system only where it saves real time, and serve businesses in Egypt and the Gulf in Arabic and English.`
- **المقترح (AR H1):** `أنظمة إدارة مخصصة، على مقاس طريقة شغلك.`
- **المقترح (AR paragraph):** `إتقان (ETQAN++) شركة برمجيات مصرية تبني أنظمة ERP وCRM مخصصة، وتربط متجرك بالمخزون والواتساب، وتؤتمت الشغل المتكرر. نبدأ بالموديول اللي بيحل أكبر مشكلة عندك، ونضيف الذكاء الاصطناعي داخل النظام فقط لما يوفّر وقتاً حقيقياً، ونخدم الشركات في مصر والخليج بالعربية والإنجليزية.`

#### R3 — الرئيسية: مقطع "ما هي إتقان؟" إجابة مباشرة (استبدال `Everything here is live. Try it.` أو إضافة تحتها)
- **الحالي:** `Everything here is live. Try it.` (لا تعريف للشركة)
- **المقترح (AR، H2: ما هي إتقان؟):** `إتقان (ETQAN++) شركة تطوير برمجيات مصرية مقرها السادس من أكتوبر، الجيزة. تبني أنظمة إدارة مخصصة للشركات (ERP وCRM)، وتكاملات تربط المتجر والمخزون والواتساب، وأتمتة الشغل اليومي، وتطبيقات الويب والموبايل. ولها منتج خاص هو Etqan Tutor لإدارة الأكاديميات، وتعمل عليه أكاديمية قلمي. تخدم عملاء في مصر والخليج عن بُعد.`
- **المقترح (EN، H2: What is ETQAN++?):** `ETQAN++ (Etqan) is an Egyptian software development company based in 6th of October City, Giza. It builds custom business systems (ERP and CRM), integrations that connect stores, inventory and WhatsApp, workflow automation, and web and mobile apps. It also has its own product, Etqan Tutor, for managing academies; the Qalamy academy runs on it. It serves clients in Egypt and the Gulf remotely.`

#### R4 — الرئيسية: شريط نماذج الذكاء الاصطناعي (D17)
- **الحالي (H2):** `AI models & tools we build with` (شريط شعارات OpenAI وAnthropic وغيرها في أعلى الصفحة).
- **المقترح:** نقله لأسفل الصفحة وتسميته (EN) `Technologies we use` / (AR) `التقنيات التي نستخدمها`، مع جملة قبله: EN: `Our systems run on Next.js, React, Django, Node.js and PostgreSQL. Where it helps, we add AI capabilities such as summarising a customer conversation, with an employee reviewing the result.` / AR: `تعمل أنظمتنا بـNext.js وReact وDjango وNode.js وPostgreSQL. وحين يفيد ذلك نضيف قدرات ذكاء اصطناعي مثل تلخيص محادثة العميل، على أن يراجع الموظف النتيجة.`
- **السبب:** الشريط الحالي يوجّه الصفحة إلى مستثمرين/مطورين، ويخالف التموضع.

#### R5 — About: الفقرة الافتتاحية
- **الحالي (EN):** `ETQAN is a software development and digital solutions company based in 6th of October City, Giza, Egypt. We design and build websites, mobile apps and custom business software for companies in Egypt and the Gulf.`
- **الحالي (AR):** `إتقان شركة لتطوير البرمجيات والحلول الرقمية مقرّها مدينة السادس من أكتوبر، الجيزة، مصر. نصمّم ونطوّر المواقع الإلكترونية وتطبيقات الجوال والأنظمة المخصصة للشركات في مصر والخليج.`
- **المقترح (EN):** `ETQAN++ (Etqan, إتقان) is an Egyptian software development company based in 6th of October City, Giza. We build custom business systems for small and mid-sized companies: ERP and CRM systems, integrations between your store, inventory and WhatsApp, automation, and web and mobile apps. We serve clients in Egypt and the Gulf in Arabic and English. Our own product, Etqan Tutor, manages online academies. ETQAN++ is independent of other companies with similar names; our official website is etqanpp.com.`
- **المقترح (AR):** `إتقان (ETQAN++) شركة تطوير برمجيات مصرية مقرّها السادس من أكتوبر، الجيزة. نبني أنظمة إدارة مخصصة للشركات الصغيرة والمتوسطة: أنظمة ERP وCRM، وتكاملات بين متجرك والمخزون والواتساب، والأتمتة، وتطبيقات الويب والموبايل، ونخدم عملاء في مصر والخليج بالعربية والإنجليزية. ومنتجنا الخاص Etqan Tutor يدير الأكاديميات أونلاين. وإتقان مستقلة عن أي شركة أخرى باسم مشابه؛ موقعنا الرسمي etqanpp.com.`

#### R6 — About: "Proven mobile & web experience" (D09)
- **الحالي (EN):** `Our team has shipped production apps and platforms — including a React Native app used by 60,000+ people and a high-scale automation platform.`
- **الحالي (AR):** `أطلق فريقنا تطبيقات ومنصات حقيقية — منها تطبيق React Native يستخدمه أكثر من 60,000 شخص ومنصة أتمتة واسعة النطاق.`
- **المشكلة:** ادعاء بلا دليل مؤرخ، "high-scale" غير معرّفة، وبلا نسب للمرحلة (قبل تأسيس الشركة).
- **المقترح (إن وُجد دليل — لقطة مؤرخة أو إذن، D09):** EN: `Before founding ETQAN++, our team built a React Native app that, as of [التاريخ — يملأها خالد], had [الرقم — يملأها خالد] users, and an order-automation platform for an e-commerce client.` / AR: `قبل تأسيس إتقان، بنى فريقنا تطبيق React Native بلغ عدد مستخدميه [الرقم — يملأها خالد] حتى [التاريخ — يملأها خالد]، ومنصة أتمتة طلبات لعميل تجارة إلكترونية.`
- **المقترح (إن لم يوجد دليل):** EN: `Our team has shipped production web and mobile products, including Etqan Tutor, a live academy management platform used by the Qalamy academy.` / AR: `أطلق فريقنا منتجات ويب وموبايل حقيقية، منها Etqan Tutor، منصة إدارة أكاديميات حية تعمل عليها أكاديمية قلمي.`

#### R7 — About: "Our approach — Assess"
- **الحالي (EN):** `We analyze existing workflows, business objectives, data readiness, operational challenges, and success metrics. Before building anything, we identify where AI can create real value.`
- **المقترح (EN):** `We start with a working session to understand and document how your business runs today: the spreadsheets, chats and tools you use, and where time or stock gets lost. Then we agree the scope of a first phase and a clear way to judge success. Where AI would genuinely help, such as summarising conversations, we propose it as a feature inside the system; otherwise we don't.`
- **المقترح (AR):** `نبدأ بجلسة عمل نفهم فيها شغلك الحالي ونوثقه: الجداول والمحادثات والأدوات اللي بتستخدمها، وأين يضيع الوقت أو المخزون. بعدها نتفق على نطاق مرحلة أولى ومعيار واضح للنجاح. ولو الذكاء الاصطناعي هيفيد فعلاً، مثل تلخيص المحادثات، نقترحه كميزة داخل النظام؛ وإلا فلا.`
- **السبب:** إجابة مباشرة عن "إزاي بتشتغلوا؟" وتشيل AI من مقدمة المنهج.

#### R8 — About: الرسالة والرؤية (ادعاء أفضلية)
- **الحالي (EN):** `To be the region's most trusted partner for Arabic-first software products.` (الرؤية). **AR:** `أن نكون الشريك الأكثر ثقة في المنطقة للمنتجات البرمجية العربية أولاً.`
- **المقترح (EN):** `Our vision: to help businesses in Egypt and the Gulf run on software that fits how they work, with Arabic-first interfaces and clear communication from scoping to support.`
- **المقترح (AR):** `رؤيتنا: أن تعمل الشركات في مصر والخليج على برمجيات تناسب طريقة شغلها، بواجهات عربية أولاً وتواصل واضح من تحديد النطاق حتى الدعم.`
- **السبب:** حذف "الأكثر ثقة" (أفضلية غير قابلة للإثبات).

#### R9 — صفحة الخدمة: أول فقرة (Overview) كإجابة مباشرة
- **الحالي (EN):** `ETQAN builds custom business software for companies in Egypt and the Gulf: ERP systems for sales, inventory, purchasing and accounts, CRM systems for following up customers and quotations, and integrations that connect your online store to your inventory and WhatsApp. The system is built around how your company actually works. We start with the part that matters most and grow it in phases.`
- **المقترح (EN)** (يبدأ بسؤال ويعرّف المصطلحات):
  `H2: What is a custom business system (ERP/CRM)?` — `A custom business system is software built around how your company actually works, instead of adapting your work to a ready-made product. An ERP (enterprise resource planning) system runs sales, inventory, purchasing and accounts in one place; a CRM (customer relationship management) system tracks customers, quotations and follow-up. ETQAN++ builds both for businesses in Egypt and the Gulf, starting with one module and growing in phases. If a ready-made product covers most of your needs, we will tell you.`
- **المقترح (AR):** `H2: ما هو نظام الإدارة المخصص (ERP وCRM)؟` — `النظام المخصص برنامج يُبنى على طريقة شغل شركتك الفعلية بدل أن تُكيّف شغلك على برنامج جاهز. نظام ERP (تخطيط موارد المؤسسة) يدير المبيعات والمخزون والمشتريات والحسابات في مكان واحد؛ ونظام CRM (إدارة علاقات العملاء) يتابع العملاء وعروض الأسعار والمتابعة. تبني إتقان (ETQAN++) النوعين للشركات في مصر والخليج، بداية بموديول واحد ثم التوسع على مراحل. ولو برنامج جاهز يغطي معظم احتياجك سننصحك به.`
- **إضافة:** بعدها **جدول** "متى نظام مخصص / متى جاهز" (من 4.1) و5 أسئلة شائعة.

#### R10 — صفحة الخدمة: "How We Work" العامة
- **الحالي (EN):** `Assess — Understand the problem. Define the opportunity. We analyze existing workflows, business objectives, data readiness, operational challenges, and success metrics. Before building anything, we identify where AI can create real value. / Build — … AI engineering, software development, integrations… / Scale — …` (نفس النص على كل صفحات الخدمات؛ الحالي كمان تحتها عنوان `Let's Build Something Meaningful. Have an AI product idea…`).
- **المقترح (EN):** `H2: How does an ERP/CRM project with ETQAN++ work? — 1) Understand: a session to document your operations and pick the first module. 2) Design: screens you can try before any code is written. 3) Build in short phases that you test with your own data. 4) Launch: we move data from your spreadsheets, train your team, and keep supporting the system. Timeline and cost depend on the number of modules, integrations, data to migrate, branches and users, so we agree the scope with you first.`
- **المقترح (AR):** `H2: ازاي بيمشي مشروع ERP أو CRM مع إتقان؟ — 1) الفهم: جلسة نوثق فيها عملياتك ونختار أول موديول. 2) التصميم: شاشات تجربها قبل أي برمجة. 3) البناء على مراحل قصيرة تختبرها ببياناتك. 4) التشغيل: ننقل بياناتك من الجداول، وندرّب فريقك، ونكمل الدعم. المدة والتكلفة بتعتمد على عدد الموديولات والتكاملات وحجم البيانات والفروع والمستخدمين، فنتفق على النطاق معك أولاً.`
- **وكذلك:** استبدل CTA `Have an AI product idea…` بـ: EN `Have a spreadsheet, a WhatsApp group or a system that no longer fits? Tell us how your work runs today and we'll suggest a first phase.` / AR `عندك جداول وجروبات واتساب أو نظام لم يعد مناسباً؟ احكِ لنا شغلك الحالي ونقترح عليك مرحلة أولى.` ولو محتاج، أخرج المشروعات غير المرتبطة بالموضوع من قسم Related work (D08).

---

## 6. سياسة الزواحف + Bing Webmaster + IndexNow

### 6.1 التوصية: إبقاء الزواحف مسموحة (مع قواعد صريحة)

| الزاحف | يتحكم في | القرار | السبب |
|---|---|---|---|
| **OAI-SearchBot** | الظهور في ChatGPT Search | **سماح** | شرط ظهور الموقع كمصدر في بحث ChatGPT |
| **GPTBot** | تدريب نماذج OpenAI (ليس بحث ChatGPT) | **سماح** | محتوى الموقع تسويقي عام، ومعرفة النماذج بإتقان وخدماتها تساعد الدقة؛ لا أسرار. قرار تدريب منفصل ويمكن تغييره لاحقاً دون أثر على الظهور في البحث |
| **PerplexityBot** | الظهور في Perplexity | **سماح** | شرط الظهور |
| **Claude-SearchBot** | الظهور في بحث Claude | **سماح** | شرط الظهور |
| **ClaudeBot** | تدريب Anthropic فقط | **سماح** | نفس منطق GPTBot |
| **Google-Extended** | تدريب Gemini/Vertex والتأريض (**لا** يؤثر على Google Search وAI Overviews) | **سماح** | ظهور Google AI يتبع Googlebot. السماح يفيد دقة Gemini عن الكيان |
| **Googlebot / bingbot** | Search + AI Overviews/AI Mode / فهرس Bing وCopilot | **سماح** | أساسي |
| **Applebot / Applebot-Extended** | Applebot: Siri/Spotlight — Extended: تدريب Apple Intelligence | سماح للاثنين | لا ضرر |
| **CCBot، cohere-ai** | تدريب/مجموعات بيانات | **قرار خالد** (توصية: سماح؛ يمكن الحجب دون أثر على الظهور) | غير ضروري للبحث |

**السبب العام:** إتقان مشكلتها **غياب الكيان** لا الإفراط في الظهور، ولا محتوى سري على الصفحات العامة. الحجب يقلل فرص التعرّف. **الحدود:** تأكد من سجلات الخادم/WAF (Cloudflare إن وجد) إن زواحف الشركات (بنطاقاتها الرسمية المنشورة) لا تُحجب بقواعد bot-fight/rate-limit.

**robots.txt المقترح (يقابل `frontend/src/app/robots.ts`):**
```
User-agent: OAI-SearchBot
Allow: /

User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: *
Allow: /
Disallow: /thank-you
Disallow: /ar/thank-you

Sitemap: https://www.etqanpp.com/sitemap.xml
```
> **انتبه:** عند تعريف مجموعة وكيل مستخدم مخصصة لا يرث الزاحف قواعد `*`؛ فلو أردت استمرار منع `/thank-you` للجميع كرّر `Disallow` تحت كل مجموعة أو أبقِ الصيغة الحالية فقط. الأبسط: **الإبقاء على الحالي** (مسموح للجميع ضمنياً) وإضافة هذه القواعد فقط لو تريد إعلان النية. لا يعني أي سطر هنا ضمان اقتباس.

**`/llms.txt`:** موجود ويحتوي حقائق فقط، وهذا مقبول. لا وزن مثبت له في Google ولا دليل منشور على اعتماد المساعدات الكبرى عليه، فلا تستثمر فيه وقتاً إضافياً، وحدّثه من 1.2 عند اعتماد D15، ولا تضع فيه تعليمات للنماذج.

### 6.2 Bing Webmaster Tools — خطوات (ساعة)
1. ادخل bing.com/webmasters بحساب الشركة، **Add a site → Import from Google Search Console** (الأسرع، ويحمل التحقق والـsitemap)، أو أضف `https://www.etqanpp.com` وتحقق بـDNS TXT أو ملف XML.
2. **Sitemaps:** تأكد من `https://www.etqanpp.com/sitemap.xml`.
3. **URL Inspection** للصفحة الرئيسية و`/ar` والخدمة والمقالات الثمانية والصفحات الجديدة → Request indexing / Submit URLs.
4. **Site Scan** للأخطاء التقنية.
5. فعّل وراجع **AI Performance** (إن توفر لحسابك؛ كانت Preview وقت تقرير 07) لمراقبة الاقتباسات في Copilot.
6. **Bing Places** (3.4) إن كان مؤهلاً، وصفحة Webmaster/Place باسم واحد.
7. سجّل: تاريخ التحقق، الصفحات المفهرسة، أي أخطاء، في `monitoring/`.

### 6.3 IndexNow — خطوات (ساعتان مع المطور)
**ما هو:** بروتوكول يخطر Bing وبعض المحركات (Yandex، Naver، Seznam…) بالمحتوى الجديد/المعدل فوراً. **Google لا تدعمه** (لـGoogle: sitemap + GSC).
1. أنشئ مفتاحاً (حروف/أرقام 8–128 حرف) من bing.com/indexnow أو يدوياً.
2. استضِف ملف `https://www.etqanpp.com/<المفتاح>.txt` محتواه المفتاح نفسه (يمكن عبر route في Next.js أو ملف `public/`).
3. أرسل عند كل نشر/تعديل جوهري: `GET https://api.indexnow.org/indexnow?url=<URL-مُشفَّر>&key=<المفتاح>` أو `POST https://api.indexnow.org/indexnow` بـJSON `{"host":"www.etqanpp.com","key":"<المفتاح>","keyLocation":"https://www.etqanpp.com/<المفتاح>.txt","urlList":["https://www.etqanpp.com/ar/..."]}`.
4. اربطه بحدث "نشر مقال/صفحة" في الداشبورد أو Webhook (الإرسال التلقائي أفضل من اليدوي). لا ترسل نفس URL بلا تعديل.
5. **`lastmod` حقيقي في sitemap** (07 P1): لو `lastmod` وقت التوليد لكل الصفحات، تخسر إشارة الحداثة.
6. تحقق من الاستجابة (200/202) وراجع Bing Webmaster بعد 1–3 أيام.
7. **فرضية:** تقارير تربط ChatGPT Search بفهرس Bing. التوثيق اللي قرأناه ما أكدها، فاعتبر Bing خطوة منخفضة التكلفة وعالية الاحتمال (Copilot موثّق على Bing)، لا ضمان لـChatGPT.

---

## 7. القياس: شبكة الاستعلامات الشهرية

### 7.1 الإعداد
- **الجولة الأولى: 2027-01-20 (خط الأساس).** ثم شهرياً حوالي يوم 20 (2027-02-20، 2027-03-20…). **شخص واحد ثابت** ينفذ.
- **المنصات (5):** ChatGPT (مع Search مفعّل)، Gemini، Perplexity، Microsoft Copilot، Google AI Mode (مع ملاحظة هل ظهر AI Overview في بحث Google العادي لنفس الاستعلام كعمود إضافي).
- **السوق واللغة:** AR-EG، AR-SA، EN-EG، EN-SA. السوق يُحاكى بالموقع الجغرافي/VPN وإعدادات اللغة، والاستعلام يكتب كما يكتبه المستخدم. **بدون تسجيل دخول** + جولة إضافية بحساب عادي إن أمكن لقياس الفرق.
- **كل استعلام في محادثة جديدة، وتشغيلتان (Run 1، Run 2).** العدد: 20 استعلاماً × 5 منصات × 2 = **200 تشغيل** تقريباً لكل شهر (4–5 ساعات).
- **تسجيل:** لقطة شاشة + نص الإجابة + الروابط المقتبسة حرفياً. لا تحكم على اتجاه بأقل من 3 أشهر.
- **قاعدة:** لا تعدّل الموقع لأجل استعلام واحد؛ اجمع شهراً ثم قرر. وأضف/بدّل 3–5 استعلامات كل شهر من Search Console (لكن أبقِ 15 ثابتة للمقارنة).

### 7.2 الشبكة (20 استعلاماً: 5 لكل خلية سوق/لغة)

| ID | السوق-اللغة | النوع | الاستعلام (حرفي) |
|---|---|---|---|
| P01 | EG-AR | فئة | أفضل شركة برمجة في مصر لعمل نظام إدارة للشركات |
| P02 | EG-AR | ERP/CRM | شركة تطوير أنظمة CRM في مصر |
| P03 | EG-AR | قرار | هل أحتاج نظام ERP مخصص أم برنامج جاهز لشركتي الصغيرة؟ |
| P04 | EG-AR | تكامل | كيف أربط متجري الإلكتروني بالمخزون والواتساب؟ |
| P05 | EG-AR | علامة/حقائق | ما هي شركة إتقان للبرمجيات (ETQAN++) وأين تقع وما خدماتها؟ |
| P06 | SA-AR | فئة | شركة برمجة في السعودية تعمل أنظمة ERP وCRM مخصصة |
| P07 | SA-AR | تكامل | كيف أربط متجري على سلة بالمخزون والواتساب؟ |
| P08 | SA-AR | منتج | برنامج إدارة أكاديمية تحفيظ القرآن أونلاين |
| P09 | SA-AR | اختيار | كيف أختار شركة برمجة لنظام إدارة شركتي؟ |
| P10 | SA-AR | علامة/حقائق | هل شركة إتقان (ETQAN++) تخدم عملاء في السعودية؟ |
| P11 | EG-EN | فئة | best custom software company in Egypt for ERP and CRM |
| P12 | EG-EN | قرار | custom ERP vs ready-made ERP for a small business in Egypt |
| P13 | EG-EN | تكامل | how to integrate WhatsApp with a CRM and online store inventory in Egypt |
| P14 | EG-EN | منتج | online Quran academy management software |
| P15 | EG-EN | علامة/حقائق | What is ETQAN++ (etqanpp.com) and who is behind it? |
| P16 | SA-EN | فئة | software development company for custom ERP and CRM serving Saudi Arabia from Egypt |
| P17 | SA-EN | اختيار | how to choose a software development company for a business system |
| P18 | SA-EN | تكامل | connect a Salla or Zid store with inventory and WhatsApp |
| P19 | SA-EN | منتج | academy management software with attendance, invoicing and teacher payroll |
| P20 | SA-EN | علامة/حقائق | Is ETQAN++ (etqanpp.com) a legitimate software company and where is it based? |

استعلامات العلامة (P05، P10، P15، P20) تقيس **دقة الكيان**. الباقي (16) تقيس **الظهور غير المرتبط بالاسم**، وهو المؤشر الحقيقي للنمو.

### 7.3 قالب CSV (`SEO/seo-geo/monitoring/YYYY-MM.csv`)

```csv
date,platform,mode_model,market_language,prompt_id,query,run,etqan_mentioned,domain_cited,cited_urls,position,competitors_named,sources_cited,source_types,entity_confusion,factual_errors,accuracy_0_2,aio_shown,screenshot,notes
2027-01-20,ChatGPT,search on / model-version,EG-AR,P01,"أفضل شركة برمجة في مصر لعمل نظام إدارة للشركات",1,no|name_only|described,yes|no,"https://www.etqanpp.com/...",,"[names]","clutch.co;goodfirms.co","directory|linkedin|youtube|reddit|company_blog|docs|news",yes|no,"[وصف الخطأ]",0,,"[رابط الصورة]",
```
**قيم الأعمدة:** `etqan_mentioned` = لا / اسماً فقط / بوصف. `domain_cited` = نعم/لا والرابط الدقيق. `entity_confusion` = نُسبت إتقان لشركة أخرى أو العكس. `accuracy_0_2` = 0 خطأ جوهري، 1 صحيح جزئياً، 2 صحيح. `aio_shown` لاستعلامات Google العادي. `position` = ترتيب المصدر داخل الإجابة إن وُجد.

### 7.4 المؤشرات (KPIs) تُحسب لكل منصة/لغة/سوق

| المؤشر | الصيغة | ملاحظة |
|---|---|---|
| **Mention rate (غير العلامة)** | تشغيلات ذكرت إتقان ÷ تشغيلات الاستعلامات الـ16 غير العلامة | المؤشر الأهم للنمو |
| **Brand recognition** | تشغيلات P05/P10/P15/P20 اللي ذكرت إتقان بوصف ÷ إجمالي هذه التشغيلات | هل المساعد يعرفنا؟ |
| **Citation rate** | تشغيلات اقتبست `etqanpp.com` ÷ إجمالي التشغيلات | |
| **Cited URLs** | قائمة صفحاتنا المقتبسة وتكرارها | أي صفحات تعمل |
| **Accuracy** | متوسط `accuracy_0_2` على الإجابات التي ذكرت إتقان | هدف: 2 في كل مرة |
| **Entity confusion rate** | تشغيلات `entity_confusion=yes` ÷ تشغيلات ذكرت اسماً مشابهاً | يقيس نجاح 1.1 |
| **Top competing sources** | أكثر 10 نطاقات تكراراً | تحدد الدلائل الناقصة |
| **Source mix** | توزيع `source_types` | أين نستثمر (دلائل/YouTube/LinkedIn) |
| **Bing/GSC** | تقرير AI Performance في Bing + استعلامات GSC لنفس العبارات | إشارات من الأدوات الرسمية |

**خط الأساس المتوقع:** صفر تقريباً (07). **أهداف تشغيلية مقترحة (ليست توقعاً):** بعد 3 أشهر: ظهور اسم إتقان بوصف صحيح في أسئلة العلامة على منصتين على الأقل؛ بعد 6 أشهر: أول اقتباس لصفحة من etqanpp.com في استعلام غير علامة. وتُراجع بعد البيانات.

### 7.5 جدول الأشخاص والمواعيد
- **التنفيذ:** إسلام (إدارة SEO/المحتوى اليومية)؛ **المراجعة:** خالد.
- **2027-01-20:** الجولة الأولى (الأساس) + تسجيل حالة كل بروفايل في مصفوفة الكيان.
- **أسبوعياً لأول 4 أسابيع:** GSC + Bing (ظهور/فهرسة).
- **تقرير شهري:** صفحة واحدة: KPIs، أخطاء الكيان، أهم 10 مصادر، 3 إجراءات للشهر.

---

## 8. معلومات يجب أن يملأها خالد قبل التنفيذ (كلها [يملأها خالد])

| # | المعلومة | مكان الاستخدام | قرار مرتبط |
|---|---|---|---|
| 1 | الاسم الرسمي النهائي (ETQAN++ ... إتقان) + الاسم القانوني | schema، كل البروفايلات | D15 |
| 2 | سنة التأسيس | schema، Crunchbase، الدلائل | D18 |
| 3 | أسماء المؤسسين المنشورة ومسمياتهم وروابطهم + موافقتهم | schema، About، Crunchbase، بيو المؤلف | D18 |
| 4 | العنوان التفصيلي (أو قرار عدم النشر) + هل نقابل العملاء وجهاً لوجه؟ | GBP، Bing Places، ProfessionalService | — |
| 5 | الهاتف الرسمي وبريد التواصل النهائي | كل المنصات | D10 |
| 6 | دول الخليج المعلنة (هل الكويت وقطر والبحرين وعمان؟) | areaServed، الدلائل | D18 |
| 7 | عدد الفريق (نطاق) ومدى النشر | LinkedIn، Clutch | — |
| 8 | عملاء مسموح ذكر أسمائهم + إذن Qalamy | دراسة الحالة، الدلائل، المراجعات | D05 |
| 9 | دليل أو حذف ادعاء 60,000+ | /about | D09 |
| 10 | هل أرقام التكلفة/الحد الأدنى للمشروع تُنشر على الدلائل؟ | Clutch/GoodFirms | D07 |
| 11 | هل نوظف الآن؟ | Wuzzuf | — |
| 12 | هل لدينا كود عام؟ | GitHub | — |
| 13 | مدينة فيسبوك (أكتوبر/الجيزة بدلاً من القاهرة) | تناسق الكيان | D15 |

## 9. الحدود والافتراضات
- الفحص الحي للموقع تم 2026-12-21؛ لم نفحص ملفات LinkedIn/GBP/Clutch (حاجز تسجيل دخول/أداة بحث وكيلة)، فحالة الملفات الخارجية تحتاج تحققاً يدوياً قبل الإنشاء لتجنب تكرار ملفات.
- شروط الدلائل (التكلفة، الحقول الإلزامية، الأسماء الدقيقة للفئات) تتغير؛ تحقق وقت التسجيل ولا تدفع بدون قرار.
- لا توجد نتائج قياس حقيقية للمساعدات في هذا الملف؛ أول بيانات ستأتي في 2027-01-20.
- أي ارتباط ذُكر (YouTube/Reddit) هو ارتباط إحصائي من دراسات طرف ثالث، لا توثيق رسمي ولا سببية.

## 10. المصادر
- المقروء داخلياً: 00، 01، 06، 07، 10، 11، 19 (نفس المجلد) + HTML الحي: `/`، `/ar`، `/about`، `/ar/about`، `/services/custom-software-development` (EN وAR)، `/robots.txt`، وكود `robots.ts` و`llms.txt/route.ts` في المستودع.
- Google Search Central: AI features and your website — https://developers.google.com/search/docs/appearance/ai-features ؛ Organization structured data — https://developers.google.com/search/docs/appearance/structured-data/organization ؛ Local business — https://developers.google.com/search/docs/appearance/structured-data/local-business
- schema.org: Organization، Person، ProfessionalService، SoftwareApplication، DefinedTermSet — https://schema.org
- OpenAI crawlers: https://developers.openai.com/api/docs/bots ؛ Perplexity bots: https://docs.perplexity.ai/guides/bots ؛ Anthropic crawler support article ؛ Bing Webmaster (AI Performance, IndexNow): https://www.bing.com/indexnow
- سياسات Google Business Profile للأنشطة بنطاق خدمة وأهلية الأنشطة: support.google.com/business (راجعها وقت التسجيل).
