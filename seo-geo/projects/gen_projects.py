import json, sys
OUT = sys.argv[1]
P = {}
L = "\n".join

# ---------------------------------------------------------------- etqan-tutor (ownership: etqan, flagship)
P["etqan-tutor"] = {
"title_ar": "إتقان تيوتر",
"industry": "Education · Academy management",
"industry_ar": "تعليم · إدارة أكاديميات القرآن",
"summary": "Etqan Tutor is an academy management system built by ETQAN for online Quran, Arabic and Islamic studies academies: subscriptions, scheduling, attendance, family invoices, teacher payroll, progress tracking and four role-based portals in one platform.",
"summary_ar": "إتقان تيوتر نظام لإدارة الأكاديميات بنته إتقان لأكاديميات القرآن والعربية والدراسات الإسلامية أونلاين: الاشتراكات والجدولة والحضور وفواتير العائلات ورواتب المعلمين ومتابعة التقدم، مع أربع بوابات بصلاحيات منفصلة في منصة واحدة.",
"description": L([
 "Subscriptions that generate recurring sessions on the academy's clock, with postponements, make-ups and trial lessons",
 "Student and teacher attendance for every session, an activity log of every change, and absence alerts to parents",
 "Family invoices issued with each subscription, online payment through Stripe and PayPal, student wallets and payment codes",
 "Teacher payroll built from the sessions each teacher taught, with hourly or fixed salaries, bonuses and deductions",
 "Levels linked to surahs and verse ranges across all 114 surahs, homework, monthly reports and verifiable certificates",
 "Finance reports for expenses, donations and monthly net profit, with data export",
 "Four portals (office, teacher, parent and student) with roles and fine-grained permissions",
 "Alerts in-app, by email, on WhatsApp and as device push notifications, plus internal chat and broadcasts",
 "Zoom or Jitsi lesson links created automatically for every session",
 "A bilingual public website for every academy, and an app that installs on phones and computers without an app store",
]),
"description_ar": L([
 "اشتراكات تولّد الحصص المتكررة بتوقيت الأكاديمية، مع التأجيل وحصص التعويض والحصص التجريبية",
 "حضور الطلاب والمعلمين في كل حصة، وسجل لكل تعديل، وتنبيه لولي الأمر عند الغياب",
 "فاتورة العائلة تصدر مع الاشتراك، ودفع أونلاين عبر Stripe وPayPal، ومحافظ للطلاب وأكواد دفع",
 "رواتب المعلمين محسوبة من الحصص التي درّسها كل معلم، بأجر بالساعة أو راتب ثابت، مع المكافآت والخصومات",
 "مستويات مرتبطة بالسور ونطاقات الآيات عبر السور الـ114 كلها، وواجبات وتقارير شهرية وشهادات يمكن التحقق منها",
 "تقارير مالية للمصروفات والتبرعات وصافي الربح الشهري، مع تصدير البيانات",
 "أربع بوابات (الإدارة والمعلم وولي الأمر والطالب) بأدوار وصلاحيات دقيقة",
 "تنبيهات داخل التطبيق وعلى البريد وواتساب وإشعارات الجهاز، مع محادثة داخلية ورسائل جماعية",
 "روابط حصص Zoom أو Jitsi تُنشأ تلقائياً لكل حصة",
 "موقع عام ثنائي اللغة لكل أكاديمية، وتطبيق يُثبَّت على الجوال والكمبيوتر من غير متجر تطبيقات",
]),
"challenge": "An online Quran academy runs on many moving parts: students in different time zones, teachers paid by the session, live lessons, family payments and parents who want to see progress.\n\nAs the academy grows, keeping all of it in WhatsApp chats and spreadsheets stops working. Timetables break with every postponement, attendance gets lost in chats, invoices are issued and chased by hand, payroll is worked out on a calculator at the end of the month, and a student's progress lives only in the teacher's head.",
"challenge_ar": "الأكاديمية القرآنية الأونلاين فيها أجزاء كثيرة تتحرك معاً: طلاب في مناطق زمنية مختلفة، ومعلمون يُحاسَبون بالحصة، وحصص مباشرة، ومدفوعات عائلات، وأولياء أمور يريدون متابعة التقدم.\n\nومع نمو الأكاديمية لا تعود محادثات واتساب وجداول البيانات كافية. الجدول يتعطل مع كل تأجيل، والحضور يضيع في المحادثات، والفواتير تُصدر وتُتابع يدوياً، والرواتب تُحسب بالآلة الحاسبة آخر الشهر، وتقدم الطالب يبقى في ذاكرة المعلم وحده.",
"solution": "Etqan Tutor is an academy management system built by ETQAN that runs a whole online school in one platform. One student subscription drives everything else: it generates the coming sessions, issues the family invoice, sets up attendance and parent alerts, and feeds the teacher's payroll.\n\nEach role sees only what is theirs. The office manages subscriptions, invoices, finance, payroll and monthly reports. Teachers see today's sessions with the lesson link, record attendance and homework, and confirm their payslips. Parents follow their children's sessions, progress, invoices and alerts. Students join lessons in one tap and see their homework, progress and certificates.\n\nProgress is tracked surah by surah and verse by verse, so parents see exactly what was memorised. The office writes each monthly report, and can start from an AI draft. The platform works in Arabic and English, with optional Spanish, and each academy switches on only the modules it needs. Qalamy Academy runs on Etqan Tutor.",
"solution_ar": "إتقان تيوتر نظام لإدارة الأكاديميات بنته إتقان، ويدير مدرسة أونلاين كاملة من منصة واحدة. اشتراك الطالب هو نقطة البداية لكل شيء: يولّد الحصص القادمة، ويُصدر فاتورة العائلة، ويجهّز الحضور وتنبيهات ولي الأمر، ويدخل في حساب راتب المعلم.\n\nكل دور يرى ما يخصه فقط. الإدارة تتابع الاشتراكات والفواتير والمالية والرواتب والتقارير الشهرية. المعلم يرى حصص اليوم برابط الحصة، ويسجل الحضور والواجبات، ويؤكد استلام راتبه. ولي الأمر يتابع حصص أبنائه وتقدمهم وفواتيرهم والتنبيهات. والطالب يدخل الحصة بضغطة واحدة ويرى واجباته وتقدمه وشهاداته.\n\nالتقدم يُتابع سورةً سورة وآيةً آية، فيعرف ولي الأمر بالضبط ما حفظه ابنه. الإدارة تكتب التقرير الشهري، ويمكنها أن تبدأ من مسودة بالذكاء الاصطناعي. المنصة تعمل بالعربية والإنجليزية مع الإسبانية اختيارياً، وكل أكاديمية تفعّل الوحدات التي تحتاجها فقط. وتعمل أكاديمية قلمي على إتقان تيوتر.",
"architecture": "Etqan Tutor is a multi-tenant platform built on Next.js and Django with PostgreSQL. Every academy runs in its own database schema, isolated from every other academy, on its own address, and can connect its own domain.\n\nEvery session is stored in one standard time and shown in the academy's time zone, so teachers, students and parents in different countries each get reminders in their own time and language. Sign-in supports two-factor authentication, password recovery and Sign in with Google, and permissions are set per role: admins, staff, teachers and supervisors.\n\nIntegrations: Stripe and PayPal for payments, Zoom or Jitsi for lesson links, WhatsApp and email for notifications, and push notifications through the installable web app (PWA) on Android, iOS and desktop.",
"architecture_ar": "إتقان تيوتر منصة متعددة المستأجرين مبنية بـ Next.js وDjango مع PostgreSQL. كل أكاديمية تعمل في مخطط قاعدة بيانات خاص بها ومعزول عن باقي الأكاديميات، وعلى عنوان خاص بها، ويمكنها ربط نطاقها الخاص.\n\nكل حصة تُحفظ بتوقيت قياسي واحد وتظهر بتوقيت الأكاديمية، فيصل التذكير للمعلم والطالب وولي الأمر في بلاد مختلفة بتوقيت كل منهم ولغته. تسجيل الدخول يدعم التحقق بخطوتين واستعادة كلمة المرور والدخول بحساب Google، والصلاحيات تُحدد حسب الدور: المديرون والموظفون والمعلمون والمشرفون.\n\nالتكاملات: Stripe وPayPal للدفع، وZoom أو Jitsi لروابط الحصص، وواتساب والبريد للتنبيهات، وإشعارات الجهاز عبر تطبيق ويب قابل للتثبيت (PWA) على Android وiOS والكمبيوتر.",
"tech_stack_ar": ["Next.js", "Django", "PostgreSQL", "Stripe", "PayPal", "PWA"],
"contribution_ar": "منتج من إتقان، أسّسه وبناه مؤسس إتقان باستخدام Next.js وDjango: كل حصة مرتبطة بسورة ونطاق آيات عبر السور الـ114 كلها، وقاعدة بيانات مستقلة لكل أكاديمية.",
"meta_title": "Etqan Tutor: Online Quran Academy Management System",
"meta_description": "Academy management system for online Quran academies: subscriptions, sessions, attendance, family invoices, teacher payroll and four portals in one platform.",
}

