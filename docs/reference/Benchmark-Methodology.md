# Benchmark methodology

## Historical experiment (source-reported, December 26 2026)

Windows 11, Intel Core i7-14700F, RTX 5070 12 GB, 64 GB RAM, Qwen 4 35B. Versions: LM Studio 0.4.32; llama.cpp b13723 (b13584 in second test); Unsloth 0.1.942 beta; Strata 0.2.44; Basalt 0.11.0; Ollama 0.40.21. Four apps shared UD-IQ4_XS (~32 GB); Ollama used 35b-a3b-q4_K_M (~36 GB), Basalt own pack (~34 GB).

Test A: five apps (not Ollama), same dinner prompt, new chat, thinking off, app-reported generation rate, usually >=3 runs; 64K context except Unsloth auto 32K vs MTP 129K. Test B: eight scripted jobs (code, story, table, long document twice each), mostly thinking, 64K context, one chat, most capped 800 tokens; long-document TTFT (~20k tokens). Ollama completed story while others often still thought; Basalt early thinking cutoff disabled for 298; Unsloth CLI MTP on and not tuned in B. Do not rank Unsloth vs Strata as controlled comparison. Different model files and reporting semantics confound cross-engine comparisons. Never combine A and B rates.

## Reproducible protocol for any hardware

1. Specify task, correctness rubric and acceptance thresholds before tests. Record model hash/quant/template/tokenizer, runtime/backend/driver, devices, memory, context, concurrency, seed when supported, sampling/thinking/output budget, OS/power/thermal state.
2. Match model/config and prompts where feasible; label unavoidable differences. Compare equal cache state (cold load separately from warm generation), same measurement boundary, no background contention where possible.
3. Record raw per-run input/output/reasoning tokens, load/prefill/decode timings, client TTFT, end-to-end time, peak per-pool memory, errors and quality. Separate warm prefix-cache hits. Use monotonic elapsed time and actual tokenizer/server counters; report metric definitions.
4. Repeat a declared number of runs, ideally interleave configurations to reduce drift. Report median, range, mean/dispersion, failure count; p95 only with meaningful sample size (state estimator and n). Keep outliers and explain exclusions. Compare per-request and aggregate throughput separately.
5. Run evaluation suite and realistic workload. No speed improvement accepted solely on a shorter/truncated answer. Restore baseline on failure.

Historical gaps: full B raw data/script unavailable, inputs incomplete, individual LM Studio parameter contributions unmeasured; no independent Mac/Linux/AMD/other capacity tests. [Results](Benchmark-Results.md) · [Evaluation](Evaluation-Suite.md).
