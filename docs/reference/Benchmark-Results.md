---
title: "Benchmark Results"
tags: [local-ai, agent-documentation]
---
# Benchmark Results

## آزمایش اول — tokens/s
| Runtime | Default | Tuned | نکته |
|---|---:|---:|---|
| LM Studio | 19 | 92 | یک load کند نزدیک 40؛ با لحاظ آن میانگین 71 |
| llama.cpp | — | 127 | فرمان کامل |
| Unsloth | 61 | 161 | context متفاوت؛ Auto → MTP |
| Strata | 116 | 179 | DFlash2 + Full performance |
| Basalt | 226 | 226 | بدون تغییر سرعت؛ context به 64K کاهش یافت |

## آزمایش دوم — tokens/s
| Runtime | Initial | Best | TTFT سند طولانی، ثانیه |
|---|---:|---:|---|
| Ollama | 43 | 75 | 14.7 سپس 10.5 |
| LM Studio | 20 | 101 | 36.5 سپس 10.0 |
| llama.cpp | 102 | 142 | 6.1 سپس 9.5 |
| Unsloth | 170 | تنظیم نشده | 5.9 |
| Strata | 131 | 238 | 3.6 در هر دو |
| Basalt | 268 | 298 | 1.9 در هر دو |

## مشاهدات تکمیلی
- LM Studio سند 18,888 توکنی: 40.7 → 10.1 ثانیه TTFT؛ هر مقدار فقط یک اجرا.
- llama.cpp در یک اجرای فرمان مقاله در آزمایش دوم به 148 رسید؛ مقدار جدول best برابر 142 است.
- Ollama در آزمون بعدی نویسنده حدود 90 tokens/s گزارش شده؛ این نتیجه جزو دو جدول اصلی نیست.
- Ollama در آزمون story خروجی نهایی تولید کرد، در حالی که چند برنامه دیگر هنوز thinking داشتند.
- Basalt برای دستیابی به 298، محدودسازی پیش‌فرض thinking را غیرفعال کرد.

## داده خام آزمایش اول
| Setup | Runs (tokens/s) | Mean reported |
|---|---|---:|
| LM Studio default | 18.6, 18.7, 19.2 | 19 |
| LM Studio tuned | 91.7, 90.2, 94.4 | 92 |
| LM Studio slow load | 41.6, 39.3 | 40 |
| llama.cpp | 125.1, 125.0, 129.6 | 127 |
| Unsloth Auto | 58.0, 62.0, 63.6, 61.4, 58.1 | 61 |
| Unsloth MTP | 156.8, 166.6, 160.9 | 161 |
| Strata default | 117.0, 116.6, 113.9 | 116 |
| Strata tuned | 187.6, 172.6, 177.0 | 179 |
| Basalt | 233, 202, 242 | 226 |

Ollama 8-job default: 42.4, 42.9 (43)؛ tuned: 75.2, 74.8, 75.0 (75). به [[Benchmark-Methodology]] مراجعه کنید.