# ---------------------------------------------------------------- qalamy-academy (ownership: etqan, runs on Tutor)
P["qalamy-academy"] = {
"title_ar": "أكاديمية قلمي",
"summary": "Qalamy Academy is an online Quran and Arabic academy for children and adults that runs on Etqan Tutor, the academy management system built by ETQAN, with its own bilingual website, student accounts and trial-lesson requests.",
"summary_ar": "أكاديمية قلمي أكاديمية أونلاين للقرآن واللغة العربية للأطفال والكبار، تعمل على إتقان تيوتر، نظام إدارة الأكاديميات الذي بنته إتقان، بموقع خاص ثنائي اللغة وحسابات للطلاب وطلبات للحصة التجريبية.",
"description": L([
 "The academy's own bilingual website on Etqan Tutor, with articles, FAQs and a Ramadan programme page",
 "A trial-lesson request form that sends every request to the academy team",
 "Student sign-up and sign-in on the academy's own address",
 "Live one-to-one lessons in tajweed, Quran memorisation and Arabic, from age five",
 "Choice of a male or female teacher, at times that suit the student",
 "Recorded courses and consultations alongside live lessons",
]),
"description_ar": L([
 "موقع خاص بالأكاديمية ثنائي اللغة على إتقان تيوتر، فيه مقالات وأسئلة شائعة وصفحة لبرنامج رمضان",
 "نموذج لطلب الحصة التجريبية يوصل كل طلب لفريق الأكاديمية",
 "إنشاء حساب وتسجيل دخول للطلاب على عنوان الأكاديمية الخاص",
 "حصص مباشرة فردية في التجويد وحفظ القرآن والعربية، من عمر خمس سنوات",
 "اختيار معلم أو معلمة، في الأوقات المناسبة للطالب",
 "دورات مسجلة واستشارات بجانب الحصص المباشرة",
]),
"challenge": "Families want their children, and themselves, to learn the Quran and Arabic with a dedicated teacher at times that fit their week.\n\nThe academy behind that needs two things at once: a public website that explains its programmes and brings in trial-lesson requests, and a system that runs students, teachers and sessions once they join.",
"challenge_ar": "تريد العائلات أن يتعلم أبناؤها، وأن يتعلموا هم أيضاً، القرآن والعربية مع معلم مخصص وفي أوقات تناسب أسبوعهم.\n\nوالأكاديمية التي تقدم ذلك تحتاج شيئين معاً: موقعاً عاماً يشرح برامجها ويجلب طلبات الحصة التجريبية، ونظاماً يدير الطلاب والمعلمين والحصص بعد التسجيل.",
"solution": "Qalamy Academy runs on Etqan Tutor: live one-to-one lessons in tajweed, Quran memorisation and Arabic for children from age five and for adults, with a male or female teacher at a time the student picks.\n\nThe academy's bilingual website, with its articles, FAQs and intensive Ramadan programme of daily lessons after Taraweeh, sits on its own address on the platform. Students create an account and sign in there, and every trial-lesson request goes straight to the academy team, who reply within one working day.\n\nBehind the website, Etqan Tutor provides the modules an academy switches on as it needs them: subscriptions that generate sessions, attendance, family invoices, teacher payroll and parent and student portals.",
"solution_ar": "تعمل أكاديمية قلمي على إتقان تيوتر: حصص مباشرة فردية في التجويد وحفظ القرآن والعربية للأطفال من عمر خمس سنوات وللكبار، مع معلم أو معلمة في الوقت الذي يختاره الطالب.\n\nموقع الأكاديمية ثنائي اللغة، بمقالاته وأسئلته الشائعة وبرنامج رمضان المكثف بحصص يومية بعد التراويح، موجود على عنوانها الخاص داخل المنصة. ينشئ الطالب حسابه ويسجل دخوله من هناك، وكل طلب حصة تجريبية يصل مباشرة لفريق الأكاديمية الذي يرد خلال يوم عمل واحد.\n\nوخلف الموقع يوفر إتقان تيوتر الوحدات التي تفعّلها الأكاديمية حسب حاجتها: اشتراكات تولّد الحصص، والحضور، وفواتير العائلات، ورواتب المعلمين، وبوابات لولي الأمر والطالب.",
"architecture": "Qalamy is one academy on the multi-tenant Etqan Tutor platform: it has its own address (qalami.tutor.etqanpp.com), its own isolated database schema, and the platform's bilingual academy website with its own name and content.\n\nThe website, the trial-lesson form and student accounts all run on the same Etqan Tutor codebase on Next.js and Django that serves every academy on the platform.",
"architecture_ar": "قلمي أكاديمية واحدة على منصة إتقان تيوتر متعددة المستأجرين: لها عنوانها الخاص (qalami.tutor.etqanpp.com)، ومخطط قاعدة بيانات خاص بها ومعزول، وموقع الأكاديمية ثنائي اللغة الذي توفره المنصة باسمها ومحتواها.\n\nالموقع ونموذج الحصة التجريبية وحسابات الطلاب كلها تعمل على نفس كود إتقان تيوتر المبني بـ Next.js وDjango، والذي يخدم كل الأكاديميات على المنصة.",
"tech_stack_ar": ["Etqan Tutor", "Next.js", "Django"],
"contribution_ar": "تعمل على إتقان تيوتر، منصة الأكاديميات التي بنتها إتقان، بالعربية والإنجليزية.",
"meta_title": "Qalamy Academy: Online Quran School Running on Etqan Tutor",
"meta_description": "Qalamy is an online Quran and Arabic academy running on Etqan Tutor: its own bilingual site, student accounts, trial-lesson requests and live 1:1 lessons.",
}

