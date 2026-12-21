# 09 — مراجعة SEO تقنية لموقع إتقان (etqanpp.com)

- **تاريخ جمع البيانات:** 2026-12-20 (بين 18:50 و 19:05 UTC تقريبًا)
- **النطاق:** `https://www.etqanpp.com` بالنسختين الإنجليزي (الجذر) والعربي (`/ar`). الـsubdomains (`tutor.etqanpp.com`, `tutorials.tutor.etqanpp.com`, `qalami.tutor.etqanpp.com`) **خارج النطاق**. ظهرت في الـcrawl لأن صفحات المشاريع بتربط لها، لكن مش داخلة في الـinventory.
- **نوع الشغل:** قراءة بس. ما اتغيّرش أي حاجة في الموقع أو الكود أو الـAPI.
- **الملف المرافق:** `02-COMPLETE-WEBSITE-INVENTORY.csv`: 85 صف، منهم 70 صفحة indexable و15 URL للاختبار (redirects و404 و thank-you).

---

## 0. الملخص التنفيذي (أهم 10 نقاط)

| # | المشكلة | الأولوية |
|---|---|---|
| 1 | صفحات الخدمات العربي الأربعة (`/ar/services/*`) فيها الـtitle والـmeta description والـH1 وschema `Service` كلها **بالإنجليزي**، لأن حقول `title_ar` و`short_description_ar` فاضية في الـDB. وكمان الـmeta description بالإنجليزي في 11 صفحة مشروع عربي. ده أكبر عائق قدام السوق المصري والخليجي. | **P0** |
| 2 | مفيش صفحة خدمة مستقلة لـ **ERP** ولا لـ **CRM**، مع إن ده التخصص الاستراتيجي. موجودين بس كبند جوه `custom-software-development`. و`/services/erp` بترجع 404. | **P0 (استراتيجي)** |
| 3 | الصفحة الرئيسية بتقدّم الشركة كـ "AI Products & Production Systems" في الـtitle والـH1 والـmeta والـOrganization schema. ده عكس القرار إن ERP/CRM هو العنوان والذكاء الاصطناعي ميزة جواه. وكمان مفيش كلمة "Egypt" ولا "شركة برمجة" في الـtitle. | **P1** |
| 4 | صفحات الخدمات خفيفة (345–513 كلمة شاملة الـnav والـfooter)، و`long_description` فاضي، ومفيش FAQ (الـ`faqs` API فيها 0 عنصر)، والـH1 هو اسم الخدمة بس ("Custom Software"). | **P1** |
| 5 | الـE-E-A-T ضعيف: الـ`authors` API فيها 0 كاتب، وصفحة `/authors/khaled-sakr` بترجع 404، وschema `Person` في المقالات من غير `url`. وكمان `team` و`clients` و`opinions` (الآراء) كلها فاضية في الـAPI. | **P1** |
| 6 | الـ`WebPage` node في الـJSON-LD العام بيشاور على **الصفحة الرئيسية** (`/#webpage`, `url: /`) في كل صفحة، حتى المقالات والخدمات. | **P2** |
| 7 | 30 صفحة من 70 مفيهاش `og:image`، منها الرئيسية وكل صفحات الخدمات والأدوات والمدونة. | **P2** |
| 8 | الـ`lastmod` في الـsitemap للصفحات الثابتة (22 URL) = وقت الطلب (`new Date()`)، يعني بيتغيّر مع كل regenerate ومش حقيقي. | **P2** |
| 9 | ما قدرناش نقيس الأداء بـPageSpeed Insights لأن الـAPI من غير key رجّعت خطأ quota على الـ6 URLs (التفاصيل في قسم 13). HTML الرئيسية حجمها ~403KB قبل الضغط و~85KB بـgzip. | **P2 (لازم يتقاس)** |
| 10 | الحاجات الكويسة: SSR كامل، canonicals صح، hreflang متبادل ومعاه x-default، redirects سليمة، مفيش روابط مكسورة ولا صفحات يتيمة، والـsitemap مطابق 100% للـcrawl. **والمسودات والمقالات المجدولة مش ظاهرة في أي مكان عام.** | ✔ |

---

## 1. طريقة الشغل (Method)

1. **robots.txt و sitemap.xml:** جبناهم بـ`curl` وحلّلناهم.
2. **Crawl:** سكريبت Python (`requests` + `BeautifulSoup`) بيبدأ من `/` و`/ar` وكل URLs الـsitemap، وبيمشي ورا كل رابط `<a href>` داخلي. كل طلب كان بـ`allow_redirects=False` عشان نسجّل كل redirect. الـHTML اللي حلّلناه هو **الـHTML الخام من السيرفر** من غير تشغيل JavaScript، فأي محتوى ظاهر في التحليل متاح للزواحف من غير render.
3. **من كل صفحة استخرجنا:** status و`<title>` و`meta description` و`meta robots` و`X-Robots-Tag` و canonical و hreflang و H1/H2 و JSON-LD (مع parse) والصور (alt) وعدد الكلمات جوه `<main>` والروابط الداخلية الداخلة والخارجة وعمق الصفحة من الرئيسية.
4. **اختبارات يدوية لـ35 URL:** http/https و www/non-www و trailing slash و `/en` و slugs قديمة و 404 و query strings.
5. **الـAPI العام `https://www.etqanpp.com/etqan_api/api/`:** list endpoints و filters (`status=draft` و`include_drafts` و`page_size`) عشان نتأكد إن المسودات مش بتتسرّب.
6. **قراءة الكود:** `frontend/src/app/sitemap.ts` و`robots.ts` و`middleware.ts` و`next.config.ts` و`lib/seo.ts` و`lib/site.ts` و`lib/api.ts` و`lib/redirects.ts` و`components/StructuredData.tsx` و`app/[locale]/layout.tsx` و`app/[locale]/services/[slug]/page.tsx`، وفي الـbackend `apps/blog/views.py` و`models.py`.
7. **الأداء:** PageSpeed Insights API v5 (mobile). **فشل بسبب الـquota** (قسم 13). سجّلنا بدلها قياسات TTFB بـ`curl`، وهي عيّنة واحدة من جهاز واحد.

