"""C3b. Analysis of the saved C3 runs (no new simulation): who keeps the value, measured
as ADVANTAGE OVER NO FORECAST, and what a resident leaves in the stock.

Why this script exists (a deviation, listed in the report). C3 as first written measured
"what a forecast is worth" to a rare design by matched removal at the strongest rule
(F4). C2 had already shown that matched removal can be positive for a rule that loses to
no forecast at all. For the question "who keeps the value" the quantity that bears on
persistence is the advantage over the same design with no forecast, at the better of the
two strengths run: adv = max(r(F1), r(F4)) - r(N). This script computes it from the
saved growth rates (runs/C3_competition_<law>.npz). It also reprints two tables that the
first C3 run of law L2 printed for the wrong parameter cell (a loop variable was reused;
the simulation was not affected), and tests one derived prediction.

Tests and WHAT WOULD CONTRADICT EACH:
 E3b (pre-registered, restated on advantage). Under a faster no-forecast resident a slower
      rare design's advantage from forecasting is under a quarter of its advantage among
      its own size; under a slower resident a faster rare design keeps over three
      quarters. Contradicted by the reverse in most cases. Both measures are printed; the
      pre-registered wording did not say which, so a failure under either is reported.
 D1 (derived, linearised; theory note Result 4). Under a no-forecast resident with
      turnover time T and share theta of the feed secured, the stock keeps the fraction
      T' / (T' + tau) of a feed component's log-variance, T' = T / theta. Tested on S1
      (tau = 100) at sigma = 0.3 over every viable resident: contradicted if the simulated
      sd of the stock over its mean differs from sigma sqrt(T'/(T'+tau)) by more than 20
      per cent in more than a fifth of cases.

Run: python3 check_C3b_who_keeps.py L2 > out_C3b_who_keeps_L2.txt   (seconds)
"""
import sys, itertools
import numpy as np
from common import *

LAW = sys.argv[1] if len(sys.argv) > 1 else "L2"
LAMH = 0.03
d = np.load(f"../runs/C3_competition_{LAW}.npz")
Rr, Se = d["r"].astype(float), d["se"].astype(float)            # (P, cells, residents, size, rule)
SUPS = ["S1 tau=100", "S2 (3,100)", "S3 d=0.4"]
BETAS = [0.15, 0.25, 1.0 / 3.0, 0.45]; LEAKS = [("fixed", 0.01), ("eps", 0.1)]; SIGMAS = [0.3, 0.6]
cfgs = [tuple(c) for c in d["cfgs"]]
ns = len(SIZES3); P = len(SUPS)
lam_s = loss_rate(LAW, SIZES3, lam_h=LAMH); T = 1 / lam_s
RES_RULES = [0, 5, 7, 8]
residents = [(j, rr) for rr in RES_RULES for j in range(ns)]
ridx = {res: q for q, res in enumerate(residents)}
shp = (P, len(cfgs), len(residents))
MU_, SD_, SH_ = d["mU"].reshape(shp), d["sdU"].reshape(shp), d["share"].reshape(shp)
W32, W512 = d["w32"].reshape(shp), d["w512"].reshape(shp)
viable = SH_ > 0.02
FLOOR = 1e-5
CREF = cfgs.index((1, 1, 1))
print(f"C3b, law {LAW}: analysis of runs/C3_competition_{LAW}.npz; turnover times " + ", ".join(f"{x:.0f}" for x in T))

def adv(p, c, q, i):
    r = Rr[p, c, q, i]; s = Se[p, c, q, i]
    k = 5 if r[5] >= r[7] else 7
    return r[k] - r[0], np.hypot(s[k], s[0])

print("\n== advantage of forecasting over no forecast (better of strengths 1 and 4), per turnover, of a rare design, by who holds the stock ==")
print("   (beta 0.25, leak eps = 0.1, sigma 0.6). Rows: rare size; columns: no-forecast resident of each size")
for p in range(P):
    print(f"   {SUPS[p]}")
    for i in range(ns):
        print(f"      rare T={T[i]:6.1f}: " + "  ".join(f"{adv(p, CREF, ridx[(j, 0)], i)[0] / lam_s[i]:+.4f}" for j in range(ns)))
print("   (the diagonal is the design among its own size)")

res = {}
for p in range(P):
    for c in range(len(cfgs)):
        for i in range(ns):
            if not viable[p, c, ridx[(i, 0)]]:
                continue
            own, so = adv(p, c, ridx[(i, 0)], i)
            if not (own > 3 * so and own > FLOOR):
                continue
            for j in range(ns):
                if j == i or not viable[p, c, ridx[(j, 0)]]:
                    continue
                v = adv(p, c, ridx[(j, 0)], i)[0]
                key = "slower rare design under a faster resident" if j < i else "faster rare design under a slower resident"
                a = res.setdefault(key, [0, 0, 0, 0])
                a[0] += 1; a[1] += v < 0.25 * own; a[2] += v > 0.75 * own; a[3] += v <= 0
print("\n== E3b on advantage over no forecast (cases where the design's advantage among its own size is above three standard errors) ==")
for key, a in res.items():
    print(f"   {key}: {a[0]} cases; keeps under a quarter of its own-size advantage in {a[1]} ({a[1] / a[0]:.3f}); over three quarters in {a[2]} ({a[2] / a[0]:.3f}); "
          f"advantage zero or negative in {a[3]} ({a[3] / a[0]:.3f})")

