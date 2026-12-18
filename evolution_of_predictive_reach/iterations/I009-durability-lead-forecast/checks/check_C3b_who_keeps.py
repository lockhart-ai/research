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
 E3c (pre-registered). Coexistence only with a signal; the durable member has the lower
      break-even stock and the faster member is the one that needs the signal.
      Contradicted by a robust coexisting pair of two no-forecast designs, or by robust
      pairs in which the slower member is the one that needs its signal.
 D1 (derived, linearised; theory note Result 3). Under a no-forecast resident with
      turnover time T and share theta of the feed secured, the stock keeps the fraction
      T' / (T' + tau) of a feed component's log-variance, T' = T / theta. Tested on S1
      (tau = 100) at sigma = 0.3 AND 0.6 over every viable resident: contradicted where
      the simulated sd of the stock over its mean differs from sigma sqrt(T'/(T'+tau))
      by more than 20 per cent in more than a fifth of cases. (The first version ran it
      at sigma 0.3 only, where it holds; the review showed it fails at 0.6 for fast
      residents. tau = 10 and saturating uptake are in the review's R2, not here.)
 After the review this script also prints the VALUE OF INFORMATION with both sides
 optimised and the E2f and E3b counts on it. The first output is kept as
 out_C3b_who_keeps_<law>_first_run.txt.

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

print("\n== VALUE OF INFORMATION (both sides optimised; adopted after the review as the headline measure) ==")
print("   best growth rate over the rules that use a feed signal (R1, R4, F1, F4) minus best over the information-free rules run (no forecast and the four")
print("   matched removals). It credits neither withholding as such nor a correlation inside a rule that loses. Standard errors here are unpaired and raw")
print("   (the saved run holds means only), so counts are conservative, and more so for slow designs (review, 2.6).")
UNF_, INF_ = [0, 2, 4, 6, 8], [1, 3, 5, 7]
def voi(p, c, q, i, inf=INF_):
    r = Rr[p, c, q, i]; s_ = Se[p, c, q, i]
    ki = inf[int(np.argmax(r[inf]))]; ku = UNF_[int(np.argmax(r[UNF_]))]
    return r[ki] - r[ku], np.hypot(s_[ki], s_[ku])
print("   per turnover, of a rare design, by who holds the stock (beta 0.25, leak eps = 0.1, sigma 0.6). Rows: rare size; columns: no-forecast resident of each size")
for p in range(P):
    print(f"   {SUPS[p]}")
    for i in range(ns):
        print(f"      rare T={T[i]:6.1f}: " + "  ".join(f"{voi(p, CREF, ridx[(j, 0)], i)[0] / lam_s[i]:+.4f}" for j in range(ns)))
resv = {}; cntv = {}
for p in range(P):
    for c in range(len(cfgs)):
        for j in range(ns):
            if not viable[p, c, ridx[(j, 0)]]:
                continue
            for i in range(ns):
                v, sv = voi(p, c, ridx[(j, 0)], i)
                key = "same size" if i == j else ("faster than resident" if i < j else "slower than resident")
                k = cntv.setdefault(key, [0, 0, []])
                k[0] += 1; k[1] += (v > 3 * sv) and (v > FLOOR); k[2].append(v / lam_s[i])
        for i in range(ns):
            if not viable[p, c, ridx[(i, 0)]]:
                continue
            own, so = voi(p, c, ridx[(i, 0)], i)
            if not (own > 3 * so and own > FLOOR):
                continue
            for j in range(ns):
                if j == i or not viable[p, c, ridx[(j, 0)]]:
                    continue
                v = voi(p, c, ridx[(j, 0)], i)[0]
                key = "slower rare design under a faster resident" if j < i else "faster rare design under a slower resident"
                a_ = resv.setdefault(key, [0, 0, 0, 0])
                a_[0] += 1; a_[1] += v < 0.25 * own; a_[2] += v > 0.75 * own; a_[3] += v <= 0
for key in ("faster than resident", "same size", "slower than resident"):
    k = cntv[key]
    print(f"   rare design {key:22s}: value of information positive (three standard errors) in {k[1]} of {k[0]} cases ({k[1] / k[0]:.3f}); "
          f"per turnover: median {np.median(k[2]):+.4f}, largest {np.max(k[2]):+.4f}")
print("   E3b on the value of information (cases where the design's value among its own size is above three standard errors):")
for key, a_ in resv.items():
    print(f"      {key}: {a_[0]} cases; keeps under a quarter of its own-size value in {a_[1]} ({a_[1] / a_[0]:.3f}); over three quarters in {a_[2]} ({a_[2] / a_[0]:.3f}); "
          f"zero or negative in {a_[3]} ({a_[3] / a_[0]:.3f})")
print("   E2f on the value of information: the rare design is rescued if no information-free rule invades and a rule that uses the signal does")
tv = {}
for p in range(P):
    for c in range(len(cfgs)):
        for j in range(ns):
            q = ridx[(j, 0)]
            if not viable[p, c, q]:
                continue
            for i in range(ns):
                if i == j:
                    continue
                r_, s_ = Rr[p, c, q, i], Se[p, c, q, i]
                pz = lambda k: (r_[k] > 3 * s_[k]) and (r_[k] > FLOOR)
                t_ = tv.setdefault((SUPS[p], "shorter" if i < j else "longer"), [0, 0, 0, 0])
                t_[0] += 1
                if any(pz(k) for k in UNF_):
                    continue
                t_[1] += 1
                react = pz(1) or pz(3); fore = pz(5) or pz(7)
                t_[2] += react; t_[3] += (fore and not react)
for key in sorted(tv):
    t_ = tv[key]
    print(f"      {key[0]:11s} rare design with the {key[1]:7s} lead: {t_[0]} cases; no information-free rule invades in {t_[1]}; of those rescued by reacting to the feed "
          f"{t_[2]} ({t_[2] / t_[0]:.3f} of all), only by forecasting it {t_[3]} ({t_[3] / t_[0]:.3f})")

print("\n== E2f with the matched-removal control: does INFORMATION turn failure into persistence, and for whom? ==")
print("   A case counts only if (i) the rare design fails with no forecast, (ii) it invades under a signal rule (R1, R4, F1 or F4), and (iii) the")
print("   SAME rule fed an independent feed does not invade. (ii) without (iii) is withholding, not information. No-forecast residents only.")
def pos_(x, s_):
    return (x > 3 * s_) & (x > FLOOR)
tl = {}
longlist = []
for p in range(P):
    for c, (ib, ik, isg) in enumerate(cfgs):
        for j in range(ns):
            q = ridx[(j, 0)]
            if not viable[p, c, q]:
                continue
            for i in range(ns):
                if i == j:
                    continue
                r_, s_ = Rr[p, c, q, i], Se[p, c, q, i]
                side = "shorter lead than resident" if i < j else "longer lead than resident"
                t_ = tl.setdefault((SUPS[p], side), [0, 0, 0, 0, 0])
                t_[0] += 1
                if pos_(r_[0], s_[0]):
                    continue
                t_[1] += 1                                             # fails with no forecast
                react = any(pos_(r_[k], s_[k]) and not pos_(r_[k + 1], s_[k + 1]) for k in (1, 3))
                fore = any(pos_(r_[k], s_[k]) and not pos_(r_[k + 1], s_[k + 1]) for k in (5, 7))
                withhold = any(pos_(r_[k], s_[k]) and pos_(r_[k + 1], s_[k + 1]) for k in (1, 3, 5, 7))
                t_[2] += react; t_[3] += (fore and not react); t_[4] += (withhold and not (react or fore))
                if i > j and (react or fore):
                    gapU = MU_[p, c, ridx[(i, 0)]] / MU_[p, c, q] - 1 if viable[p, c, ridx[(i, 0)]] else np.nan
                    longlist.append((SUPS[p], BETAS[ib], LEAKS[ik], SIGMAS[isg], T[j], T[i], gapU))
for key in sorted(tl):
    t_ = tl[key]
    print(f"   {key[0]:11s} rare design with {key[1]:26s}: {t_[0]} cases; fails with no forecast {t_[1]}; of those, information lets it invade by reacting {t_[2]} "
          f"({t_[2] / t_[0]:.3f} of all cases), only by forecasting {t_[3]} ({t_[3] / t_[0]:.3f}); invades under a rule whose matched removal also invades {t_[4]}")
gaps = np.array([g_[6] for g_ in longlist]) if longlist else np.array([])
print(f"   longer-lead designs that information lets invade a shorter-lead no-forecast resident: {len(longlist)}"
      + (f"; the excess of their no-forecast break-even stock over the resident's ranges {np.nanmin(gaps):+.4f} to {np.nanmax(gaps):+.4f}" if len(longlist) else ""))
for g_ in longlist[:12]:
    print(f"      {g_[0]}, beta {g_[1]:.2f}, leak {g_[2]}, sigma {g_[3]}: resident T={g_[4]:.0f}, invader T={g_[5]:.0f}, break-even excess {g_[6]:+.4f}")

print("\n== E3c again: coexistence by mutual invasibility, with and without self-handicapping residents ==")
print("   A forecasting monoculture whose rule does worse than none (the no-forecast design of its own size invades it) holds the stock above its")
print("   own no-forecast break-even, and lets in designs that the same size without a forecast would exclude. Such pairs are counted separately.")
def pos(x, s_):
    return (x > 3 * s_) & (x > FLOOR)
RNAME = {0: "N", 5: "F1", 7: "F4"}
tab = {}
ex = []
for p in range(P):
    for c, (ib, ik, isg) in enumerate(cfgs):
        ents = [(j, rr_) for rr_ in (0, 5, 7) for j in range(ns) if viable[p, c, ridx[(j, rr_)]]]
        for a_i, A in enumerate(ents):
            for Bn in ents[a_i + 1:]:
                if A[0] == Bn[0]:
                    continue
                qa, qb = ridx[A], ridx[Bn]
                if not (pos(Rr[p, c, qb, A[0], A[1]], Se[p, c, qb, A[0], A[1]]) and pos(Rr[p, c, qa, Bn[0], Bn[1]], Se[p, c, qa, Bn[0], Bn[1]])):
                    kind = None
                else:
                    handicap = any(m[1] != 0 and pos(Rr[p, c, ridx[m], m[0], 0], Se[p, c, ridx[m], m[0], 0]) for m in (A, Bn))
                    kind = "self-handicapping member" if handicap else "robust"
                fast, slow = (A, Bn) if A[0] < Bn[0] else (Bn, A)
                key = ("fast " + ("N" if fast[1] == 0 else "F") + " with slow " + ("N" if slow[1] == 0 else "F"))
                t_ = tab.setdefault(key, [0, 0, 0, 0, 0])
                t_[0] += 1
                if kind == "robust":
                    t_[1] += 1
                    slow_lower = MU_[p, c, ridx[(slow[0], 0)]] < MU_[p, c, ridx[(fast[0], 0)]]
                    t_[3] += slow_lower
                    # does the forecasting member need its signal? (its no-forecast version fails to invade the other member's monoculture)
                    for m, o in ((fast, slow), (slow, fast)):
                        if m[1] != 0 and not pos(Rr[p, c, ridx[o], m[0], 0], Se[p, c, ridx[o], m[0], 0]):
                            t_[4] += (m is slow)
                    if len(ex) < 12:
                        ex.append(f"{SUPS[p]}, beta {BETAS[ib]:.2f}, {LEAKS[ik]}, sigma {SIGMAS[isg]}: {RNAME[fast[1]]} T={T[fast[0]]:.0f} with {RNAME[slow[1]]} T={T[slow[0]]:.0f}")
                elif kind:
                    t_[2] += 1
for key in sorted(tab):
    t_ = tab[key]
    print(f"   {key}: pairs {t_[0]}; mutual invasibility, robust: {t_[1]} ({t_[1] / t_[0]:.4f}); with a self-handicapping member: {t_[2]}; "
          f"robust pairs in which the slow member has the lower no-forecast mean stock: {t_[3]}; robust pairs in which the SLOW member is the one that needs its signal: {t_[4]}")
print("   examples of robust pairs: " + " | ".join(ex))

print("\n== what the resident leaves in the stock: sd of the stock over its mean, raw / averaged over 32 / over 512 time units ==")
print("   (beta 0.25, leak eps = 0.1, sigma 0.6; no-forecast residents by size, then F4 residents)")
for p in range(P):
    for rr_, nm in ((0, "N "), (7, "F4")):
        row = []
        for j in range(ns):
            q = ridx[(j, rr_)]
            row.append(f"{SD_[p, CREF, q] / MU_[p, CREF, q]:.3f}/{W32[p, CREF, q] / MU_[p, CREF, q]:.3f}/{W512[p, CREF, q] / MU_[p, CREF, q]:.3f}")
        print(f"   {SUPS[p]:11s} {nm}: " + "  ".join(row))

print("\n== D1. derived prediction for the stock's variance under a no-forecast resident (S1, tau = 100), at sigma 0.3 AND 0.6 ==")
print("   (the first version tested sigma 0.3 only, where the linearisation holds; review, required change 7.) The formula gives the log-variance left in the")
print("   stock, sigma^2 T'/(T'+tau), T' = T/share. The saved run holds the stock's sd over its mean (cv), not its log-variance, so two comparisons are printed:")
print("   cv against sigma sqrt(T'/(T'+tau)) (as before; tolerance 20 per cent), and ln(1 + cv^2) over the formula's log-variance (exact for a log-normal stock).")
p = 0
for sg in (0.3, 0.6):
    tot = bad = 0; rows = []; vr = {j: [] for j in range(ns)}
    for c, (ib, ik, isg) in enumerate(cfgs):
        if SIGMAS[isg] != sg:
            continue
        for j in range(ns):
            q = ridx[(j, 0)]
            if not viable[p, c, q]:
                continue
            theta = SH_[p, c, q]
            Tp = T[j] / theta
            pred = sg * np.sqrt(Tp / (Tp + 100.0))
            sim = SD_[p, c, q] / MU_[p, c, q]
            tot += 1; bad += abs(sim / pred - 1) > 0.2
            vr[j].append(np.log1p(sim * sim) / (pred * pred))
            if (ib, ik) == (1, 1):
                rows.append(f"T={T[j]:.0f}, share {theta:.2f}: predicted {pred:.3f}, simulated {sim:.3f}")
    print(f"   sigma {sg}, beta 0.25, leak eps: " + "; ".join(rows))
    print(f"   sigma {sg}: cv differs from the prediction by more than 20 per cent in {bad} of {tot} viable residents ({bad / max(tot, 1):.3f}); "
          f"log-variance left over the formula, median by resident T: " + ", ".join(f"T={T[j]:.0f}: {np.median(vr[j]):.2f}" for j in range(ns) if vr[j]))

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
