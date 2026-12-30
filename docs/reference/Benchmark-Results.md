# Historical benchmark results

All values are article-reported, not reproduced here. See [methodology](Benchmark-Methodology.md).

## Test A: generation tok/s
| Runtime | Before | After | Caveat |
|---|---:|---:|---|
| LM Studio | 19 | 92 | slow load ~40; including it ~71 |
| llama.cpp | not tested | 127 | full command |
| Unsloth | 61 | 161 | different context sizes |
| Strata | 116 | 179 | DFlash2 + Full performance |
| Basalt | 226 | 226 | context lowered to 64K |

## Test B: generation tok/s and long-document TTFT
| Runtime | Initial | Best | TTFT seconds initial → tuned |
|---|---:|---:|---|
| Ollama | 43 | 75 | 14.7 → 10.5 |
| LM Studio | 20 | 101 | 36.5 → 10.0 |
| llama.cpp | 102 (one setting) | 142 | 6.1 → 9.5 |
| Unsloth | 170 | not tuned | 5.9 |
| Strata | 131 | 238 | 3.6 → 3.6 |
| Basalt | 268 | 298 | 1.9 → 1.9 |

## Raw Test A runs
| Setup | Runs | Reported mean |
|---|---|---:|
| LM Studio default | 18.6, 18.7, 19.2 | 19 |
| LM Studio tuned | 91.7, 90.2, 94.4 | 92 |
| LM Studio slow load | 41.6, 39.3 | 40 |
| llama.cpp | 125.1, 125.0, 129.6 | 127 |
| Unsloth Auto | 58.0, 62.0, 63.6, 61.4, 58.1 | 61 |
| Unsloth MTP | 156.8, 166.6, 160.9 | 161 |
| Strata default | 117.0, 116.6, 113.9 | 116 |
| Strata tuned | 187.6, 172.6, 177.0 | 179 |
| Basalt | 233, 202, 242 | 226 |

Test B Ollama initial 42.4, 42.9; tuned 75.2, 74.8, 75.0. LM Studio 18,888-token prompt TTFT 40.7→10.1 s, one run each. Single llama.cpp run of article command in B reached 148 vs reported best aggregate 142. Subsequent author test ~90 for Ollama and LM Studio, separate workload. Smaller fully fitting model reportedly similar speed between those two. One slow LM Studio load (one of 13) excluded from 92; with the two runs included average ~71. Basalt slowest A run exceeded Strata fastest A run, but file differences remain. Do not rank across tables or generalize to other hardware.

[Original article](Original-Research-Article.md) · [Index](../INDEX.md).