print("\n== how often forecasting beats no forecast at all, by whether the rare design is faster or slower than the no-forecast resident ==")
cnt = {}
for p in range(P):
    for c in range(len(cfgs)):
        for j in range(ns):
            if not viable[p, c, ridx[(j, 0)]]:
                continue
            for i in range(ns):
                a_, s_ = adv(p, c, ridx[(j, 0)], i)
                key = (SUPS[p], "same size" if i == j else ("faster than resident" if i < j else "slower than resident"))
                k = cnt.setdefault(key, [0, 0, 0.0])
                k[0] += 1; k[1] += (a_ > 3 * s_) and (a_ > FLOOR); k[2] += a_ / lam_s[i]
for key in sorted(cnt):
    k = cnt[key]
    print(f"   {key[0]:11s} rare design {key[1]:22s}: forecasting beats no forecast in {k[1]} of {k[0]} cases ({k[1] / k[0]:.3f}); mean advantage per turnover {k[2] / k[0]:+.4f}")

print("\n== what the resident leaves in the stock: sd of the stock over its mean, raw / averaged over 32 / over 512 time units ==")
print("   (beta 0.25, leak eps = 0.1, sigma 0.6; no-forecast residents by size, then F4 residents)")
for p in range(P):
    for rr_, nm in ((0, "N "), (7, "F4")):
        row = []
        for j in range(ns):
            q = ridx[(j, rr_)]
            row.append(f"{SD_[p, CREF, q] / MU_[p, CREF, q]:.3f}/{W32[p, CREF, q] / MU_[p, CREF, q]:.3f}/{W512[p, CREF, q] / MU_[p, CREF, q]:.3f}")
        print(f"   {SUPS[p]:11s} {nm}: " + "  ".join(row))

print("\n== D1. derived prediction for the stock's variance under a no-forecast resident (S1, tau = 100, sigma = 0.3) ==")
p = 0; tot = bad = 0; rows = []
for c, (ib, ik, isg) in enumerate(cfgs):
    if SIGMAS[isg] != 0.3:
        continue
    for j in range(ns):
        q = ridx[(j, 0)]
        if not viable[p, c, q]:
            continue
        theta = SH_[p, c, q]
        Tp = T[j] / theta
        pred = 0.3 * np.sqrt(Tp / (Tp + 100.0))
        sim = SD_[p, c, q] / MU_[p, c, q]
        tot += 1; bad += abs(sim / pred - 1) > 0.2
        if (ib, ik) == (1, 1):
            rows.append(f"T={T[j]:.0f}, share {theta:.2f}: predicted {pred:.3f}, simulated {sim:.3f}")
print("   beta 0.25, leak eps: " + "; ".join(rows))
print(f"   simulated sd/mean differs from the prediction by more than 20 per cent in {bad} of {tot} viable residents ({bad / max(tot, 1):.3f})")

print("\n== absolute terms: share of the feed a monoculture secures with no forecast (N), with its forecast (F1, F4), with the matched removal (F4') ==")
print("   (beta 0.25, leak eps = 0.1, sigma 0.6)")
for p in range(P):
    for rr_, nm in ((0, "N  "), (5, "F1 "), (7, "F4 "), (8, "F4'")):
        print(f"   {SUPS[p]:11s} {nm}: " + "  ".join(f"{SH_[p, CREF, ridx[(j, rr_)]]:.4f}" for j in range(ns)))
dm = []; dm1 = []
for p in range(P):
    for c in range(len(cfgs)):
        for j in range(ns):
            if SH_[p, c, ridx[(j, 0)]] > 0.9:
                dm.append(SH_[p, c, ridx[(j, 7)]] - SH_[p, c, ridx[(j, 8)]]); dm1.append(SH_[p, c, ridx[(j, 5)]] - SH_[p, c, ridx[(j, 0)]])
if dm:
    print(f"   cells where the no-forecast monoculture secures more than 0.9 of the feed: {len(dm)}; share with forecast F4 minus share with its matched removal: "
          f"largest {max(dm):+.4f}, smallest {min(dm):+.4f}; share with F1 minus share with no forecast: largest {max(dm1):+.4f}, smallest {min(dm1):+.4f}")
else:
    print("   no cell in this run has a no-forecast monoculture securing more than 0.9 of the feed (the largest share is "
          f"{SH_[:, :, :ns].max():.3f}); the pre-registered statement E2g cannot be tested as worded and is tested on all viable monocultures instead:")
allv = [(SH_[p, c, ridx[(j, 5)]] - SH_[p, c, ridx[(j, 0)]], SH_[p, c, ridx[(j, 7)]] - SH_[p, c, ridx[(j, 0)]]) for p in range(P) for c in range(len(cfgs))
        for j in range(ns) if viable[p, c, ridx[(j, 0)]]]
allv = np.array(allv)
print(f"   over all {len(allv)} viable monocultures: share with F1 minus share with none: mean {allv[:, 0].mean():+.4f}, range {allv[:, 0].min():+.4f} to {allv[:, 0].max():+.4f}; "
      f"with F4 minus none: mean {allv[:, 1].mean():+.4f}, range {allv[:, 1].min():+.4f} to {allv[:, 1].max():+.4f}")
