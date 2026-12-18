"""I002 review: regenerate chosen histories of the production campaign with the
builder's own driver (runs/run.py, function job) and compare every stored
quantity with the committed runs/out/<condition>.npz.

Usage: reproduce.py <rd1d binary> <scratch dir> D1:3,9 D3:4,10 ...

Nothing is written inside the repository. Output: one line per history with
the number of arms compared and the number that differ in any stored array or
in the final-state checksum.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
IT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(IT, "runs"))
import run as R  # noqa: E402  (the builder's driver)

R.BIN = sys.argv[1]
scratch = sys.argv[2]
os.makedirs(scratch, exist_ok=True)
cfgs = {}
for fn in ("configs.json", "configs_d0x.json"):
    c = json.load(open(os.path.join(IT, "runs", fn)))
    for name, cond in c["conditions"].items():
        cfgs[name] = (cond, c["common"], c["general"])

KEYS = ("n", "V", "cons", "umean", "n_hi", "n_lo", "V_hi", "V_lo", "surv", "surv_hi", "surv_lo", "win", "t")
total_bad = 0
for spec in sys.argv[3:]:
    cname, hs = spec.split(":")
    cond, common, gen = cfgs[cname]
    Z = np.load(os.path.join(IT, "runs", "out", cname + ".npz"))
    stored_base = json.load(open(os.path.join(IT, "runs", "out", cname + ".meta.json")))["base"]
    for h in (int(x) for x in hs.split(",")):
        part = os.path.join(scratch, f"repro_{cname}_h{h}.pkl")
        if os.path.exists(part):
            os.remove(part)
        cn, hh, rows, base, secs = R.job((cname, cond, common, h, scratch, gen, part))
        bad = 0; ncmp = 0; maxdiff = 0.0
        base_ok = all(base[k]["checksum"] == stored_base[str(h)][k]["checksum"] for k in base)
        for r in rows:
            i = np.flatnonzero((Z["hist"] == h) & (Z["fork"] == r["fork"]) & (Z["arm"] == r["arm"]))
            assert len(i) == 1, (cname, h, r["fork"], r["arm"])
            i = i[0]; ncmp += 1
            same = str(Z["checksum"][i]) == r["checksum"] and int(Z["n_sub"][i]) == r["n_sub"] and int(Z["n0"][i]) == r["n0"]
            for k in KEYS:
                if k in r and k in Z.files:
                    a = np.asarray(r[k], dtype=np.float32); b = Z[k][i][:len(a)]
                    eq = np.array_equal(a, b, equal_nan=True)
                    if not eq:
                        maxdiff = max(maxdiff, float(np.nanmax(np.abs(a - b))))
                    same = same and eq
            bad += not same
        total_bad += bad + (not base_ok)
        print(f"{cname} history {h}: base checksums {'match' if base_ok else 'DIFFER'}; {ncmp} arms compared, "
              f"{bad} differ (largest absolute difference {maxdiff:g}); {secs:.0f} s", flush=True)
print("ALL IDENTICAL" if total_bad == 0 else f"{total_bad} MISMATCHES", flush=True)
