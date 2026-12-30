---
title: "llama.cpp Server"
tags: [local-ai, agent-documentation]
---
# llama.cpp Server

## Preconditions
مجوز نصب/اجرا؛ Windows + NVIDIA برای دستور آزمایش‌شده؛ build b13723 یا نسخه سازگار، دو فایل GGUF مدل UD-IQ4_XS در پوشه `models` بدون تغییر نام؛ سایر runtimeها مدل را از GPU خارج کرده باشند.

## Windows command (exact source)
```powershell
.\llama-server -m models\Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf -c 65536 -np 1 --jinja --fit off -ngl all -ncmoe 40 --moe-cache-mib 4336 -lm dio -ub 1024 -b 1024 -bs --spec-type draft-mtp --spec-draft-n-max 2 --spec-draft-sampling probabilistic --spec-draft-n-ubatch 256 -ctkd q8_0 -ctvd q8_0 --prio 2 --poll 100 --offline --port 9940
```

## Linux variant (provided but untested)
```bash
./llama-server -m models/Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf -c 65536 -np 1 --jinja --fit off -ngl all -ncmoe 40 --moe-cache-mib 4336 -lm dio -ub 1024 -b 1024 -bs --spec-type draft-mtp --spec-draft-n-max 2 --spec-draft-sampling probabilistic --spec-draft-n-ubatch 256 -ctkd q8_0 -ctvd q8_0 --prio 2 --poll 100 --offline --port 9940
```

## Mac Apple Silicon M1+ (untested)
```bash
llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M -c 65536 --no-mmproj --moe-cache-fit
```

## Procedure
1. نسخه binary و پشتیبانی flagها را بررسی کن؛ منابع: [release b13723](https://github.com/ggml-org/llama.cpp/releases/tag/b13723) و [server flags](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md).
2. دو shard مدل را از [Hugging Face](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-IQ4_XS) دریافت کن، پس از تأیید کاربر.
3. مسیر را مطابق دستور تنظیم کن؛ سرور را فقط پس از مجوز اجرا کن.
4. `http://localhost:9940` را باز کن و خروجی/latency را اندازه بگیر.

## Flag contracts
`-m`: shard اول؛ `-c`: context؛ `-np`: parallel chats؛ `--jinja`: template؛ `--fit off`: auto-fit off؛ `-ngl all`: GPU layers؛ `-ncmoe 40`: expert CPU layers؛ `--moe-cache-mib 4336`: cache؛ `-lm dio`: direct I/O؛ `-ub 1024 -b 1024`: prompt batches؛ `-bs`: GPU sampling (experimental)؛ `--spec-type draft-mtp`: MTP؛ `--spec-draft-n-max 2`: max draft؛ `--spec-draft-sampling probabilistic`: draft sampling؛ `--spec-draft-n-ubatch 256`: draft microbatch؛ `-ctkd q8_0 -ctvd q8_0`: cache quantization؛ `--prio 2`: high priority؛ `--poll 100`: CPU polling؛ `--offline`: offline؛ `--port 9940`: local port.

## Recovery
صفحه سفید: refresh؛ کندی PC: حذف `--prio 2` با مجوز؛ حافظه کمتر: کاهش cache با آزمون؛ توقف: پایان فرایند سرور. سرعت مرجع 127 tokens/s است؛ نسخه قدیمی b13584 در آزمایش دوم نیز استفاده شده است.
