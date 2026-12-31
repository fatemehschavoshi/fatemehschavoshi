# نسخه Midnight Navy
این بسته فقط تغییرات نسخه جدید است. تمام محتویات را در ریشه ریپازیتوری محلی قبلی Extract و فایل‌های هم‌نام را جایگزین کنید. پوشه .git و workflow قبلی حفظ می‌شوند. نام کاربری، لینک‌ها، وضعیت Private/Public و تاریخچه کامیت‌ها تغییر داده نمی‌شوند.

در PowerShell، ابتدا از پوشه محلی اصلی:
```powershell
git status
git pull --ff-only
```
اگر pull بدون خطا انجام شد، پس از دانلود ZIP:
```powershell
Expand-Archive -Path "$HOME\Downloads\Fatemeh-Midnight-Navy-Update.zip" -DestinationPath "." -Force
git add .
git commit -m "Redesign profile with midnight navy and animated project cards"
git push
```

- شش فایل GIF حلقه‌ای واقعی: هدر، مهارت‌ها، MATRA، ReqLang، Roll-a-Ball و The Lightkeepers. بقیه کارت‌ها ایستا هستند تا صفحه شلوغ نشود.
- ۱۰ پروژه عمومیِ قابل مشاهده در ۳۱ دسامبر ۲۰۲۶ اضافه شده‌اند (ریپازیتوری ویژه پروفایل از طریق لینک Profile source در هدر قابل دسترسی است). پروژه‌های خصوصی درج نشده‌اند.
- آمار اولیه از فهرست عمومی گیت‌هاب بررسی شده است. نمودار زبان‌ها زبان اصلی هر ریپازیتوری غیرفورک به جز خود پروفایل و نه درصد خطوط کد است؛ نمایش آمار روزانه با workflow موجود حفظ شده است. به دلیل محدودیت موقت API، اجرای تازه‌سازی کامل در زمان ساخت بسته امکان‌پذیر نبود؛ workflow از توکن داخلی خودش استفاده می‌کند.
- برای ساخت مجدد انیمیشن‌ها (اختیاری) Python و Inkscape و FFmpeg را نصب کنید؛ ImageMagick برای کاهش حجم اختیاری است. سپس از ریشه ریپازیتوری `python scripts/render_navy_animation.py` اجرا کنید.
- آواتار جدید در `assets/navy/portrait.png` است. انیمیشن‌ها در نمایشگرهای پشتیبان GIF نمایش می‌یابند؛ اگر دستگاه انیمیشن را متوقف کند، فریم ایستا دیده می‌شود.
