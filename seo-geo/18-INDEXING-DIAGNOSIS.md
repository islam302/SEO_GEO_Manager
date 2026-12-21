# تشخيص: الموقع مفهرس لكن ظهوره في Google شبه صفر (تحديث بعد بيانات GSC)

تاريخ: 2026-12-21. فحص قراءة فقط. اتحدّث بعد ما وصلت بيانات Search Console الحقيقية (sc-domain:etqanpp.com).

## الخلاصة
المشكلة مش "الموقع مش مفهرس". الموقع **مفهرس فعلًا** (حوالي 48 URL ظهرت، حوالي 330 impression، 0 clicks) لكن **visibility ضعيفة جدًا**. مفيش حاجز تقني، والسبب هو ضعف authority وقلة المحتوى القوي وعدم وجود sitemap مقدّم وعدم توافق الكلمات المفتاحية مع الـ positioning.

## الفحص التقني (متحقق منه بـ curl، Googlebot desktop وsmartphone ومتصفح، نتيجة واحدة)
- Redirects: http و non-www -> `https://www.etqanpp.com/` بـ 301 (سلسلة قصيرة). `/en` -> 308 للجذر. الرئيسية و/ar و/services = 200، و HEAD = 200.
- مفيش `X-Robots-Tag`. meta robots = `index, follow`. canonical وhreflang (en/ar/x-default) صح. HTML حقيقي SSR (402KB فيه title وh1).
- robots.txt: Allow / ويمنع بس thank-you. sitemap.xml: 200، application/xml، XML سليم، روابط absolute https://www بتطابق الـ canonicals.
- nginx مباشرة، مفيش Cloudflare ولا bot protection.
- etqan.agency: NXDOMAIN، ومفيش canonical أو sitemap بيشاور عليه (نص غلط في الـ dashboard بس).
- كود: `frontend/src/lib/seo.ts` فيه `NEXT_PUBLIC_NOINDEX_SITE` (يعمل noindex لكل الموقع لو true). الإنتاج الحالي مش متأثر؛ تأكد إنه مش معرّف في env الإنتاج.
- Wayback فاضي. RDAP بيقول registration = 2026-08-22، وده بيتعارض مع ظهور impressions من 2025-09 في GSC؛ على الأرجح التاريخ ده re-registration أو تغيير، فاعتبره غير حاسم. اتحقق من تاريخ الدومين الحقيقي عند الـ registrar.

## ليه الـ visibility صغيرة (مرتبة)
1. **Authority/backlinks شبه معدومة** (ثقة عالية): دومين بدون روابط خارجية بيتصنف في مراكز ضعيفة. أمثلة: الرئيسية pos 9.4 بـ 50 imp (غالبًا بحث brand أو long-tail)، /ar/about pos 6 بـ 8 imp. مراكز 6-10 بدون clicks معناها استعلامات صغيرة جدًا.
2. **مفيش sitemap اتقدم أبدًا** (ثقة عالية إنه عامل مساعد، مش سبب وحيد): Google بيكتشف عبر الروابط الداخلية فقط، فبطيء. الـ sitemap نفسه سليم، يتقدم النهارده.
3. **محتوى جديد وضعيف التنافس** (ثقة متوسطة-عالية): مقالات مثل website-development-cost-egypt-gulf (pos 19) وerp-crm-system-cost-small-business (pos 19.8) على صفحة 2، بتنافس مواقع عربية/عالمية قوية على كلمات تجارية عالية المنافسة. صفحة 2 = 0 clicks تقريبًا.
4. **Keyword/positioning mismatch** (ثقة متوسطة): النتائج الأفضل هي /projects/tazakka وds-mate (أسماء مشاريع/براند) مش خدمات "Custom ERP/CRM مصر". صفحات الخدمات (services) غالبًا thin ومش بتستهدف استعلامات بحث فعلية (مثل "برنامج ERP للشركات الصغيرة مصر").
5. **صفحات عربية فيها إنجليزي كتير** (ثقة متوسطة): الـ title الإنجليزي ("AI Products & Production Systems") عام ومش بيطابق نية البحث بالعربي؛ لازم title/H1/نص عربي أصيل في /ar بدل ترجمة جزئية.
6. **Subdomains (qalami.tutor / tutor.etqanpp.com) في نفس الـ property**: بتشتت الظهور في GSC وممكن تخلط التقارير، ولو فيها محتوى مختلف/ضعيف تقلل الـ topical focus. افصلها بـ URL-prefix property أو راجع هل لازم تتفهرس.
7. **ثانوي**: `lastmod` في sitemap.ts بيتغير في كل طلب (وقت الطلب)، فيضعف الثقة فيه.

أسباب مستبعدة: noindex، حجب robots، canonical غلط، duplicate مع etqan.agency، bot protection، JS rendering. Manual action/Security issues/Removals غير متحقق منها من برا (لازم تتراجع في GSC).

## الإصلاحات
كود:
- `frontend/src/app/sitemap.ts`: lastmod حقيقي لكل صفحة (تاريخ آخر تعديل) بدل `new Date()`.
- صفحات الخدمات: وسّع كل صفحة (500+ كلمة حقيقية، FAQ، أمثلة، أسعار تقريبية، schema Service/FAQPage) واستهدف استعلام واحد واضح لكل صفحة.
- `/ar/*`: title وdescription وH1 عربي أصيل بالكلمات اللي الناس بتبحث بيها، وتقليل الإنجليزي في الصفحات العربية.
- روابط داخلية: من المقالات (pos 19) لصفحات الخدمات المناسبة ومن الرئيسية للمقالات القوية، بـ anchor text وصفي.
- صحح ذكر "etqan.agency" في الـ dashboard. تأكد `NEXT_PUBLIC_NOINDEX_SITE` مش true في الإنتاج.

## اللي المالك يعمله في Search Console
1. **Sitemaps**: قدّم `https://www.etqanpp.com/sitemap.xml`، وتأكد Status = Success وعدد الصفحات المكتشفة.
2. **URL Inspection + Test Live URL** للرئيسية و/ar وكل صفحة خدمة، وبعدها **Request Indexing** للصفحات اللي لسه مش مفهرسة (من تقرير Pages شوف "Discovered/Crawled - currently not indexed").
3. **Manual actions** و**Security issues**: لازم "No issues". **Removals**: تأكد مفيش temporary removal.
4. **Performance**: فلتر على الصفحات اللي pos 8-20 (مثل المقالين على صفحة 2) وحسّن title/محتوى لدفعها لصفحة 1 قبل أي حاجة تانية؛ راقب Queries الفعلية بدل التخمين.
5. اعمل property منفصلة للـ subdomains (tutor / qalami.tutor) عشان البيانات متتخلطش.
6. ابنِ backlinks حقيقية (LinkedIn الشركة، Google Business Profile، دلائل ونتايج شغل مصرية، مقالات ضيف، ذكر المشاريع Tazakka وDS-Mate بروابط للموقع). ده أكبر رافعة للـ visibility.
7. الصبر: بعد 2-4 أسابيع من تقديم sitemap وتحسين الصفحات، قيّم التحسن في impressions والـ average position.
