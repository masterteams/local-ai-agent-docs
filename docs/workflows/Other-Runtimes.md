# Ollama, Unsloth, Strata and Basalt

## Ollama
Inspect installed version, ollama list, ollama ps, logs and supported GPU/backend. Historical command ollama run qwen4 --verbose may download ~37 GB if absent; obtain permission. eval rate is generation, prompt eval rate is prefill. Historical 43→75 tok/s in eight-job test, later ~90 reported separately. Exact tuned settings absent; [author's separate guide](https://afrozahmad.com/blog/make-ollama-lm-studio-faster/) is an unverified secondary reference. For current settings consult official FAQ, context and API docs; tune context, keep-alive/residency, concurrency, cache precision, supported attention and placement one factor at a time. Avoid guessing environment variable names/defaults. Inspect output metrics and real device usage.

## Unsloth
Historical Studio 0.1.942 beta, same UD-IQ4_XS. Run settings → Speed → Speculative Decoding Auto to MTP → Reload model; other settings Auto. 61→161 tok/s, but context changed 32K→129K. CLI MTP already enabled in second test. Current Studio supports multiple inference engines; check engine-specific capabilities rather than assuming training optimizations transfer to inference. Diagnose wrong output by checking model revision, chat template, special tokens, EOS/stop and parser. Keep model in GPU memory was associated with two metro failures but other runs passed; causation unknown.

## Strata
Historical 0.2.44, Models → Qwen4-35B-A3B → UD-IQ4_XS → expert mode if required → Drafting DFlash2 → Computer use Full performance → Load model. Context 64K, Read pictures off. 116→179 tok/s. Approx. 20 GB extra converted storage on top of 32 GB download. Full performance leaves less GPU for other tasks. DFlash2 uses a compatible helper, not a substitute verifier. Current upstream docs distinguish Terminal and source-checkout flags. Use documented doctor/diagnostic options only when installed version supports them. Check RAM, disk, engine/helper components, readiness and logs before changing settings. Verify actual platform/model support.

## Basalt
Historical 0.11.0, dedicated 34 GB Qwen pack, engine and Desktop separate, context 256K→64K, no speed settings changed, 226 tok/s. Second test 298 after disabling default early thinking cutoff. Historical Windows required cublas64_13.dll and cublasLt64_13.dll beside basalt.exe; unsigned Desktop installer reported. Verify official distribution and signatures/checksums where published; do not bypass OS warnings. Desktop tried saving dinner answer to a file; author requested output in chat. Fan-made RTX 40 port not tested.

Current upstream describes supported Blackwell sm_120 x64 Linux/Windows and integrated Blackwell sm_121 Arm64 systems (DGX Spark/RTX Spark); selected older GPU peer configurations require special builds and a supported primary Blackwell device. This does not imply standalone RTX 40 or AMD support. Upstream now lists multiple supported models and dedicated .basalt packs. Use platform, model, running/configuration, doctor/probe and cache docs at installed revision. Do not substitute GGUF files by renaming.

For all four: record model format/version, actual device allocation, context, concurrency, baseline and tuned metrics, quality and failures. [Upstream source directory](../reference/Upstream-Sources.md) · [debugging](../troubleshooting/Troubleshooting.md).