# ---------------------------------------------------------------- original-software (ownership: etqan)
P["original-software"] = {
"title_ar": "أوريجينال سوفتوير",
"summary": "Original Software is an Arabic-first online store and admin dashboard, designed and built by ETQAN, that sells genuine software licences from more than twenty software companies to individuals, companies, banks and government bodies in Iraq.",
"summary_ar": "أوريجينال سوفتوير متجر إلكتروني بالعربية أولاً مع لوحة إدارة، صمّمته إتقان وبنته، يبيع تراخيص برمجيات أصلية من أكثر من عشرين شركة برمجيات للأفراد والشركات والبنوك والجهات الحكومية في العراق.",
"description": L([
 "Arabic-first storefront, right to left, with English and Kurdish, in a premium dark-and-gold identity",
 "Product catalogue of licences from more than twenty software companies, with offers, wishlist and cart",
 "Local payment with Zain Cash and FIB, plus Visa and Mastercard",
 "Digital delivery in three steps: buy, receive the original licence code, download and activate",
 "A full admin dashboard that runs the store",
]),
"description_ar": L([
 "واجهة متجر بالعربية أولاً من اليمين لليسار، مع الإنجليزية والكردية، بهوية فاخرة بالأسود والذهبي",
 "كتالوج تراخيص من أكثر من عشرين شركة برمجيات، مع العروض وقائمة الأمنيات وسلة المشتريات",
 "دفع محلي عبر زين كاش وFIB، إضافة إلى فيزا وماستركارد",
 "تسليم رقمي في ثلاث خطوات: الشراء، واستلام كود الترخيص الأصلي، ثم التنزيل والتفعيل",
 "لوحة إدارة متكاملة تدير المتجر",
]),
"challenge": "Individuals, companies, banks and government departments in Iraq need genuine software licences they can pay for locally and receive straight away.\n\nThe store had to make that as simple as any online purchase, in three languages with Arabic first, and give the business one place to run its catalogue, offers and orders.",
"challenge_ar": "يحتاج الأفراد والشركات والبنوك والجهات الحكومية في العراق إلى تراخيص برمجيات أصلية يدفعون ثمنها محلياً ويستلمونها فوراً.\n\nوكان على المتجر أن يجعل ذلك سهلاً مثل أي شراء أونلاين، بثلاث لغات والعربية أولاً، وأن يمنح النشاط التجاري مكاناً واحداً لإدارة الكتالوج والعروض والطلبات.",
"solution": "Original Software is an online store for genuine software licences in Iraq and the region, designed and built by ETQAN: Arabic first, with English and Kurdish, secure checkout and digital delivery, all run from a full admin dashboard.\n\nLicences come from more than twenty software companies. Customers browse the catalogue and offers, save items to a wishlist, pay locally with Zain Cash or FIB or by Visa or Mastercard, then activate with the original licence code and download from the official site.",
"solution_ar": "أوريجينال سوفتوير متجر إلكتروني لتراخيص البرمجيات الأصلية في العراق والمنطقة، صمّمته إتقان وبنته: بالعربية أولاً مع الإنجليزية والكردية، ودفع آمن وتسليم رقمي، وكل ذلك يُدار من لوحة إدارة متكاملة.\n\nالتراخيص من أكثر من عشرين شركة برمجيات. يتصفح العميل الكتالوج والعروض، ويحفظ ما يريده في قائمة الأمنيات، ويدفع محلياً عبر زين كاش أو FIB أو بفيزا أو ماستركارد، ثم يفعّل البرنامج بكود الترخيص الأصلي ويحمّله من الموقع الرسمي.",
"architecture": "The project has two sides: a customer storefront and an admin dashboard. The storefront serves three languages, Arabic first with English and Kurdish, with a right-to-left layout for Arabic.\n\nCheckout connects local payment through Zain Cash and FIB with card payment through Visa and Mastercard, and each completed order delivers the original licence code digitally, with no shipping step.",
"architecture_ar": "المشروع له جانبان: واجهة متجر للعملاء ولوحة إدارة. واجهة المتجر تخدم ثلاث لغات، العربية أولاً مع الإنجليزية والكردية، بتصميم من اليمين لليسار للعربية.\n\nصفحة الدفع تربط الدفع المحلي عبر زين كاش وFIB مع الدفع بالبطاقات عبر فيزا وماستركارد، وكل طلب مكتمل يسلّم كود الترخيص الأصلي رقمياً من غير أي شحن.",
"tech_stack_ar": ["تصميم UI/UX", "تطوير ويب", "تجارة إلكترونية"],
"contribution": "Designed and fully developed by ETQAN: UX and UI built on the brand identity, the Arabic storefront, the catalogue, offers, wishlist and cart, and the buy, download and activate journey.",
"contribution_ar": "صمّمته إتقان وطوّرته بالكامل: تجربة وواجهة مستخدم مبنية على الهوية، وواجهة المتجر العربية، والكتالوج والعروض وقائمة الأمنيات والسلة، ورحلة الشراء والتنزيل والتفعيل.",
"meta_title": "Original Software: Arabic Store for Genuine Licences",
"meta_description": "Arabic-first online store for genuine software licences in Iraq, built by ETQAN: local payment with Zain Cash and FIB, digital delivery and an admin dashboard.",
}

