"""I002: quantities the independent review asked the report to state.

Usage: after_review.py <runs/out dir> <analysis/out dir> [<review/out dir>]

Written after the review; nothing here was pre-registered. Everything is
computed from the committed per-arm outputs (and, for the pooled
constant-drive figure, from the reviewer's own output file if it is given).
Writes after_review.md.

  A  mean substrate on the ring just after a record substitution, by donor
     and radius kept (the masked arms do not put the same amount of substrate
     on the ring with the two donors)
  B  pulse counts at the fork and shortly after in the transplant arms
     (region-wise transplants cut pulses at the seams; the fragments are
     counted as pulses present at the fork)
  C  the ring's own seam under the travelling drive: pulses per window in the
     untouched runs, first and last window against interior windows; and the
     pulse number under the travelling against the unstructured drive
  D  the constant-drive calibration pooled over every history available
  E  the Markov drive at a switch instant (post hoc run, and the reviewer's)
     against the pre-registered forks inside an interval
"""
import json
import os
import sys

import numpy as np
from scipy import stats

rundir, outdir = sys.argv[1], sys.argv[2]
revdir = sys.argv[3] if len(sys.argv) > 3 else None


def ci(x):
    x = np.asarray(x, dtype=float); n = len(x)
    m = x.mean(); h = stats.t.ppf(0.975, n - 1) * x.std(ddof=1) / np.sqrt(n)
    return m, m - h, m + h


def fmt(x, d=2, pct=False):
    m, lo, hi = ci(x)
    u = "%" if pct else ""
    return f"{m:+.{d}f}{u} [{lo:+.{d}f}, {hi:+.{d}f}]"


def load(name, d=None):
    z = np.load(os.path.join(d or rundir, name + ".npz"))
    return {k: z[k] for k in z.files}


def arm_rows(D, arm):
    """dict (hist, fork) -> row index"""
    return {(int(h), int(f)): i for i, (h, f, a) in enumerate(zip(D["hist"], D["fork"], D["arm"])) if a == arm}


def per_hist(D, arm, fn, forks=None):
    """mean over forks of fn(row index), per history"""
    rows = arm_rows(D, arm)
    hs = sorted({h for h, f in rows})
    return np.array([np.mean([fn(i) for (h, f), i in rows.items() if h == hh and (forks is None or f in forks)]) for hh in hs])


L = ["# I002: quantities asked for by the review", "",
     "From `analysis/after_review.py`. Not pre-registered. Brackets are 95% intervals over histories (Student t).", ""]

# ---- A ---------------------------------------------------------------------
L += ["## A. Substrate on the ring just after a record substitution", "",
      "Mean of u over the ring in the first frame of each arm (after the substitution, before the first step).", ""]
for name in ("D1", "D3"):
    D = load(name)
    radii = sorted({int(a.rsplit("_r", 1)[1]) for a in D["arm"] if a.startswith("rec_twin_r")})
    rec_forks = sorted({int(f) for f, a in zip(D["fork"], D["arm"]) if a.startswith("rec_twin_r")})
    un = per_hist(D, "untouched", lambda i: D["umean"][i, 0], rec_forks)
    L += [f"### {name} (untouched run: {un.mean():.3f})", "",
          "| r kept | twin donor | independent donor | independent relative to twin |", "| --- | --- | --- | --- |"]
    for r in radii:
        t = per_hist(D, f"rec_twin_r{r}", lambda i: D["umean"][i, 0])
        b = per_hist(D, f"rec_indep_r{r}", lambda i: D["umean"][i, 0])
        L.append(f"| {'none (whole ring)' if r < 0 else r} | {t.mean():.3f} | {b.mean():.3f} | {fmt(100 * (b / t - 1), 1, True)} |")
    L.append("")

# ---- B ---------------------------------------------------------------------
L += ["## B. Pulses counted at the fork in the transplant arms", "",
      "A pulse is a run of cells with v > 0.1. Region-wise transplants cut pulses at region edges; each piece counts.", ""]
