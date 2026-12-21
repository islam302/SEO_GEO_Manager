import os
HERE = os.path.dirname(os.path.abspath(__file__))
# Builds the link-map tables for 13-INTERNAL-LINKING-ARCHITECTURE.md
import collections, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

LIVE = ["website-or-mobile-app-or-custom-software", "build-app-for-gulf-market-saudi-uae-kuwait",
        "erp-crm-system-cost-small-business", "website-development-cost-egypt-gulf",
        "mobile-app-development-cost-egypt-gulf", "arabic-rtl-ux-mistakes", "flutter-vs-react-native",
        "how-to-choose-a-software-development-company", "organize-whatsapp-website-sheet-orders"]
SCHED = ["store-inventory-not-accurate-causes-and-fix"]

# page keys -> (path without locale prefix, exists?)
P = {
 "CS": ("/services/custom-software-development", True),
 "WEB": ("/services/web-development", True),
 "MOB": ("/services/mobile-app-development", True),
 "UX": ("/services/ui-ux-design-branding", True),
 "ERP": ("/services/erp-system-development", False),
 "CRM": ("/services/crm-system-development", False),
 "INT": ("/services/system-integration", False),
 "TUT": ("/services/academy-management-system", False),
 "CALC": ("/tools/project-cost-calculator", True),
 "QUIZ": ("/tools/website-or-app-quiz", True),
 "PTUT": ("/projects/etqan-tutor", True),
 "PQAL": ("/projects/qalamy-academy", True),
 "PTAZ": ("/projects/tazakka", True),
 "PROJ": ("/projects", True),
 "BLOG": ("/blog", True),
 "HOME": ("/", True),
 "CONTACT": ("/contact", True),
}
FALLBACK = {"ERP": "CS", "CRM": "CS", "INT": "CS", "TUT": "PTUT"}

S = {}  # source -> list of (target, ar, en, reason)
def L(src, *rows): S[src] = list(rows)

# ---------- live ----------
L("website-or-mobile-app-or-custom-software",
  ("QUIZ", "اختبار سريع: موقع ولا تطبيق ولا سيستم؟", "a quick website, app or system quiz", "أداة تكمل نفس القرار"),
  ("CS", "سيستم مخصص لإدارة شغل شركتك", "custom software for running your business", "الخيار الثالث في المقال = صفحة الفلوس"),
  ("WEB", "تصميم وبرمجة موقع لشركتك", "website development", "خدمة مباشرة للي اختار موقع"),
  ("MOB", "برمجة تطبيق موبايل", "mobile app development", "خدمة مباشرة للي اختار تطبيق"),
  ("7-signs-your-store-outgrew-spreadsheets", "علامات إن الإكسل مابقاش مكفّي", "signs you have outgrown spreadsheets", "يوجّه القارئ لمسار السيستم (يُضاف بعد نشره)"))
L("build-app-for-gulf-market-saudi-uae-kuwait",
  ("MOB", "تطوير تطبيقات للسوق السعودي والخليجي", "app development for Saudi and Gulf businesses", "صفحة الخدمة الأقرب لنية المقال"),
  ("ksa-e-invoicing-fatoorah-small-business-guide", "الفوترة الإلكترونية (فاتورة) في السعودية", "Saudi e-invoicing (Fatoorah)", "موضوع سعودي فعلي، المقال يذكره بدون تفصيل"),
  ("ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom", "ربط متجر سلة أو زد بالمخزون", "connecting a Salla or Zid store to inventory", "موضوع سعودي فعلي"),
  ("ksa-custom-or-ready-erp-for-small-business-in-saudi", "نظام ERP جاهز ولا مخصص للمنشآت في السعودية", "custom vs ready-made ERP in Saudi Arabia", "يحوّل من التطبيقات لأنظمة الإدارة (التخصص)"),
  ("CALC", "حاسبة تكلفة المشروع (بالريال أو الجنيه)", "project cost calculator (SAR or EGP)", "الحاسبة فيها اختيار السوق والعملة"))
L("erp-crm-system-cost-small-business",
  ("ERP", "تطوير نظام ERP مخصص", "custom ERP development", "الـpillar التجاري لازم يصب في صفحة الخدمة"),
  ("CRM", "نظام CRM مخصص لمتابعة العملاء", "custom CRM development", "نصف المقال عن CRM"),
  ("what-is-erp-simple-explanation", "يعني إيه نظام ERP أصلًا", "what an ERP system is", "تعريف لمن بدأ من التكلفة"),
  ("difference-between-erp-and-crm", "الفرق بين ERP وCRM", "ERP vs CRM", "يحل سؤال «أحتاج أنهي واحد»"),
  ("start-with-one-module-instead-of-a-huge-system", "تبدأ بوحدة واحدة بدل نظام ضخم", "start with one module", "أهم طريقة لتقليل التكلفة"),
  ("ksa-custom-or-ready-erp-for-small-business-in-saudi", "لو منشأتك في السعودية", "if your business is in Saudi Arabia", "يفصل نية السوق السعودي بدل ما المقال يخاطب السوقين"))
