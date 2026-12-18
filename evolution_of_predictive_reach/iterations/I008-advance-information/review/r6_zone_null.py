"""I008 review R6: a known zero for the zone measure (rule in prestated.md). Unstructured switching drive, no
direction anywhere; low-x and high-x edge zones must hold the same number of pulses.
Usage: r6_zone_null.py <binary> <h> [<h> ...]; writes review/out/R6_h<h>.npz (temporary name, then renamed)."""
import os, shutil, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "analysis")); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "models", "M01-rd-spots"))
import extract
BIN = sys.argv[1]
P = dict(N=4000, dx=0.2, dt=0.1, Du=1.0, Dv=0.01, kappa=0.09, F_lo=0.01, F_hi=0.05, Lr=125, t_switch=100, sigma_u=0.002, sigma_v=0.02,
         n_init=16, drive=1, p_stay=0.5, T=4500, t_burn=490, t_out=10, dump=1)
for h in map(int, sys.argv[2:]):
    out = os.path.join(HERE, "out", f"R6_h{h}.npz")
    if os.path.exists(out):
        continue
    scratch = f"/tmp/i008_review/scratch_r6_{h}"; shutil.rmtree(scratch, ignore_errors=True); os.makedirs(scratch)
    seed = 39000 + 10 * h + 1
    pre = os.path.join(scratch, "run")
    subprocess.run([BIN] + [f"{k}={v}" for k, v in dict(P, seed=seed, seed_drive=seed).items()] + [f"out={pre}"], check=True)
    m = extract.measures(pre, theta=0.1, horizons=[], Lr=125, edge=50, bin_len=100, track_until=0)
    tmp = out + ".tmp.npz"
    np.savez_compressed(tmp, seed=seed, t=m["t"], n=m["n"].astype(np.float32), zone=m["zone"][:, :, :, 0], levels=m["levels"], checksum=m["checksum"])
    os.replace(tmp, out); shutil.rmtree(scratch, ignore_errors=True)
    print(f"R6 h{h} done", flush=True)