# ---------------------------------------------------------------- tazakka (ownership: team, before ETQAN)
P["tazakka"] = {
"title_ar": "تزكّى",
"summary": "Tazakka is an Islamic mobile app that helps people wake up for Fajr and keep every prayer on time, with reminders, prayer streaks, motivational content and step counting, built in React Native by ETQAN's founder before ETQAN was founded.",
"summary_ar": "تزكّى تطبيق إسلامي للجوال يساعد على الاستيقاظ لصلاة الفجر والمحافظة على كل صلاة في وقتها، بالتذكيرات وسلاسل الالتزام والمحتوى التحفيزي وعدّاد الخطوات، بناه مؤسس إتقان بـ React Native قبل تأسيس الشركة.",
"description": L([
 "Prayer times from the user's local time, with a live countdown to the next prayer",
 "A Fajr alarm and prayer reminders through push notifications",
 "A score and streak for every prayer, from 7 days to a year, and a prayer-by-prayer history grid",
 "Motivational content and interactive worship challenges",
 "Step counting",
 "Arabic and English interface, with deep links into app content",
 "Fast local storage with MMKV and smooth Reanimated animations",
]),
"description_ar": L([
 "مواقيت الصلاة حسب توقيت المستخدم المحلي، مع عدّاد تنازلي للصلاة القادمة",
 "منبّه للفجر وتذكيرات بالصلوات عبر الإشعارات",
 "نقاط وسلسلة التزام لكل صلاة من 7 أيام حتى سنة، وجدول تاريخي لكل صلاة",
 "محتوى تحفيزي وتحديات تفاعلية للعبادة",
 "عدّاد الخطوات",
 "واجهة بالعربية والإنجليزية، مع روابط عميقة إلى محتوى التطبيق",
 "تخزين محلي سريع بـ MMKV وحركات انسيابية بـ Reanimated",
]),
"challenge": "Waking up for Fajr and keeping every prayer on time is hard to sustain day after day.\n\nAn app that helps with a daily habit has to earn its place on the phone: reminders that arrive on time, a clear picture of progress, and an app that opens fast and feels smooth every day, in Arabic and English.",
"challenge_ar": "الاستيقاظ لصلاة الفجر والمحافظة على كل صلاة في وقتها أمر صعب الاستمرار عليه يوماً بعد يوم.\n\nوالتطبيق الذي يساعد على عادة يومية لا بد أن يستحق مكانه على الجوال: تذكيرات تصل في وقتها، وصورة واضحة للتقدم، وتطبيق يفتح بسرعة ويعمل بسلاسة كل يوم، بالعربية والإنجليزية.",
"solution": "Tazakka is an Islamic companion app built in React Native: prayer times from your local time with a live countdown to the next prayer, a Fajr alarm and prayer reminders, and a score and streak for every prayer, from 7 days to a year.\n\nA prayer-by-prayer history grid shows consistency over time, alongside motivational content, worship challenges and step counting. It is on Google Play as \u201cTazakka: Fajr Alarm & Prayers\u201d, in Arabic and English.",
"solution_ar": "تزكّى تطبيق إسلامي مبني بـ React Native: مواقيت الصلاة حسب توقيتك المحلي مع عدّاد تنازلي للصلاة القادمة، ومنبّه للفجر وتذكيرات بالصلوات، ونقاط وسلسلة التزام لكل صلاة من 7 أيام حتى سنة كاملة.\n\nجدول تاريخي لكل صلاة يوضح الالتزام مع الوقت، ومعه محتوى تحفيزي وتحديات للعبادة وعدّاد خطوات. التطبيق متاح على Google Play باسم \u201cTazakka: Fajr Alarm & Prayers\u201d بالعربية والإنجليزية.",
"architecture": "Tazakka is a React Native app. Data fetching and caching run on SWR, local data is kept in MMKV for fast reads, and animations run on Reanimated.\n\nPush notifications deliver the Fajr alarm and prayer reminders, i18n handles the Arabic and English interface, and deep linking opens users straight into app content.",
"architecture_ar": "تزكّى تطبيق مبني بـ React Native. جلب البيانات وتخزينها المؤقت يعمل بـ SWR، والبيانات المحلية محفوظة في MMKV لقراءة سريعة، والحركات تعمل بـ Reanimated.\n\nالإشعارات توصل منبّه الفجر وتذكيرات الصلاة، وi18n يدير الواجهة بالعربية والإنجليزية، والروابط العميقة تفتح محتوى التطبيق مباشرة.",
"results_ar": [
 {"value": "+100K", "label": "تنزيل", "source": "صفحة التطبيق على Google Play"},
 {"value": "+60,000", "label": "مستخدم نشط", "source": "Google Play Console"},
],
"tech_stack_ar": ["React Native", "SWR", "Reanimated", "MMKV", "i18n", "Push Notifications"],
"contribution_ar": "بناه مؤسس إتقان بصفته مهندس React Native قبل تأسيس الشركة: بنية التطبيق وتحسين الأداء والحركات الانسيابية ودعم تعدد اللغات والإشعارات والتخزين المحلي والروابط العميقة وجلب البيانات وإدارة الحالة.",
"meta_title": "Tazakka: Fajr Alarm and Prayer App Built in React Native",
"meta_description": "Tazakka is a React Native prayer app with a Fajr alarm, reminders and prayer streaks, built by ETQAN's founder before ETQAN. 100K+ downloads on Google Play.",
}

