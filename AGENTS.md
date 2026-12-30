---
title: "Agent Operating Contract"
tags: [local-ai, agent-documentation]
---
# Agent Operating Contract

## Trigger routing
- انتخاب برنامه یا GPU: [[Runtime-Selection]].
- ادعای سرعت، کیفیت یا مقایسه: [[Benchmark-Methodology]] و [[Benchmark-Results]].
- تنظیم LM Studio: [[LM-Studio-Optimization]].
- اجرای llama.cpp: [[llama-cpp-Server]].
- تنظیم Unsloth، Strata، Basalt یا Ollama: [[Other-Runtimes]].
- کندی، کرش یا مشکل GPU: [[Troubleshooting]].
- بازتولید سنجش و آزمون کیفیت: [[Evaluation-Suite]].
- بررسی اصطلاحات و پارامترها: [[Runtime-Concepts]] و [[Original-Research-Article]].

## Execution contract
1. مشخصات GPU/VRAM/RAM/OS، نسخه برنامه، مدل و quantization، context، فایل مدل، workload و هدف کاربر را بررسی و ثبت کن.
2. پیش از هر توصیه عددی، مشخص کن داده متعلق به کدام آزمایش است؛ داده‌های دو آزمایش را با هم رتبه‌بندی نکن.
3. تفاوت context و فایل‌های مدل را به‌عنوان عامل مخدوش‌کننده گزارش کن.
4. تغییرات را ابتدا پیشنهاد بده؛ بدون مجوز نصب، دانلود، اجرای فرمان یا تغییر تنظیمات نکن.
5. در صورت مجوز، baseline، تغییرات و آزمون پس از تغییر را جدا ثبت کن؛ معیار موفقیت throughput، latency، ثبات و صحت پاسخ است.
6. اگر داده کافی نیست، نتیجه را UNKNOWN اعلام کن؛ تعمیم نتایج RTX 5070 به GPU دیگر ممنوع است.

## Output
گزارش باید شامل پیکربندی مشاهده‌شده، منبع ادعا، پیشنهاد یا اقدام مجاز، نتیجه قابل‌اندازه‌گیری، محدودیت‌ها و وضعیت تأیید باشد.

## Stop conditions
عدم احراز سازگاری سخت‌افزاری، کمبود حافظه، نبود اجازه اجرا، فایل ناشناس یا عدم امکان بازتولید امن؛ در این موارد فقط مسیر تشخیص و پرسش‌های باز را گزارش کن.
