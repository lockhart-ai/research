"""I008, post hoc (written after the second stage's contrasts were read; nothing here was registered).

Usage: posthoc.py <runs/out> <analysis/out_stage2>

1. The edge asymmetry of each arm by time bin: (low-x edge minus high-x edge) of the ring's pulse count, per cent of
   the mean edge count of that arm and bin. Shows how fast the asymmetry builds from histories without it (H7) and
   how fast it turns round when the jump is reversed in histories that have it (H1).
2. Whole-ring pulse count of every arm by time bin, per cent of the mean over the arms of that fork: the course of
   "continuing against reversing" in H1.
"""
import glob
import os
import sys

import numpy as np
from scipy import stats

rundir, outdir = sys.argv[1], sys.argv[2]


def load(c):
    return [dict(np.load(p)) for p in sorted(glob.glob(os.path.join(rundir, f"{c}_h*.npz")), key=lambda p: int(p.split("_h")[-1][:-4]))]


def ci(x):
    x = np.asarray(x, float); m = x.mean(); h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return f"{m:+.1f} [{m - h:+.1f}, {m + h:+.1f}]"


L = ["# I008 post hoc tables (analysis/posthoc.py). Not registered; unadjusted.\n"]
for c in ("H7", "H1"):
    hs = load(c)
    arms = sorted(set(int(s) for s in hs[0]["arm_s"]), key=lambda s: (abs(s), -s))
    nb = hs[0]["zone"].shape[1]
    L.append(f"## {c}: edge asymmetry, low-x edge minus high-x edge, per cent of the arm's mean edge count; 95% interval over {len(hs)} histories\n")
    L.append("| Bin | " + " | ".join(f"arm {s:+d}" for s in arms) + " |")
    L.append("| --- |" + " --- |" * len(arms))
    for b in range(nb):
        row = []
        for s in arms:
            v = []
            for H in hs:
                i = np.flatnonzero(H["arm_s"] == s)
                lo = H["zone"][i][:, b, :, 0, 0].sum(axis=1).mean(); hi = H["zone"][i][:, b, :, 2, 0].sum(axis=1).mean()
                v.append(100 * (lo - hi) / (0.5 * (lo + hi)))
            row.append(ci(v))
        L.append(f"| ({b * 100}, {(b + 1) * 100}] | " + " | ".join(row) + " |")
    L.append("")
    L.append(f"## {c}: whole-ring pulse count by arm, per cent difference from the mean over the five arms\n")
    L.append("| Bin | " + " | ".join(f"arm {s:+d}" for s in arms) + " | mean count |")
    L.append("| --- |" + " --- |" * (len(arms) + 1))
    t = hs[0]["t"]
    for b in range(nb):
        sel = (t > b * 100 + 1e-9) & (t <= (b + 1) * 100 + 1e-9)
        per = {s: np.array([H["n"][np.flatnonzero(H["arm_s"] == s)][:, sel].mean() for H in hs]) for s in arms}
        mean = np.mean([per[s] for s in arms], axis=0)
        L.append(f"| ({b * 100}, {(b + 1) * 100}] | " + " | ".join(ci(100 * (per[s] - mean) / mean) for s in arms) + f" | {mean.mean():.1f} |")
    L.append("")
with open(os.path.join(outdir, "posthoc.md"), "w") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))
