# Multi-client inference and resource scheduling

## Objective and boundaries

Prevent concurrent local AI clients from overcommitting dedicated VRAM, shared memory, host RAM or CPU. Applies to single- and multi-device machines. Inspect the system before deployment; no installation, service restart or configuration change without authorization. Read [memory equations](../reference/Hardware-Calculations.md), [environment inspection](Environment-and-Tuning.md) and [security](Security-and-Privacy.md).

## Architecture selection

| Design | Admission and waiting owner | Use when |
|---|---|---|
| Clients -> one Ollama server | Runtime queue | Minimal overhead |
| Clients -> one LM Studio model | Model prediction scheduling | Desktop workflow |
| Clients -> one llama.cpp server | Server slots | Explicit engine control |
| Clients -> LiteLLM OR 9Router -> one runtime | Runtime queue; gateway routing/auth | Shared API and policy |
| Clients -> bounded scheduler -> gateway/runtime | Shared resource scheduler | Multiple engines or global resource constraints |

One gateway is usually enough. Both can be chained when they solve distinct needs (e.g. 9Router -> LiteLLM -> one local runtime), but never create cycles or alternate paths to the same GPU. Neither gateway is a general GPU memory manager. A limiter per model, deployment, key or process does not guarantee a device-wide limit. Every local consumer, including embeddings, reranking, vision and background jobs, must share admission control, use a separate verified pool, or be explicitly accounted for as unmanaged. Apps with embedded engines cannot be controlled just by configuring a remote gateway.

## Capacity and starting profile

Plan against minimum observed available memory under normal co-running apps, not the highest reading. Check GB versus GiB. Initial example for 4–6 GiB free dedicated VRAM: concurrency 1, one resident model, context 2048–4096, output 256–1024 tokens, waiting queue 8–16 (expand after measuring), reserve 1 GiB as an illustrative starting point. Select a compatible small quantized model, e.g. 1–4B candidates, or measured CPU/partial offload. None of these numbers guarantees fit. Use actual model metadata, workspace and logs.

    min_available >= weights + peak_KV + workspace + auxiliary + reserve

For unified memory count shared physical allocations once. For multiple devices enforce budgets per device. For unknown hardware recalculate rather than reuse the example. Test maximum prompt and generation, cold and warm loads, model switching and external workload changes. Never evict an active model. Do not treat swap as practical inference capacity.

## Runtime-owned queue: first choice

### Ollama
See [official FAQ](https://docs.ollama.com/faq) and [context guidance](https://docs.ollama.com/context-length). Use [example environment](../../configs/gateways/ollama-low-memory.env.example): OLLAMA_NUM_PARALLEL=1, OLLAMA_MAX_LOADED_MODELS=1, OLLAMA_MAX_QUEUE=16, OLLAMA_CONTEXT_LENGTH=4096. Bind loopback. Queued requests may get 503 if the queue is full; queue limit is not a RAM budget. Context and keep_alive may be overridden by API callers; enforce a trusted policy. Parallelism affects context memory. Confirm one real serving process, ollama ps, memory and server logs. Do not accidentally start a second server.

Set environment on the serving process, not just a client. Windows: stop the authorized existing tray/server instance and launch with the selected environment, or configure the documented user environment and restart the app. Linux: inspect the service owner and unit; use a scoped service override if applicable and authorized; restart the same instance. macOS: use documented app launch environment. Record original values for rollback. See [runtime workflows](Other-Runtimes.md).

### LM Studio
For supported llama.cpp engine versions, set Max Concurrent Predictions=1 in advanced model load options; load one model, restrict other model/JIT loading, choose context and batch based on actual fit. Initial physical batch 128–256 is only a trial, not a guarantee. Disable unsupported speculative decoding during baseline. Verify queued requests and actual memory; do not assume a global cap across multiple loaded models or all backends. See [parallel requests](https://lmstudio.ai/docs/app/advanced/parallel-requests) and [optimization](LM-Studio-Optimization.md).

### llama.cpp
Inspect installed help. Example: llama-server -m model.gguf -np 1 -c 4096 --host 127.0.0.1 --port 8080. Set placement according to fit; confirm actual context per slot and backlog behavior on the chosen build. See [server guide](llama-cpp-Server.md) and [upstream options](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md).

## Gateway choice

- [LiteLLM](LiteLLM-Gateway.md): explicit YAML, local provider mapping, authentication, model policy, optional database/Redis; rejection-based caps and version-specific limited queue features.
- [9Router](9Router-Gateway.md): dashboard-first custom providers, client configuration and model aliases/combos. No verified global GPU reservation or FIFO contract.
- For ordinary coding tools using streaming, prefer runtime-owned waiting. If they cannot tolerate long waits or queues reject requests, add a bounded shared admission service.

## Shared scheduler contract (design, not implemented)

States: RECEIVED -> WAITING -> ADMITTED -> RUNNING -> COMPLETED, FAILED or CANCELLED. Reject invalid model/input, oversized request and full queue before forwarding. Use a single admission owner per resource pool and atomic reservation; a process-local semaphore does not coordinate multiple workers or engines. Hold reservation through full stream consumption and backend completion/cancellation, not merely response headers. If disconnect or timeout occurs, verify backend stopped before releasing the slot; quarantine the resource if termination is unknown. Keep one resident model initially; model changes serialize with active jobs and account for load peak. Do not trust caller-supplied GPU cost or priority blindly.

Illustrative policy: global active generation=1, queue=16, FIFO with optional bounded priority and aging, per-client outstanding cap=4, request/token/byte limits, explicit queue deadline, execution deadline and retry budget, local-only routing. Use backpressure (429 or 503 with Retry-After when appropriate), bounded exponential backoff with jitter, circuit breaker after repeated failures, and reject new work when health or available memory is unsafe. Never retry partially streamed responses or non-idempotent tool actions automatically. Scheduler must cap all API paths including embeddings and multimodal, or reject unsupported ones. Prefer failing closed over admitting work after a coordination failure. Redis or a database can coordinate leases but does not itself implement these invariants.

Queue estimate: with one worker and mean service time E[S], utilization rho=lambda*E[S] (lambda in requests/s). For sustained stability require rho < 1; bursts still need a bounded queue. Approximate wait for n equal-duration jobs ahead: n*E[S] plus current remaining work. Little's Law L=lambda*W applies to stable observed systems, not a hard latency guarantee. For measured 20s service time, 4 waiting jobs imply roughly 80s plus active remaining time; choose client read/deadline budget accordingly. Cap long generations to prevent starvation. Report queue wait separately from prefill, decode and TTFT.

## Verification and rollback

Before switching clients, capture baseline and configuration snapshot. Run [gateway acceptance plan](../reference/Gateway-Validation.md) using short synthetic prompts, first single request then two and bounded bursts. Verify backend active count and resident model count, peak memory, queue timeout, disconnect recovery, full queue and no external fallback. Do not intentionally induce OOM on a working machine. Roll back client endpoints, stop only the new gateway, restore previous runtime config and verify baseline; retain state backups securely. If tests cannot run, mark NOT RUN and do not claim crash prevention.