# ---------------------------------------------------------------- hawadeet (ownership: team, before ETQAN)
P["hawadeet"] = {
"title_ar": "حواديت",
"summary": "Hawadeet is a social mobile app where Arabic speakers write stories together, one part each, built in React Native and Expo by ETQAN's founder before ETQAN was founded, and published by TechYAM on the App Store and Google Play.",
"summary_ar": "حواديت تطبيق اجتماعي للجوال يكتب فيه المتحدثون بالعربية الحكايات معاً، كل واحد جزءاً، بناه مؤسس إتقان بـ React Native وExpo قبل تأسيس الشركة، ونشرته TechYAM على App Store وGoogle Play.",
"description": L([
 "Collaborative stories: start a story and let others write the next part",
 "Feed with posts, likes, comments and shares, plus chat",
 "Media upload with lighter, smoother media loading",
 "Deep links into posts and profiles",
 "iOS and Android from one codebase",
 "Performance-tuned lists and data fetching with React Query",
]),
"description_ar": L([
 "حكايات مشتركة: ابدأ حكاية واترك غيرك يكتب الجزء التالي",
 "خلاصة بالمنشورات والإعجابات والتعليقات والمشاركات، مع المحادثات",
 "رفع الوسائط مع تحميل أخف وأكثر سلاسة",
 "روابط عميقة إلى المنشورات والملفات الشخصية",
 "iOS وAndroid من قاعدة برمجية واحدة",
 "قوائم محسّنة الأداء وجلب بيانات بـ React Query",
]),
"challenge": "Storytelling is usually a solo act. Hawadeet makes it a shared one for Arabic speakers.\n\nA social app built around shared stories needs a feed that stays fast as content grows, media that loads without stalling, and links that open a story or a profile directly, on both iOS and Android.",
"challenge_ar": "كتابة الحكايات عادةً عمل فردي، وحواديت تجعلها عملاً مشتركاً للمتحدثين بالعربية.\n\nوالتطبيق الاجتماعي القائم على الحكايات المشتركة يحتاج خلاصة تبقى سريعة مع زيادة المحتوى، ووسائط تُحمّل من غير توقف، وروابط تفتح الحكاية أو الملف الشخصي مباشرة، على iOS وAndroid معاً.",
"solution": "Hawadeet is a social app where Arabic speakers write stories together, one segment each: start a story and let others add the next part, with likes, comments and chat.\n\nIt was built in React Native and Expo with React Query, deep linking and lighter media loading, and is published by TechYAM on the App Store (iPhone, iPad and Apple-silicon Macs, iOS 15.1 or later) and on Google Play.",
"solution_ar": "حواديت تطبيق اجتماعي يكتب فيه المتحدثون بالعربية الحكايات معاً، كل واحد جزءاً: ابدأ حكاية واترك غيرك يكمل الجزء التالي، مع الإعجابات والتعليقات والمحادثات.\n\nمبني بـ React Native وExpo مع React Query والروابط العميقة وتحميل أخف للوسائط، ومنشور بواسطة TechYAM على App Store (آيفون وآيباد وأجهزة ماك بمعالجات Apple، بنظام iOS 15.1 أو أحدث) وعلى Google Play.",
"architecture": "One React Native codebase, built and shipped with Expo, runs on iOS and Android. React Query handles data fetching and caching for the feed, posts and comments, and lists are tuned for performance.\n\nDeep linking opens posts and profiles directly, and media handling is tuned for lighter loading.",
"architecture_ar": "قاعدة برمجية واحدة بـ React Native، تُبنى وتُنشر عبر Expo، وتعمل على iOS وAndroid. React Query يدير جلب البيانات وتخزينها المؤقت للخلاصة والمنشورات والتعليقات، والقوائم محسّنة الأداء.\n\nالروابط العميقة تفتح المنشورات والملفات الشخصية مباشرة، والتعامل مع الوسائط مضبوط لتحميل أخف.",
"tech_stack_ar": ["React Native", "Expo", "React Query", "Deep Linking"],
"contribution_ar": "بناه مؤسس إتقان بصفته مهندس React Native قبل تأسيس الشركة: تطوير متعدد المنصات باستخدام Expo، وجلب البيانات بـ React Query، والروابط العميقة، والتعامل مع الوسائط، وتحسين الأداء على iOS وAndroid.",
"meta_title": "Hawadeet: Arabic Story-Writing Social App in React Native",
"meta_description": "Hawadeet is a social app where Arabic speakers write stories together, built in React Native and Expo by ETQAN's founder before ETQAN, on iOS and Android.",
}