L("website-development-cost-egypt-gulf",
  ("WEB", "خدمة تصميم وبرمجة المواقع", "website development service", "صفحة الفلوس"),
  ("CALC", "احسب تكلفة موقعك التقريبية", "estimate your website cost", "أداة تحويل"),
  ("website-or-mobile-app-or-custom-software", "موقع ولا تطبيق ولا سيستم؟", "website, app or custom system?", "قرار قبل التكلفة"),
  ("connect-store-inventory-whatsapp-in-one-system", "ربط المتجر بالمخزون والواتساب", "connecting your store, inventory and WhatsApp", "يحوّل قارئ المتجر الإلكتروني لتخصص إتقان (بعد النشر)"))
L("mobile-app-development-cost-egypt-gulf",
  ("MOB", "خدمة برمجة تطبيقات الموبايل", "mobile app development service", "صفحة الفلوس"),
  ("CALC", "احسب تكلفة تطبيقك التقريبية", "estimate your app cost", "أداة تحويل"),
  ("flutter-vs-react-native", "Flutter ولا React Native", "Flutter vs React Native", "قرار تقني بيأثر على التكلفة"),
  ("build-app-for-gulf-market-saudi-uae-kuwait", "متطلبات التطبيق في السوق الخليجي", "Gulf market requirements", "سياق خليجي للقارئ من الخليج"))
L("arabic-rtl-ux-mistakes",
  ("UX", "تصميم واجهات عربية (UI/UX)", "Arabic UI/UX design", "صفحة الفلوس الوحيدة المناسبة"),
  ("WEB", "برمجة مواقع عربية وثنائية اللغة", "bilingual website development", "خدمة مكمّلة"),
  ("build-app-for-gulf-market-saudi-uae-kuwait", "تطبيقات للسوق الخليجي", "apps for the Gulf market", "نفس الجمهور"))
L("flutter-vs-react-native",
  ("MOB", "برمجة تطبيق موبايل", "mobile app development", "صفحة الفلوس"),
  ("mobile-app-development-cost-egypt-gulf", "تكلفة تطوير تطبيق موبايل", "mobile app development cost", "السؤال اللي بعده عند صاحب القرار"),
  ("PTAZ", "تطبيق تزكّى (React Native)", "the Tazakka app (React Native)", "دليل عملي من خبرة الفريق"))
L("how-to-choose-a-software-development-company",
  ("CS", "برمجة سيستم مخصص لشركتك", "custom software development", "صفحة الفلوس"),
  ("prepare-your-requirements-before-contacting-a-software-company", "إزاي تجهّز متطلباتك قبل ما تكلم شركة", "how to prepare your requirements", "الخطوة التالية في نفس الرحلة (بعد النشر)"),
  ("erp-crm-system-cost-small-business", "تكلفة نظام ERP أو CRM", "ERP or CRM system cost", "يربط قرار الاختيار بالتخصص"),
  ("PROJ", "أعمال إتقان السابقة", "ETQAN's past projects", "دليل خبرة (E-E-A-T)"))
L("organize-whatsapp-website-sheet-orders",
  ("INT", "ربط الواتساب والمتجر بسيستم واحد", "connecting WhatsApp and your store to one system", "صفحة الفلوس للمشكلة دي"),
  ("connect-store-inventory-whatsapp-in-one-system", "ربط المتجر بالمخزون والواتساب", "connect store, inventory and WhatsApp", "الـpillar التجاري (بعد نشره)"),
  ("store-inventory-not-accurate-causes-and-fix", "ليه المخزون مش مظبوط", "why your stock numbers are wrong", "المقال المجدول بكرة"),
  ("whatsapp-order-status-bot-what-it-does-and-its-limits", "بوت حالة الطلب على الواتساب وحدوده", "a WhatsApp order-status bot and its limits", "خطوة أتمتة بعد التنظيم"),
  ("7-signs-your-store-outgrew-spreadsheets", "علامات إن الشيت مابقاش مكفّي", "signs you have outgrown the sheet", "تشخيص مكمّل"))
# ---------- scheduled / drafts ----------
L("store-inventory-not-accurate-causes-and-fix",
  ("ERP", "سيستم إدارة مخزون ومبيعات", "an inventory and sales system", "الحل التجاري"),
  ("organize-whatsapp-website-sheet-orders", "تجميع أوردرات الواتساب والموقع في مكان واحد", "bring WhatsApp and website orders together", "منشور، ونفس الجمهور"),
  ("monthly-stocktake-takes-days-how-to-make-it-easier", "إزاي الجرد ياخد ساعات مش أيام", "make stocktaking faster", "الإجراء بعد الأسباب"),
  ("connect-store-inventory-whatsapp-in-one-system", "ربط المتجر بالمخزون", "connecting your store to inventory", "الـpillar"))
