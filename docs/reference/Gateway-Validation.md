# Gateway acceptance and overload validation

Use before migrating multiple clients to LiteLLM, 9Router or a shared queue. Synthetic, short requests only. Authorization required for requests, load tests and configuration changes. No destructive stress or deliberate OOM. Inspect hardware headroom first; stop on instability or unexpected memory pressure.

## Record
OS, available RAM/VRAM minimum, runtime and gateway versions, model/quant/context, listening addresses, queue owner, max active and waiting, timeout/retry behavior, process count, model residency, client endpoints and expected route. Capture prior configs and state backup; do not collect keys or private prompts. Use backend telemetry rather than gateway HTTP concurrency alone.

| Gate | Method | Acceptance |
|---|---|---|
| Direct backend | One small prompt and model list | Correct local model; sane memory |
| Auth | Model request without/with valid key | Unauthorized denied where required; scoped key only approved model |
| Route | /v1/models, short chat | Exact model ID maps to intended local backend |
| Streaming | Consume full SSE stream | Complete output, release only after backend finishes |
| Two clients | Start two short requests together | One backend active if configured; second waits or rejects according to declared policy |
| Overload | Small bounded burst, within safe memory limits; preferably mock backend | Waiting cap and documented status; no unbounded retries |
| Disconnect | Cancel one short request | Verify backend terminates or reservation remains until completion |
| Timeout | Controlled queue/execute delay, ideally mock | Predictable timeout, no duplicate generation |
| Residency | Observe model changes, embedding and other consumers | No unauthorized overlapping loads; headroom holds |
| Outbound | Inspect approved network logs while using synthetic prompt | No unintended external provider or data transfer |
| Recovery | Stop/restart authorized gateway or mock failure | No retry storm, no stale reservation, local recovery |
| Regression | Structured output/tool-call dry run, RAG | Required semantics preserved |

Separate expected 429 (reject policy) from 503 (queue full/overload), 408/504 (deadlines) and provider-specific behavior; verify exact version. Record queue wait, TTFT, total time, status, retries, active count, resident models, peak memory, correctness and source/version. Do not claim FIFO from response completion order. Invariant for strict queue: never more admitted/running jobs than resource budget; no slot leakage after cancellation, no release before backend termination.

## Minimal synthetic smoke request
Use an API client configured with gateway base URL, actual model ID and secret supplied via protected environment. Example payload (not credentials):

```json
{"model":"local-chat","messages":[{"role":"user","content":"Reply with OK."}],"max_tokens":16,"stream":false}
```

For 9Router substitute actual exposed ID. GET /v1/models and POST /v1/chat/completions are common paths; verify installed support. Client timeout must cover queue plus processing, not just generation. For streaming, repeat with stream true; consume to completion. Avoid external log collectors. Actual tests NOT RUN by documentation authors.

[Scheduling](../workflows/Multi-Client-Scheduling.md) · [LiteLLM](../workflows/LiteLLM-Gateway.md) · [9Router](../workflows/9Router-Gateway.md).