**حدود التحليل:**
- عدد الكلمات بيشمل نص `<main>` كله، ومعاه أجزاء من الـfooter والـcontact bar لو جوه main. يعني هو **تقدير أعلى** من المحتوى الحقيقي.
- ما عندناش وصول لـGoogle Search Console، فمعرفناش حالة الفهرسة الفعلية ولا الـCWV الحقيقية (field data).
- ما عندناش slugs المسودات الـ34 ولا المقالتين المجدولتين، فما قدرناش نجرّب نفتحهم بالـURL المباشر. اتأكدنا بالـAPI والـsitemap وفهرس المدونة وقراءة الكود (قسم 3).
- الـcrawl ما شغّلش JavaScript. ده كفاية هنا لأن الموقع SSR (قسم 9).

---

## 2. robots.txt

```
User-Agent: *
Allow: /
Disallow: /thank-you
Disallow: /ar/thank-you
Host: https://www.etqanpp.com
Sitemap: https://www.etqanpp.com/sitemap.xml
```
المصدر: `frontend/src/app/robots.ts`

| URL | المشكلة | التأثير | الأولوية | الإصلاح | التحقق |
|---|---|---|---|---|---|
| `/robots.txt` | الـdirective `Host:` مش standard (Yandex بس بيستخدمه). | مفيش ضرر، Google بيتجاهله. | P3 | شيل `host: SITE_URL` من `robots.ts`. | `curl /robots.txt` |
| `/thank-you`, `/ar/thank-you` | الصفحة عليها `noindex, follow` وكمان `Disallow`. الـDisallow بيمنع Google يشوف الـnoindex، فلو حد ربط لها برّه ممكن تتفهرس من غير محتوى. | ضعيف، لأن الصفحة مش مربوطة من الموقع. | P3 | يا إما تشيلها من `Disallow` وتسيب الـ`noindex` يشتغل (ده رأي Google)، يا إما تسيبها زي ما هي. | URL Inspection في GSC |
| — | مفيش قواعد خاصة بزواحف الذكاء الاصطناعي، يعني كلهم مسموح لهم (GPTBot و ClaudeBot و PerplexityBot و Google-Extended). ده مقصود حسب التعليق في الكود. | إيجابي للـGEO. | — | — | — |
| `/etqan_api/*` | الـAPI بيرجّع `X-Robots-Tag: noindex, nofollow`. | ✔ صح، JSON الـAPI مش هيتفهرس. صور `/etqan_api/media/` مسموح لها تتفهرس. | — | — | — |

---

## 3. هل المسودات والمقالات المجدولة بتتسرّب؟ ✔ لأ

| الاختبار | النتيجة |
|---|---|
| `GET /etqan_api/api/blog/` | `count: 8`، وهي نفس المقالات الـ8 المنشورة (كلها `published_at` 2026-12-04). |
| `?status=draft` | `count: 0` |
| `?status=in_review` | `count: 0` |
| `?status=scheduled` | 400 (القيمة مش من الاختيارات المتاحة) |
| `?include_drafts=1` / `?page_size=100` / `?ordering=-published_at` | لسه 8 بس |
| `sitemap.xml` | 8 slugs × لغتين = 16 URL للمقالات، ومفيش غيرهم. |
| `/blog` و `/ar/blog` | 8 روابط مقالات في كل واحدة. |
| الـcrawl الداخلي | ما لقاش أي رابط لمقالة غير الـ8. |
| slug مش موجود `/blog/nonexistent-post-xyz` | 404 + `noindex` |
| RSS (`/rss.xml` و`/feed` و`/feed.xml` و`/atom.xml`) | 404، مفيش feed أصلًا، فمفيش مصدر تسريب. |
| الكود | `apps/blog/views.py` → `get_queryset()` بيرجّع `live_q()` للزوار. `live_q` = `status=published` **و** `published_at <= now`. والمقالة المجدولة بـ`published_at` في المستقبل بتتعامل كـscheduled ومش بتظهر. |

**الخلاصة:** مفيش تسريب. **ملاحظة:** الـsitemap عنده `revalidate = 3600` والصفحات عليها cache `s-maxage=60` مع `stale-while-revalidate` طويل جدًا (حوالي 365 يوم). فلما المقالتين المجدولتين (2026-12-20 19:00Z و 2026-12-21 08:00Z) يتنشروا، ممكن يتأخروا لحد ساعة في الـsitemap وفهرس المدونة لو مفيش on-demand revalidation وقت النشر (`app/api/revalidate`). **تحقق:** بعد 19:00Z افتح `/sitemap.xml` و`/blog` وشوف المقالة الجديدة ظهرت ولا لأ. لو اتأخرت، اربط عملية النشر المجدول بـwebhook يكلّم `/api/revalidate`.

