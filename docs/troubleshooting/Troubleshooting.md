# Troubleshooting runbook

Start read-only: [inventory](../workflows/Environment-and-Tuning.md), [upstream sources](../reference/Upstream-Sources.md), [memory equations](../reference/Hardware-Calculations.md). Reproduce minimal failing case, capture sanitized logs and compare last known good configuration. Do not change multiple factors or reinstall blindly.

| Symptom | Check and candidate fix | Verification |
|---|---|---|
| No GPU/offload | actual placement, build/driver/device compatibility, device visibility | logs and utilization confirm intended backend |
| OOM/load failure | per-pool allocation, KV, batch, auxiliary model, competing processes; reduce context/batch/concurrency or choose smaller model | repeat load and peak-memory test |
| Low decode throughput | weight/KV traffic, CPU fallback, cache misses, paging, link bandwidth, thermals | fixed warm workload, telemetry |
| Slow TTFT | load vs prefill vs queue, long context/tool schemas, cold cache | separate timings and matched prompt |
| Wrong/gibberish/repetition | tokenizer/template/BOS/EOS, model integrity, quantization, sampling, stop handling | known correctness cases |
| Broken tool calls | model's native template/parser, tool schema, endpoint compatibility | dry-run schema validation |
| Multi-GPU imbalance | per-device split/replication, link and NUMA, unsupported kernels | per-device logs/peak use |
| LM Studio anomalous load | eject/reload with same settings; cause unknown | multiple repeated loads |
| LM Studio draft=2 crash | test 1 only if supported/authorized (source suggestion, not tested) | no crash plus quality |
| Small VRAM / 32 GB host RAM | reduce expert cache; smaller quant/model if paging | actual per-pool headroom |
| llama.cpp blank browser | refresh; check health/log/listener | browser/API response |
| llama.cpp host sluggish | remove high priority option if used; inspect threads/polling | responsiveness and throughput |
| Strata stalled/space pressure | engine/helper readiness, RAM/disk, conversion cache; supported doctor | clean diagnostic and load |
| Basalt startup/DLL warning | official platform/pack, runtime dependency and artifact integrity; do not bypass security | documented doctor and smoke test |
| Remote API timeout/503 | listener/auth, queue, concurrency, memory, client timeout | controlled requests and logs |

Stop on unsupported device, untrusted artifact, unexplained repeated crashes, insufficient memory or missing authorization. Report unresolved causes with evidence; roll back authorized changes if gates fail. [Evaluation](../reference/Evaluation-Suite.md).

## Shared inference and gateways
Read [multi-client scheduling](../workflows/Multi-Client-Scheduling.md) and [gateway validation](../reference/Gateway-Validation.md) for simultaneous clients, unexpected 429/503/408, stalled streams, duplicate generation, or gateway routing errors. Distinguish rejected requests from queued requests; verify actual backend active count and model residency. Avoid retry amplification, direct-client bypass and automatic external fallback. Inspect gateway-specific diagnostics in [LiteLLM](../workflows/LiteLLM-Gateway.md) or [9Router](../workflows/9Router-Gateway.md).
