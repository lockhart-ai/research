"""I002 review: the reviewer's own runs, through the builder's driver
(runs/run.py, function job), unchanged.

Usage: run_review.py <rd1d binary> <scratch dir> <condition> <first history> <last history + 1>

Each finished history is kept as a pickle under <scratch dir>/parts and the
whole condition is written to review/out/<condition>.npz (per arm: history,
fork, arm, checksum, pulse count, autocatalyst, consumption per frame,
lineage survival) when every history of the configuration is present.
"""
import json
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
IT = os.path.abspath(os.path.join(HERE, ".."))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(IT, "runs"))
import run as R  # noqa: E402

R.BIN = sys.argv[1]
scratch = sys.argv[2]
cname, h0, h1 = sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
cfg = json.load(open(os.path.join(HERE, "configs_review.json")))
cond = cfg["conditions"][cname]
gen = dict(cfg["general"]); gen["T_cont"] = cond["T_cont"]; gen["horizons"] = cond["horizons"]
parts = os.path.join(scratch, "parts"); os.makedirs(parts, exist_ok=True)
for h in range(h0, h1):
    part = os.path.join(parts, f"{cname}_h{h}.pkl")
    cn, hh, rows, base, secs = R.job((cname, cond, cfg["common"], h, os.path.join(scratch, f"s_{cname}_{h0}"), gen, part))
    print(f"{cname} history {h}: {len(rows)} arms, {secs:.0f} s", flush=True)
have = [os.path.join(parts, f"{cname}_h{h}.pkl") for h in range(cond["n_hist"])]
if all(os.path.exists(p) for p in have):
    rows, bases = [], {}
    for p in have:
        cn, hh, r, b, secs = pickle.load(open(p, "rb"))
        rows += r; bases[str(hh)] = b
    rows.sort(key=lambda r: (r["hist"], r["fork"], r["arm"]))
    out = {k: np.array([r[k] for r in rows]) for k in ("arm", "fork", "t0", "hist", "checksum", "n0")}
    for k in ("n", "V", "cons", "surv", "t", "n_hi", "n_lo", "surv_hi", "surv_lo"):
        if k in rows[0]:
            out[k] = np.array([r[k] for r in rows], dtype=np.float32)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    np.savez_compressed(os.path.join(HERE, "out", cname + ".npz"), **out)
    json.dump(dict(condition=cond, common=cfg["common"], general=gen, base=bases),
              open(os.path.join(HERE, "out", cname + ".meta.json"), "w"), indent=1, sort_keys=True)
    print(f"{cname}: wrote {len(rows)} arms", flush=True)
