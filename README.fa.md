<div align="center">
  <img src="assets/laravel-quality.png" alt="Laravel Quality" width="100%">
</div>

<p align="center"><a href="README.md">English</a> · <a href="https://ardavanshamroshan.github.io/ai-skills/fa/skills/laravel-quality">راهنمای فارسی و نمونه‌درخواست‌ها</a> · <a href="README.md#install">نصب همهٔ مهارت‌ها</a></p>

<h1 dir="rtl" lang="fa">تحلیل و بازآرایی کد با Laravel Quality</h1>

<p dir="rtl" lang="fa"><a href="examples/orders/README.md">مثال عملی</a> · <a href="https://github.com/ardavanshamroshan/laravel-quality/releases/tag/v4.4.0">دریافت نسخهٔ <bdi dir="ltr">v4.4.0</bdi></a> · <a href="docs/evaluation.md">نتیجهٔ ارزیابی به انگلیسی</a></p>

<p dir="rtl" lang="fa">مهارت بازبینی فقط کد منبع را می‌خواند. برای اجرای آزمون‌ها از مهارت جداگانهٔ آزمون استفاده کنید.</p>

<p dir="rtl" lang="fa">این مجموعه را برای بررسی ساختار پروژه‌های لاراول و PHP، پاک‌سازی کد و بازآرایی آن ساختم. هر یک از ده مهارت را می‌توانید جداگانه در کدکس یا کرسر نصب کنید.</p>

<p dir="rtl" lang="fa">در نسخهٔ <bdi dir="ltr">4.3</bdi> مهارت <code dir="ltr">cleanup</code> ساختار پوشه‌ها را پیش و پس از تغییر بررسی می‌کند. <a href="skills/laravel-quality-cleanup/scripts/inventory.py">ابزار فهرست‌برداری</a> پوشه‌های خالی و پوشه‌هایی را که فقط زیرپوشهٔ خالی دارند گزارش می‌دهد و چیزی را حذف نمی‌کند.</p>

<h2 dir="rtl" lang="fa">از کجا شروع کنم؟</h2>

<p dir="rtl" lang="fa">برای شناسایی منطق تکراری در کل ماژول از <code dir="ltr">audit</code> و برای بازبینی تغییرات از <code dir="ltr">review</code> استفاده کنید. هر دو فقط گزارش می‌دهند. برای ساده‌سازی موضعی از <code dir="ltr">cleanup</code> و برای انتقال منطق مشترک و کاهش کوئری‌های تکراری از <code dir="ltr">refactor</code> کمک بگیرید.</p>

<p dir="rtl" lang="fa">با <code dir="ltr">readable</code> خوانایی کد، قالب‌های Blade و آزمون‌ها را بهتر کنید. با <code dir="ltr">test</code> برای حالت‌های فراموش‌شده آزمون بنویسید. چهار مهارت دیگر برای بررسی سازگاری نسخه‌ها، مهاجرت، پیاده‌سازی قواعد دسترسی و یادگیری با تمرین هستند.</p>

<h2 dir="rtl" lang="fa">بازبینی فهرست سفارش‌ها</h2>

<p dir="rtl" lang="fa">برای نصب مهارت بازبینی در کدکس، دستور زیر را با Git و Node.js در ریشهٔ پروژه اجرا کنید. برای کرسر، <code dir="ltr">cursor</code> را جایگزین <code dir="ltr">codex</code> کنید.</p>

```bash
npx skills add ardavanshamroshan/laravel-quality --skill laravel-quality-review --agent codex
```

<p dir="rtl" lang="fa">در گفت‌وگویی تازه، <code dir="ltr">$laravel-quality-review</code> را انتخاب کنید و این درخواست را بفرستید.</p>

<blockquote dir="rtl" lang="fa">ردیابی کن که نام مشتری در فهرست سفارش‌ها از کجا می‌آید. برای یک سفارش و بیست سفارش تعداد کوئری‌ها را پیش‌بینی کن. فقط گزارش بده.</blockquote>

<p dir="rtl" lang="fa">در <a href="examples/orders">مثال سفارش‌ها</a> با یک سفارش، هر دو روش دو کوئری اجرا می‌کنند. با ۲۰ سفارش از ۲۰ مشتری متفاوت، تعداد کوئری‌ها در بارگذاری تنبل به ۲۱ می‌رسد و در بارگذاری پیشاپیش همان دو کوئری می‌ماند. بررسی کنید شناسهٔ سفارش‌ها و نام مشتری‌ها در هر دو روش یکسان باشد.</p>

<p dir="rtl" lang="fa">دربارهٔ اینکه چرا یک سفارش برای آشکار شدن این مشکل کافی نیست، در <a href="https://laravel-news.com/community/why-one-order-can-hide-an-eloquent-n1-problem-20671">بخش جامعهٔ کاربران Laravel News</a> نوشته‌ام.</p>
