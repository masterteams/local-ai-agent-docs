# Runtime selection

## Inputs and decision procedure

Collect actual hardware, available memory, OS/driver, model architecture/license/format, desired context and concurrency, workload (chat, code, RAG, batch, vision, tools), latency/quality objectives and installation constraints. Use [backends](../reference/Hardware-Backends.md) and [equations](../reference/Hardware-Calculations.md).

1. Filter by exact platform/backend/model compatibility and required API/tools/features. Do not infer support from a vendor name.
2. Estimate capacity per pool, including auxiliary models and disk. Reject infeasible configurations or reduce context, quantization, concurrency or model size; check quality trade-offs.
3. Select a minimal candidate set: LM Studio for UI and supported CLI; Ollama for existing integrations and local API; llama.cpp for granular GGUF controls; Unsloth Studio for supported engines and model workflows; Strata for supported memory-tiered/drafting profiles; Basalt for supported Blackwell platforms and model packs. For high-concurrency serving consider supported vLLM or TensorRT-LLM; for Apple Silicon consider MLX-LM; CPU/NPU specialists only with verified compatibility.
4. Prefer tuning an already working runtime before migration. Use [environment and tuning](Environment-and-Tuning.md) to compare on identical workloads.
5. Report candidates, source revision, memory/disk cost, API/tool support, setup complexity, evidence and uncertainty. Reject unsupported or unsafe candidates.

## Historical decisions, not default rules

The article recommended Basalt on RTX 50 with a 34 GB pack, Unsloth or Strata for alternatives, LM Studio six-setting optimization, Ollama for existing connectors, llama.cpp for CLI. It reported ~20 GB extra Strata storage; AMD support claims were not tested. Current Basalt upstream also lists integrated Blackwell platforms; see [sources](../reference/Upstream-Sources.md). Verify every model and platform anew. A smaller fully resident model may outperform a larger offloaded model; evaluate the actual task quality.

Exit: ranked compatible test candidates (not guaranteed speed ranking), assumptions and a benchmark plan. If hardware is unknown, give conditional branches, not personalized claims. [Index](../INDEX.md).
