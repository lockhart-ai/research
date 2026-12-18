"""I002 review: analysis of the reviewer's own runs (review/out/D0r.npz,
review/out/D1s.npz) by the rules of prestated.md. Prints; writes nothing.
"""
import json
import os
import sys

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
RNG = np.random.default_rng(7)


def load(path):
    Z = np.load(path); Z = {k: Z[k] for k in Z.files}
    idx = {(int(h), int(f), str(a)): i for i, (h, f, a) in enumerate(zip(Z["hist"], Z["fork"], Z["arm"]))}
    return Z, idx


def per_hist(Z, idx, ax, ay, key="n", lo=0, hi=200, surv=None):
    hs = sorted(set(int(h) for h in Z["hist"])); fk = sorted(set(int(f) for f in Z["fork"]))
    d, ys = [], []
    for h in hs:
        dd = []
        for f in fk:
            ix, iy = idx[(h, f, ax)], idx[(h, f, ay)]
            if surv is None:
                t = Z["t"][ix]; sel = (t > lo) & (t <= hi)
                x, y = Z[key][ix][sel].mean(), Z[key][iy][sel].mean()
            else:
                x, y = Z[key][ix][surv], Z[key][iy][surv]
            dd.append(x - y); ys.append(y)
        d.append(np.mean(dd))
    return np.array(d), float(np.mean(ys))


def show(label, d, scale=None):
    k = 100.0 / scale if scale else 1.0
    n = len(d); m = d.mean(); h = stats.t.ppf(0.975, n - 1) * d.std(ddof=1) / np.sqrt(n)
    b = d[RNG.integers(0, n, size=(20000, n))].mean(axis=1)
    print(f"{label}: {k * m:+.3f} t[{k * (m - h):+.3f}, {k * (m + h):+.3f}] boot[{k * np.percentile(b, 2.5):+.3f}, {k * np.percentile(b, 97.5):+.3f}]"
          f"{' %' if scale else ''} (n={n}, sd={k * d.std(ddof=1):.3f}, p={stats.ttest_1samp(d, 0).pvalue:.3g}, positive {int((d > 0).sum())}, negative {int((d < 0).sum())}, zero {int((d == 0).sum())})")
    return m, m - h, m + h


p0 = os.path.join(HERE, "out", "D0r.npz")
if os.path.exists(p0):
    print("== R1. Constant drive, 96 fresh histories (seeds 25001 to 25953): independent minus twin, pulse count (0, 200]")
    Z, idx = load(p0)
    d, sc = per_hist(Z, idx, "drive_indep", "drive_twin")
    m, lo, hi = show("fresh 96, percent of twin", d, sc)
    show("fresh 96, pulses", d)
    fails = (lo > 0 or hi < 0) and abs(100 * m / sc) > 1
    print(f"   pre-registered rule (interval excludes zero and |estimate| > 1%): {'FAILS' if fails else 'passes'}")
    npos, nneg = int((d > 0).sum()), int((d < 0).sum())
    print(f"   sign test, two-sided: {npos} positive, {nneg} negative, p = {stats.binomtest(npos, npos + nneg).pvalue:.3f}")
    # the same driver with the roles of the two donors exchanged is the same test with the sign reversed; nothing to add.
    # pooled with the builder's 6 and 24
    B = []
    for name in ("D0", "D0x"):
        Zb, ib = load(os.path.join(HERE, "..", "runs", "out", name + ".npz"))
        db, sb = per_hist(Zb, ib, "drive_indep", "drive_twin"); B.append(db)
    allv = np.concatenate(B + [d])
    show("all 126 histories (builder's 6 + 24, reviewer's 96), percent of twin", allv, sc)
    show("builder's 30 alone, pulses", np.concatenate(B))
    show("the 120 histories other than the first six, percent of twin", np.concatenate([B[1], d]), sc)
    six = B[0]
    pool = np.concatenate([B[1], d])
    # how unusual are the first six? draw six at random from the other 120 and ask how often their Student interval excludes zero with |mean| > 1%
    k = 0; R = 200000
    ii = np.array([RNG.choice(len(pool), 6, replace=False) for _ in range(20000)])
    s = pool[ii]; mm = s.mean(axis=1); hh = stats.t.ppf(0.975, 5) * s.std(axis=1, ddof=1) / np.sqrt(6)
    exc = ((mm - hh > 0) | (mm + hh < 0)) & (np.abs(100 * mm / sc) > 1)
    print(f"   six histories drawn at random from the other 120 fail the rule in {100 * exc.mean():.1f}% of draws "
          f"(nominal at most 5%); first six: mean {six.mean():+.2f} pulses, sd {six.std(ddof=1):.2f}; the 120: mean {pool.mean():+.2f}, sd {pool.std(ddof=1):.2f}")
    print(f"   twin count at the fork: mean {sc:.1f}")

p1 = os.path.join(HERE, "out", "D1s.npz")
if os.path.exists(p1):
    print("== R2. Markov drive, forks at a switch instant (8 fresh histories, seeds 27001 to 27073)")
    Z, idx = load(p1)
    for key in ("n", "V", "cons"):
        d, sc = per_hist(Z, idx, "drive_indep", "drive_twin", key)
        show(f"independent - twin, {key} (0,200], percent of twin", d, sc)
    for lo, hi in ((0, 50), (50, 100), (100, 200), (200, 400), (400, 600)):
        d, sc = per_hist(Z, idx, "drive_indep", "drive_twin", "n", lo, hi)
        show(f"   n ({lo},{hi}]", d, sc)
    d, _ = per_hist(Z, idx, "drive_indep", "drive_twin", "surv", surv=1)
    show("independent - twin, lineage survival to 200", d)
    d, sc = per_hist(Z, idx, "drive_twin", "untouched", "n")
    show("twin - untouched, n (0,200], percent of untouched", d, sc)
    # split by the level in force after the fork (the new levels)
    for key in ("n_hi", "n_lo"):
        for lo, hi in ((0, 50), (50, 100), (100, 200)):
            d, sc = per_hist(Z, idx, "drive_indep", "drive_twin", key, lo, hi)
            show(f"   {key} ({lo},{hi}] independent - twin, pulses (twin {sc:.1f})", d)
    for arm in ("drive_twin", "drive_indep"):
        hs = sorted(set(int(h) for h in Z["hist"])); fk = sorted(set(int(f) for f in Z["fork"]))
        sh = np.array([np.mean([Z["n_hi"][idx[(h, f, arm)]][0] / (Z["n_hi"][idx[(h, f, arm)]][0] + Z["n_lo"][idx[(h, f, arm)]][0]) for f in fk]) for h in hs])
        print(f"   share of fork-time pulses in regions high after the switch, {arm}: {sh.mean():.3f}")
