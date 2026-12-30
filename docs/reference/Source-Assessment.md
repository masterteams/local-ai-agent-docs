---
title: "Source Assessment"
tags: [local-ai, agent-documentation]
---
# Source Assessment

## Evidence classification
**SOURCE-SUPPORTED:** تمامی سرعت‌ها، زمان‌ها، نسخه‌ها، پیکربندی‌ها و امتیازها گزارش نویسنده از آزمایش‌های 26 دسامبر 2026 هستند. بازتولید مستقل در این مخزن انجام نشده است.

**LIMITED:** یک PC، یک مدل اصلی، عمدتاً یک prompt کوتاه یا هشت وظیفه محدود، اندازه‌گیری داخلی برنامه‌ها در آزمایش اول، عدم یکسانی context و فایل مدل، نمونه کوچک، و نداشتن آزمون جداگانه برای هر پارامتر.

**UNVERIFIED:** سازگاری نسخه‌های جدید، سرعت Mac/Linux/AMD/8GB/32GB RAM، تأثیر مستقل flagها، اصالت فایل‌های دانلودی و کارایی GPU دیگر. لینک‌های خارجی در آرشیو کامل هستند ولی در این تبدیل بررسی زنده نشده‌اند.

**APPARENT TENSIONS (not silently reconciled):** سرعت llama.cpp در آزمایش دوم 142 به‌عنوان best و 148 برای یک run فرمان مقاله؛ اعداد متعلق به شرایط متفاوت‌اند. میانگین LM Studio tuned برابر 92، ولی با load کند 71 گزارش شده. Unsloth 32K و 129K در آزمایش اول، 64K در آزمایش دوم. مقایسه‌های بین‌آزمایشی نامعتبر است.

## Provenance
[مقاله Afroz Ahmad، منتشرشده 27 Dec 2026](https://afrozahmad.com/blog/local-ai-apps-strata-vs-basalt-vs-unsloth/)؛ منابع پروژه و راهنماها در [[Original-Research-Article]] محفوظ‌اند.

## Open questions
مدل و روش دقیق سنجش token/s هر برنامه؛ دسترسی به داده خام 8-job؛ اسکریپت benchmark؛ توزیع خطا و واریانس؛ اثر مستقل تنظیمات؛ تأیید سخت‌افزار و نسخه‌های جدید.