# ---------------------------------------------------------------- teslla-study (ownership: team, "Built by ETQAN's founder")
P["teslla-study"] = {
"title_ar": "تسلا ستادي",
"summary": "Teslla Study is a bilingual Arabic and English website that guides Arab students applying to universities in Türkiye, from shortlist to visa; ETQAN's founder built the site and its free consultation form.",
"summary_ar": "تسلا ستادي موقع ثنائي اللغة بالعربية والإنجليزية يرشد الطلاب العرب في التقديم على الجامعات في تركيا، من اختيار الجامعة حتى التأشيرة، وبنى مؤسس إتقان الموقع ونموذج الاستشارة المجانية.",
"description": L([
 "Arabic (right to left) and English (left to right) from one site",
 "Five steps: choose, documents, apply, accept, arrive",
 "Certificate review, translations and attestations",
 "Guidance on visas, residence permits and housing",
 "Five partner universities in Istanbul",
 "A free consultation form in Arabic, with consultation on WhatsApp",
]),
"description_ar": L([
 "العربية من اليمين لليسار والإنجليزية من اليسار لليمين في موقع واحد",
 "خمس خطوات: الاختيار، الأوراق، التقديم، القبول، الوصول",
 "مراجعة الشهادات والترجمة والتصديقات",
 "إرشاد في التأشيرة والإقامة والسكن",
 "خمس جامعات شريكة في إسطنبول",
 "نموذج استشارة مجانية بالعربية، مع استشارة على واتساب",
]),
"challenge": "Studying in Türkiye from abroad means shortlists, applications and a visa.\n\nThe site had to explain that whole path clearly to Arab students in two languages and turn interest into consultation requests that the Teslla Study team can follow up.",
"challenge_ar": "الدراسة في تركيا من الخارج تعني اختيار الجامعات، والتقديم، والتأشيرة.\n\nوكان على الموقع أن يشرح هذا الطريق كله بوضوح للطلاب العرب بلغتين، وأن يحوّل الاهتمام إلى طلبات استشارة يتابعها فريق تسلا ستادي.",
"architecture": "One site serves both directions: Arabic right to left and English left to right, with the same pages and steps in each language.\n\nThe consultation form is the main path from a visitor to the Teslla Study team, with WhatsApp as the channel for the free consultation in Arabic.",
"architecture_ar": "موقع واحد يخدم الاتجاهين: العربية من اليمين لليسار والإنجليزية من اليسار لليمين، بنفس الصفحات والخطوات في كل لغة.\n\nنموذج الاستشارة هو الطريق الأساسي من الزائر إلى فريق تسلا ستادي، وواتساب هو قناة الاستشارة المجانية بالعربية.",
"tech_stack_ar": ["العربية RTL", "الإنجليزية LTR"],
"contribution_ar": "بناه مؤسس إتقان: الموقع ثنائي اللغة من اليمين لليسار ومن اليسار لليمين، مع نموذج الاستشارة.",
"meta_title": "Teslla Study: Bilingual Site for Studying in Türkiye",
"meta_description": "Teslla Study is a bilingual Arabic and English site guiding Arab students to universities in Türkiye in five steps, with a free consultation form in Arabic.",
}

