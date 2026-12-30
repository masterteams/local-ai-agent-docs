# Offline capacity estimator

Python 3 standard library only. Run from repository root after reviewing the script. It performs arithmetic only, no hardware discovery, downloads or network access.

```bash
python tools/capacity.py --params-b 7 --bits 4 --layers 32 --kv-heads 8 --head-dim 128 --kv-bytes 2 --context 8192 --sequences 1 --available-gib 8 --workspace-gib 0.8 --reserve-gib 1 --weights-gib 4
python tools/capacity.py --self-test
```

Provide measured available GiB, actual weights if known, effective cache element bytes, and allocated context per independent sequence. Optional --bandwidth-gbs and --traffic-gb estimate a bandwidth ceiling; both must be supplied together. Optional --decode-tps and --output-tokens estimate decode seconds. The program does not model partial offload, shared prefix blocks, hybrid/latent attention or dynamic workspace; calculate per pool manually and use runtime logs. --weights-gib overrides the ideal quantization estimate. A fit result is a candidate, not validation. See [equations](../docs/reference/Hardware-Calculations.md).