---

## 4. Sitemap

- URL واحد `https://www.etqanpp.com/sitemap.xml` من غير index. فيه **70 URL** (35 EN + 35 AR) ومعاه `xhtml:link` hreflang لكل URL.
- **التغطية:** الـcrawl لقى 70 صفحة 200 indexable، و**الاتنين متطابقين 100%**. مفيش صفحة indexable برّه الـsitemap، ومفيش URL في الـsitemap مش 200.
- **اللغتين موجودين؟** أيوه، كل صفحة ليها نسخة EN ونسخة AR.

| URL | المشكلة | التأثير | الأولوية | الإصلاح | التحقق |
|---|---|---|---|---|---|
| `/sitemap.xml` (22 URL ثابت) | `lastmod` = وقت توليد الـsitemap (`2026-12-20T18:53:42Z`) لكل الصفحات الثابتة، من السطر `lastModified ? new Date(lastModified) : new Date()` في `src/app/sitemap.ts`. | Google بيتجاهل `lastmod` لو شافه مش دقيق بشكل ثابت، وده بيضعف الثقة في lastmod المقالات والمشاريع اللي هي دقيقة. | P2 | للصفحات الثابتة: يا إما متحطش `lastModified` خالص، يا إما تحط تاريخ ثابت لكل صفحة (مثلًا من `getSite().updated_at` أو ثابت في الكود يتحدّث مع تعديل المحتوى). | `curl -s /sitemap.xml \| grep lastmod \| sort \| uniq -c` |
| `/sitemap.xml` | مفيش `x-default` في الـsitemap، مع إنه موجود في الـHTML. | ضعيف، لأن الـHTML كفاية ومتسق. | P3 | ضيف `"x-default": absoluteUrl("en", path)` لـ`alternates.languages` في `sitemap.ts` عشان يبقى متطابق. | — |
| صفحات الكتّاب | `getSitemapAuthors()` بترجّع 0 لأن الـAPI `/sitemap/` مفيهاش authors. | مفيش صفحات كتّاب أصلًا (قسم 12). | P1 (مع E-E-A-T) | فعّل `AuthorProfile` (`is_active=True`) للكاتب واربطه بالمقالات. | `/etqan_api/api/authors/` count > 0 |
| `changefreq`/`priority` | Google بيتجاهلهم. | مفيش. | — | — | — |

---

## 5. Status codes و Redirects

| الاختبار | النتيجة | التقييم |
|---|---|---|
| `http://etqanpp.com/` | 301 → `https://etqanpp.com/` → 301 → `https://www.etqanpp.com/` | ⚠ **سلسلة من خطوتين** |
| `https://etqanpp.com/` | 301 → `https://www.etqanpp.com/` | ✔ |
| `http://www.etqanpp.com/*` | 301 → https بنفس الـpath | ✔ |
| HSTS | `Strict-Transport-Security: max-age=63072000` (من غير includeSubDomains/preload) | ✔ |
| trailing slash `/about/`, `/ar/about/`, `/services/web-development/` | 308 → من غير slash | ✔ |
| `/ar/` | 308 → `/ar` | ✔ |
| `/en` | 308 → `/` ؛ `/en/about` → 308 → `/about` | ✔ |
| `/en/` | 308 → `/en` → 308 → `/` | ⚠ سلسلة خطوتين (تأثير ضعيف) |
| `/work`, `/work/tazakka`, `/ar/work` | 308 → `/projects...` | ✔ |
| `/services/digital-marketing`, `/services/marketing` | 308 → `/services` | ✔ |
| `/services/custom-software`, `/services/mobile-apps` (slugs قديمة) | 308 → الـslug الجديد | ✔ |
| `/About` (حروف كبيرة) | 404 | مقبول |
| `/services/erp`, `/services/erp-crm` | **404** | ⚠ مفيش صفحة (قسم 7) |
| `/blog?tag=pricing` | 200 مع canonical → `/blog` | ✔ |
| `/?utm_source=x` | 200 مع canonical → `/` | ✔ |
| صفحات 404 | 404 حقيقي + `noindex`، بس الـ`<title>` بتاعها هو title الرئيسية | P3: خلّي `not-found.tsx` يحط title "Page not found". |
| `/etqan_api/admin/` | 302 → login | مش مهم للـSEO؛ الـ`X-Robots-Tag` على الـAPI بيغطّيه. |

| URL | المشكلة | التأثير | الأولوية | الإصلاح | التحقق |
|---|---|---|---|---|---|
| `http://etqanpp.com/*` | redirect على خطوتين (http→https بعدين non-www→www). | ضياع بسيط في الـcrawl budget وفي الـlink equity، وأبطأ أول مرة. | P3 | في nginx: `server { listen 80; server_name etqanpp.com www.etqanpp.com; return 301 https://www.etqanpp.com$request_uri; }`. ملفات nginx مش في الـrepo ده؛ هتلاقيها في الـdeploy repo/السيرفر. | `curl -sIL http://etqanpp.com/about` لازم يبقى hop واحد |

**روابط مكسورة:** 0. كل الروابط الداخلية الـ70 اللي اتزحفت رجعت 200. **الروابط الخارجية** الوحيدة هي wa.me و Facebook و Instagram و LinkedIn وsubdomains إتقان، وما اتجرّبتش واحدة واحدة.