L("connect-store-inventory-whatsapp-in-one-system",
  ("INT", "خدمة ربط المتجر والواتساب بالسيستم", "store and WhatsApp integration service", "صفحة الفلوس"),
  ("ERP", "سيستم مخزون ومبيعات مخصص", "custom inventory and sales system", "الشق الإداري"),
  ("organize-whatsapp-website-sheet-orders", "تنظيم أوردرات الواتساب", "organizing WhatsApp orders", "مقال فرعي"),
  ("store-inventory-not-accurate-causes-and-fix", "أسباب إن المخزون مش مظبوط", "why inventory is inaccurate", "مقال فرعي"),
  ("unify-online-and-branch-sales", "ربط مخزون الفرع بالمتجر الأونلاين", "unifying branch and online stock", "مقال فرعي"),
  ("whatsapp-order-status-bot-what-it-does-and-its-limits", "بوت حالة الطلب", "order-status bot", "مقال فرعي"),
  ("what-is-api-and-system-integration-simple-explanation", "يعني إيه API وربط الأنظمة", "what an API is", "تعريف تقني مبسط"),
  ("ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom", "لو متجرك على سلة أو زد", "if your store runs on Salla or Zid", "توجيه القارئ السعودي"))
L("7-signs-your-store-outgrew-spreadsheets",
  ("ERP", "سيستم لإدارة المتجر بدل الإكسل", "a store management system instead of Excel", "صفحة الفلوس (مؤقتًا CS)"),
  ("connect-store-inventory-whatsapp-in-one-system", "ربط المتجر والمخزون والواتساب", "connect store, inventory and WhatsApp", "الـpillar"),
  ("move-data-from-spreadsheets-to-new-system", "نقل بياناتك من الإكسل للسيستم", "moving your data from Excel", "الخطوة التالية"),
  ("organize-whatsapp-website-sheet-orders", "تجميع الأوردرات من الواتساب والموقع", "collecting orders from WhatsApp and the site", "منشور"))
L("whatsapp-order-status-bot-what-it-does-and-its-limits",
  ("INT", "ربط الواتساب بسيستم الأوردرات", "connecting WhatsApp to your order system", "صفحة الفلوس"),
  ("connect-store-inventory-whatsapp-in-one-system", "ربط المتجر والمخزون والواتساب", "connect store, inventory and WhatsApp", "الـpillar"),
  ("order-tracking-and-returns-management-for-online-stores", "تتبع الطلبات والمرتجعات", "order tracking and returns", "مقال مكمّل"),
  ("ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits", "النسخة الخاصة بمتاجر سلة وزد", "the Salla/Zid version", "يفصل السوقين (بعد النشر)"))
L("whatsapp-customers-getting-lost-follow-up",
  ("CRM", "نظام متابعة عملاء (CRM) مخصص", "a custom CRM", "صفحة الفلوس"),
  ("crm-for-small-service-company", "CRM لشركة خدمات صغيرة", "CRM for a small service company", "الـpillar"),
  ("quotations-sales-follow-up-in-one-system", "متابعة عروض الأسعار", "following up quotations", "مقال فرعي"),
  ("ai-customer-conversation-summary-inside-crm", "تلخيص محادثات العملاء جوه الـCRM", "summarizing customer chats inside the CRM", "الذكاء الاصطناعي كميزة"))
L("what-is-erp-simple-explanation",
  ("ERP", "تطوير نظام ERP مخصص", "custom ERP development", "صفحة الفلوس"),
  ("difference-between-erp-and-crm", "الفرق بين ERP وCRM", "ERP vs CRM", "السؤال التالي"),
  ("erp-crm-system-cost-small-business", "تكلفة نظام ERP", "ERP system cost", "الـpillar التجاري"),
  ("system-permissions-who-sees-what", "صلاحيات المستخدمين في النظام", "user permissions", "تفصيلة داعمة"))
L("difference-between-erp-and-crm",
  ("ERP", "نظام ERP مخصص", "custom ERP", "صفحة فلوس"),
  ("CRM", "نظام CRM مخصص", "custom CRM", "صفحة فلوس"),
  ("what-is-erp-simple-explanation", "شرح مبسط لنظام ERP", "ERP explained simply", "تعريف"),
  ("crm-for-small-service-company", "CRM لشركة خدمات", "CRM for a service company", "pillar الـCRM"),
  ("erp-crm-system-cost-small-business", "تكلفة ERP وCRM", "ERP and CRM cost", "pillar التكلفة"))
L("ksa-custom-or-ready-erp-for-small-business-in-saudi",
  ("ERP", "تطوير نظام ERP مخصص لمنشأتك", "custom ERP development", "صفحة الفلوس"),
  ("ksa-e-invoicing-fatoorah-small-business-guide", "ربط النظام بالفوترة الإلكترونية (فاتورة)", "linking the system to Fatoorah", "فرق سعودي حقيقي"),
  ("ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom", "ربط سلة وزد بالمخزون", "Salla/Zid inventory integration", "فرق سعودي حقيقي"),
  ("erp-crm-system-cost-small-business", "إيش يرفع تكلفة نظام ERP", "what drives ERP cost", "pillar التكلفة"),
  ("build-app-for-gulf-market-saudi-uae-kuwait", "متطلبات السوق الخليجي", "Gulf market requirements", "pillar الخليج"))
L("ksa-build-your-system-step-by-step-one-unit-at-a-time")  # merged, no outbound
L("quotations-sales-follow-up-in-one-system",
  ("CRM", "نظام CRM يتابع عروض الأسعار", "a CRM that tracks quotations", "صفحة الفلوس"),
  ("crm-for-small-service-company", "CRM لشركة خدمات صغيرة", "CRM for a small service company", "الـpillar"),
  ("whatsapp-customers-getting-lost-follow-up", "عملاء الواتساب اللي بيضيعوا", "WhatsApp leads that get lost", "مقال فرعي"))