# ---------------------------------------------------------------- agentopia (ownership: team, "Built by ETQAN's founder"; AI product)
P["agentopia"] = {
"title_ar": "أجنتوبيا",
"summary": "Agentopia is a web app that runs AI coding agents as a team: hire AI employees from six role templates, hand the AI manager a task and approve risky actions before they run. ETQAN's founder built it on Next.js with a local runner.",
"summary_ar": "أجنتوبيا تطبيق ويب يدير وكلاء البرمجة بالذكاء الاصطناعي كفريق عمل: وظّف موظفين من ستة قوالب أدوار، وسلّم المدير مهمة، ووافق على الإجراءات الحساسة قبل تنفيذها. بناه مؤسس إتقان بـ Next.js مع مشغّل محلي.",
"description": L([
 "Six role templates: manager, frontend, backend, UI/UX, QA and research",
 "An editable eleven-field prompt for every AI employee, versioned with rollback",
 "The AI manager plans the work and hands subtasks to specialists",
 "Shell commands, network access and file edits wait for approval",
 "A live office view of who is working, waiting or blocked",
 "Runs on the user's own Claude Code or OpenAI Codex sign-in, with no tokens stored",
]),
"description_ar": L([
 "ستة قوالب أدوار: مدير، فرونت إند، باك إند، UI/UX، اختبار، وبحث",
 "تعليمات قابلة للتعديل من أحد عشر حقلاً لكل موظف، بإصدارات وإمكانية الرجوع",
 "المدير يخطط للعمل ويوزّع المهام الفرعية على المتخصصين",
 "أوامر الطرفية والوصول للشبكة وتعديل الملفات تنتظر الموافقة",
 "مكتب حي يوضح من يعمل ومن ينتظر ومن متوقف",
 "يعمل بحساب المستخدم في Claude Code أو OpenAI Codex، من غير تخزين أي بيانات دخول",
]),
"challenge": "AI agents are easy to start and hard to keep track of.\n\nOnce several agents work on the same project, someone needs to see who is doing what, control what each agent is allowed to run, and review the work before it counts.",
"challenge_ar": "تشغيل وكلاء الذكاء الاصطناعي سهل، لكن متابعتهم صعبة.\n\nوحين يعمل أكثر من وكيل على نفس المشروع، لا بد أن يرى أحد من يفعل ماذا، وأن يتحكم فيما يُسمح لكل وكيل بتنفيذه، وأن يراجع الشغل قبل اعتماده.",
"architecture": "Agentopia is a Next.js web app plus a local runner on the user's computer. The runner works through the user's own Claude Code or OpenAI Codex CLI sign-in, so tokens are never stored by the app.\n\nAn approval gate sits between agents and risky actions: shell commands, network access and file edits wait until the user approves them. Prompts are versioned, so any change can be rolled back.",
"architecture_ar": "أجنتوبيا تطبيق ويب بـ Next.js مع مشغّل محلي على جهاز المستخدم. المشغّل يعمل من خلال حساب المستخدم في Claude Code أو OpenAI Codex CLI، فلا يخزّن التطبيق أي بيانات دخول.\n\nبين الوكلاء والإجراءات الحساسة توجد خطوة موافقة: أوامر الطرفية والوصول للشبكة وتعديل الملفات تنتظر حتى يوافق المستخدم. والتعليمات لها إصدارات، فيمكن الرجوع عن أي تعديل.",
"tech_stack_ar": ["Next.js", "Claude Code", "OpenAI Codex"],
"contribution_ar": "بناه مؤسس إتقان: تطبيق Next.js مع مشغّل محلي يعمل بحساب Claude Code أو Codex الخاص بالمستخدم دون تخزين بيانات دخوله.",
"meta_title": "Agentopia: Run AI Coding Agents as a Team With Approvals",
"meta_description": "Agentopia runs AI coding agents as a team: six role templates, an AI manager, versioned prompts and approval for risky actions, on your Claude Code or Codex.",
}

# ---------------------------------------------------------------- lmfoundry (ownership: team, founder "worked on" as engineer; AI product)
P["lmfoundry"] = {
"title_ar": "LMFoundry",
"summary": "LMFoundry is an enterprise AI platform for building, fine-tuning and running language models and AI agents in the cloud, on-premise or at the edge, with governance built in. ETQAN's founder worked on the platform as an engineer.",
"summary_ar": "LMFoundry منصة ذكاء اصطناعي للمؤسسات لبناء النماذج اللغوية ووكلاء الذكاء الاصطناعي وضبطها وتشغيلها على السحابة أو داخل الشركة أو على الأطراف، مع حوكمة مدمجة. وشارك فيها مؤسس إتقان كمهندس.",
"description": L([
 "AI Workbench to build, train and refine models",
 "A gallery of pre-built and custom models",
 "Fine-tuning, evaluation and observability in production",
 "AI agents that work together on business tasks",
 "Enterprise knowledge sources with governance built in",
 "Deployment in the cloud, on-premise or at the edge",
]),
"description_ar": L([
 "AI Workbench لبناء النماذج وتدريبها وتحسينها",
 "معرض لنماذج جاهزة ومخصصة",
 "ضبط دقيق وتقييم ومراقبة للنماذج في التشغيل",
 "وكلاء ذكاء اصطناعي يتعاونون في مهام العمل",
 "مصادر معرفة مؤسسية مع حوكمة مدمجة",
 "تشغيل على السحابة أو داخل الشركة أو على الأطراف",
]),
"challenge": "Companies need AI that runs where their data lives, with security and governance built in.\n\nThat means one place to build and tune models, check how they perform once they are in production, and connect them to company knowledge without the data leaving the company's own environment.",
"challenge_ar": "تحتاج الشركات إلى ذكاء اصطناعي يعمل حيث توجد بياناتها، مع أمان وحوكمة مدمجين.\n\nوهذا يعني مكاناً واحداً لبناء النماذج وضبطها، ومتابعة أدائها بعد التشغيل، وربطها بمعرفة الشركة من غير أن تخرج البيانات من بيئة الشركة.",
"architecture": "LMFoundry is designed to be deployed in the cloud, on-premise or at the edge, so models and agents can run inside the company's own environment.\n\nThe platform combines a workbench for building and tuning models, evaluation and observability for models in production, AI agents that work together on business tasks, and enterprise knowledge sources with governance. Its interface is in English and French.",
"architecture_ar": "صُممت LMFoundry لتعمل على السحابة أو داخل الشركة أو على الأطراف، فتعمل النماذج والوكلاء داخل بيئة الشركة نفسها.\n\nتجمع المنصة بين مساحة عمل لبناء النماذج وضبطها، وتقييم ومراقبة للنماذج في التشغيل، ووكلاء يتعاونون في مهام العمل، ومصادر معرفة مؤسسية مع حوكمة. وواجهتها بالإنجليزية والفرنسية.",
"tech_stack_ar": ["LLMs", "AI Agents", "On-premise"],
"contribution_ar": "شارك مؤسس إتقان في المنصة بصفته مهندساً.",
"meta_title": "LMFoundry: Enterprise AI Platform for LLMs and AI Agents",
"meta_description": "LMFoundry: enterprise AI platform to build, fine-tune and run language models and AI agents in the cloud, on-premise or at the edge, with built-in governance.",
}