---

## 6. Canonical و hreflang

- **Canonical:** كل الـ70 صفحة canonical بتاعها **self-referencing وabsolute**. الـquery strings بتتعمل لها canonical للنسخة النضيفة. ✔ (المصدر `lib/seo.ts → pageMetadata`)
- **hreflang:** كل صفحة فيها `en` و`ar` و`x-default` (= EN). **متبادل:** الصفحة EN بتشاور على AR والعكس، والـURLs absolute وبترجع 200. ✔
- `<html lang>` = `en` أو `ar` و`dir="rtl"` للعربي. ✔
- **ملاحظة استراتيجية:** `x-default` = النسخة الإنجليزي. لو السوق الأول مصر والخليج، ممكن تفكر تخلّي x-default = `/ar`، أو تعمل صفحة اختيار لغة. ده **قرار مش bug**. القيمة الحالية سليمة تقنيًا. (P3)
- **hreflang من غير region** (`ar` بس، مش `ar-EG` أو `ar-SA`). ده صح طالما مفيش نسخ مختلفة لكل دولة. ✔
- **`og:locale:alternate` = `ar_AR`:** مش locale حقيقي (Facebook بيستخدمه، فمقبول). P3، ممكن تغيّره لـ`ar_EG`.

| URL | المشكلة | الأولوية | الإصلاح |
|---|---|---|---|
| `/ar/projects/etqan-studio` و `/ar/projects/qalamy-academy` و `/ar/projects/etqan-tutor` | في روابط جوه نص المشروع العربي بتروح لنسخ EN (`/` و`/projects/etqan-studio`) بدل `/ar/...`. | P3 | عدّل الروابط في حقول المشروع العربي من الـdashboard، أو خلّي الـmarkdown renderer يحوّل الروابط الداخلية للغة الصفحة. |

---

## 7. الـMetadata (title / description / H1)

### 7.1 أخطاء حرجة

| URL | المشكلة | التأثير | الأولوية | الإصلاح | التحقق |
|---|---|---|---|---|---|
| `/ar/services/web-development` و `/ar/services/mobile-app-development` و `/ar/services/custom-software-development` و `/ar/services/ui-ux-design-branding` | الـtitle ("Custom Software \| ETQAN") والـmeta description والـH1 والـbreadcrumb الأخير وschema `Service` (`name` و`description` و`serviceType`) **كلهم إنجليزي**. الـAPI بترجّع `title_ar: ""` و`short_description_ar: ""` و`long_description_ar: ""` و`features_ar: []`. والكود (`lib/api.ts` السطر 140 تقريبًا `pick(s.title_ar, s.title)`) بيرجع للإنجليزي لما العربي يكون فاضي. | صفحات الفلوس العربي مش هتطلع على أي كلمة عربي ("شركة برمجة تطبيقات"، "برمجة نظام ERP")، وممكن Google يعتبرها نسخة مكررة من الإنجليزي بلغة غلط. | **P0** | (1) املا كل حقول `*_ar` + `meta_title`/`meta_description` بالعربي للخدمات الأربعة من الـdashboard. (2) في الكود: لو `locale==="ar"` والعنوان العربي فاضي، اعمل log/alert أو حط `noindex` مؤقت لحد ما يتترجم، بدل ما تنشر صفحة عربي بمحتوى إنجليزي (`app/[locale]/services/[slug]/page.tsx` → `generateMetadata`). | `curl -s https://www.etqanpp.com/ar/services/custom-software-development \| grep -o "<title>[^<]*"` لازم يطلع عربي |
| `/ar/projects/*` (11 مشروع، كل المشاريع ما عدا islamportfolio) | الـmeta description إنجليزي (`summary_ar` فاضي)، والـtitle مخلوط ("Tazakka — React Native · خبرة الفريق \| ETQAN"). | ضعف في ظهور النسخة العربي. | P1 | املا `summary_ar` و`contribution_ar` و`challenge_ar` و`solution_ar` وغيرهم من الـdashboard. | نفس طريقة الـcurl |
| `/blog/how-to-choose-a-software-development-company` | الـtitle = "How to Choose a Software Development Company \| ETQAN \| ETQAN"، يعني البراند متكرر لأن `meta_title` فيه "\| ETQAN" والـtemplate `%s \| ETQAN` بيزوّده تاني. | شكل غير احترافي في نتائج البحث، والعنوان 60 حرف. | P1 (سهل) | شيل "\| ETQAN" من `meta_title` المقالة، أو في `app/[locale]/blog/[slug]/page.tsx` مرّر `absoluteTitle: /ETQAN\|إتقان/.test(title)`. | grep على الـtitle |

### 7.2 أخطاء متوسطة/ضعيفة