L("crm-for-small-service-company",
  ("CRM", "تطوير CRM مخصص لشركتك", "custom CRM development", "صفحة الفلوس"),
  ("quotations-sales-follow-up-in-one-system", "متابعة عروض الأسعار", "quotation follow-up", "فرعي"),
  ("whatsapp-customers-getting-lost-follow-up", "متابعة عملاء الواتساب", "WhatsApp customer follow-up", "فرعي"),
  ("scheduling-visits-and-appointments-for-service-company", "جدولة زيارات الفنيين", "scheduling technician visits", "فرعي"),
  ("ai-customer-conversation-summary-inside-crm", "تلخيص المحادثات بالذكاء الاصطناعي", "AI conversation summaries", "فرعي"),
  ("difference-between-erp-and-crm", "الفرق بين CRM وERP", "CRM vs ERP", "توضيح"))
L("academy-schedule-and-classes-management",
  ("TUT", "Etqan Tutor لإدارة السنتر والأكاديمية", "Etqan Tutor academy management", "صفحة الفلوس (مؤقتًا صفحة المشروع)"),
  ("PQAL", "تجربة أكاديمية قلمي", "the Qalamy Academy case", "دليل حقيقي"),
  ("teacher-accounts-and-payouts-for-online-academies", "حساب مستحقات المدرسين", "teacher payouts", "فرعي"),
  ("student-attendance-and-fee-collection-without-paper", "حضور الطلاب وتحصيل المصاريف", "attendance and fee collection", "فرعي"),
  ("academy-subscription-renewal-and-teacher-accounts", "متابعة تجديد الاشتراكات", "subscription renewals", "فرعي"))
L("teacher-accounts-and-payouts-for-online-academies",
  ("TUT", "برنامج إدارة الأكاديمية Etqan Tutor", "Etqan Tutor", "صفحة الفلوس"),
  ("academy-schedule-and-classes-management", "تنظيم جدول الحصص والمجموعات", "class scheduling", "الـpillar"),
  ("academy-subscription-renewal-and-teacher-accounts", "تجديد اشتراكات الطلاب", "student renewals", "مكمّل"))
L("academy-subscription-renewal-and-teacher-accounts",
  ("TUT", "متابعة الاشتراكات في Etqan Tutor", "renewals in Etqan Tutor", "صفحة الفلوس"),
  ("academy-schedule-and-classes-management", "إدارة جدول السنتر", "managing the centre timetable", "الـpillar"),
  ("student-attendance-and-fee-collection-without-paper", "تحصيل المصاريف من غير ورق", "paperless fee collection", "مكمّل"))
L("order-tracking-and-returns-management-for-online-stores",
  ("INT", "ربط تتبع الشحن بسيستم الأوردرات", "linking shipment tracking to your order system", "صفحة الفلوس"),
  ("whatsapp-order-status-bot-what-it-does-and-its-limits", "بوت حالة الطلب على الواتساب", "WhatsApp order-status bot", "مكمّل"),
  ("store-inventory-not-accurate-causes-and-fix", "المرتجع وأثره على دقة المخزون", "returns and stock accuracy", "مكمّل"),
  ("connect-store-inventory-whatsapp-in-one-system", "ربط المتجر والمخزون", "store-inventory integration", "الـpillar"))
L("unify-online-and-branch-sales",
  ("ERP", "سيستم مخزون واحد للفرع والأونلاين", "one stock system for branch and online", "صفحة الفلوس"),
  ("connect-store-inventory-whatsapp-in-one-system", "ربط المتجر بالمخزون", "store-inventory integration", "الـpillar"),
  ("store-inventory-not-accurate-causes-and-fix", "ليه أرقام المخزون بتختلف", "why stock numbers drift", "مكمّل"),
  ("monthly-stocktake-takes-days-how-to-make-it-easier", "جرد أسرع", "faster stocktakes", "مكمّل"))
L("monthly-stocktake-takes-days-how-to-make-it-easier",
  ("ERP", "سيستم مخازن بيسهّل الجرد", "an inventory system that eases stocktakes", "صفحة الفلوس"),
  ("store-inventory-not-accurate-causes-and-fix", "أسباب فرق الجرد", "causes of stock variance", "مكمّل"),
  ("unify-online-and-branch-sales", "توحيد مخزون الفرع والأونلاين", "unifying branch and online stock", "مكمّل"))
L("ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom",
  ("INT", "ربط مخصص بين المتجر ونظام المخزون", "custom store-inventory integration", "صفحة الفلوس"),
  ("connect-store-inventory-whatsapp-in-one-system", "شرح أوسع لربط المتجر والمخزون والواتساب", "a fuller guide to store, stock and WhatsApp integration", "الـpillar (لغة محايدة في الـanchor)"),
  ("ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits", "أتمتة طلبات الواتساب للمتجر", "WhatsApp order automation", "سعودي مكمّل"),
  ("ksa-custom-or-ready-erp-for-small-business-in-saudi", "نظام ERP جاهز ولا مخصص", "ready vs custom ERP", "سعودي مكمّل"))
