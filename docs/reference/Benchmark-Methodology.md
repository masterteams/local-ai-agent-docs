---
title: "Benchmark Methodology"
tags: [local-ai, agent-documentation]
---
# Benchmark Methodology

## محیط آزمایش (گزارش نویسنده)
Windows 11؛ Intel Core i7-14700F؛ RTX 5070 12GB؛ RAM 64GB؛ Qwen 4 35B؛ تاریخ 26 December 2026.

| Runtime | Version |
|---|---|
| LM Studio | 0.4.32 |
| llama.cpp | b13723 (آزمایش اول)؛ b13584 در بخشی از آزمایش دوم |
| Unsloth | 0.1.942 beta |
| Strata | 0.2.44 |
| Basalt | 0.11.0 |
| Ollama | 0.40.21 |

## آزمایش اول
پرسش ثابت برنامه غذایی هفتگی با thinking خاموش؛ پنج برنامه؛ چت تازه؛ حداقل سه اجرا در هر پیکربندی؛ سرعت اعلامی خود برنامه. Context برابر 64K به‌جز Unsloth که خودکار 32K یا 129K انتخاب کرده است. Ollama در این آزمایش حضور ندارد.

## آزمایش دوم
اسکریپت با ۸ وظیفه (code/story/table/long document، هرکدام دو بار)؛ 64K context، یک چت هم‌زمان؛ بیشتر وظایف در 800 توکن متوقف شدند؛ عمدتاً thinking فعال. فایل‌های مدل یکسان نبودند: Ollama ~36GB، Basalt ~34GB، چهار برنامه دیگر ~32GB. TTFT سند حدود 20,000 توکن نیز ثبت شده است.

## قواعد استنتاج
- اعداد فقط درون هر جدول آزمایش مقایسه شوند.
- رتبه‌بندی مستقیم Unsloth و Strata در آزمایش اول مجاز نیست (context متفاوت).
- تفاوت فایل مدل و رفتار thinking در آزمایش دوم مانع نتیجه‌گیری قطعی درباره موتور اجراست.
- سرعت تولید، زمان کامل وظیفه و کیفیت خروجی سه معیار جداگانه‌اند.
- تمام آزمایش‌ها تنها روی یک PC ویندوزی انجام شده‌اند؛ Mac، Linux، AMD و GPU با VRAM متفاوت آزمایش نشده‌اند.

جزئیات دقیق و promptها: [[Original-Research-Article]]؛ نتایج: [[Benchmark-Results]].
