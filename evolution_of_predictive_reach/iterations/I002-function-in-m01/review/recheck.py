"""I002 review: the report's headline numbers recomputed from the committed
per-arm outputs (runs/out/*.npz) with the reviewer's own code, with a
bootstrap over histories beside the Student interval.

Usage: recheck.py [runs/out dir]      (prints; nothing is written)

Does not import the builder's analysis. Unit of replication: the history;
a history's forks are averaged first. Bootstrap: histories resampled with
replacement, 20000 resamples, percentile interval; for ratios numerator and
denominator are resampled together.
"""
import json
import os
import sys

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "runs", "out")
RNG = np.random.default_rng(20261218)
NB = 20000


def load(name, d=RUNS):
    Z = np.load(os.path.join(d, name + ".npz"))
    Z = {k: Z[k] for k in Z.files}             # read every array once (an .npz decompresses on each access)
    meta = json.load(open(os.path.join(d, name + ".meta.json")))
    idx = {(int(h), int(f), str(a)): i for i, (h, f, a) in enumerate(zip(Z["hist"], Z["fork"], Z["arm"]))}
    return Z, meta, idx


def tci(x):
    x = np.asarray(x, float); n = len(x)
    m = x.mean(); h = stats.t.ppf(0.975, n - 1) * x.std(ddof=1) / np.sqrt(n)
    return m, m - h, m + h


def bci(x):
    x = np.asarray(x, float); n = len(x)
    b = x[RNG.integers(0, n, size=(NB, n))].mean(axis=1)
    return np.percentile(b, 2.5), np.percentile(b, 97.5)


def wmean(Z, i, key, lo, hi):
    t = Z["t"][i]
    return float(np.nanmean(Z[key][i][(t > lo) & (t <= hi)]))


def per_hist(Z, idx, hists, forks, arm_x, arm_y, key="n", lo=0, hi=200, surv=None):
    """x - y per history (forks averaged), and the mean of y over everything (the scale)."""
    d, ys = [], []
    for h in hists:
        dd = []
        for f in forks:
            ix, iy = idx[(h, f, arm_x)], idx[(h, f, arm_y)]
            if surv is None:
                x, y = wmean(Z, ix, key, lo, hi), wmean(Z, iy, key, lo, hi)
            else:
                x, y = float(Z[key][ix][surv]), float(Z[key][iy][surv])
            dd.append(x - y); ys.append(y)
        d.append(np.nanmean(dd))
    return np.array(d), float(np.nanmean(ys))


def show(label, d, scale=None, unit="%"):
    k = 100.0 / scale if scale else 1.0
    m, lo, hi = tci(d); blo, bhi = bci(d)
    p = stats.ttest_1samp(d, 0).pvalue
    print(f"{label}: {k * m:+.3f} t[{k * lo:+.3f}, {k * hi:+.3f}] boot[{k * blo:+.3f}, {k * bhi:+.3f}] {unit if scale else ''} "
          f"(n={len(d)}, p={p:.2g}, positive {int((d > 0).sum())}/{len(d)})")
    return m


def forks_of(meta, kind, phase=None):
    ts = meta["common"]["t_switch"]
    return [i for i, f in enumerate(meta["condition"]["forks"])
            if kind in f["arms"] and (phase is None or (abs(f["t"] % ts) < 1e-6) == (phase == "switch"))]


print("== Calibration, constant drive: independent minus twin, pulse count (0, 200], percent of twin")
allD0 = []
for name in ("D0", "D0x"):
    Z, meta, idx = load(name)
    hs = sorted(set(int(h) for h in Z["hist"]))
    d, sc = per_hist(Z, idx, hs, forks_of(meta, "drive"), "drive_indep", "drive_twin")
    show(f"{name}", d, sc)
    print("   per history (pulses):", np.round(d, 2).tolist())
    allD0.append((d, sc))
d = np.concatenate([a for a, _ in allD0]); sc = np.mean([s for _, s in allD0])
show("D0 + D0x pooled", d, sc)
print(f"   sign test, two-sided: p = {stats.binomtest(int((d > 0).sum()), int((d != 0).sum())).pvalue:.3f}; "
      f"sd of the first six {allD0[0][0].std(ddof=1):.2f} pulses against {allD0[1][0].std(ddof=1):.2f} for the 24")