L("ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits",
  ("INT", "ربط الواتساب بنظام الطلبات", "connecting WhatsApp to your orders", "صفحة الفلوس"),
  ("ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom", "ربط سلة أو زد بالمخزون", "Salla/Zid inventory integration", "سعودي مكمّل"),
  ("whatsapp-order-status-bot-what-it-does-and-its-limits", "قواعد واتساب بزنس وحدود البوت بالتفصيل", "WhatsApp Business rules and bot limits in detail", "التوأم المصري أعمق في القواعد"),
  ("build-app-for-gulf-market-saudi-uae-kuwait", "متطلبات السوق الخليجي", "Gulf market requirements", "pillar الخليج"))
L("what-is-api-and-system-integration-simple-explanation",
  ("INT", "خدمة ربط الأنظمة ببعض", "system integration service", "صفحة الفلوس"),
  ("connect-store-inventory-whatsapp-in-one-system", "مثال عملي: ربط المتجر بالمخزون والواتساب", "a worked example: store, stock and WhatsApp", "الـpillar"),
  ("e-invoicing-egypt-and-custom-business-system", "ربط السيستم بمنظومة الفاتورة الإلكترونية", "linking to Egypt's e-invoice system", "مثال ربط حكومي"))
L("prepare-your-requirements-before-contacting-a-software-company",
  ("CS", "تطوير سيستم مخصص", "custom software development", "صفحة الفلوس"),
  ("how-to-choose-a-software-development-company", "إزاي تختار شركة برمجة", "how to choose a software company", "منشور، نفس الرحلة"),
  ("start-with-one-module-instead-of-a-huge-system", "ابدأ بوحدة واحدة", "start with one module", "يقلل النطاق"),
  ("CALC", "حاسبة تكلفة المشروع", "project cost calculator", "أداة"))
L("start-with-one-module-instead-of-a-huge-system",
  ("ERP", "نظام ERP بيتبني على مراحل", "an ERP built in phases", "صفحة الفلوس"),
  ("erp-crm-system-cost-small-business", "تكلفة نظام ERP", "ERP cost", "pillar"),
  ("prepare-your-requirements-before-contacting-a-software-company", "تجهيز متطلبات المرحلة الأولى", "preparing phase-one requirements", "مكمّل"),
  ("how-to-know-your-new-system-succeeded", "تعرف إزاي إن السيستم نجح", "how to tell the system worked", "مكمّل"))
L("scheduling-visits-and-appointments-for-service-company",
  ("CRM", "CRM فيه جدولة الزيارات", "a CRM with visit scheduling", "صفحة الفلوس"),
  ("crm-for-small-service-company", "CRM لشركة خدمات صغيرة", "CRM for a small service company", "الـpillar"),
  ("quotations-sales-follow-up-in-one-system", "من عرض السعر للزيارة", "from quotation to visit", "مكمّل"))
L("daily-dashboard-numbers-business-owner-should-see",
  ("ERP", "داشبورد جوه نظام الإدارة", "a dashboard inside your management system", "صفحة الفلوس"),
  ("link-expenses-and-accounting-to-sales", "حساب صافي الربح الحقيقي", "calculating real profit", "مكمّل"),
  ("how-to-know-your-new-system-succeeded", "مؤشرات نجاح السيستم", "system success indicators", "مكمّل"))
L("ai-customer-conversation-summary-inside-crm",
  ("CRM", "CRM مخصص فيه ميزات ذكاء اصطناعي", "a custom CRM with AI features", "صفحة الفلوس (AI ميزة مش عنوان)"),
  ("crm-for-small-service-company", "أساسيات CRM لشركة خدمات", "CRM basics for service firms", "الـpillar"),
  ("whatsapp-customers-getting-lost-follow-up", "متابعة محادثات الواتساب", "following up WhatsApp chats", "مكمّل"))
L("ksa-custom-crm-for-service-company",
  ("CRM", "نظام CRM مخصص لمنشأتك", "custom CRM development", "صفحة الفلوس"),
  ("ksa-custom-or-ready-erp-for-small-business-in-saudi", "نظام ERP جاهز ولا مخصص", "ready vs custom ERP", "سعودي مكمّل"),
  ("ksa-whatsapp-order-automation-for-store-what-bot-does-and-limits", "أتمتة الواتساب", "WhatsApp automation", "سعودي مكمّل"))
L("student-attendance-and-fee-collection-without-paper",
  ("TUT", "الحضور والمصاريف في Etqan Tutor", "attendance and fees in Etqan Tutor", "صفحة الفلوس"),
  ("academy-schedule-and-classes-management", "إدارة جدول السنتر", "managing the timetable", "الـpillar"),
  ("PQAL", "أكاديمية قلمي", "Qalamy Academy", "دليل"),
  ("academy-subscription-renewal-and-teacher-accounts", "تجديد الاشتراكات", "renewals", "مكمّل"))