| URL | المشكلة | الأولوية | الإصلاح |
|---|---|---|---|
| `/` | الـtitle "ETQAN — AI Products & Production Systems" (40 حرف) مفيهوش "software company" ولا "Egypt" ولا "ERP/CRM". الـmeta 174 حرف (أطول من الحد) والـH1 "AI Products. Production Systems." | **P1** | title مقترح (EN): `ETQAN — Custom Software, ERP & CRM Development Company in Egypt` (حوالي 60). (AR): `إتقان — شركة برمجة أنظمة ERP وCRM وبرمجيات مخصصة في مصر`. الـH1 يتغير في نفس الاتجاه. الـcopy في `src/i18n/en.ts` و`ar.ts` (`meta.title`/`meta.description`) أو من الـsite-copy overrides في الـdashboard. **ملاحظة:** `lib/site.ts → SITE_TITLE` مكتوب فيه أصلًا "Software Development & Digital Solutions Company in Egypt" بس مش هو اللي معروض. |
| `/services/*` (EN) | الـtitles قصيرة وعامة: "Web Development \| ETQAN" (23)، "Mobile Apps \| ETQAN" (19)، "Custom Software \| ETQAN" (23)، "UI/UX & Branding \| ETQAN" (24). مفيش مكان ولا نية بحث. | P1 | املا `meta_title` من الـdashboard، مثال: "Custom ERP & CRM Software Development in Egypt \| ETQAN". |
| `/ar/services` و`/services` | الـmeta قصيرة (81 و103 حرف) ومفيهاش كلمات بحث. | P2 | اكتب meta فيها "شركة برمجة في مصر والخليج". |
| `/projects`, `/ar/projects` | الـmeta 69 و55 حرف. | P2 | وسّعها. |
| `/projects/islamportfolio` | الـmeta 197 حرف، وده موقع شخصي في portfolio شركة. | P2 | قصّر الوصف وفكّر في إخفاء المشروع أو تحويله لـnoindex. |
| `/ar/*` (معظم الصفحات) | لاحقة البراند في الـtitle "\| ETQAN" بالإنجليزي بدل "\| إتقان". | P2 | في `app/[locale]/layout.tsx` خلّي الـtemplate يعتمد على اللغة: `` template: `%s | ${locale==="ar" ? "إتقان" : "ETQAN"}` ``. الـdictionary عنده الاسم أصلًا. |
| صفحات 404 | الـtitle = title الرئيسية. | P3 | `not-found.tsx` → metadata خاصة بيها. |

**H1:** كل صفحة فيها H1 واحد بس. ✔ **H2:** موجودة في كل صفحة. ✔

---

## 8. محتوى مكرر وصفحات خفيفة

| URL | المشكلة | الأولوية | الإصلاح |
|---|---|---|---|
| `/services/*` × 2 لغة | من 345 لـ513 كلمة **شاملة** الـnav والـfooter وقسم "أعمال ذات صلة". مفيش long description ولا FAQ ولا خطوات شغل ولا أسعار ولا case study مربوط بالنص. | **P1** | املا `long_description` و`long_description_ar` (800–1500 كلمة لكل خدمة)، وضيف FAQ مخصوص لكل خدمة من الـdashboard (الـ`faqs` API = 0 دلوقتي). الـpage بتعرض `getFaqs(slug)` أصلًا. |
| `/ar/services/*` مقابل `/services/*` | نفس المحتوى الإنجليزي في النسختين (قسم 7.1)، يعني **محتوى مكرر بين لغتين**. | P0 | زي قسم 7.1. |
| `/tools/website-or-app-quiz` (235 كلمة) | صفحة أداة تفاعلية، والنص قليل. | P3 | ضيف شرح قصير + FAQ تحت الأداة. |
| **مفيش صفحة ERP ولا CRM** | الـkeyword الأساسي في الاستراتيجية مالوش landing page. موجود بس مقالة `erp-crm-system-cost-small-business` وبند جوه custom software. | **P0 استراتيجي** | اعمل خدمتين جديدتين من الـdashboard (مثلًا `erp-system-development` و`crm-system-development`، EN+AR)، واربطهم من الرئيسية وصفحة custom software ومقالة الـERP. الـsitemap هيضيفهم لوحده. |

---

## 9. الـRendering (SSR ولا JS بس؟) ✔ SSR

- الهيدرز: `x-nextjs-prerender: 1` و`x-nextjs-cache: HIT/STALE/MISS` و`X-Powered-By: Next.js`. ده **Next.js App Router مع ISR**.
- الـHTML الخام فيه: الـtitle والـmeta والـcanonical والـhreflang والـJSON-LD والـH1 والنص الأساسي (مثلًا الرئيسية 1,950 كلمة، والمقالات من 1,754 لـ3,033 كلمة). **مفيش محتوى أساسي بيعتمد على JS بس.**
- الأدوات (calculator و quiz) تفاعلية، لكن حواليها نص SSR.
- ملاحظة: الـHTML الخام للرئيسية **402,806 bytes** قبل الضغط و**84,861 bytes** بـgzip. السبب غالبًا الـRSC payload المكرر (`self.__next_f`) والـSVG/الأنيميشن. مش مشكلة فهرسة (Google بيقرا لحد 15MB)، بس بيأثر على TTFB/FCP على الموبايل. P2: راجع حجم الـprops اللي بتتبعت للـclient components في الرئيسية.

---

## 10. الروابط الداخلية، العمق، والصفحات اليتيمة

- **العمق:** أقصى عمق = **2** (الرئيسية → المدونة → المقالة، أو → الأدوات → الأداة). الخدمات والمشاريع على عمق 1. ✔
- **صفحات يتيمة:** **0**. كل URL في الـsitemap ليه رابط داخلي واحد على الأقل. ✔
- **روابط مكسورة:** **0**. ✔

