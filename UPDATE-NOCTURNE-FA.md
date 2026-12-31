# نسخه Nocturne

طراحی مستقل، بر پایه هویت پیکسلی قبلی، با پس‌زمینه نزدیک مشکی و کارت‌های دو ستونه. تمام تصاویر متحرک GIF چندفریمی هستند؛ آمار و فعالیت هم روزانه به صورت GIF رندر می‌شوند. فایل‌های نسخه‌های پیشین حذف نمی‌شوند.

**قبل از Push**، پیش‌نمایش HTML را در مرورگر باز کنید. اگر GIFها در آن حرکت می‌کنند اما در گیت‌هاب ثابت‌اند، تنظیم Autoplay animated images را در Settings → Accessibility → Motion فعال کنید. گیت‌هاب و مرورگر ممکن است طبق تنظیمات دسترسی‌پذیری نمایش حرکت را متوقف کنند.

```powershell
cd "$HOME\GitHub\fatemeh-profile-live"
git status
git pull --ff-only
Expand-Archive -Path "$HOME\Downloads\Fatemeh-Nocturne-Profile-Update.zip" -DestinationPath "." -Force
git add .
git commit -m "Compact dark profile with visible animations"
git push origin main
```

هر مرحله باید موفق شود. Workflow جدید برای ساخت GIF از Inkscape و FFmpeg استفاده می‌کند. اعداد واقعی ثابت‌اند و افکت صرفاً روی قاب یا نمودار نمایش داده می‌شود.