for name in ("D1", "D3"):
    D = load(name)
    forks = sorted({int(f) for f, a in zip(D["fork"], D["arm"]) if a == "drive_lm"})
    L += [f"### {name}, forks inside an interval", "",
          "| Arm | pulses at the fork | at t = 10 | at t = 20 | share in currently-high regions at the fork | at t = 20 | lineage survival to 200 as stored |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    val = {}
    for arm in ("untouched", "drive_twin", "drive_indep", "drive_shuf", "drive_lm"):
        n = [per_hist(D, arm, lambda i, k=k: D["n"][i, k], forks).mean() for k in (0, 1, 2)]
        sh = [per_hist(D, arm, lambda i, k=k: D["n_hi"][i, k] / (D["n_hi"][i, k] + D["n_lo"][i, k]), forks).mean() for k in (0, 2)]
        sv = per_hist(D, arm, lambda i: D["surv"][i, 1], forks).mean()
        val[arm] = (n, sv)
        L.append(f"| {arm.replace('drive_', '')} | {n[0]:.1f} | {n[1]:.1f} | {n[2]:.1f} | {sh[0]:.3f} | {sh[1]:.3f} | {sv:.3f} |")
    for a, ref in (("drive_lm", "drive_twin"), ("drive_shuf", "drive_indep")):
        n, sv = val[a]; nr, svr = val[ref]
        L += ["", f"{a.replace('drive_', '')}: if its extra pieces at the fork all end at once and everything else survives as in the {ref.replace('drive_', '')} arm, "
              f"its stored lineage survival would be {svr:.3f} x {nr[0]:.1f} / {n[0]:.1f} = {svr * nr[0] / n[0]:.3f} "
              f"(using the count at t = 20 for the pieces that are pulses: {svr:.3f} x {n[2]:.1f} / {n[0]:.1f} = {svr * n[2] / n[0]:.3f}); stored: {sv:.3f}."]
    L.append("")

# ---- C ---------------------------------------------------------------------
D = load("D2")
meta = json.load(open(os.path.join(rundir, "D2.meta.json")))
bins = meta["general"]["comb_bins"]
dur = np.array([hi - lo for lo, hi in bins], dtype=float); w = dur / dur[1:].sum(); w[0] = 0.0
nw = D["win"].shape[2]
interior = np.arange(2, nw - 2)
L += ["## C. The ring's own seam under the travelling drive", "",
      "The pattern enters the ring at x = 0. In every untouched run the first window therefore has an upstream neighbour unrelated",
      "to what will arrive, and the last window a downstream neighbour unrelated to what has left: the comb's roles U and D,",
      f"in place since time zero. Untouched arms, pulses per window, time average over (0, 400]; interior = windows 2 to {nw - 3}.", "",
      "| Zone of the window | interior | first window | first minus interior, % of interior | last window | last minus interior, % of interior |",
      "| --- | --- | --- | --- | --- | --- |"]
tw = lambda i, win, zone: float((D["win"][i][:, win, zone, 0].reshape(len(bins), -1).mean(axis=1) * w).sum())
for zone, zname in ((0, "whole window"), (1, "upstream 10 length units"), (2, "downstream 10 length units")):
    inte = per_hist(D, "untouched", lambda i: tw(i, interior, zone))
    first = per_hist(D, "untouched", lambda i: tw(i, [0], zone))
    last = per_hist(D, "untouched", lambda i: tw(i, [nw - 1], zone))
    L.append(f"| {zname} | {inte.mean():.3f} | {first.mean():.3f} | {fmt(100 * (first - inte) / inte.mean(), 0, True)} | {last.mean():.3f} | {fmt(100 * (last - inte) / inte.mean(), 0, True)} |")
inte = per_hist(D, "untouched", lambda i: tw(i, interior, 0))
first = per_hist(D, "untouched", lambda i: tw(i, [0], 0)); last = per_hist(D, "untouched", lambda i: tw(i, [nw - 1], 0))
L += ["", f"First minus last, whole window: {fmt(100 * (first - last) / inte.mean(), 0, True)} of the interior value.", ""]
tsel = lambda D: (D["t"][0] > 0) & (D["t"][0] <= 200)
n2 = per_hist(D, "untouched", lambda i: np.nanmean(D["n"][i][tsel(D)]))
D3 = load("D3")
n3 = per_hist(D3, "untouched", lambda i: np.nanmean(D3["n"][i][tsel(D3)]))
L += [f"Pulses on the ring, untouched runs, mean over (0, 200]: travelling drive {n2.mean():.1f} (s.d. over histories {n2.std(ddof=1):.1f}), "
      f"unstructured drive {n3.mean():.1f} (s.d. {n3.std(ddof=1):.1f}). The feed has the same statistics at every point under both. "
      f"Travelling relative to unstructured: {100 * (n2.mean() / n3.mean() - 1):+.0f}%.", ""]

# ---- D ---------------------------------------------------------------------
def d0_diffs(D):
    sel = tsel(D)
    tw_ = per_hist(D, "drive_twin", lambda i: np.nanmean(D["n"][i][sel]))
    ind = per_hist(D, "drive_indep", lambda i: np.nanmean(D["n"][i][sel]))
    return ind - tw_, tw_

sets = [("pre-registered 6", load("D0")), ("post hoc 24", load("D0x"))]
if revdir and os.path.exists(os.path.join(revdir, "D0r.npz")):
    sets.append(("reviewer's 96", load("D0r", revdir)))
L += ["## D. Constant drive, independent minus twin, pulse count over (0, 200]", "",
      "| Set | histories | pulses | percent of the twin arm | positive, negative |", "| --- | --- | --- | --- | --- |"]
alld, allt = [], []
for label, D in sets:
    d, t = d0_diffs(D); alld.append(d); allt.append(t)
    L.append(f"| {label} | {len(d)} | {fmt(d)} | {fmt(100 * d / t.mean(), 2, True)} | {(d > 0).sum()}, {(d < 0).sum()} |")
d, t = np.concatenate(alld), np.concatenate(allt)
L.append(f"| all | {len(d)} | {fmt(d)} | {fmt(100 * d / t.mean(), 2, True)} | {(d > 0).sum()}, {(d < 0).sum()} |")
L.append("")
# ---- E ---------------------------------------------------------------------
def drive_sets(D):
    """per history: independent minus twin over (0, 200]; the same difference at the fork; twin level"""
    sel = tsel(D)
    tw_ = per_hist(D, "drive_twin", lambda i: np.nanmean(D["n"][i][sel]))
    ind = per_hist(D, "drive_indep", lambda i: np.nanmean(D["n"][i][sel]))
    f0 = per_hist(D, "drive_indep", lambda i: D["n"][i, 0]) - per_hist(D, "drive_twin", lambda i: D["n"][i, 0])
    return ind - tw_, f0, tw_


def at_equal(d, f0, tw_):
    r = stats.linregress(f0, d)
    h = stats.t.ppf(0.975, len(d) - 2) * r.intercept_stderr
    return r, f"{r.intercept:+.2f} [{r.intercept - h:+.2f}, {r.intercept + h:+.2f}] pulses, {100 * r.intercept / tw_.mean():+.1f}% [{100 * (r.intercept - h) / tw_.mean():+.1f}, {100 * (r.intercept + h) / tw_.mean():+.1f}]"


L += ["## E. Markov drive: forks at a switch instant against forks inside an interval", "",
      "Independent minus twin, pulse count over (0, 200]. 'Donor difference at the fork' is the pulse number of the independent donor",
      "minus that of the twin donor in the first frame; its expectation is zero. The last column is the intercept of a straight-line",
      "fit of the per-history effect on that difference, that is, the effect at equal donor pulse numbers (post hoc adjustment).", "",
      "| Set | histories | twin count | effect, pulses | effect, % of twin | donor difference at the fork | correlation | effect at equal donor numbers |",
      "| --- | --- | --- | --- | --- | --- | --- | --- |"]
E = [("switch instant, builder (post hoc)", drive_sets(load("D1s")))]
if revdir and os.path.exists(os.path.join(revdir, "D1s.npz")):
    E.append(("switch instant, reviewer", drive_sets(load("D1s", revdir))))
    E.append(("switch instant, both", tuple(np.concatenate([E[0][1][k], E[1][1][k]]) for k in range(3))))
E.append(("inside an interval, pre-registered", drive_sets(load("D1"))))
for label, (d, f0, tw_) in E:
    r, txt = at_equal(d, f0, tw_)
    L.append(f"| {label} | {len(d)} | {tw_.mean():.1f} | {fmt(d)} | {fmt(100 * d / tw_.mean(), 1, True)} | {f0.mean():+.2f} (s.d. {f0.std(ddof=1):.1f}) | {r.rvalue:.2f} | {txt} |")
if len(E) == 4:
    w = stats.ttest_ind(E[0][1][0], E[1][1][0], equal_var=False)
    w2 = stats.ttest_ind(E[2][1][0], E[3][1][0], equal_var=False)
    L += ["", f"Builder's against reviewer's switch-instant histories, effect in pulses, Welch test: t = {w.statistic:.2f}, p = {w.pvalue:.3f}. "
          f"All 20 switch-instant histories against the 12 inside-interval ones: t = {w2.statistic:.2f}, p = {w2.pvalue:.2f}."]
L.append("")
open(os.path.join(outdir, "after_review.md"), "w").write("\n".join(L) + "\n")
print("wrote", os.path.join(outdir, "after_review.md"))