| URL | المشكلة | الأولوية | الإصلاح |
|---|---|---|---|
| `/` (الـbody) | محتوى الرئيسية بيربط بالـ12 مشروع وبـ`/about` و`/projects`، لكن **مش بيربط بصفحات الخدمات ولا بالمدونة** من الـbody، الربط من الـnav والـfooter بس. قسم "What We Do" مش لينكات. | P1 | خلّي كروت "What We Do" (`components/WhatWeDo.tsx` / `Services.tsx`) تربط بـ`/services/<slug>`، وضيف قسم "أحدث المقالات" فيه 3 مقالات. |
| `/blog/erp-crm-system-cost-small-business` (in=3) و`/blog/arabic-rtl-ux-mistakes` (in=3) و`/blog/flutter-vs-react-native` (in=4) | روابط داخلية داخلة قليلة، والمقالة الأهم استراتيجيًا (ERP/CRM) من أقل الصفحات في الروابط. | P1 | اربط مقالة ERP من `/services/custom-software-development` (الـbody) ومن الرئيسية. |
| `/tools/website-or-app-quiz` (in=3) | مربوطة من `/tools` ومقالة واحدة بس. | P2 | اربطها من `/services` و `/contact`. |
| صفحات المشاريع (in = 4–9) | مقبول. | — | — |

(الأعداد الكاملة لكل صفحة في عمودي `internal_links_in_count` و `internal_links_out_count` في الـCSV.)

---

## 11. Structured Data: الموجود والمطلوب

المصدر: `components/StructuredData.tsx` (graph عام في كل صفحة) + JSON-LD خاص بكل page.

| النوع | موجود فين | الحالة | ملاحظات وإصلاح |
|---|---|---|---|
| `Organization` | كل الصفحات (`#organization`) | ✔ موجود | فيه name و alternateName و url و logo و email و telephone و sameAs و knowsAbout. **مشاكل:** (1) `sameAs` LinkedIn بيشاور على **profile شخصي** `linkedin.com/in/etqan-agency-...` مش company page (P2: اعمل company page وحط `linkedin.com/company/...`). (2) `description` = "AI-powered products..." وده عكس قرار التموضع (P1). (3) `knowsAbout` مفيهوش "ERP" ولا "CRM" صريح (P2). (4) `alternateName` فيه "ETQAN Agency" و"وكالة إتقان"، وكلمة "وكالة" مش متسقة مع "شركة برمجيات" (P3). |
| `ProfessionalService` (LocalBusiness) | كل الصفحات | ✔ | فيه العنوان (6th of October City, Giza, EG) و`openingHours` و`areaServed` (EG, SA, AE). **ناقص:** `streetAddress` و`postalCode` و`geo` و`hasMap` (P2، مهمين لـLocal SEO في مصر). الكويت مش في `areaServed` مع إن المقالات بتستهدفها (P3). |
| `WebSite` | كل الصفحات | ✔ | مفيش `SearchAction`، ومش لازم. |
| `WebPage` | كل الصفحات | ⚠ **غلط** | الـnode هو `@id: {SITE_URL}{localePath(locale,"/")}#webpage` و`url` = الرئيسية في **كل** الصفحات (`StructuredData.tsx` السطر 66 تقريبًا). يعني المقالة بتقول إن الـWebPage بتاعها هو الرئيسية. **P2:** إما تشيل الـWebPage من الـgraph العام وتحطه في كل page بالـURL بتاعها، إما تمرّر `path` للـcomponent. |
| `Service` | `/services/*` | ✔ موجود | في العربي الاسم والوصف إنجليزي (P0، قسم 7). ناقص `offers`/`priceRange` و`hasOfferCatalog` و`areaServed` كـ`Country` objects (P3). |
| `BlogPosting` | المقالات | ✔ | فيه headline و description و datePublished و dateModified و image و author و publisher و inLanguage. **مشكلة:** `author` = `{"@type":"Person","name":"khaled sakr"}` من غير `url`/`sameAs`، والاسم بحروف صغيرة (P1). |
| `Blog` | `/blog` | ✔ | — |
| `BreadcrumbList` | كل الصفحات الداخلية | ✔ | العنصر الأخير إنجليزي في `/ar/services/*` (بسبب 7.1). |
| `FAQPage` | `/contact`، `/tools/project-cost-calculator` | ✔ صالح | **ملاحظة Google:** من أغسطس 2023 الـFAQ rich results بقت للمواقع الحكومية والصحية بس، فمش هتطلع كـrich result. بس الـschema لسه مفيد لفهم المحتوى ولمحركات الإجابة (GEO). **ناقص في صفحات الخدمات** (P1 لأسباب المحتوى/GEO). |
| `Person` (صفحة كاتب) | — | ✘ مش موجود | `/authors/<slug>` بترجع 404، والـ`authors` API = 0 (P1). |
| `CreativeWork` / `SoftwareApplication` / `CollectionPage` / `AboutPage` / `ContactPage` / `WebApplication`+`Offer` | المشاريع والأدوات والصفحات العامة | ✔ | راجع إن `Offer` على الأدوات فيه `price: 0` و`priceCurrency` (ما اتراجعش في Rich Results Test). |

**ما اتعملش:** ما شغّلناش Google Rich Results Test ولا Schema Markup Validator. الـJSON-LD اتعمله parse بس (ومفيش JSON غلط). **التحقق:** https://search.google.com/test/rich-results على صفحة خدمة ومقالة.

---

## 12. E-E-A-T والثقة (تأثير SEO مباشر)

