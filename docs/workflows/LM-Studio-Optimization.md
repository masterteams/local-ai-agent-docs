---
title: "LM Studio Optimization"
tags: [local-ai, agent-documentation]
---
# LM Studio Optimization

## Trigger / prerequisites
LM Studio 0.4.32، مدل Qwen4-35B-A3B UD-IQ4_XS، GPU 12GB در آزمایش مرجع؛ قبل از اعمال تغییرات VRAM و نسخه را بررسی کن و مجوز بگیر.

## Parameters
| Setting | Baseline | Tested value |
|---|---:|---:|
| GPU Offload | 11 | 41 (max) |
| Physical Batch Size | 512 | 2048 |
| Number of layers for which to force MoE weights onto CPU | 0 | 41 (max) |
| MoE Expert Cache (MiB) | 0 | 4336 |
| Speculative Decoding | Off | MTP |
| Max draft tokens | 3 | 2 |

## Procedure (only after authorization)
1. Pick a model → Open model loader → Manually choose model load parameters → Qwen 4 35B UD-IQ4_XS.
2. Show advanced settings را فعال کن؛ در غیر این صورت پارامترها پنهان می‌مانند.
3. GPU Offload=41 و **Physical Batch Size**=2048؛ **Evaluation Batch Size** را تغییر نده.
4. MoE CPU layers=41؛ MoE Expert Cache=4336 MiB.
5. Speculative Decoding=MTP و Max draft tokens=2.
6. Remember settings → Load Model؛ baseline و throughput جدید را ثبت کن.
7. Context Length را متناسب با ورودی انتخاب کن؛ آزمایش مرجع 65536 بوده است. Max Concurrent Predictions را می‌توان پیش‌فرض گذاشت.

## Failure / rollback
- VRAM کمتر: cache را کاهش بده؛ مقدار دقیق برای 8GB آزمایش نشده.
- RAM 32GB: احتمال paging؛ نسخه 3-bit کوچک‌تر در مقاله پیشنهاد شده است.
- load کند: eject و reload با همان تنظیمات؛ یک load کند گزارش شده.
- crash: کاهش Max draft tokens به 1 فقط پیشنهادِ آزمایش‌نشده نویسنده است.
- برآورد UI برابر 33.71GB بوده ولی مصرف GPU مشاهده‌شده کمی بیش از 9GB؛ این را تضمین مصرف ندان.

## Verification
مقایسه baseline/after با prompt و context ثابت، مشاهده پایداری و عدم افت صحت. مشاهده نویسنده 19→92 tokens/s و TTFT 40.7→10.1 ثانیه (هرکدام یک run) بوده است.
