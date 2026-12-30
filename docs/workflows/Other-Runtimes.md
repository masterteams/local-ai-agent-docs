---
title: "Ollama, Unsloth, Strata and Basalt"
tags: [local-ai, agent-documentation]
---
# Ollama, Unsloth, Strata and Basalt

## Ollama
Baseline: `ollama list` برای نام مدل و سپس (فقط با مجوز) `ollama run qwen4 --verbose`. اگر مدل نصب نباشد، ممکن است ~37GB دانلود شود. پس از پاسخ طولانی، **eval rate** را ثبت کن، نه **prompt eval rate**. در آزمایش دوم 43→75 tokens/s و در آزمون بعدی نویسنده حدود 90 گزارش شده است؛ پارامترهای دقیق تنظیم Ollama در این مقاله نیامده و به [راهنمای جداگانه](https://afrozahmad.com/blog/make-ollama-lm-studio-faster/) ارجاع داده شده است.

## Unsloth
پیش‌شرط: Qwen4-35B-A3B UD-IQ4_XS؛ Run settings → Speed → Speculative Decoding: Auto→MTP → Reload model. بقیه Auto. گزارش: 61→161 tokens/s؛ context خودکار 32K در Auto و 129K با MTP، پس مقایسه مستقیم با Strata منصفانه نیست. در آزمایش دوم MTP در CLI از قبل فعال بوده است.

## Strata
Models → Qwen4-35B-A3B → UD-IQ4_XS → expert mode در صورت نیاز → Drafting=DFlash2 → Computer use=Full performance → Load model. Context 64K، Read pictures خاموش. 116→179 tokens/s؛ تقریباً 20GB فایل تبدیل‌شده علاوه بر دانلود ~32GB؛ Full performance منابع GPU بیشتری اشغال می‌کند. DFlash2 helper speculative است، نه تصمیم‌گیر نهایی.

## Basalt
در گزارش رسمی نیازمند NVIDIA Blackwell / RTX 50؛ فایل مدل اختصاصی [34GB](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)؛ [engine](https://github.com/jesdga95/basalt) و [desktop](https://github.com/jesdga95/basalt-desktop) جدا. در Windows فایل‌های `cublas64_13.dll` و `cublasLt64_13.dll` کنار `basalt.exe` طبق راهنمای رسمی؛ installer بدون امضای دیجیتال گزارش شده، بنابراین اصالت فایل را مستقل بررسی کن و هشدار امنیتی را بی‌بررسی دور نزن. Context از 256K به 64K کاهش یافت؛ بدون tuning سرعت 226 tokens/s. در آزمون دوم با غیرفعال‌کردن قطع زودهنگام thinking سرعت 298 گزارش شده. نسخه غیررسمی RTX 40 آزمایش نشده. Desktop ممکن است خروجی را در فایل بنویسد؛ نویسنده از «Answer here in the chat.» استفاده کرد.

## Validation
هر بار version، context، مدل، quantization، baseline، سرعت، TTFT و correctness را ثبت کن. برای مشکلات [[Troubleshooting]] را بخوان.