| URL / API | المشكلة | الأولوية | الإصلاح |
|---|---|---|---|
| `/etqan_api/api/authors/` = 0 و`/authors/khaled-sakr` = 404 | المقالات منسوبة لكاتب مالوش صفحة ولا bio ولا LinkedIn. الكود والـsitemap جاهزين لصفحات الكتّاب (`app/[locale]/authors/[slug]/page.tsx`)، بس مفيش `AuthorProfile` نشط. | **P1** | من الـdashboard اعمل `AuthorProfile` (name بالشكل الصح "Khaled Sakr" / "خالد صقر"، وbio بالعربي والإنجليزي، وصورة، و`sameAs` LinkedIn) و`is_active=True`. بعدها ضيف `url` للـauthor في BlogPosting. |
| `/etqan_api/api/team/` و`clients/` و`opinions/` = 0 | مفيش فريق ولا عملاء ولا آراء معروضة. | P1 | املاهم ولو بعدد قليل حقيقي. |
| صفحات مشاريع "Team experience" (7 من 12) | العنوان نفسه بيقول إنها خبرة الفريق مش مشاريع الشركة، ومنها `islamportfolio` (موقع شخصي). | P2 | رتّب المشاريع بحيث مشاريع الشركة الفعلية (Etqan Tutor و Qalamy و Original Software) تبقى الأول، وضيف نتائج بالأرقام. |

---

## 13. الأداء (Core Web Vitals)

**PageSpeed Insights API (mobile):** اتطلب يوم 2026-12-20 حوالي 19:00Z لـ6 URLs (`/` و`/ar` و`/services/custom-software-development` و`/ar/services/custom-software-development` و`/blog/erp-crm-system-cost-small-business` و`/ar/blog/erp-crm-system-cost-small-business`). **كلهم رجّعوا:**
> `Quota exceeded for quota metric 'Queries' and limit 'Queries per day' of service 'pagespeedonline.googleapis.com'`

يعني الـquota اليومية المشتركة للاستخدام من غير key خلصت. **ما عندناش أرقام Lighthouse ولا CrUX، ومش هنخمّن.**

**القياسات الحقيقية المتاحة** (`curl` من جهاز واحد، عيّنة واحدة، `Accept-Encoding: gzip`، الموقع الجغرافي للجهاز غير محدد):

| URL | TTFB | الوقت الكلي | الحجم المضغوط |
|---|---|---|---|
| `/` | 0.956s | 1.213s | 84,861 B |
| `/ar` | 0.366s | 1.180s | 94,423 B |
| `/services/custom-software-development` | 0.529s | 0.562s | 20,395 B |
| `/blog/erp-crm-system-cost-small-business` | 0.473s | 0.481s | 27,513 B |
| `/ar/blog/erp-crm-system-cost-small-business` | 0.716s | 1.061s | 32,646 B |
| `/contact` | 0.608s | 0.608s | 14,646 B |

**ملاحظات من الكود والهيدرز:**
- الهيدر `Cache-Control: s-maxage=60, stale-while-revalidate=31535940` على الـHTML. مفيش CDN واضح قدام nginx (مفيش `cf-cache-status` ولا `x-cache`)، فالـTTFB متوقف على السيرفر الأصلي. P2: حط CDN (Cloudflare مثلًا) قدام الموقع، وده هيفيد الخليج كمان.
- الصور بتتعرض بـ`next/image` (AVIF/WebP، `formats` متظبطة في `next.config.ts`) و`loading="lazy"` لصور المشاريع ✔. الأصول نفسها تقيلة: cover `islamportfolio` PNG حجمه **4,993,565 B** ومستخدم كـ`og:image` مباشرة، وأغلفة المقالات PNG حوالي **212KB** (الـoptimizer بيطلّعها ~14KB WebP ✔).
- **الخطوط:** Readex Pro من `next/font/google`، يعني self-hosted، و`display: swap`، وملفين woff2 عليهم preload ✔.
- **التحقق المطلوب (P2):** شغّل PSI تاني من https://pagespeed.web.dev لنفس الـ6 URLs (أو بـAPI key)، وراجع CrUX/CWV في Search Console.

---

## 14. الصور

| URL | المشكلة | الأولوية | الإصلاح |
|---|---|---|---|
| `/`, `/ar` (13 صورة) و`/projects` (1) و`/services/mobile-app-development` (1) | صور المشاريع `alt=""` (`components/FeaturedWork.tsx` السطر 75 و96). الـalt الفاضي معناه "زخرفة"، فـGoogle Images مش هيفهم الصورة. | P2 | حط `alt={project.title + " — " + category}` (بالعربي في `/ar`). |
| 30 صفحة (الرئيسية والخدمات والأدوات والمدونة والقانونية والـabout والـcontact) | مفيش `og:image`. ملف `app/opengraph-image.tsx` موجود و`/opengraph-image` بيرجع 200، بس مش بيتحط في الـmeta، غالبًا لأن `openGraph` في `[locale]/layout.tsx` و`pageMetadata` بيعمل override. | P2 | في `lib/seo.ts → pageMetadata`: لو مفيش `image`، حط `images: [{ url: "/opengraph-image" }]`، أو انقل `opengraph-image.tsx` لـ`app/[locale]/`. ولصفحات الخدمات استخدم `service.image`. |
| `/projects/islamportfolio` | الـ`og:image` ملف PNG حجمه 5MB. | P2 | استخدم نسخة webp/jpg عرضها 1200px. |
| — | مفيش image sitemap. | P3 | مش ضروري. |

---

## 15. llms.txt و GEO

