# 08 — مراجعة المحتوى المرئي (صور وفيديو) وخطة SEO للصور والفيديو — إتقان (etqanpp.com)

- **تاريخ جمع البيانات:** 2026-12-20 (حوالي 19:00–19:30 UTC)
- **النطاق:** `https://www.etqanpp.com` بالنسختين (EN في الجذر، AR تحت `/ar`)، الـ72 URL اللي في `sitemap.xml`، والـAPI العام `https://www.etqanpp.com/etqan_api/api/`، وكود `frontend/src` و`frontend/public`.
- **نوع الشغل:** قراءة بس. ما اتغيّرش أي حاجة في الموقع أو الكود أو الـAPI أو البورد.
- **ملفات مرتبطة:** `02-COMPLETE-WEBSITE-INVENTORY.csv` (عدد الصور والـalt الفاضي لكل صفحة) و`09-TECHNICAL-SEO-AUDIT.md` (مشكلة `og:image` الناقصة في 30 صفحة). مش هنكرر اللي فيهم، هنبني عليه.

---

## 0. الملخص التنفيذي

| # | النتيجة | الأولوية |
|---|---|---|
| 1 | **مفيش ولا فيديو واحد بيشرح منتج أو مشروع** على الموقع. الفيديوهات الموجودة كلها خلفيات زخرفية (`hero-hand.mp4` في صفحة `/projects`). مفيش `VideoObject` ولا embed من YouTube في أي صفحة من الـ72. | **P1** |
| 2 | **قناة YouTube `@etqanpp` (اسمها "etqan++") موجودة بس فاضية** («This channel doesn't have any content»)، ومش مربوطة من الموقع ولا موجودة في `sameAs`. | **P1** |
| 3 | صورة غلاف مشروع `islamportfolio` (والـog:image بتاعه) ملفات **PNG حجم كل واحد ~5MB** واسمهم `Screenshot_2026-11-24_at_9.07.57PM.png`. أكبر ملف صورة في الموقع بفارق كبير. | **P1** |
| 4 | الـalt في الصفحات العربية **إنجليزي**: أسماء المشاريع (`Etqan Tutor`، `DS Mate`...) وكابشنز الجاليري (`caption_ar` فاضي في كل الصور). | **P1** |
| 5 | صور المشاريع على الرئيسية (13 صورة) الـalt بتاعها `""` عن قصد (decorative لأن العنوان مكتوب جنبها). ده سليم من ناحية الإتاحة، لكن الصور مش بتاخد أي إشارة لبحث الصور. | **P2** |
| 6 | أغلفة المقالات الـ8 PNG (‏212–325KB) ورسومات عامة (dashboard فاضي + عملات) **مش لقطات حقيقية**، ومقالة واحدة (`organize-whatsapp-website-sheet-orders`) **من غير غلاف ولا og:image**. | **P2** |
| 7 | أغلفة المشاريع **لقطات حقيقية** من صفحات المواقع (original). ده أصل مهم. بس كلها لقطات للـlanding page، مش للنظام نفسه (لوحة تحكم، workflow، تقارير). ده بالظبط اللي بيحتاجه مشتري ERP/CRM. | **P2** |
| 8 | شريط شعارات «AI models & tools we build with» على الرئيسية بيعرض شعارات تجارية (OpenAI وAnthropic وNVIDIA وMeta...). ممكن يتفهم إنه شراكة، وكمان بيخلي الذكاء الاصطناعي هو العنوان، وده ضد قرار التموضع. | **P2** |
| 9 | **مفيش أي أثر لمشروع التحقق من الأخبار / الـnewsroom** في أي صفحة عامة أو في الـAPI أو في `frontend/src` (بحثنا بكلمات EN وAR). ✔ | ✔ |

---

## 1. طريقة الشغل

1. سحبنا كل الـURLs من `sitemap.xml` (72 URL) بسكريبت Python (`urllib` + `HTMLParser`)، واستخرجنا كل وسوم `img` و`video` و`iframe` و`source`، ومعاها `og:image` و`twitter:image`، ودوّرنا على `VideoObject` و`ImageObject` و`youtube|vimeo` في الـHTML الخام.
2. قرينا الـAPI: `projects` (12 مشروع)، `blog` (9 مقالات)، `project-images` (بيرجّع **404**، الصور جوه حقل `gallery` في المشروع نفسه)، و`faqs` و`opinions` و`clients` و`team` (كلهم `count: 0`).
3. قسنا حجم الملفات بـ`curl -I` (Content-Length) لعيّنة من 11 ملف، ونزّلنا 3 صور وبصّينا عليهم بالعين (غلاف مقالة ERP، غلاف DS-Mate، غلاف Etqan Tutor).
4. قرينا الكود: `components/FeaturedWork.tsx`، `components/detail/ProjectCard.tsx`، `app/[locale]/projects/[slug]/page.tsx`، `app/[locale]/blog/[slug]/page.tsx`، `components/Hero.tsx`، `components/intro/HeroVideo.tsx`، `components/TrustedBrands.tsx`، `components/ServiceVisual.tsx`، `lib/data.ts`، و`public/`.
5. يوتيوب: بحث ويب (من غير نتيجة) وبعدين فحص مباشر للـhandles: `@etqanpp` بيرجّع 200، و`@etqan_plusplus` و`@etqanplusplus` و`@etqan_plusplus1` بيرجّعوا 404.

---

## 2. جرد كل الصور والفيديو

### 2.1 الهوية والـUI (موجودة في كل صفحة)

| الملف | الصفحات | الحجم | alt | أصلي/stock | الدور |
|---|---|---|---|---|---|
| `/brand/etqan-logo.png` (632×196) | 72/72 | 41.9KB | `ETQAN` | أصلي | هوية. الـalt كويس. ممكن يبقى `ETQAN — إتقان` في AR |
| `/brand/etqan-logo-white.png` | 72/72 | 21KB | `ETQAN` | أصلي | نفس اللي فوق (footer) |
| `/brand/etqan-mark.png` | مش ظاهرة في الـHTML | 25.7KB | — | أصلي | مرشّح لـ`Organization.logo` |
| `/brand/etqan-tab.png` | مش ظاهرة | **1.27MB** | — | أصلي | ملف تقيل ملوش استخدام ظاهر. لازم يتراجع |
| `app/icon.png` | favicon | — | — | أصلي | — |
| `/opengraph-image` (Next route) | EN بس | PNG | — | مولّد | `/ar/opengraph-image` بيرجّع **404**. وحسب ملف 09، الرئيسية مفيهاش `og:image` في الـHTML |

### 2.2 الفيديو

| الملف | مستخدم فين | الحجم | النوع | دور SEO/GEO |
|---|---|---|---|---|
| `/videos/hero-hand.mp4` + poster `/images/posters/hero-hand.webp` | `/projects` و`/ar/projects` (`components/Hero.tsx`) | 2.7MB | خلفية زخرفية (إيد) | **ملوش أي دور**. زخرفة بس. مفيش transcript ولا موضوع |
| `/videos/hero-head.mp4` | `components/intro/HeroVideo.tsx` (`IntroHero`). **مش ظاهر في الرئيسية الحالية** اللي بتستخدم `PeakHero` | 574KB | زخرفي | ملوش |
| `/videos/hero-bg.mp4` | مالقيناش أي استخدام ليه في `src` | 2.9MB | زخرفي | ملوش. ملف ممكن يكون مش مستخدم |

> **النتيجة:** صفر فيديو بيشرح منتج أو خدمة. صفر `VideoObject`. صفر embed.

### 2.3 صور المشاريع (من الـAPI، `media/projects/...`)

| المشروع (slug) | الغلاف | الأبعاد / الحجم | الجاليري | alt في EN | alt في AR | ملاحظات |
|---|---|---|---|---|---|---|
| `original-software` | `original-software.webp` | 2200×1240 / 173.6KB | 0 | `Original Software` | `Original Software` (إنجليزي) | لقطة حقيقية للمتجر. أتقل webp |
| `etqan-tutor` | `etqan-tutor.webp` | 1600×893 / 63KB | 1: `etqan-tutor-quran.webp` (1600×879، 51KB). كابشن EN بس | `Etqan Tutor` | إنجليزي | **أهم أصل مرئي (المنتج الجاهز)**. صورة واحدة بس للنظام من جوه |
| `qalamy-academy` | `qalamy-academy.webp` | 1600×893 / ~60KB | 0 | `Qalamy Academy` | إنجليزي | لقطة لموقع الأكاديمية |
| `tazakka` | `tazakka.webp` | 418×436 / **7.7KB** (صغيرة جدًا للـog) | 3 لقطات موبايل 890×1616 (~33–42KB) | الاسم + الكابشنز | إنجليزي | الغلاف أصغر من الحد الأدنى المناسب لـog:image (1200×630) |
| `hawadeet` | `hawadeet.webp` | 660×862 / 30KB | 0 | `Hawadeet` | إنجليزي | portrait، مش مناسب كـog:image |
| `ds-mate` | `ds-mate.webp` | 2200×1231 / 69.8KB | 0 | `DS Mate` | إنجليزي | لقطة للـlanding (مش لوحة التشغيل). وفيها عبارة «AI system» |
| `teslla-study` | `teslla-study.webp` | 1600×894 / 63KB | 0 | `Teslla Study` | إنجليزي | — |
| `agentopia` | `agentopia.webp` | 1600×891 / 95.7KB | 0 | `Agentopia` | إنجليزي | — |
| `lmfoundry` | `lmfoundry.webp` | 1600×891 / 27KB | 0 | `LMFoundry` | إنجليزي | — |
| `ds-mate-tutorial` | `ds-mate-tutorial.webp` | 1600×894 / 49.5KB | 0 | `DS-Mate Tutorial` | إنجليزي | — |
| `etqan-studio` | `etqan-studio.webp` | 1600×871 / 66KB | 0 | `ETQAN` | إنجليزي | الـalt بيكرر لوجو الشركة. الأحسن: `ETQAN website and CMS dashboard` |
| `islamportfolio` | `Screenshot_2026-11-24_at_9.07.57PM.png` | 3456×1926 / **4.99MB PNG** | 0 | `Islam portfolio` | `موقع اسلام` | og:image = `seo/Screenshot_2026-11-24_at_9.12.07PM.png` (**4.99MB**). اسم ملف عشوائي، صيغة غلط، حجم ضخم |

**ملاحظات على الكود:**
- `components/FeaturedWork.tsx` سطر 75 و96: `alt=""` في كل صور الرئيسية (decorative مقصود). علشان كده الـ13 alt الفاضي اللي في ملف 02.
- `components/detail/ProjectCard.tsx` سطر 40: أول صورة بس بتاخد `alt={project.title}` والباقي `""`.
- `app/[locale]/projects/[slug]/page.tsx` سطر 177: الجاليري بيستخدم `g.alt` (الكابشن). كويس، لكن `caption_ar` فاضي، فالعربي بيظهر بالإنجليزي.
- الصور بتتعرض عبر `/_next/image` (بيعمل AVIF/WebP و`srcset`)، فالـPNG الـ5MB بيتصغّر للزائر. **لكن** الـog:image بيتبعت خام (5MB) لفيسبوك ولينكدإن وواتساب، وده ممكن يخلي المعاينة تفشل أو تتأخر.

### 2.4 أغلفة المقالات (`media/blog/covers/`)

| المقالة | الملف | الحجم | alt (EN / AR) | النوع |
|---|---|---|---|---|
| mobile-app-development-cost-egypt-gulf | `01-…png` | 325KB | عنوان المقالة / عنوان عربي ✔ | رسم توضيحي عام بألوان البراند |
| website-development-cost-egypt-gulf | `02-…png` | ~? | ✔ | نفس النمط |
| erp-crm-system-cost-small-business | `03-…png` | 212KB | ✔ | dashboard فاضي + عملات (شفناه بالعين). **مش لقطة لنظام حقيقي** |
| website-or-mobile-app-or-custom-software | `04-…png` | 247KB | ✔ | رسم عام |
| build-app-for-gulf-market-saudi-uae-kuwait | `05-…png` | — | ✔ | رسم عام |
| how-to-choose-a-software-development-company | `06-…png` | 246KB | ✔ | رسم عام |
| flutter-vs-react-native | `07-…png` | — | ✔ | رسم عام |
| arabic-rtl-ux-mistakes | `08-…png` | — | ✔ | رسم عام |
| organize-whatsapp-website-sheet-orders (منشورة 2026-12-20) | **مفيش** | — | — | **من غير غلاف ولا og:image**. مع إنها أقرب مقالة لعرض «متجر + مخزون + واتساب» |

- الـalt في المقالات **أحسن حاجة في الموقع**: بيستخدم العنوان باللغة الصح.
- الأغلفة رسومات (مش stock photos ومش AI realistic). ده مقبول، لكن ملهاش قيمة في بحث الصور ولا في الاستشهاد، لأنها مش بتوري حاجة حقيقية.
- الصيغة PNG (200–325KB). الأحسن WebP/AVIF أقل من 120KB بأبعاد 1200×630.

### 2.5 صور الخدمات

- `components/ServiceVisual.tsx`: رسومات SVG inline فيها `role="img"` و`aria-label={title}`. كويسة للإتاحة، لكن مش بتتفهرس كصور ومفيهاش `og:image` (ده مذكور في ملف 09).
- صفحات الخدمات بتعيد استخدام أغلفة المشاريع (مثلًا `/services/web-development` فيها 9 صور)، والـalt فيها إنجليزي حتى في `/ar/services/*`.

### 2.6 شعارات الطرف التالت

- `components/TrustedBrands.tsx`: أيقونات `react-icons` لـOpenAI وAnthropic وClaude وDeepSeek وGemini وMeta وNVIDIA وMidjourney وغيرهم تحت عنوان «AI models & tools we build with»، ومعاها شريط stack (Next.js وDjango...).
- **مخاطرة:** الشعارات علامات تجارية. ممكن الزائر يفهم إنها شراكة أو عملاء. وكمان بتحط الذكاء الاصطناعي في مقدمة الصفحة الرئيسية، وده عكس قرار «ERP/CRM هو العنوان».

---

## 3. التقييم العام: الأصول المرئية بتخدم SEO/GEO ولا لأ؟

| المعيار | الحالة |
|---|---|
| صور أصلية (مش stock) | ✔ أغلب الصور لقطات حقيقية أو رسومات بالبراند |
| بتوري **النظام من جوه** (لوحات تحكم، workflows، تقارير) | ✘ تقريبًا لأ. صورة واحدة بس (`etqan-tutor-quran.webp`) |
| alt عربي في `/ar` | ✘ في المشاريع والخدمات. ✔ في المدونة |
| أسماء ملفات وصفية | ✔ في الأغلفة (`etqan-tutor.webp`)، ✘ في `Screenshot_…PM.png` |
| فيديو يشرح | ✘ مفيش |
| Schema للصور/الفيديو | ✘ مفيش `ImageObject` ولا `VideoObject` |
| og:image لكل صفحة | ✘ 30 صفحة ناقصة (ملف 09)، و`/ar/opengraph-image` بيرجّع 404 |
| YouTube | ✘ القناة فاضية ومش مربوطة |

---

## 4. خطة SEO للصور والفيديو

### 4.1 الفيديوهات المخطط لها: تتحط فين؟

المعلومات عن الأصول دي جاية من الـbrief بس. **مش متحقق منها على الموقع** لأن البورد مش متاح لنا.

| الأصل | الصفحة الأساسية (embed) | صفحات ثانوية | الكلمة المستهدفة (EN / AR) |
|---|---|---|---|
| **ديمو 60–90 ث: متجر + مزامنة مخزون + بوت واتساب لحالة الطلب** | مقالة `/blog/organize-whatsapp-website-sheet-orders` (+`/ar/…`) | `/services/custom-software-development` (قسم integrations)، وصفحة خدمة مستقبلية «تكامل المتجر والمخزون وواتساب» | inventory sync WhatsApp order status / ربط المتجر بالمخزون وواتساب |
| **ديمو Etqan Tutor** | `/projects/etqan-tutor` (+`/ar`) فوق الجاليري | `/projects/qalamy-academy` (يشتغل على نفس المنتج)، وصفحة منتج مستقبلية `/products/etqan-tutor` | academy management system / نظام إدارة أكاديمية قرآن أونلاين |
| **ديمو mini CRM + AI Copilot (ملخص المحادثة)** | صفحة CRM مستقبلية (مش موجودة دلوقتي، `/services/erp` بيرجّع 404 حسب ملف 09) | مقالة `/blog/erp-crm-system-cost-small-business` | CRM system Egypt / نظام CRM للشركات في مصر. **الذكاء الاصطناعي يتقدم كميزة جوه الـCRM** |
| **سلسلة ريلز «Etqan Tutor»** (فكرة، فهم، قرار، بناء، إطلاق، بعد التسليم؛ ح1 اتنشرت 2026-12-16) | قسم «قصة البناء» في `/projects/etqan-tutor`: الحلقات كـplaylist أو Shorts | case study المنتج (ملف 11) | — |
| **الموسم 2: E-commerce + Inventory Sync مع بوت واتساب** | نفس مقالة الواتساب، وصفحة integrations | — | — |

**قواعد الـembed:**
1. فيديو رئيسي واحد بس في كل صفحة (Google بيفهرس فيديو واحد كـ«main video» لكل صفحة). الفيديو يكون موضوع الصفحة، مش ديكور.
2. embed خفيف (facade: صورة thumbnail + تشغيل عند الضغط) علشان الـLCP. الـHTML الحالي ~403KB أصلًا (ملف 09).
3. transcript نصي تحت الفيديو بالعربي (والإنجليزي في نسخة EN). ده **أهم عنصر للـGEO**، لأن محركات الإجابة بتقرا النص، مش الفيديو.
4. chapters (فصول) في الوصف بتطابق مراحل الـworkflow.

### 4.2 احتياجات `VideoObject` schema

لكل صفحة فيها فيديو رئيسي، JSON-LD فيه:
`name`، `description` (بلغة الصفحة)، `thumbnailUrl` (1280×720 على الأقل)، `uploadDate` (ISO 8601)، `duration` (مثلًا `PT1M20S`)، `contentUrl` أو `embedUrl`، `inLanguage`، `publisher` → `{"@id": "https://www.etqanpp.com/#business"}`، و`hasPart` (`Clip`) للفصول. الـtranscript يكون في الصفحة نفسها مش في الـschema.

**مكان التنفيذ المقترح:** حقل `video` (URL + thumbnail + duration + uploadDate + transcript_ar/en) في موديل `Project` و`BlogPost` في الـbackend (`backend/apps/projects`، `backend/apps/blog`)، ويترندر في `app/[locale]/projects/[slug]/page.tsx` و`app/[locale]/blog/[slug]/page.tsx` جنب الـJSON-LD الموجود. وبعدها `video sitemap` أو إضافة `<video:video>` في `app/sitemap.ts`.

### 4.3 YouTube كقناة (للاستشهاد في محركات الذكاء الاصطناعي)

- **الحالة:** `https://www.youtube.com/@etqanpp` (channel ID `UCvTosDeZhEcEKG-fZVz00AQ`، الاسم «etqan++») موجودة، والصفحة فيها رابط لـ`etqanpp.com`، **ومفيهاش أي محتوى**. الثقة إنها قناة إتقان: **متوسطة-عالية** (نفس الاسم + رابط الموقع). **لازم صاحب الحساب يأكد.**
- **ليه مهمة:** يوتيوب من أكتر المصادر اللي Google AI Overviews وGemini وPerplexity بيستشهدوا بيها في أسئلة «إزاي / ديمو / مقارنة». والفيديو بالعربي عن ERP/CRM ومزامنة المخزون مع واتساب قليل جدًا، فالمنافسة ضعيفة.
- **المطلوب:**
  1. القناة: اسم واضح `ETQAN إتقان`، ووصف عربي + إنجليزي بيقول «شركة برمجيات مصرية: أنظمة ERP وCRM وتكاملات وأتمتة» (من غير أرقام عملاء ولا أسعار)، ورابط الموقع وصفحة التواصل.
  2. ترفع الـ3 ديموهات كفيديوهات أفقية كاملة، والريلز كـShorts في playlist لكل موسم.
  3. لكل فيديو: عنوان فيه الكلمة المستهدفة بالعربي، وأول سطرين في الوصف فيهم رابط الصفحة المقابلة في الموقع، وchapters، وترجمة (SRT) عربي + إنجليزي مرفوعة يدويًا (مش auto).
  4. تضيف القناة لـ`sameAs` في `components/StructuredData.tsx` وفي `contact.socials` (`lib/data.ts` سطر 82–84 / إعدادات الداشبورد). ونفس الكلام لـTikTok وX، لو الحسابات موجودة: **مش ظاهرين على الموقع دلوقتي**.
  5. ملحوظة: لينك LinkedIn الحالي `linkedin.com/in/etqan-agency-a26111403` بروفايل شخصي (`/in/`) مش Company Page (`/company/`). يُفضّل يبقى فيه Company Page ويتحط في `sameAs`.

### 4.4 فرص بحث الصور (Google Images / Lens)

| الفرصة | الصورة المطلوبة | الصفحة |
|---|---|---|
| «شاشة نظام إدارة أكاديمية» / academy management dashboard | 4–6 لقطات حقيقية من Etqan Tutor (بوابة المكتب، الحضور، فواتير العائلات، تقرير ولي الأمر، رواتب المعلمين) **ببيانات تجريبية** | `/projects/etqan-tutor` |
| «لوحة مزامنة المخزون» / inventory sync dashboard | لقطات من الديمو (بيانات وهمية) | مقالة الواتساب + صفحة integrations |
| «شاشة CRM عربي» | لقطات mini CRM | صفحة CRM |
| مخططات workflow (قبل/بعد) | SVG/PNG مرسوم بالبراند: «طلب → مخزون → واتساب» | مقالات + case studies |
| DS-Mate | لقطات من لوحة التشغيل (لو العميل وافق) | `/projects/ds-mate` |

قواعد: لقطات حقيقية بس. **مفيش صور stock ولا صور AI تجميلية**. أي بيانات عملاء أو أرقام حقيقية تتشال أو تتبدّل ببيانات تجريبية واضحة. ومفيش أرقام نتائج جوه الصور إلا لو متحقق منها.

### 4.5 قواعد التسمية والـalt (عربي/إنجليزي)

**اسم الملف:** `{project-or-topic}-{screen}-{lang?}.webp`، lowercase، شرطات، بالإنجليزي (URL ثابت للغتين).
أمثلة: `etqan-tutor-attendance-dashboard.webp`، `inventory-sync-whatsapp-order-status.webp`، `mini-crm-conversation-summary.webp`.
ممنوع: `Screenshot_…PM.png`، `IMG_1234`، `final-v2`.

**الـalt:** جملة بتوصف اللي **ظاهر فعلًا** + السياق، أقل من ~125 حرف، من غير «صورة لـ»، ومن غير حشو كلمات.
- EN: `Etqan Tutor attendance screen showing student and teacher check-ins for one class`
- AR: `شاشة الحضور في إتقان تيوتر تعرض تسجيل حضور الطلاب والمعلم لحصة واحدة`
- صورة زخرفية بحتة: `alt=""` (زي ما هو في `FeaturedWork.tsx`). ده صح.

**التنفيذ:** `caption_ar` و`alt_ar` في `ProjectImage`، وfallback في الكود: `locale === "ar" ? (g.caption_ar || g.caption) : g.caption`. وأغلفة المشاريع في `/ar` تاخد `title_ar` (فاضي في 11 من 12 مشروع).

**الصيغة والحجم:** WebP (أو AVIF)، الغلاف 1600×900، والـog:image 1200×630 أقل من 300KB. لقطات الموبايل 900×1600.

---

## 5. الأدلة والمصادر

- `https://www.etqanpp.com/sitemap.xml` (72 URL)، كل الصفحات اتسحبت بالـHTML الخام.
- `https://www.etqanpp.com/etqan_api/api/projects/?page_size=100` (12 مشروع)، و`/blog/` (9)، و`/project-images/` → 404، و`/faqs/` و`/opinions/` و`/clients/` و`/team/` → `count: 0`.
- `curl -I` للأحجام: `Screenshot_2026-11-24_at_9.07.57PM.png` = 4,993,565 bytes، و`seo/Screenshot_2026-11-24_at_9.12.07PM.png` = 4,987,498 bytes.
- `https://www.etqanpp.com/ar/opengraph-image` → 404، و`/opengraph-image` → 200.
- `https://www.youtube.com/@etqanpp` → 200، «This channel doesn't have any content».
- كود: `frontend/src/components/FeaturedWork.tsx:75,96`، `components/detail/ProjectCard.tsx:25,40`، `app/[locale]/projects/[slug]/page.tsx:128,177`، `app/[locale]/blog/[slug]/page.tsx:117`، `components/Hero.tsx:7-8`، `components/TrustedBrands.tsx`، `lib/data.ts:76-84`، `frontend/public/videos/*`.

## 6. درجة الثقة والافتراضات والحدود

- **الثقة:** عالية في الجرد والأحجام والـalt (مقاسة مباشرة). متوسطة-عالية في ملكية قناة يوتيوب. متوسطة في تصنيف «رسم عام» لأغلفة المقالات (شفنا عيّنة واحدة بالعين).
- **افتراضات:** الأصول المخطط لها (3 ديموهات + الريلز + الموسم 2) جاية من الـbrief. ما شفناش البورد ولا الفيديوهات نفسها، ولا اتأكدنا إن ح1 منشورة فعلًا (ما فتحناش إنستجرام/تيك توك).
- **حدود:** ما شغّلناش JavaScript (صور بتتحمّل client-side ممكن ما تظهرش في الجرد). ما قسناش LCP الفعلي. وأحجام بعض أغلفة المقالات ما اتقاستش (اتعلّمت بـ«—»).

## 7. الخطوات الجاية (مرتبة بالأولوية)

| الأولوية | الإجراء | المسؤول / الملف |
|---|---|---|
| **P1** | استبدال غلاف `islamportfolio` والـog:image بتاعه بـWebP 1600×900 أقل من 200KB باسم وصفي | داشبورد (Projects) |
| **P1** | تعبئة `title_ar` و`caption_ar` لكل المشاريع، وfallback عربي للـalt في الكود | داشبورد + `app/[locale]/projects/[slug]/page.tsx`، `ProjectCard.tsx` |
| **P1** | تجهيز قناة `@etqanpp` (اسم ووصف وروابط) ورفع أول ديمو (Tutor، لأنه منتج جاهز) + ربطها في `sameAs` | الماركتينج + `components/StructuredData.tsx` |
| **P1** | حقل فيديو + `VideoObject` + transcript في صفحات المشاريع والمقالات | backend models + صفحات `[slug]` |
| **P2** | غلاف + og:image لمقالة `organize-whatsapp-website-sheet-orders` (لقطة من ديمو المزامنة لما يجهز) | داشبورد Blog |
| **P2** | 4–6 لقطات حقيقية من Etqan Tutor ببيانات تجريبية للجاليري | فريق المنتج |
| **P2** | إصلاح `/ar/opengraph-image` (404) وإضافة og:image للصفحات الناقصة (ملف 09) | `app/opengraph-image.tsx` / `app/[locale]/…` |
| **P2** | مراجعة شريط شعارات الذكاء الاصطناعي: إما يتشال، أو يتغيّر لـ«تقنيات نستخدمها» من غير علامات تجارية للموديلات، أو ينزل تحت | `components/TrustedBrands.tsx`، `app/[locale]/page.tsx` |
| **P3** | تحويل أغلفة المقالات لـWebP 1200×630، ومراجعة `etqan-tab.png` (1.27MB) و`hero-bg.mp4` (2.9MB، مش ظاهر إنه مستخدم) | `public/`، media |
| **P3** | `ImageObject` (license/creator) للقطات المنتج بعد ما تتعمل | `lib/seo.ts` |
