# llama.cpp server

## Portable procedure
Choose a compatible build from upstream. Inspect llama-server --version and --help; select a supported backend, compatible model shards and explicit loopback binding. Calculate context and offload before launch. Start small, verify actual placement and health, test a short request, then scale. For CPU-only select CPU build/zero GPU layers when supported; for GPU/Metal/HIP/SYCL/Vulkan check matching build docs. For multi-GPU consult supported split modes and per-device fit. Do not assume any historical flag exists in a new build.

## Exact historical command (Windows NVIDIA, b13723)
Prerequisites: authorized download/launch, both ~32 GB GGUF shards unchanged in models folder; unload other model runtimes. This archival command is not a safe general default. Verify flags, memory and network binding before running.
```powershell
.\llama-server -m models\Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf -c 65536 -np 1 --jinja --fit off -ngl all -ncmoe 40 --moe-cache-mib 4336 -lm dio -ub 1024 -b 1024 -bs --spec-type draft-mtp --spec-draft-n-max 2 --spec-draft-sampling probabilistic --spec-draft-n-ubatch 256 -ctkd q8_0 -ctvd q8_0 --prio 2 --poll 100 --offline --port 9940
```
Linux equivalent supplied but not tested:
```bash
./llama-server -m models/Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf -c 65536 -np 1 --jinja --fit off -ngl all -ncmoe 40 --moe-cache-mib 4336 -lm dio -ub 1024 -b 1024 -bs --spec-type draft-mtp --spec-draft-n-max 2 --spec-draft-sampling probabilistic --spec-draft-n-ubatch 256 -ctkd q8_0 -ctvd q8_0 --prio 2 --poll 100 --offline --port 9940
```
Apple Silicon M1+ example supplied but not tested; may download a different quantization:
```bash
llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M -c 65536 --no-mmproj --moe-cache-fit
```

Flag interpretation in historical source: -m first shard; -c context; -np parallel; --jinja model template; --fit off disables auto-fit; -ngl all GPU layers; -ncmoe 40 CPU MoE layers; --moe-cache-mib 4336 expert cache; -lm dio direct IO; -ub/-b 1024 microbatch/batch; -bs experimental backend sampling; --spec-type draft-mtp MTP; --spec-draft-n-max 2 draft limit; --spec-draft-sampling probabilistic sampling; --spec-draft-n-ubatch 256 draft microbatch; -ctkd/-ctvd q8_0 draft cache types; --prio 2 priority; --poll 100 polling; --offline avoids model network retrieval (not a firewall or authorization mechanism); --port 9940 port. Verify exact flag semantics against installed build.

The author used http://localhost:9940, observed blank browser once (refresh), suggested removing --prio 2 if system sluggish, lower expert cache on smaller GPU, and stopping the server to unload. Historical rate 127 tok/s; older b13584 in second test. Use explicit --host 127.0.0.1 only if supported and inspect listener; never rely on --offline to prevent network access.

[Build docs](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md) · [server flags](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) · [benchmark](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md) · [historical release](https://github.com/ggml-org/llama.cpp/releases/tag/b13723) · [historical model shards](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-IQ4_XS). [Security](Security-and-Privacy.md).
