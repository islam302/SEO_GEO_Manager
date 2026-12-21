# Skills للـSEO والـGEO والتسويق المتسطبة على الجهاز ده

## مين يقدر يستخدمها؟
- **أي سيشن Claude Code على الجهاز ده**، في أي مشروع أو فولدر، تقدر تستخدمها، والمهام المجدولة كمان. مش مقصورة على السيشن دي.
  - الـskills اللي في `C:\Users\DELL\.claude\skills\` (زي `seo` و`seo-geo`) متسطبة لحسابك على الجهاز كله.
  - اللي اسمها فيه «:» (زي `marketing:seo-audit` و`social-media-skills:hook-writer`) جاية من plugins متفعّلة في التطبيق.
- **مش موجودة تلقائيًا** في claude.ai على الموبايل أو الويب، ولا على جهاز تاني، إلا لو اتسطبت هناك.
- **الذاكرة** (ملاحظاتي عن الريف) خاصة بفولدر المشروع ده. أي مشروع تاني بيبدأ من غيرها، وعلشان كده عملنا `SEO-GEO-PLAYBOOK-GENERIC.md`.

## إزاي تستخدمها في أي سيشن
1. **اكتب اسمها بشرطة:** مثلًا `/seo-audit https://example.com` أو `/seo-geo https://example.com`.
2. **أو اطلب بكلامك:** «اعمل audit تقني للموقع ده». Claude بيختار الـskill المناسبة لوحده.
3. **لمشروع جديد:** ابدأ بـ`/seo-plan` أو `/seo-audit`، وحط `SEO-GEO-PLAYBOOK-GENERIC.md` في فولدر المشروع وقوله «امشي على الملف ده».

---

## ١) مجموعة SEO و GEO (الأساسية)
| الـSkill | بتعمل إيه |
|---|---|
| `seo` | المدخل العام. بيوزّع الشغل على الباقيين لو مش عارف تبدأ منين |
| `seo-audit` | فحص كامل للموقع: تقني ومحتوى وschema وسرعة وGEO، بأكتر من agent |
| `seo-plan` | خطة SEO استراتيجية لنشاط جديد (حسب نوع النشاط) |
| `seo-page` | فحص صفحة واحدة بالتفصيل |
| `seo-technical` | الأرشفة، والفهرسة، والـrobots، والـcanonical، والموبايل، وJS |
| `seo-content` | جودة المحتوى وE-E-A-T، والمحتوى الضعيف، وقابلية الاقتباس في AI |
| `seo-content-brief` | بريف مقال قبل الكتابة: الكلمات والعناوين والأسئلة |
| `seo-cluster` | تجميع الكلمات في مواضيع، وخريطة hub & spoke، وفجوات المنافسين |
| `seo-schema` | بيانات منظمة JSON-LD: Product وFAQ وLocalBusiness وArticle، فحص وتوليد |
| `seo-sitemap` | فحص خريطة الموقع أو عمل واحدة جديدة |
| `seo-images` | الصور: alt والحجم والفورمات والسرعة |
| `seo-geo` | **GEO:** الظهور في AI Overviews وChatGPT وPerplexity وCopilot، والـllms.txt، وكرولرات AI |
| `seo-agentic` | جاهزية الموقع لوكلاء الذكاء الاصطناعي: llms.txt وMarkdown والـaccessibility |
| `seo-local` | SEO محلي: جوجل بيزنس، وتطابق الاسم والعنوان والتليفون، والتقييمات، والأدلة |
| `seo-bing` | بينج وCopilot: Bing Webmaster وIndexNow |
| `seo-google` | بيانات جوجل الحقيقية: GSC وCrUX وGA4 |
| `seo-backlinks` | تحليل الباك لينكات من مصادر مجانية |
| `seo-competitor-pages` | صفحات مقارنة مع المنافسين («X ضد Y» و«بدائل X») |
| `seo-sxo` | ليه صفحة كويسة مش بتترتب: تحليل نية الباحث من نتايج البحث |
| `seo-drift` | مراقبة أي تراجع في عناصر SEO مقارنة بلقطة سابقة |
| `seo-hreflang` | المواقع متعددة اللغات والدول |
| `seo-dataforseo` | بيانات DataForSEO المدفوعة (محتاجة اشتراك) |
| `marketing:seo-audit` | audit سريع للكلمات وon-page وفجوات المحتوى (من plugin التسويق) |
| `social-media-skills:ai-search-optimization` | تحسين الظهور في محركات AI للمحتوى والبراند |
| `social-media-skills:social-seo` | SEO جوه السوشيال (بحث تيك توك وإنستجرام ويوتيوب) |
| `social-media-skills:instagram-seo` / `pinterest-seo` | SEO لكل منصة |