for name, phases in (("D1", ("mid",)), ("D3", ("switch", "mid")), ("D2", ("switch",))):
    Z, meta, idx = load(name)
    hs = sorted(set(int(h) for h in Z["hist"]))
    for ph in phases:
        fk = forks_of(meta, "drive", ph)
        print(f"== {name}, forks {'at a switch instant' if ph == 'switch' else 'inside an interval'} {[meta['condition']['forks'][i]['t'] for i in fk]}")
        for key in ("n", "V", "cons"):
            d, sc = per_hist(Z, idx, hs, fk, "drive_indep", "drive_twin", key)
            show(f"  independent - twin, {key} (0,200]", d, sc)
        d, _ = per_hist(Z, idx, hs, fk, "drive_indep", "drive_twin", "surv", surv=1)
        show("  independent - twin, lineage survival to 200", d)
        d, sc = per_hist(Z, idx, hs, fk, "drive_twin", "untouched", "n")
        show("  twin - untouched, n (0,200]", d, sc)
        for lo, hi in ((0, 50), (50, 100), (100, 200), (200, 400), (400, 600)):
            d, sc = per_hist(Z, idx, hs, fk, "drive_indep", "drive_twin", "n", lo, hi)
            show(f"    n ({lo},{hi}]", d, sc)
        if (hs[0], fk[0], "drive_lm") in idx:
            a, sc = per_hist(Z, idx, hs, fk, "drive_lm", "drive_twin", "n")
            b, _ = per_hist(Z, idx, hs, fk, "drive_shuf", "drive_twin", "n")
            c, _ = per_hist(Z, idx, hs, fk, "drive_indep", "drive_twin", "n")
            show("  level-matched - twin, n (0,200]", a, sc)
            show("  shuffled - twin, n (0,200]", b, sc)
            show("  independent - shuffled, n (0,200]", c - b, sc)
            d, _ = per_hist(Z, idx, hs, fk, "drive_lm", "drive_twin", "surv", surv=1)
            show("  level-matched - twin, lineage survival to 200", d)
            for lab, den in (("shuffled", b), ("independent", c)):
                ii = RNG.integers(0, len(a), size=(NB, len(a)))
                bs = 1 - a[ii].mean(axis=1) / den[ii].mean(axis=1)
                print(f"  share explained, 1 - (lm - twin)/({lab} - twin): {1 - a.mean() / den.mean():.3f} "
                      f"boot[{np.percentile(bs, 2.5):.3f}, {np.percentile(bs, 97.5):.3f}]")
            # the residual in pulses: what the level-matched arm could have left undetected
            m, lo_, hi_ = tci(a)
            print(f"  level-matched - twin in pulses: {m:+.2f} [{lo_:+.2f}, {hi_:+.2f}]; deficit of the shuffled arm {b.mean():+.2f}; "
                  f"largest residual deficit compatible with the interval: {100 * lo_ / b.mean():.0f}% of the deficit")

print("== Record substitution: independent minus twin and twin minus untouched, pulse count (0, 200], percent of untouched")
for name in ("D0", "D1", "D3"):
    Z, meta, idx = load(name)
    hs = sorted(set(int(h) for h in Z["hist"]))
    fk = forks_of(meta, "record")
    for r in meta["general"]["radii"]:
        d, _ = per_hist(Z, idx, hs, fk, f"rec_indep_r{r}", f"rec_twin_r{r}", "n")
        _, sc = per_hist(Z, idx, hs, fk, "untouched", "untouched", "n")
        show(f"  {name} r={r}: independent - twin", d, sc)
        d2, _ = per_hist(Z, idx, hs, fk, f"rec_twin_r{r}", "untouched", "n")
        show(f"  {name} r={r}: twin - untouched", d2, sc)
        # what the substitution does to the amount of substrate at the instant it is made (mean u over the ring, frame 0)
        u = {a: np.mean([[Z["umean"][idx[(h, f, a)]][0] for f in fk] for h in hs]) for a in (f"rec_indep_r{r}", f"rec_twin_r{r}", "untouched")}
        du = np.array([np.mean([Z["umean"][idx[(h, f, f"rec_indep_r{r}")]][0] - Z["umean"][idx[(h, f, f"rec_twin_r{r}")]][0] for f in fk]) for h in hs])
        m, lo_, hi_ = tci(du)
        print(f"      mean substrate just after substitution: untouched {u['untouched']:.4f}, twin donor {u[f'rec_twin_r{r}']:.4f}, "
              f"independent donor {u[f'rec_indep_r{r}']:.4f}; independent - twin {m:+.4f} [{lo_:+.4f}, {hi_:+.4f}] "
              f"({100 * m / u['untouched']:+.2f}% of the untouched mean)")

