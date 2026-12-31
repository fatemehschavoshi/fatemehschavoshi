# نصب نسخه Atelier

این بسته به‌صورت به‌روزرسانی روی ریپازیتوری اصلی fatemehschavoshi/fatemehschavoshi طراحی شده است. فایل‌های قبلی حذف نمی‌شوند و مسیر جدید assets/atelier مستقل از آنهاست.

پس از دانلود ZIP، در PowerShell:

```powershell
cd "$HOME\GitHub\fatemeh-profile-live"
git status
git pull --ff-only
Expand-Archive -Path "$HOME\Downloads\Fatemeh-Atelier-Profile-Update.zip" -DestinationPath "." -Force
git add .
git commit -m "Restore pixel identity and unify profile layout"
git push origin main
```

هر مرحله باید موفق باشد. اگر Git خطا داد، ادامه ندهید. اگر حساب GitHub در هنگام Push به‌روزرسانی Workflow را مجاز ندانست، خطا را بررسی کنید؛ تغییر Workflow برای حفظ یکپارچگی آمار ضروری است. GitHub Actions روزانه، و پس از تغییر اسکریپت‌های مربوطه، آمار را در مسیر جدید به‌روزرسانی می‌کند. اعداد مربوط به داده‌های عمومی گیت‌هاب هستند.

پیش‌نمایش مستقل HTML، GIFهای قابل مشاهده و SVGهای آمار را نمایش می‌دهد. محیط README واقعی گیت‌هاب اجازه JavaScript یا CSS اختصاصی کل صفحه را نمی‌دهد.