# ---------------------------------------------------------------- etqan-studio (ownership: etqan)
P["etqan-studio"] = {
"title_ar": "موقع إتقان",
"industry": "Software development · Business systems",
"industry_ar": "تطوير برمجيات · أنظمة إدارة الأعمال",
"summary": "The ETQAN website is the bilingual Arabic and English site of ETQAN (ETQAN++), an Egyptian software company that builds custom business systems, designed and built in-house on Next.js and Django with a custom admin dashboard.",
"summary_ar": "موقع إتقان هو الموقع ثنائي اللغة بالعربية والإنجليزية لشركة إتقان (ETQAN++)، شركة برمجيات مصرية تبني أنظمة إدارة مخصصة للشركات، صمّمته إتقان وبنته بـ Next.js وDjango مع لوحة إدارة مخصصة.",
"description": L([
 "Arabic and English, right to left and left to right",
 "Services, projects, blog and contact, all edited from a custom admin dashboard",
 "On-demand updates: dashboard edits reach the site within seconds",
 "SEO, structured data and accessibility built in",
 "An llms.txt file and IndexNow pings for new and updated articles",
]),
"description_ar": L([
 "العربية والإنجليزية، من اليمين لليسار ومن اليسار لليمين",
 "الخدمات والمشاريع والمدونة والتواصل، وكلها تُعدّل من لوحة إدارة مخصصة",
 "تحديث عند الطلب: تعديلات لوحة الإدارة تظهر على الموقع خلال ثوانٍ",
 "تحسين لمحركات البحث وبيانات منظمة وإتاحة مدمجة",
 "ملف llms.txt وإشعارات IndexNow للمقالات الجديدة والمحدّثة",
]),
"challenge": "A software company's own site has to explain custom business systems clearly, in Arabic and English, to business owners who are not technical.\n\nThe team also has to publish and update services, projects and articles every week without waiting on a developer, while every page stays fast and readable by search engines.",
"challenge_ar": "موقع شركة البرمجيات نفسها لا بد أن يشرح أنظمة الإدارة المخصصة بوضوح، بالعربية والإنجليزية، لأصحاب أعمال ليسوا متخصصين في التقنية.\n\nوالفريق يحتاج أن ينشر ويحدّث الخدمات والمشاريع والمقالات كل أسبوع من غير انتظار مطوّر، مع بقاء كل صفحة سريعة ومقروءة لمحركات البحث.",
"solution": "The ETQAN website is the bilingual site of ETQAN (ETQAN++), a software company founded in Giza, Egypt, that builds custom business systems such as ERP and CRM, integrations, and web and mobile apps. ETQAN designed and built it in-house.\n\nThe team edits every service, project and article from a custom admin dashboard, and changes reach the live site within seconds. Every ETQAN project follows six steps, from discovery to launch, then ongoing support.",
"solution_ar": "موقع إتقان هو الموقع ثنائي اللغة لشركة إتقان (ETQAN++)، شركة برمجيات تأسست في الجيزة بمصر، وتبني أنظمة إدارة مخصصة مثل ERP وCRM، والتكاملات، وتطبيقات الويب والموبايل. صمّمته إتقان وبنته بنفسها.\n\nيعدّل الفريق كل خدمة ومشروع ومقال من لوحة إدارة مخصصة، وتظهر التعديلات على الموقع خلال ثوانٍ. وكل مشروع تنفذه إتقان يمر بست خطوات، من الاكتشاف حتى الإطلاق، ثم دعم مستمر.",
"architecture": "The front end is built in Next.js and Tailwind CSS, on a Django REST back end with PostgreSQL. Pages are rendered ahead of time and refreshed on demand, so a dashboard edit updates the live page within seconds.\n\nEvery page has Arabic and English versions with hreflang links, structured data and accessible markup. The site publishes an llms.txt file and pings IndexNow when blog posts are published or updated.",
"architecture_ar": "الواجهة مبنية بـ Next.js وTailwind CSS، على خلفية Django REST مع PostgreSQL. الصفحات تُجهَّز مسبقاً وتُحدَّث عند الطلب، فأي تعديل في لوحة الإدارة يغيّر الصفحة المنشورة خلال ثوانٍ.\n\nلكل صفحة نسخة عربية وأخرى إنجليزية مع روابط hreflang، وبيانات منظمة، وكود يراعي الإتاحة. والموقع ينشر ملف llms.txt ويرسل إشعار IndexNow عند نشر مقال أو تحديثه.",
"tech_stack_ar": ["Next.js", "Django REST", "PostgreSQL", "Tailwind CSS"],
"contribution_ar": "صمّمته إتقان وبنته: موقع Next.js على خلفية Django، ولوحة إدارة المحتوى التي يستخدمها الفريق لتعديله.",
"meta_title": "Bilingual Arabic-English Website With a Custom Admin CMS",
"meta_description": "ETQAN's own bilingual Arabic and English website, built on Next.js and Django with a custom admin dashboard, instant updates, structured data and accessibility.",
}

ORDER = ["etqan-tutor","qalamy-academy","original-software","tazakka","hawadeet","teslla-study","agentopia","lmfoundry","etqan-studio"]
out = []
for s in ORDER:
    for f, v in P[s].items():
        out.append({"slug": s, "field": f, "value": v})
json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(out), "patches")