## ٢) التسويق والمحتوى
| الـSkill | بتعمل إيه |
|---|---|
| `marketing:campaign-plan` | خطة حملة كاملة: الهدف والجمهور والقنوات والميزانية والقياس |
| `marketing:content-creation` / `marketing:draft-content` | كتابة محتوى: مقالات وإيميلات وبوستات |
| `marketing:email-sequence` | سلسلة إيميلات (ترحيب، رجوع عميل، إطلاق) |
| `marketing:competitive-brief` | بريف عن منافس |
| `marketing:brand-review` | مراجعة محتوى على هوية البراند |
| `marketing:performance-report` | تقرير أداء تسويقي |
| `creative-director` / `brand` / `design` / `banner-design` | إخراج فني، وهوية، وتصميم بانرات |
| `etqan-content` / `abdullah-content-writer` | كتابة محتوى بأسلوب محدد |
| `sales:draft-outreach` / `sales:competitive-intelligence` | رسايل بيع وتحليل منافسين |

## ٣) السوشيال ميديا (`social-media-skills:*`، أهمها)
| الـSkill | الاستخدام |
|---|---|
| `hook-writer` / `caption-writer` / `carousel-writer` / `story-writer` | هوكات، وكابشنز، وكاروسيل، وستوري |
| `reels-script` / `tiktok-script` / `short-form-video-script` / `youtube-shorts` | سكريبتات فيديو قصير |
| `content-calendar` / `batch-content-plan` / `content-pillars` | تقويم وخطة محتوى |
| `facebook-strategy` / `facebook-groups` / `instagram-growth` / `tiktok-growth` | نمو كل منصة |
| `social-proof-and-testimonials` / `ugc-and-influencer` | آراء العملاء والمؤثرين |
| `competitor-analysis` / `audience-research` / `analytics-and-reporting` | تحليل المنافسين والجمهور والأرقام |
| `seasonal-and-moment-marketing` / `campaign-and-launch-planning` | المواسم والإطلاقات (رمضان، الأعياد) |
| `social-selling-and-dm` / `community-management` / `reply-and-comment-writer` | البيع في الرسايل والرد على الكومنتات |
| `link-in-bio-and-traffic` / `lead-magnets-and-funnels` | تحويل المتابعين لزيارات وعملاء |
| `canva` / `nano-banana` / `image-prompt` / `thumbnail-design` | تصميم وصور |

## ٤) إنستجرام (`instagram-agent:*`)
`ig-audit` (فحص الحساب) · `ig-plan` (خطة) · `ig-caption` · `ig-carousel` · `ig-reel` · `ig-story` · `ig-viral` · `ig-profile` · `ig-comment` / `ig-reply` / `ig-dm` · `ig-repurpose`

## ٥) الإعلانات والتحليلات
| الـSkill | الاستخدام | ملحوظة |
|---|---|---|
| `adspirer-analytics:*` (`performance-review`، `wasted-spend`، `tracking-audit`) | مراجعة أداء الإعلانات والفلوس المهدورة والتتبع | محتاج تسجيل دخول للـconnector |
| `855249dd…:supermetrics-*` (`seo-and-content-performance`، `wasted-spend-audit`، `campaign-performance-review`…) | بيانات حقيقية من جوجل وميتا وتيك توك | محتاج تسجيل دخول Supermetrics |
| `marketing:performance-report` | تقرير أداء | |

## ٦) نصايح
- **في مشروع جديد:**
  1. `/seo-audit <الموقع>`
  2. `/seo-plan`
  3. `/seo-cluster` للكلمات
  4. `/seo-content-brief` لكل مقال
  5. `/seo-schema` و`/seo-geo` و`/seo-local`
- **كل أسبوع:** `/seo-google` للأرقام، و`/seo-drift` للتراجع، و`/seo-sxo` للصفحات اللي مش بتطلع.
- **دايمًا:** أي سعر أو ادعاء يتراجع على مصدره الحقيقي قبل النشر. الـskills أدوات وبس، ومش بديل عن البيانات الحقيقية.