L("ksa-e-invoicing-fatoorah-small-business-guide",
  ("INT", "ربط نظامك بمنصة فاتورة", "integrating your system with Fatoorah", "صفحة الفلوس"),
  ("ksa-custom-or-ready-erp-for-small-business-in-saudi", "نظام ERP جاهز ولا مخصص", "ready vs custom ERP", "سعودي مكمّل"),
  ("e-invoicing-egypt-and-custom-business-system", "منظومة الفاتورة الإلكترونية في مصر", "Egypt's e-invoice system", "توضيح السوق لمن عنده فرعين"),
  ("build-app-for-gulf-market-saudi-uae-kuwait", "متطلبات السوق الخليجي", "Gulf market requirements", "pillar الخليج"))
L("link-expenses-and-accounting-to-sales",
  ("ERP", "نظام يربط المصروفات بالمبيعات", "a system that ties expenses to sales", "صفحة الفلوس"),
  ("daily-dashboard-numbers-business-owner-should-see", "الأرقام اليومية اللي تتابعها", "daily numbers to watch", "مكمّل"),
  ("unify-online-and-branch-sales", "توحيد مبيعات الفرع والأونلاين", "unifying branch and online sales", "مكمّل"))
L("automation-for-small-business-how-to-start",
  ("INT", "ربط وأتمتة الأنظمة", "integration and automation", "صفحة الفلوس"),
  ("CS", "سيستم مخصص", "custom software", "صفحة فلوس بديلة"),
  ("whatsapp-order-status-bot-what-it-does-and-its-limits", "مثال: بوت حالة الطلب", "example: an order-status bot", "مثال"),
  ("start-with-one-module-instead-of-a-huge-system", "ابدأ بخطوة واحدة", "start with one step", "مكمّل"))
L("system-permissions-who-sees-what",
  ("ERP", "صلاحيات مضبوطة في نظام ERP مخصص", "role permissions in a custom ERP", "صفحة الفلوس"),
  ("what-is-erp-simple-explanation", "يعني إيه ERP", "what ERP is", "pillar معرفي"),
  ("how-to-train-your-team-on-a-new-system", "تدريب الفريق على السيستم", "training your team", "مكمّل"))
L("how-to-know-your-new-system-succeeded",
  ("ERP", "تطوير نظام إدارة مخصص", "custom management system development", "صفحة الفلوس"),
  ("daily-dashboard-numbers-business-owner-should-see", "الأرقام اليومية", "daily numbers", "مكمّل"),
  ("how-to-train-your-team-on-a-new-system", "تدريب الفريق", "team training", "مكمّل"),
  ("start-with-one-module-instead-of-a-huge-system", "البداية بوحدة واحدة", "starting with one module", "مكمّل"))
L("how-to-train-your-team-on-a-new-system",
  ("CS", "سيستم مخصص لشركتك", "custom business software", "صفحة الفلوس"),
  ("move-data-from-spreadsheets-to-new-system", "نقل البيانات من الإكسل", "migrating from Excel", "مكمّل"),
  ("how-to-know-your-new-system-succeeded", "قياس نجاح السيستم", "measuring success", "مكمّل"),
  ("system-permissions-who-sees-what", "مين يشوف إيه في السيستم", "who sees what", "مكمّل"))
L("move-data-from-spreadsheets-to-new-system",
  ("ERP", "نظام إدارة بيستقبل بياناتك القديمة", "a management system that takes your old data", "صفحة الفلوس"),
  ("7-signs-your-store-outgrew-spreadsheets", "علامات إن الإكسل مابقاش مكفّي", "signs you outgrew Excel", "مكمّل"),
  ("how-to-train-your-team-on-a-new-system", "تدريب الفريق بعد النقل", "training after migration", "مكمّل"))
L("e-invoicing-egypt-and-custom-business-system",
  ("INT", "ربط السيستم بمنظومة الفاتورة الإلكترونية", "e-invoice integration", "صفحة الفلوس"),
  ("what-is-api-and-system-integration-simple-explanation", "يعني إيه API", "what an API is", "تعريف"),
  ("link-expenses-and-accounting-to-sales", "ربط الحسابات بالمبيعات", "linking accounts to sales", "مكمّل"),
  ("ksa-e-invoicing-fatoorah-small-business-guide", "لو منشأتك في السعودية: فاتورة", "if you operate in Saudi Arabia: Fatoorah", "يفصل السوقين"))

