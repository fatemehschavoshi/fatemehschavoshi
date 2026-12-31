# نسخه Midnight Dashboard
بسته فقط تغییرات نسخه جدید است. محتویات آن را در ریشه ریپازیتوری محلی فعلی استخراج و جایگزین کنید. فضای .git و workflow قبلی دست‌نخورده می‌مانند.

ابتدا:
```powershell
git status
git pull --ff-only
```
پس از موفقیت Pull و دانلود ZIP:
```powershell
Expand-Archive -Path "$HOME\Downloads\Fatemeh-Midnight-Dashboard-Update.zip" -DestinationPath "." -Force
git add .
git commit -m "Add animated workspace and interactive yearly activity"
git push
```

- هدر کارت‌های پروژه به سبک طراحی خودتان در MATRA دارد. شش GIF حلقه‌ای: هدر، مهارت‌ها، MATRA، ReqLang و دو بازی Unity.
- دکمه‌های مسیر Skills/Projects/Activity، کارت‌های پروژه و لینک‌های ارتباطی قابل کلیک‌اند. دسته‌های پروژه با details/summary باز و بسته می‌شوند و در حالت اولیه باز هستند.
- ۱۰ پروژه عمومی قابل مشاهده نگه داشته شده‌اند. ریپازیتوری خصوصی یا فهرست فعالیت خصوصی منتشر نمی‌شود.
- تقویم یک‌ساله از داده عمومی نمایش‌داده‌شده توسط خود GitHub (۳۶۵ روز واقعی) تولید می‌شود. آمار اولیه تقویم: ۱۸۶ مشارکت، ۱۰۶ روز فعال، ۱۸ روز طولانی‌ترین دنباله تا تاریخ ۳۱ دسامبر ۲۰۲۶. کلیک روی بخش Activity صفحه اصلی GitHub را باز می‌کند تا تعاملات بومی تقویم را استفاده کنید.
- رنگ زمینه بیرون README توسط تم GitHub مشخص می‌شود؛ نمی‌توان CSS یا JavaScript دلخواه را داخل README اجرا کرد. تعامل داخل تصاویر به محدودیت GitHub وابسته است و خود خانه‌های نمودار در README قابل انتخاب نیستند.
- فایل آمار پیشین با همان مسیر assets/stats.svg به‌روزرسانی می‌شود؛ workflow قبلی آن را روزانه refresh می‌کند. خواندن تقویم بر اساس HTML عمومی گیت‌هاب است و در صورت تغییر ساختار یا دسترسی ناموفق، اسکریپت خطا می‌دهد و آخرین تصویری که با موفقیت تولید شده را پاک نمی‌کند.
- برای بازتولید انیمیشن‌ها (اختیاری): Inkscape، FFmpeg و Python نصب باشند؛ ImageMagick برای بهینه‌سازی اختیاری است. سپس python scripts/render_dashboard_animation.py را اجرا کنید.