print("== Comb (travelling drive), reviewer's own role assignment; percent of role S")
Z, meta, idx = load("D2")
hs = sorted(set(int(h) for h in Z["hist"]))
fk = forks_of(meta, "comb")
bins = meta["general"]["comb_bins"]
W = meta["general"]["comb_W"]; nw = meta["common"]["N"] // W
dur = np.array([hi - lo for lo, hi in bins], float)


def role_sum(h, f, role, zone, meas, elig):
    """sum over eligible windows of the window measure in the arm that gives the window this role -> [bin]"""
    off = dict(U=-1, D=+1, S=+2, X=0)[role]
    tot = np.zeros(len(bins))
    for w in elig:
        j = (w + off) % 4                      # the class that must be scrambled for window w to have this role
        tot += Z["win"][idx[(h, f, f"comb_c{j}")]][:, w, zone, meas]
    return tot


def comb(rx, ry, zx=0, zy=0, meas=0, sel=(1, 2, 3, 4, 5), elig=range(1, nw - 1)):
    sel = list(sel); w = dur[sel] / dur[sel].sum()
    d, s = [], []
    for h in hs:
        dd = []
        for f in fk:
            x = (role_sum(h, f, rx, zx, meas, elig)[sel] * w).sum(); y = (role_sum(h, f, ry, zy, meas, elig)[sel] * w).sum()
            dd.append(x - y); s.append((role_sum(h, f, "S", zy, meas, elig)[sel] * w).sum())
        d.append(np.mean(dd))
    return np.array(d), float(np.mean(s))


for lab, args in (("U - D whole window", ("U", "D")), ("U - S whole window", ("U", "S")), ("D - S whole window", ("D", "S")),
                  ("X - S whole window", ("X", "S")), ("U - S upstream zone", ("U", "S", 1, 1)), ("D - S downstream zone", ("D", "S", 2, 2)),
                  ("U - S downstream zone (far side)", ("U", "S", 2, 2)), ("D - S upstream zone (far side)", ("D", "S", 1, 1))):
    for sel, sl in (((1, 2, 3, 4, 5), "(0,400]"), ((1, 2), "(0,100]"), ((3,), "(100,200]"), ((5,), "(300,400]")):
        d, sc = comb(*args, sel=sel)
        show(f"  {lab}, n {sl}", d, sc)

print("== R3. The ring's own seam in the untouched runs at the fork instants (stationary state, no intervention)")
# pulses per window at the fork instant (bin 0), untouched arm; windows 0 (role U since time zero), nw-1 (role D since time zero), interior 2..nw-3
for zone, zl in ((0, "whole window"), (1, "upstream 10"), (2, "downstream 10")):
    first, last, inter = [], [], []
    for h in hs:
        a = np.array([Z["win"][idx[(h, f, "untouched")]][0, :, zone, 0] for f in fk])      # [fork, window]
        first.append(a[:, 0].mean()); last.append(a[:, nw - 1].mean()); inter.append(a[:, 2:nw - 2].mean())
    first, last, inter = map(np.array, (first, last, inter))
    print(f"  {zl}: interior windows {inter.mean():.3f} pulses per window; first window {first.mean():.3f}; last window {last.mean():.3f}")
    show(f"    first window - interior ({zl})", first - inter, inter.mean())
    show(f"    last window - interior ({zl})", last - inter, inter.mean())
    show(f"    first - last ({zl})", first - last, inter.mean())
# the same from the time-averaged bins of the untouched continuation (0, 400], which uses 40 frames per fork instead of one
for zone, zl in ((0, "whole window"), (1, "upstream 10"), (2, "downstream 10")):
    w = dur[1:] / dur[1:].sum()
    first, last, inter = [], [], []
    for h in hs:
        a = np.array([(Z["win"][idx[(h, f, "untouched")]][1:, :, zone, 0] * w[:, None]).sum(axis=0) for f in fk])
        first.append(a[:, 0].mean()); last.append(a[:, nw - 1].mean()); inter.append(a[:, 2:nw - 2].mean())
    first, last, inter = map(np.array, (first, last, inter))
    print(f"  time average over (0,400], {zl}: interior {inter.mean():.3f}; first {first.mean():.3f}; last {last.mean():.3f}")
    show(f"    first window - interior ({zl})", first - inter, inter.mean())
    show(f"    last window - interior ({zl})", last - inter, inter.mean())
    show(f"    first - last ({zl})", first - last, inter.mean())