# ---------- money / project / hub pages -> content ----------
PAGES = {
 "HOME": [("CS","سيستم مخصص لشركتك","custom business software","كروت What We Do"),("ERP","أنظمة ERP","ERP systems","كروت"),("CRM","أنظمة CRM","CRM systems","كروت"),("INT","ربط الواتساب والمتجر","WhatsApp and store integration","كروت"),("TUT","Etqan Tutor","Etqan Tutor","FeaturedProduct بدل /projects"),("erp-crm-system-cost-small-business","تكلفة نظام ERP","ERP system cost","قسم أحدث/أهم المقالات")],
 "CS": [("erp-crm-system-cost-small-business","تكلفة نظام ERP أو CRM","ERP/CRM cost","مقالات ذات صلة"),("prepare-your-requirements-before-contacting-a-software-company","جهّز متطلباتك","prepare your requirements","مقالات ذات صلة"),("how-to-choose-a-software-development-company","إزاي تختار شركة برمجة","choosing a software company","مقالات ذات صلة"),("ERP","أنظمة ERP","ERP","خدمة شقيقة"),("CRM","أنظمة CRM","CRM","خدمة شقيقة")],
 "WEB": [("website-development-cost-egypt-gulf","تكلفة تصميم موقع","website cost","مقالات ذات صلة"),("website-or-mobile-app-or-custom-software","موقع ولا تطبيق","website or app","مقالات ذات صلة")],
 "MOB": [("mobile-app-development-cost-egypt-gulf","تكلفة تطبيق موبايل","app cost","مقالات ذات صلة"),("flutter-vs-react-native","Flutter ولا React Native","Flutter vs React Native","مقالات ذات صلة"),("build-app-for-gulf-market-saudi-uae-kuwait","تطبيقات للسوق الخليجي","apps for the Gulf","مقالات ذات صلة")],
 "UX": [("arabic-rtl-ux-mistakes","أخطاء تصميم الواجهات العربية","Arabic RTL mistakes","مقالات ذات صلة")],
 "ERP": [("erp-crm-system-cost-small-business","تكلفة نظام ERP","ERP cost","pillar"),("what-is-erp-simple-explanation","يعني إيه ERP","what is ERP","تعريف"),("start-with-one-module-instead-of-a-huge-system","البداية بوحدة واحدة","one module first","منهجية"),("store-inventory-not-accurate-causes-and-fix","دقة المخزون","stock accuracy","مشكلة"),("ksa-custom-or-ready-erp-for-small-business-in-saudi","ERP للمنشآت في السعودية","ERP in Saudi Arabia","سوق ثاني")],
 "CRM": [("crm-for-small-service-company","CRM لشركة خدمات","CRM for service firms","pillar"),("quotations-sales-follow-up-in-one-system","متابعة عروض الأسعار","quotation follow-up","فرعي"),("whatsapp-customers-getting-lost-follow-up","عملاء الواتساب","WhatsApp leads","فرعي"),("ai-customer-conversation-summary-inside-crm","تلخيص المحادثات بالذكاء الاصطناعي","AI summaries","ميزة")],
 "INT": [("connect-store-inventory-whatsapp-in-one-system","ربط المتجر والمخزون والواتساب","store-stock-WhatsApp integration","pillar"),("organize-whatsapp-website-sheet-orders","تنظيم أوردرات الواتساب","organizing WhatsApp orders","فرعي"),("whatsapp-order-status-bot-what-it-does-and-its-limits","بوت حالة الطلب","order-status bot","فرعي"),("what-is-api-and-system-integration-simple-explanation","يعني إيه API","what is an API","تعريف"),("ksa-connect-salla-zid-store-to-inventory-ready-app-or-custom","ربط سلة وزد","Salla/Zid integration","سوق ثاني"),("e-invoicing-egypt-and-custom-business-system","ربط الفاتورة الإلكترونية","e-invoice integration","حالة ربط")],
 "TUT": [("academy-schedule-and-classes-management","إدارة جدول السنتر","centre timetable","pillar"),("teacher-accounts-and-payouts-for-online-academies","مستحقات المدرسين","teacher payouts","فرعي"),("student-attendance-and-fee-collection-without-paper","الحضور والمصاريف","attendance and fees","فرعي"),("PTUT","مشروع Etqan Tutor","Etqan Tutor project","دليل"),("PQAL","أكاديمية قلمي","Qalamy Academy","دليل")],
 "PTUT": [("TUT","صفحة Etqan Tutor","Etqan Tutor page","المشروع يصب في صفحة المنتج"),("academy-schedule-and-classes-management","إدارة جدول السنتر","centre timetable","محتوى")],
 "PQAL": [("TUT","برنامج إدارة الأكاديمية","academy management software","المشروع يصب في المنتج"),("student-attendance-and-fee-collection-without-paper","الحضور والمصاريف","attendance and fees","محتوى")],
 "CALC": [("erp-crm-system-cost-small-business","تكلفة ERP/CRM بالتفصيل","ERP/CRM cost explained","شرح بعد الأداة"),("website-development-cost-egypt-gulf","تكلفة المواقع","website cost","شرح"),("mobile-app-development-cost-egypt-gulf","تكلفة التطبيقات","app cost","شرح")],
 "CONTACT": [("prepare-your-requirements-before-contacting-a-software-company","جهّز متطلباتك قبل المكالمة","prepare before the call","يرفع جودة الطلبات")],
}


