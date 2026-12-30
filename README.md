# Local AI Runtime Engineering

English-only, hardware-neutral knowledge base for AI agents and engineers. Select, size, configure, benchmark, troubleshoot and integrate local inference on supported hardware. Historical measurements from one RTX 5070 system are evidence, not universal rankings.

## Quick start

1. Open this repository as an agent workspace (or grant the agent read access through a GitHub connector).
2. Ask the agent to read [AGENTS.md](AGENTS.md), then only the relevant pages from [docs/INDEX.md](docs/INDEX.md).
3. For retrieval-based hosts, use [rag/README.md](rag/README.md) and [rag/manifest.json](rag/manifest.json). Index canonical English pages, not the full archive by default.
4. For skills-compatible hosts, discover or register the directories in [skills/README.md](skills/README.md) according to the host's instructions. Otherwise explicitly ask the agent to read the relevant SKILL.md. No universal slash command or automatic activation is assumed.
5. Use [the offline calculator](tools/README.md) for estimates, then confirm actual allocations and performance.

## Copy-ready prompts

### Read-only system audit

```text
Read AGENTS.md. Use the hardware inventory and backend guides. Inspect my actual
OS, CPU ISA, GPU/NPU, drivers, memory topology, available RAM/VRAM, disk, model
files and runtime versions. Do not install or change anything. Return observations,
unknowns, compatible candidates, source links and a prioritized diagnostic plan.
```

### Model sizing and selection

```text
Read docs/reference/Hardware-Calculations.md and docs/workflows/Runtime-Selection.md.
Given my hardware, intended model, context, concurrency and workload, calculate
weight storage, KV cache, workspace and reserve for every memory pool. State units,
assumptions, feasibility and uncertainty. Recommend compatible candidate models
and runtimes; do not assume RTX 5070 performance or invent missing metadata.
```

### Professional tuning

```text
Follow AGENTS.md and the runtime-tuning skill. Inspect installed help, model metadata
and official version-matched documentation. Capture a baseline, propose a minimal
reversible tuning sequence with predicted trade-offs, acceptance gates and rollback.
Do not apply changes until authorized. Separate estimates from measurements.
```

### Debugging

```text
Use docs/reference/Upstream-Sources.md and docs/troubleshooting/Troubleshooting.md.
Diagnose the supplied error/logs against my exact runtime, driver, model and OS.
Redact secrets. Rank evidence-supported causes, give read-only checks first,
and specify how to verify each proposed fix. Avoid reinstalling or disabling security.
```

### Benchmarking and agent quality

```text
Follow the benchmark-validation skill. Compare candidate configurations using the
same model revision, tokenizer, context, thinking policy, prompt, output budget
and cache state. Measure TTFT, prefill/decode rate, peak memory, failures and
correctness. Report raw runs, median and tails where meaningful, and confounders.
```

### RAG and integrations

```text
Use rag/manifest.json to retrieve only relevant canonical sections. Consult the
upstream directory and version-specific docs for stale or uncertain settings.
Recommend a minimal MCP/plugin/skill stack for my agent, with trust boundaries,
credential scopes, tool-schema token costs and a validation plan. Do not install.
```

### Shared local inference and gateway setup

```text
Read AGENTS.md and the gateway-deployment skill. Inspect my hardware and all
local AI clients, backend processes, model residency, context and available
memory. Use Context7 and official version-matched sources to verify LiteLLM
and/or 9Router. Select one bounded queue owner, calculate memory headroom, and
propose a local-only gateway setup using configs/gateways templates. Distinguish
actual waiting from 429 rejection and test streaming, cancellation, overload,
auth and rollback. Do not install or change services until authorized.
```

## Navigation

[Hardware equations](docs/reference/Hardware-Calculations.md) · [Backend compatibility](docs/reference/Hardware-Backends.md) · [Upstream settings and debugging](docs/reference/Upstream-Sources.md) · [Integrations](docs/workflows/Agent-Integrations.md) · [Multi-client scheduling](docs/workflows/Multi-Client-Scheduling.md) · [LiteLLM](docs/workflows/LiteLLM-Gateway.md) · [9Router](docs/workflows/9Router-Gateway.md) · [Gateway examples](configs/gateways/README.md) · [Work report](WORK-REPORT.md).

Scope: inference and agent integration, not model training. No installation, external access, local execution or configuration changes are authorized solely by these examples. Preserve originals and use reversible changes. No secrets or model binaries belong in this repository. The historical article remains unchanged; read only relevant excerpts.
