---
title: "Troubleshooting"
tags: [local-ai, agent-documentation]
---
# Troubleshooting

## Diagnosis workflow
1. سیستم، مدل، فایل، GPU offload، VRAM/RAM، context، تنظیمات و نسخه را بدون تغییر بررسی کن.
2. baseline با prompt ثابت بگیر؛ eval rate را از prompt eval rate جدا کن.
3. فقط یک تغییر مجاز در هر مرحله اعمال و ثبت کن؛ در مقاله اثر مستقل شش تنظیم LM Studio اندازه‌گیری نشده است.
4. بعد از هر تغییر سرعت، TTFT، مصرف حافظه، پایداری و پاسخ صحیح را بررسی کن.

## Known cases
| Symptom | Source-backed action | Caveat |
|---|---|---|
| LM Studio slow load | eject/reload | علت یک load کند مشخص نشده |
| LM Studio crash with draft=2 | draft=1 را برای آزمون پیشنهاد بده | نویسنده شخصاً 1 را آزمایش نکرده |
| VRAM <12GB | lower expert cache | مقدار دقیق نامعلوم |
| RAM 32GB | مدل 3-bit کوچک‌تر | احتمال paging؛ آزمایش نشده |
| llama.cpp blank chat page | refresh browser | یک بار گزارش شده |
| PC sluggish with llama.cpp | remove `--prio 2` | نیازمند مجوز تغییر |
| Ollama unexpectedly slow | بررسی استفاده واقعی از GPU | راهنمای خارجی در مقاله |
| Basalt warning | اعتبار فایل و امضا را بررسی کن | هشدار را کورکورانه bypass نکن |
| Strata disk pressure | ظرفیت مدل و کپی اضافی را بررسی کن | ~20GB اضافه گزارش شده |

## Exit criteria
مشکل بازتولید/رفع شده و تفاوت قبل و بعد ثبت شده، یا به‌صورت unresolved با شواهد مشخص گزارش شود.