# ---------- additions to reach >=2 inbound ----------
S["build-app-for-gulf-market-saudi-uae-kuwait"].append(("arabic-rtl-ux-mistakes", "أخطاء تصميم الواجهات العربية RTL", "Arabic RTL design mistakes", "تفصيلة تصميم للسوق نفسه"))
S["connect-store-inventory-whatsapp-in-one-system"].append(("order-tracking-and-returns-management-for-online-stores", "تتبع الشحنات والمرتجعات", "shipment tracking and returns", "مقال فرعي"))
S["quotations-sales-follow-up-in-one-system"].append(("scheduling-visits-and-appointments-for-service-company", "جدولة الزيارة بعد قبول العرض", "scheduling the visit after acceptance", "الخطوة التالية في نفس العملية"))
S["crm-for-small-service-company"].append(("ksa-custom-crm-for-service-company", "لو شركتك في السعودية", "if your company is in Saudi Arabia", "يفصل السوقين"))
S["ksa-custom-or-ready-erp-for-small-business-in-saudi"].append(("ksa-custom-crm-for-service-company", "نظام CRM مخصص لشركات الخدمات", "a custom CRM for service companies", "سعودي مكمّل"))
S["what-is-api-and-system-integration-simple-explanation"].append(("automation-for-small-business-how-to-start", "أتمتة الشغل: تبدأ منين", "where to start with automation", "استخدام عملي للربط"))
S["whatsapp-order-status-bot-what-it-does-and-its-limits"].append(("automation-for-small-business-how-to-start", "أتمتة الشغل للشركات الصغيرة", "small-business automation", "الصورة الأوسع"))
PAGES["WEB"].append(("arabic-rtl-ux-mistakes","أخطاء الواجهات العربية","Arabic RTL mistakes","مقالات ذات صلة"))
PAGES["INT"].append(("order-tracking-and-returns-management-for-online-stores","تتبع الطلبات والمرتجعات","order tracking and returns","فرعي"))
PAGES["CRM"].append(("scheduling-visits-and-appointments-for-service-company","جدولة الزيارات","visit scheduling","فرعي"))
PAGES["CRM"].append(("ksa-custom-crm-for-service-company","CRM للشركات في السعودية","CRM in Saudi Arabia","سوق ثاني"))
PAGES["CS"].append(("automation-for-small-business-how-to-start","أتمتة الشغل","business automation","مقالات ذات صلة"))

def url(key, ar=True):
    if key in P:
        path, exists = P[key]
    else:
        path, exists = f"/blog/{key}", True
    pre = "/ar" if ar else ""
    return (pre + path) if path != "/" else ("/ar" if ar else "/"), exists

def status(slug):
    if slug in LIVE: return "منشور"
    if slug in SCHED: return "مجدول 21/12"
    if slug.startswith("ksa-build"): return "يُدمج"
    return "مسودة"

def dep(src, tgt):
    notes = []
    if tgt in P and not P[tgt][1]:
        notes.append(f"⏳ صفحة غير موجودة؛ مؤقتًا → {url(FALLBACK[tgt])[0]}")
    if tgt not in P and status(tgt) != "منشور":
        notes.append(f"بعد نشر الهدف ({status(tgt)})")
    return "؛ ".join(notes) or "—"

out = []
out.append("| # | المصدر (slug) | حالة المصدر | الهدف (AR) | anchor عربي | anchor EN | السبب | الاعتماد |")
out.append("|---|---|---|---|---|---|---|---|")
n = 0
inbound = collections.defaultdict(list)
for src, rows in S.items():
    if not rows:
        n += 1
        out.append(f"| {n} | `{src}` | {status(src)} | — | — | — | يُدمج في `ksa-custom-or-ready-erp-for-small-business-in-saudi` (توصية 03b)؛ ما يتنشرش منفصل | — |")
        continue
    for tgt, ar, en, why in rows:
        n += 1
        out.append(f"| {n} | `{src}` | {status(src)} | `{url(tgt)[0]}` | {ar} | {en} | {why} | {dep(src,tgt)} |")
        if tgt not in P: inbound[tgt].append(src)
for pg, rows in PAGES.items():
    for tgt, ar, en, why in rows:
        n += 1
        srcu, ex = url(pg)
        st = "موجودة" if ex else "⏳ غير موجودة"
        out.append(f"| {n} | `{srcu}` | {st} | `{url(tgt)[0]}` | {ar} | {en} | {why} | {dep(pg,tgt)} |")
        if tgt not in P: inbound[tgt].append(srcu)
table = "\n".join(out)

# inbound summary
allslugs = list(S.keys())
inb = ["| المقال | الحالة | عدد الروابط الداخلة المقترحة (من مقالات/صفحات) | المصادر |", "|---|---|---|---|"]
low = []
for s in allslugs:
    srcs = inbound.get(s, [])
    if s.startswith("ksa-build"): continue
    if len(srcs) < 2: low.append(s)
    inb.append(f"| `{s}` | {status(s)} | {len(srcs)} | {', '.join('`'+x+'`' for x in srcs)} |")
inb_table = "\n".join(inb)
open(os.path.join(HERE, r"linkmap_table.md"),"w",encoding="utf-8").write(table)
open(os.path.join(HERE, r"inbound_table.md"),"w",encoding="utf-8").write(inb_table)
print("rows", n, "articles", len(S), "low-inbound", low)
missing = set()
import json
arts = json.load(open(os.path.join(HERE, r"articles.json"), encoding="utf-8"))
alls = set(x["slug"] for x in arts) | set(LIVE)
print("not covered:", alls - set(S), "extra:", set(S) - alls)
# money-page inbound counts
mon = collections.Counter(t for rows in S.values() for t,*_ in rows if t in P)
print(mon)
