# Hardware and backend compatibility

Compatibility is the intersection of exact device/ISA, OS, driver, backend build, model format/architecture, quantization, required operators and memory. A brand or TOPS value alone is insufficient.

| Hardware | Candidate routes (verify exact device) | Critical checks |
|---|---|---|
| x86-64 CPU | llama.cpp CPU, Ollama CPU, OpenVINO, supported CPU servers | ISA, SIMD, memory channels, NUMA, RAM |
| ARM64 CPU | llama.cpp CPU/NEON, platform-specific engines | ABI, ISA, bandwidth, thermals |
| NVIDIA GPU | CUDA llama.cpp/LM Studio/Ollama, supported vLLM/TensorRT-LLM; Strata/Basalt when listed | compute capability, driver/toolkit, kernels, VRAM |
| AMD GPU | ROCm/HIP, Vulkan, supported Ollama/LM Studio/llama.cpp/Strata/vLLM | exact architecture and OS matrix, driver, offload |
| Intel GPU | SYCL/Vulkan/OpenVINO, supported XPU runtimes | drivers, device and operator support |
| Apple Silicon | Metal, MLX/MLX-LM, supported desktop engines | OS/chip, model format, unified memory |
| APU/iGPU | vendor-supported GPU stack or CPU | shared-memory cap, bandwidth contention |
| Qualcomm/mobile/edge | supported CPU/GPU/NPU vendor SDK | ABI, supported graph/quant, RAM, thermal budget |
| Dedicated NPU | vendor inference engine (e.g. supported OpenVINO NPU) | compiled graph, supported ops, context, placement |
| Multi-GPU/server | layer/tensor/pipeline/expert parallel supported engines | per-device fit, PCIe/NVLink/interconnect, NUMA, collective support |

For unknown accelerators consult vendor support; use verified CPU fallback or report UNKNOWN. Do not force unsupported driver overrides. Inspect actual placement and memory before scaling. Multi-device capacity is not simply sum of memory; use [equations](Hardware-Calculations.md).

Primary candidate resources: [llama.cpp build](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md), [Ollama GPU](https://docs.ollama.com/gpu), [LM Studio requirements](https://lmstudio.ai/docs/app/system-requirements), [NVIDIA compute capability](https://developer.nvidia.com/cuda-gpus), [AMD ROCm matrix](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html), [OpenVINO docs](https://docs.openvino.ai/), [MLX-LM](https://github.com/ml-explore/mlx-lm), [vLLM docs](https://docs.vllm.ai/), [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM). These are discovery entry points; not every platform/combination was individually verified.

[Selection](../workflows/Runtime-Selection.md) · [Index](../INDEX.md).
