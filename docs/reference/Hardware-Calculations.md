# Hardware-independent capacity and performance equations

Use exact tensor metadata, measured available memory and observed allocation logs whenever possible. Equations are estimates, not promises. The [calculator](../../tools/README.md) implements the basic conventional-attention case.

## Units and weight storage

1 GB = 10^9 bytes; 1 GiB = 2^30 bytes; 1 MiB = 2^20 bytes. Advertised bandwidth in GB/s is normally decimal. P is a parameter count, not gigabytes.

```text
W_ideal = P_total * bits_per_weight / 8
W_exact = sum(tensor_storage_bytes_i)
effective_bits_per_weight = 8 * W_exact / P_total
W_GiB = W_bytes / 2^30
```

For blocks of N weights occupying S bytes, effective bits = 8*S/N; account for scales, padding, mixed tensor precision, embeddings, metadata and auxiliary weights. Use actual tensor sizes for memory and summed shard sizes for disk. Compression/download size is not necessarily loaded size.

| Parameters | FP16 ideal GB | INT8 ideal GB | 4-bit ideal GB |
|---:|---:|---:|---:|
| 1B | 2 | 1 | 0.5 |
| 3B | 6 | 3 | 1.5 |
| 7B | 14 | 7 | 3.5 |
| 14B | 28 | 14 | 7 |
| 32B | 64 | 32 | 16 |
| 70B | 140 | 70 | 35 |

MoE total weights still need storage. With identical routed experts, P_active ≈ P_shared + (k/E)*P_routed for k selected out of E; real architectures may differ. Use active parameters only for approximate compute/traffic, not total storage. Account for all expert tiers, cache misses and transfers.

## KV cache and context

For conventional full decoder attention with homogeneous layers:

```text
K_per_token = L * H_kv * D_k * bytes_per_key
V_per_token = L * H_kv * D_v * bytes_per_value
KV_per_token = K_per_token + V_per_token
KV_bytes = KV_per_token * sum(allocated_tokens_per_sequence)
# equal dimensions/precision and equal independent allocations:
KV_bytes = 2 * L * H_kv * D * bytes_per_element * C * S
```

L = attention layers, H_kv = KV heads (not query heads), D = head dimension, C = allocated tokens per sequence, S = concurrent independent sequences. FP16/BF16 use 2 bytes per element. Quantized caches need effective block bytes. Sum layer-specific values for heterogeneous models. Windowed layers may cap cached tokens; MLA, recurrent/state-space, hybrid and cross-attention architectures need their own equations. Runtime block rounding, prefix sharing, metadata, static pools and offload alter actual allocation. Do not multiply an already shared total context pool by concurrency again.

```text
required_context = system + history + input + tool_schema
                   + retrieved_chunks + tool_results + output_reserve
usable_context <= min(native_model_limit, runtime_request_limit)
C_max_est = floor((M_available - W - workspace - auxiliary - reserve)
                  / (S * KV_per_token))
```

Use actual tokenizer/template and account for reasoning tokens where applicable. Clamp C_max to zero and verified native/runtime limits; negative fixed headroom means no fit. Workspace can vary with context and batch. Recalculate and measure.

## Per-pool capacity, offload and disk

```text
required_pool = weights_pool + KV_pool + workspace_pool + auxiliary_pool + reserve_pool
headroom_pool = available_pool - required_pool
fit_candidate = all constrained pools have nonnegative headroom
disk_required = model_shards + conversion_outputs + temporary_peak + caches + reserve
```

Available memory is measured before proposed loading; do not subtract OS usage twice. Reserve is explicit and adjustable; no universal percentage. For dedicated GPUs, test each VRAM pool and host RAM separately, including pinned host copies and staging. For unified memory, account once for shared physical allocations and check OS/runtime accelerator limits. Do not sum GPU VRAM and RAM and assume an arbitrary model fits. Multi-GPU layer/expert/tensor splits need per-device weights, replicated buffers, KV ownership and interconnect support. A rough equal-layer weight fraction is only a starting estimate; tensor sizes are nonuniform. Disk paging can destroy latency; do not equate swap with practical RAM.

## Throughput and latency planning

```text
BW_peak_bytes_s = bus_width_bits / 8 * effective_transfer_rate_per_pin
BW_sustained = measured_transfer_bytes / elapsed_seconds
F_dense_approx = 2 * P_active  # FLOPs/token for weight matmuls only
r_bw = BW_sustained_bytes_s / estimated_bytes_moved_per_token
r_compute = effective_FLOPs_per_second / FLOPs_per_token
r_roofline_est <= min(r_bw, r_compute)
t_serial_transfer = bytes_transferred_per_token / sustained_link_bytes_s
t_total = t_queue + t_load + t_prefill + t_decode + t_tools + other_overhead
t_decode_est = generated_tokens / measured_decode_tokens_s
```

Count weight reads, KV reads/writes, dequantization, attention, transfers and auxiliary costs. FLOPs convention counts multiply-add as two operations; active parameter approximation excludes attention/context overhead. Do not mix TOPS with FLOPs or use FP16 peaks for unsupported quantized kernels. Bandwidth ceiling assumes the specified traffic; cache reuse, batch and speculation change bytes/token. Multiple serial stages add time; overlapped stages are bounded by the slowest resource, not sum of peak bandwidths. Use measured sustained memory and link rates rather than vendor peaks. Batch can amortize weights across sequences but increases KV and latency. Speculative decode speed depends on accepted tokens per verification cycle, draft/verify cost and acceptance distribution; estimate measured committed tokens / wall time, not guesses / second.

Approximate full-attention score/value matmul work per decoded token is 4*L*H_query*D*T FLOPs for T cached tokens, excluding projections and other operations; hybrid layers differ. Prefill is generally more compute-heavy; decode often bandwidth-limited, but measure rather than assume.

## Worked examples (illustrative, not tested)

A conventional 7B model at ideal 4 bits: 3.5 GB = 3.26 GiB. Assume 32 attention layers, 8 KV heads, head dimension 128, FP16 cache. KV/token = 131,072 bytes (128 KiB); at 8,192 tokens = 1 GiB; at 32,768 = 4 GiB per independent sequence. Four sequences at 8,192 = 4 GiB. Assume actual weights 4.0 GiB, workspace 0.8 GiB, reserve 1.0 GiB, auxiliary 0. A GPU with 8 GiB available has 2.2 GiB left for KV (about 18,022 tokens at S=1 before rounding/other limits; about 4,505 at S=4). A 16 GiB unified pool with 4 GiB already in use has 12 GiB available, not 16+12. Subtract model, workspace and reserve from 12 GiB once. On CPU-only with sustained 45 GB/s and estimated 4.5 GB/token, rough bandwidth ceiling is 10 tokens/s under those assumptions; on a GPU at 400 GB/s and identical traffic, ~89 tokens/s, not guaranteed. MoE and offload need different traffic estimates.

## Acceptance

Record actual weight allocation, KV pool, per-device memory, peak workspace, prompt length, output rate, thermal and paging behavior. Reconcile estimate versus observation; if unsupported architecture or unknown metadata, report UNKNOWN rather than false precision.

References: [Transformers caching](https://huggingface.co/docs/transformers/main/cache_explanation), [cache strategies](https://huggingface.co/docs/transformers/main/kv_cache), [llama.cpp build](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md), [upstream directory](Upstream-Sources.md). [Index](../INDEX.md).