| URL | النتيجة | الأولوية | الإصلاح |
|---|---|---|---|
| `/llms.txt` | **404** | P2 | اعمل `app/llms.txt/route.ts` بيرجّع Markdown فيه: مين إتقان (شركة برمجيات في 6 أكتوبر، الجيزة، بتخدم مصر والخليج)، والخدمات (ERP/CRM أولًا) بروابطها، وأهم المقالات، وطريقة التواصل. **ملاحظة:** الـmiddleware matcher بيستثني أي path فيه `.`، فالـroute مش هيتعمله rewrite لـ`/en` ✔. |
| `/llms-full.txt` | 404 | P3 | اختياري. |
| robots.txt | كل زواحف الذكاء الاصطناعي مسموح لها | ✔ | — |
| المقالات | بتبدأ بـ"Short answer:" (إجابة مختصرة في الأول) ✔، وهو شكل مناسب للاقتباس في AI Overviews. | ✔ | — |

---

## 16. الهيدرز الأمنية المرتبطة بالـSEO

| الهيدر | القيمة | التقييم |
|---|---|---|
| HSTS | `max-age=63072000` | ✔ (ممكن تضيف `includeSubDomains; preload` بعد ما تراجع الـsubdomains). P3 |
| `X-Content-Type-Options` | `nosniff` | ✔ |
| `X-Frame-Options` | `DENY` | ✔ |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | ✔ (بيحافظ على الـreferrer للتحليلات) |
| `Permissions-Policy` | موجود | ✔ (`interest-cohort` قديم ومش ضار) |
| CSP | `Content-Security-Policy-Report-Only` بس | P3، مش SEO. التعليق في `next.config.ts` بيقول إنه هيتفعّل بعدين. |
| `X-Powered-By: Next.js` | بيكشف التقنية | P3: `poweredByHeader: false` في `next.config.ts`. |
| `Server: nginx` | — | — |

## 17. الموبايل

- `<meta name="viewport" content="width=device-width, initial-scale=1">` موجود في كل الصفحات ✔.
- `dir="rtl"` للعربي ✔.
- ما اتعملش اختبار mobile-friendly بصري (PSI فشل). **التحقق:** Lighthouse/PSI لما الـquota ترجع.

---

## 18. قائمة الشغل مرتبة بالأولوية

| الأولوية | المهمة | المكان |
|---|---|---|
| P0 | ترجمة الخدمات الأربعة بالكامل للعربي (title و short و long و features و meta_title و meta_description) | Dashboard → Services |
| P0 | إنشاء صفحتي خدمة ERP و CRM (EN+AR) وربطهم | Dashboard → Services + `components/WhatWeDo.tsx` |
| P1 | تعديل title و H1 و meta الرئيسية و `Organization.description` حسب قرار التموضع (ERP/CRM + مصر) | `src/i18n/en.ts`، `src/i18n/ar.ts`، site-copy overrides |
| P1 | محتوى طويل + FAQ لكل خدمة | Dashboard → Services/FAQs |
| P1 | ملف كاتب نشط + `author.url` في BlogPosting | Dashboard → Authors، `app/[locale]/blog/[slug]/page.tsx` |
| P1 | ترجمة `summary_ar` وغيرها لكل المشاريع | Dashboard → Projects |
| P1 | إصلاح "\| ETQAN \| ETQAN" | Dashboard → Blog post meta_title |
| P1 | ربط الخدمات والمدونة من الـbody في الرئيسية، وربط مقالة ERP من صفحة custom software | `components/*` |
| P2 | `WebPage` node ياخد الـURL بتاع كل صفحة | `components/StructuredData.tsx` |
| P2 | og:image افتراضي + صورة لكل خدمة | `lib/seo.ts` |
| P2 | `lastmod` حقيقي للصفحات الثابتة | `app/sitemap.ts` |
| P2 | alt للصور في FeaturedWork | `components/FeaturedWork.tsx` |
| P2 | `llms.txt` | `app/llms.txt/route.ts` (جديد) |
| P2 | لاحقة title عربي "\| إتقان" | `app/[locale]/layout.tsx` |
| P2 | LinkedIn company page + `streetAddress` و`geo` في ProfessionalService | Dashboard → Site + `StructuredData.tsx` |
| P2 | قياس CWV فعلي (PSI و GSC) + CDN | — |
| P3 | redirect http→https و non-www في hop واحد، شيل `Host:`، title صفحة 404، `poweredByHeader:false`، x-default في الـsitemap | nginx، `robots.ts`، `not-found.tsx`، `next.config.ts`، `sitemap.ts` |

---

## 19. الثقة في النتايج والحدود

- **ثقة عالية:** status codes، redirects، canonicals، hreflang، تغطية الـsitemap، الـmetadata، أنواع JSON-LD، عدم تسريب المسودات من الـAPI والـsitemap والفهرس. كل ده من بيانات حية اتجمعت في نفس اليوم.
- **ثقة متوسطة:** عدد الكلمات (شامل أجزاء ثابتة)، وعدد الروابط الداخلية (بيعدّ روابط الـnav والـfooter).
- **مش متقاس:** Core Web Vitals (فشل PSI بسبب الـquota)، حالة الفهرسة الفعلية في Google، الـbacklinks، الوصول المباشر لـslugs المسودات.
- الـcache بتاع الموقع ISR، فأي تعديل بعد 2026-12-20 19:05Z ممكن يغيّر النتايج.
