# Environment inspection and controlled tuning

## Read-only discovery

Use existing commands only; inspect help and permissions first. Do not install missing tools during discovery. Examples: Windows PowerShell Get-CimInstance Win32_Processor and Win32_VideoController, Get-CimInstance Win32_OperatingSystem, Get-PSDrive; Linux lscpu, free -b, lspci, df -h; macOS system_profiler SPHardwareDataType SPDisplaysDataType, vm_stat, df -h. Windows display-controller AdapterRAM can be inaccurate; prefer vendor tools/runtime logs. On supported NVIDIA systems nvidia-smi reports devices, driver, memory and utilization; ROCm amd-smi or rocm-smi, Intel vendor tools, and OS GPU monitors are alternatives depending on installed stack. Check unified-memory pressure, paging, NUMA and interconnect. Do not use administrative changes to obtain diagnostics by default.

Inventory installed executable/version/backend, runtime log path, model name/revision/hash/shards, tensor types, attention configuration, template, load options, context, concurrency, CPU threads, GPU split, cache precision, disk headroom and power/thermal state. Avoid collecting unrelated files or credentials. Record unavailable fields as UNKNOWN.

## Controlled tuning order

1. Establish target workload and acceptance criteria. Record cold-load and warm baseline separately with repeated fixed prompts.
2. Choose feasible model/quant/context using [calculations](../reference/Hardware-Calculations.md). Keep an explicit memory reserve.
3. Try supported device placement/offload. Check real placement; increase only while maintaining headroom. For CPU tune thread count against physical cores, bandwidth and NUMA rather than maximizing blindly.
4. Tune prompt batch/microbatch; measure prefill and peak memory. Tune context/concurrency against KV budgets. Evaluate supported Flash Attention and KV precision separately for correctness.
5. For MoE tune expert cache/CPU layers and memory-tier policies only where supported. Observe cache hit/miss, transfers, RAM and GPU usage. For multi-GPU compare partitioning strategies; avoid assuming linear scaling.
6. Evaluate compatible speculative decoding with matched verifier, draft model and sampling. Record acceptance/overhead and tool-call validity. Do not enable incompatible switches.
7. Tune model residency, prefix cache and scheduling against actual interaction pattern. Do not confuse warm-cache speed with cold performance.
8. Repeat quality and stability checks after each change. Preserve configuration snapshots. Roll back on OOM, crashes, wrong answers, excessive thermal throttling, unexpected device fallback or failed acceptance thresholds.

Output baseline/config/measurements/delta and rollback record. No actual runtime action without authorization. See [methodology](../reference/Benchmark-Methodology.md), [debugging](../troubleshooting/Troubleshooting.md) and [sources](../reference/Upstream-Sources.md).
