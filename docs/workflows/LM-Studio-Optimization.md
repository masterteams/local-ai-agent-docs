# LM Studio optimization

## General workflow
Check [system requirements](https://lmstudio.ai/docs/app/system-requirements), backend/build and model architecture. Use lms ls to inventory models if installed; lms load supports memory estimation with --estimate-only in documented builds (confirm help first; lms may start the app). Inspect actual allocation and runtime logs. Tune GPU offload, context, physical batch, cache and concurrency in the supported load options. MoE and MTP parameters are not generic dense-model settings.

## Historical profile only
LM Studio 0.4.32, Windows, Qwen4-35B-A3B UD-IQ4_XS, RTX 5070 12 GB, RAM 64 GB.

| Exact UI setting | Before | Tested |
|---|---:|---:|
| GPU Offload | 11 | 41 (max) |
| Physical Batch Size | 512 | 2048 |
| Number of layers for which to force MoE weights onto CPU | 0 | 41 (max) |
| MoE Expert Cache (MiB) | 0 | 4336 |
| Speculative Decoding | Off | MTP |
| Max draft tokens | 3 | 2 |

After authorization: Pick a model → Open model loader → Manually choose model load parameters → model → Show advanced settings. Set the six values only if reproducing the same supported profile. Do not confuse Physical Batch Size with Evaluation Batch Size. Remember settings → Load Model. Historical context 65536, concurrency one for the second experiment; author also reported a fast load with defaults for context/concurrency. For other hardware calculate budget and adjust one factor at a time.

Historical results 19→92 tok/s; one slow load near 40 in 13 loads; including slow runs mean ~71. Long prompt 18,888 tokens TTFT 40.7→10.1 s (one run each). UI estimate 33.71 GB versus observed slightly over 9 GB VRAM is not a universal estimator correction. Lower expert cache for smaller VRAM; 32 GB RAM may page with ~32 GB model, consider smaller 3-bit file. Eject/reload on anomalous slow load. Draft count 1 was suggested for crashes but not tested by author. MTP-off advice from an older different-model test is not transferable.

Verify same context/prompt, peak memory, correctness and repeated results. [CLI load/estimate](https://lmstudio.ai/docs/cli/local-models/load) · [source directory](../reference/Upstream-Sources.md) · [tuning](Environment-and-Tuning.md).
