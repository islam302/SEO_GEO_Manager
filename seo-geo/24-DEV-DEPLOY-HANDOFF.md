# 24. تسليم لفريق التطوير: نشر وإعدادات SEO (2026-12-21)

## 1. فروع تتنشر
| الفرع | فيه إيه | بعد النشر |
|---|---|---|
| `fix/arabic-blog-tags` (commit 4b2df56) | الوسوم العربي في المدونة | `python manage.py migrate` (migration 0008) |
| `seo/technical-fixes` | hreflang، صفحة 404، WebPage schema، alt للصور، `/llms.txt`، IndexNow (backend 7eef9f2 + frontend 2d25eb3)، وسوم التحقق | خطوات 2 و3 تحت |

`seo/technical-fixes` متفرع من `fix/arabic-blog-tags`، فنشر التاني بيشمل الأول.

## 2. متغيرات البيئة

**الموقع (frontend):**
```
NEXT_PUBLIC_GTM_ID=GTM-TR382Z9V          # Google tag لحساب GA4 الجديد (admin@etqanpp.com، الخاصية etqanpp.com)
NEXT_PUBLIC_CLARITY_ID=zwas4zl7v7       # Microsoft Clarity، بيتحمّل بس بعد موافقة الزائر في بانر الكوكيز
INDEXNOW_KEY=<نفس المفتاح اللي في الباك إند>   # server-side مش NEXT_PUBLIC
NEXT_PUBLIC_NOINDEX_SITE=false           # لازم يفضل false في الإنتاج
# اختياري (التحقق اتعمل بالـ DNS خلاص، فمش لازمين):
# NEXT_PUBLIC_GOOGLE_SITE_VERIFICATION=
# NEXT_PUBLIC_BING_SITE_VERIFICATION=
```

**الـ API (backend):**
```
INDEXNOW_KEY=<32 حرف hex>   # python -c "import secrets;print(secrets.token_hex(16))"
SITE_URL=https://www.etqanpp.com
```

## 3. بعد النشر
1. افتح `https://www.etqanpp.com/indexnow-key.txt` لازم يرجّع المفتاح.
2. افتح `https://www.etqanpp.com/llms.txt` لازم يشتغل (مش 404).
3. شغّل مرة واحدة: `python manage.py indexnow_ping --all`
4. cron يومي على سيرفر الـ API (المقالات بتنزل 08:00 UTC):
   ```
   5 8 * * * cd /path/to/backend && docker compose exec -T web python manage.py indexnow_ping --hours 25 >> /var/log/etqan-indexnow.log 2>&1
   ```
   لو ساعة السيرفر بتوقيت مصر: `5 10 * * *`.
5. اتأكد إن GA4 بيستقبل: Realtime في Google Analytics بعد ما توافق على الكوكيز في الموقع (الموقع بيبدأ بـ consent مرفوض، وده صح).

## 4. اتعمل من غير كود (للعلم)
- Google Search Console: الدومين متحقق بحساب admin@etqanpp.com (TXT في Hostinger) + sitemap اتبعت.
- Bing Webmaster: متحقق (CNAME في Hostinger) + sitemap + 46 رابط.
- **ما تمسحوش** سجلات `google-site-verification` ولا CNAME `59b28b97701d637f3bb4b1946e1b5912` من DNS.
