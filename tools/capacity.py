"""Offline planning estimates for homogeneous full-attention inference."""
import argparse
import json
import math

GIB = 2**30

def positive(x):
    n = float(x)
    if not math.isfinite(n) or n <= 0:
        raise argparse.ArgumentTypeError("must be finite and positive")
    return n

def nonnegative(x):
    n = float(x)
    if not math.isfinite(n) or n < 0:
        raise argparse.ArgumentTypeError("must be finite and nonnegative")
    return n

def integer(x):
    n = int(x)
    if n <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return n

def estimate(a):
    w = a.weights_gib if a.weights_gib is not None else a.params_b * 1e9 * a.bits / 8 / GIB
    k = 2 * a.layers * a.kv_heads * a.head_dim * a.kv_bytes
    kv = k * a.context * a.sequences / GIB
    fixed = w + a.workspace_gib + a.reserve_gib + a.auxiliary_gib
    remaining = a.available_gib - fixed
    total = fixed + kv
    r = {"weights_gib": w, "kv_bytes_per_token_per_sequence": k,
         "kv_gib": kv, "required_gib": total, "headroom_gib": a.available_gib-total,
         "fixed_allocations_fit": remaining >= 0,
         "fit_candidate": total <= a.available_gib,
         "estimated_max_context_per_sequence": max(0, math.floor(remaining*GIB/(k*a.sequences))),
         "scope": "single memory pool, homogeneous full decoder attention, estimate only"}
    if a.bandwidth_gbs is not None:
        r["bandwidth_ceiling_tokens_s"] = a.bandwidth_gbs / a.traffic_gb
    if a.decode_tps is not None:
        r["estimated_decode_seconds"] = a.output_tokens / a.decode_tps
    return r

def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    for flag in ("params-b", "bits", "kv-bytes", "available-gib"):
        p.add_argument("--"+flag, type=positive)
    for flag in ("layers", "kv-heads", "head-dim", "context"):
        p.add_argument("--"+flag, type=integer)
    p.add_argument("--sequences", type=integer, default=1)
    for flag in ("workspace-gib", "reserve-gib", "auxiliary-gib"):
        p.add_argument("--"+flag, type=nonnegative, default=0)
    p.add_argument("--weights-gib", type=positive)
    p.add_argument("--bandwidth-gbs", type=positive)
    p.add_argument("--traffic-gb", type=positive)
    p.add_argument("--decode-tps", type=positive)
    p.add_argument("--output-tokens", type=integer)
    return p

def main():
    p = parser()
    a = p.parse_args()
    if a.self_test:
        x = p.parse_args("--params-b 7 --bits 4 --layers 32 --kv-heads 8 --head-dim 128 --kv-bytes 2 --context 8192 --available-gib 8 --weights-gib 4 --workspace-gib 0.8 --reserve-gib 1".split())
        r = estimate(x)
        assert r["kv_bytes_per_token_per_sequence"] == 131072
        assert r["kv_gib"] == 1 and r["fit_candidate"]
        assert r["estimated_max_context_per_sequence"] == 18022
        x.sequences = 4
        assert estimate(x)["kv_gib"] == 4 and not estimate(x)["fit_candidate"]
        x.available_gib = 2
        assert estimate(x)["estimated_max_context_per_sequence"] == 0
        print("PASS: arithmetic self-test")
        return
    for field in ("params_b","bits","layers","kv_heads","head_dim","kv_bytes","context","available_gib"):
        if getattr(a,field) is None:
            p.error("--"+field.replace("_","-")+" is required")
    for left,right in (("bandwidth_gbs","traffic_gb"),("decode_tps","output_tokens")):
        if (getattr(a,left) is None) != (getattr(a,right) is None):
            p.error(left+" and "+right+" must be supplied together")
    print(json.dumps(estimate(a), indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
