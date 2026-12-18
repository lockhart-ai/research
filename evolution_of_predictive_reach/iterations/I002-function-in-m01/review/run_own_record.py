"""I002 review, R5 of prestated.md: the record specific to where a run's own
pulses are. Uses the builder's sim() and extract.measures() unchanged.

Usage: run_own_record.py <rd1d binary> <scratch dir> <first history> <last history + 1>
Writes review/out/R5_h<h>.json per history.
"""
import json
import os
import shutil
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
IT = os.path.abspath(os.path.join(HERE, ".."))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(IT, "runs"))
import run as R  # noqa: E402
import extract  # noqa: E402
import m01io  # noqa: E402

R.BIN = sys.argv[1]
scratch_root = sys.argv[2]
cfg = json.load(open(os.path.join(IT, "runs", "configs.json")))
cond = cfg["conditions"]["D1"]; gen = cfg["general"]
p = dict(cfg["common"]); p.update({k: v for k, v in cond.items() if k in R.MODEL_KEYS})
forks = [f["t"] for f in cond["forks"]]
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
for h in range(int(sys.argv[3]), int(sys.argv[4])):
    scratch = os.path.join(scratch_root, f"R5_h{h}"); shutil.rmtree(scratch, ignore_errors=True); os.makedirs(scratch)
    s0 = cond["seed0"] + 10 * h
    st = {}
    for tag, sd, sn, ninit in (("A", s0 + 1, s0 + 1, 16), ("Ap", s0 + 1, s0 + 2, 16), ("C", s0 + 1, s0 + 5, 13)):
        q = dict(p); q["n_init"] = ninit
        pre = os.path.join(scratch, tag)
        R.sim(q, pre, T=max(forks), t_out=max(forks), dump=0, seed=sn, seed_drive=sd, save_times=",".join(map(str, forks)), T_drive=max(forks) + 610)
        st[tag] = pre
    rows = []
    for fi, t0 in enumerate(forks):
        S = {tag: f"{st[tag]}.s{int(round(t0 / p['dt']))}.state" for tag in st}
        A = m01io.read_state(S["A"]); C = m01io.read_state(S["C"]); Ap = m01io.read_state(S["Ap"])
        a = A["v"] > gen["theta"]
        over = {"twin": float((a & (Ap["v"] > gen["theta"])).sum() / a.sum()), "C": float((a & (C["v"] > gen["theta"])).sum() / a.sum())}
        arms = [("untouched", {})]
        for r in (-1, 0, 2):
            mask = np.ones(p["N"], dtype=np.uint8) if r < 0 else extract.far_mask(A["v"], gen["theta"], int(round(r / p["dx"]))).astype(np.uint8)
            mpath = os.path.join(scratch, f"mask_{fi}_r{r}.bin"); mask.tofile(mpath)
            arms.append((f"rec_twin_r{r}", dict(sub_u=S["Ap"], sub_mask=mpath)))
            arms.append((f"rec_C_r{r}", dict(sub_u=S["C"], sub_mask=mpath)))
        for name, extra in arms:
            pre = os.path.join(scratch, f"arm_{fi}_{name}")
            m = R.sim(p, pre, T=t0 + 200, t_out=gen["t_out"], dump=1, init_frame=1, restart=S["A"], seed=s0 + 1, seed_drive=s0 + 1, **extra)
            out = extract.measures(pre, gen["theta"], [100, 200])
            rows.append(dict(hist=h, fork=fi, arm=name, n=out["n"].tolist(), V=out["V"].tolist(), cons=out["cons"].tolist(),
                             umean=out["umean"].tolist(), surv=[float(x) for x in out["surv"]], n_sub=m["n_sub"], overlap=over))
            for ext in (".fields", ".drive", ".ts", ".meta.json"):
                os.remove(pre + ext)
    shutil.rmtree(scratch, ignore_errors=True)
    json.dump(rows, open(os.path.join(HERE, "out", f"R5_h{h}.json"), "w"))
    print(f"R5 history {h}: {len(rows)} arms", flush=True)
