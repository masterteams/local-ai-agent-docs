# Runtime concepts

Inference has distinct phases: model loading, tokenization, prompt processing (prefill), autoregressive generation (decode), and optional tools/postprocessing. A desktop app may embed an engine; a server exposes an API. LM Studio, Ollama and standalone llama.cpp are different products even when related engine code is used.

- **Dense:** most weights participate in each token. **MoE:** a router selects experts; total parameters govern storage, active experts plus shared layers help estimate traffic and compute.
- **GGUF:** model tensor/metadata container; architecture, quantization, shard and template support depend on runtime version. Safetensors, MLX and proprietary packs are not interchangeable by renaming.
- **Quantization:** reduced precision trades capacity, quality, kernel performance and dequantization work. Effective bits include block metadata and mixed precision.
- **Context:** system instructions, history, user prompt, tool schemas/results, retrieved material and output share the usable token budget. 64K commonly means 65,536 tokens. Native and configured limits differ.
- **KV cache:** attention state grows with cached tokens for conventional full attention; GQA/MQA reduce KV heads. Hybrid, windowed and latent architectures require specialized accounting.
- **Expert cache:** frequently used MoE weights resident in fast memory. Hit rate is workload-dependent.
- **Offload:** place weights or computation in another memory/device tier. CPU computation differs from moving weights across PCIe.
- **Unified memory:** CPU/accelerator share physical memory; GPU allocations are not additional RAM.
- **MTP:** model-supported multi-token drafting and verification. **DFlash2:** separate compatible draft helper in the historical Strata profile. Verify model/backend support; speculation has verification cost and quality/sampling constraints.
- **Eject/unload:** release resident model without deleting files.
- **Flash attention:** IO-aware attention implementation; compatible kernels may reduce traffic/workspace, not eliminate KV storage.

Metrics: TTFT is time to first generated token (define client/server boundary). Prefill rate and decode rate are separate. End-to-end latency includes queueing, load, prefill, decode and tool overhead. Aggregate throughput differs from per-request throughput; visible and reasoning tokens must be distinguished. Quality is a separate metric.

See [equations](../reference/Hardware-Calculations.md), [sources](../reference/Upstream-Sources.md) and [index](../INDEX.md).
