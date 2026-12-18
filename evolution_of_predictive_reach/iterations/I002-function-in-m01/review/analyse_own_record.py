"""I002 review, R5: analysis of review/out/R5_h*.json by the rule in prestated.md. Prints only."""
import glob
import json
import os
import sys

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for fn in sorted(glob.glob(os.path.join(HERE, "out", "R5_h*.json"))):
    rows += json.load(open(fn))
idx = {(r["hist"], r["fork"], r["arm"]): r for r in rows}
hs = sorted(set(r["hist"] for r in rows)); fk = sorted(set(r["fork"] for r in rows))
print(f"{len(hs)} histories, {len(fk)} forks, {len(rows)} arms")
# the twin arms repeat stored production arms: compare the first 21 frames of the pulse count
Z = np.load(os.path.join(HERE, "..", "runs", "out", "D1.npz")); Z = {k: Z[k] for k in Z.files}
zi = {(int(h), int(f), str(a)): i for i, (h, f, a) in enumerate(zip(Z["hist"], Z["fork"], Z["arm"]))}
bad = 0; ncmp = 0
for (h, f, a), r in idx.items():
    if a == "untouched" or a.startswith("rec_twin"):
        ncmp += 1
        bad += not (np.array_equal(np.float32(r["n"]), Z["n"][zi[(h, f, a)]][:21]) and np.array_equal(np.float32(r["V"]), Z["V"][zi[(h, f, a)]][:21]))
print(f"repeat of stored production arms (untouched and twin-donor): {ncmp} compared, {bad} differ")
ov = np.array([[idx[(h, f, "untouched")]["overlap"][k] for k in ("twin", "C")] for h in hs for f in fk])
print(f"share of A's pulse cells that are pulse cells in the donor: twin {ov[:, 0].mean():.3f}, C {ov[:, 1].mean():.3f}")


def w(r, key="n"):
    return float(np.mean(r[key][1:21]))            # frames at 10, 20, ..., 200


def contrast(ax, ay, key="n"):
    d = np.array([np.mean([w(idx[(h, f, ax)], key) - w(idx[(h, f, ay)], key) for f in fk]) for h in hs])
    sc = np.mean([w(idx[(h, f, "untouched")], key) for h in hs for f in fk])
    n = len(d); m = d.mean(); hw = stats.t.ppf(0.975, n - 1) * d.std(ddof=1) / np.sqrt(n)
    return 100 * m / sc, 100 * (m - hw) / sc, 100 * (m + hw) / sc, int((d > 0).sum()), int((d < 0).sum()), stats.ttest_1samp(d, 0).pvalue


for r in (-1, 0, 2):
    for lab, ax, ay in (("C donor - twin donor", f"rec_C_r{r}", f"rec_twin_r{r}"), ("C donor - untouched", f"rec_C_r{r}", "untouched"),
                        ("twin donor - untouched", f"rec_twin_r{r}", "untouched")):
        for key in ("n", "V", "cons"):
            m, lo, hi, npos, nneg, pv = contrast(ax, ay, key)
            print(f"r = {r:2d}: {lab}, {key} (0,200]: {m:+.3f}% [{lo:+.3f}, {hi:+.3f}] (positive {npos}, negative {nneg}, p = {pv:.3g})")
    u = {a: np.mean([idx[(h, f, a)]["umean"][0] for h in hs for f in fk]) for a in (f"rec_C_r{r}", f"rec_twin_r{r}", "untouched")}
    print(f"        mean substrate just after substitution: untouched {u['untouched']:.4f}, twin donor {u[f'rec_twin_r{r}']:.4f}, C donor {u[f'rec_C_r{r}']:.4f}")
    for lab, ax, ay in (("C donor - twin donor", f"rec_C_r{r}", f"rec_twin_r{r}"),):
        d = np.array([np.mean([idx[(h, f, ax)]["surv"][1] - idx[(h, f, ay)]["surv"][1] for f in fk]) for h in hs])
        hw = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
        print(f"        lineage survival to 200, {lab}: {d.mean():+.4f} [{d.mean() - hw:+.4f}, {d.mean() + hw:+.4f}]")
    # time course of the count
    for lo_, hi_ in ((0, 5), (5, 10), (10, 20)):
        d = np.array([np.mean([np.mean(idx[(h, f, f"rec_C_r{r}")]["n"][lo_ + 1:hi_ + 1]) - np.mean(idx[(h, f, f"rec_twin_r{r}")]["n"][lo_ + 1:hi_ + 1]) for f in fk]) for h in hs])
        dv = np.array([np.mean([np.mean(idx[(h, f, f"rec_C_r{r}")]["V"][lo_ + 1:hi_ + 1]) - np.mean(idx[(h, f, f"rec_twin_r{r}")]["V"][lo_ + 1:hi_ + 1]) for f in fk]) for h in hs])
        scn = np.mean([np.mean(idx[(h, f, "untouched")]["n"][lo_ + 1:hi_ + 1]) for h in hs for f in fk]); scv = np.mean([np.mean(idx[(h, f, "untouched")]["V"][lo_ + 1:hi_ + 1]) for h in hs for f in fk])
        print(f"        ({10 * lo_},{10 * hi_}]: n {100 * d.mean() / scn:+.2f}%, V {100 * dv.mean() / scv:+.2f}%")
