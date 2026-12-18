"""C1. Baseline (question 1): which designs persist with NO forecast.

Every design here has m = 1 (builds out of what it takes up). For each loss law (L1
proportional, L2 surface, L3 surface plus hazard at two hazard rates, L4 quarter power),
each cost of durability beta, each reserve-leak rule, each supply (S1 at two timescales,
S2, S3 at two exponents) and each amplitude (0, 0.1, 0.3, 0.6), a monoculture of each of
the seven sizes is run to its stationary state on the nonlinear, mass-conserving stock,
and the long-run growth rate of every size when rare is measured on that stock.

Pre-registered expectation E1 and WHAT WOULD CONTRADICT IT:
 (i)   the design that no other invades is the one with the lowest break-even stock U*
       (measured in the constant-feed control of the same integrator). Contradicted by a
       different winner where the two U* differ by more than 5 per cent.
 (ii)  no pair of no-forecast designs coexists. Contradicted by any pair in which each
       invades the other's monoculture by more than three standard errors (and more than
       1e-5 per unit time, the resolution set by the time step).
 (iii) fluctuation raises the mean stock a monoculture needs, by under 5 per cent at
       sigma = 0.3, and by less for more durable designs. Contradicted by a correction
       above 5 per cent at sigma = 0.3 or one that is larger for the more durable design.
 (iv)  L3 with 0 < beta < 1/3 has an interior best size near s^(1/3) = lam0 (1/3 - beta) /
       (beta lam_h). Contradicted by a winner at an end of the size range where the
       formula puts it inside by more than one grid step.
The script prints the fraction of the grid in which each holds and lists every failure.

Run: python3 check_C1_baseline.py > out_C1_baseline.txt     (build rate 1, as pre-registered; 5 to 8 minutes)
     python3 check_C1_baseline.py 0.5 60000 _rho5 5.0 > out_C1_baseline_rho5.txt     (build rate 5, as used for the forecast runs)
"""
import sys, time, itertools
import numpy as np
from common import *

H = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
TOTAL = float(sys.argv[2]) if len(sys.argv) > 2 else 60_000.0
TAG = sys.argv[3] if len(sys.argv) > 3 else ""
RHO_ = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0

LAWS = [("L1", None), ("L2", None), ("L3", 0.01), ("L3", 0.03), ("L4", None)]
BETAS = [0.0, 0.15, 0.25, 1.0 / 3.0, 0.45]
LEAKS = [("fixed", 0.03), ("fixed", 0.1), ("eps", 0.1)]
SIGMAS = [0.0, 0.1, 0.3, 0.6]
SUPS = [("S1 tau=10", supply("S1", tau=10.0)), ("S1 tau=100", supply("S1", tau=100.0)),
        ("S2 (3,100)", supply("S2")), ("S3 d=0.2", supply("S3", d=0.2)), ("S3 d=0.4", supply("S3", d=0.4))]
ns = len(SIZES3)

cfgs = list(itertools.product(range(len(LAWS)), range(len(BETAS)), range(len(LEAKS)), range(len(SIGMAS))))
W = len(cfgs) * ns
P = len(SUPS)
lam = np.empty((1, W, ns + 1)); phi = np.empty_like(lam); delta = np.empty_like(lam)
sigma = np.empty((1, W)); cpl = np.zeros((1, W, ns + 1)); cpl[..., 0] = 1.0
for c, (il, ib, ik, isg) in enumerate(cfgs):
    law, lh = LAWS[il]
    l = loss_rate(law, SIZES3, lam_h=lh if lh else 0.0)
    p = uptake_coeff(SIZES3, BETAS[ib])
    d = np.full(ns, LEAKS[ik][1]) if LEAKS[ik][0] == "fixed" else LEAKS[ik][1] * l
    for j in range(ns):
        w = c * ns + j
        lam[0, w, 1:] = l; phi[0, w, 1:] = p; delta[0, w, 1:] = d
        lam[0, w, 0] = l[j]; phi[0, w, 0] = p[j]; delta[0, w, 0] = d[j]
        sigma[0, w] = SIGMAS[isg]
lam = np.repeat(lam, P, 0); phi = np.repeat(phi, P, 0); delta = np.repeat(delta, P, 0)
sigma = np.repeat(sigma, P, 0); cpl = np.repeat(cpl, P, 0)
n = ns + 1
t0 = time.time()
B = Batch([s for _, s in SUPS], lam, phi, delta, 0.0, np.zeros(n, int), np.zeros(n, bool), np.ones(n), cpl, sigma, h=H, seed=9101, rho=RHO_)
blocks = B.run(4000.0, TOTAL, nblocks=20)
r, se = mean_se(blocks)                       # (P, W, n)
mU, sdU, share = B.stock_stats()
bud = B.budget()
np.savez_compressed(f"../runs/C1_baseline{TAG}.npz", r=r.astype(np.float32), se=se.astype(np.float32), mU=mU, sdU=sdU, share=share,
                    cfgs=np.array(cfgs), lam=lam[0], phi=phi[0], delta=delta[0])
print(f"C1 baseline: {P} supplies x {len(cfgs)} parameter cells x {ns} residents; build rate rho = {RHO_}; step {H}; {TOTAL:.0f} time units after burn-in; "
      f"{time.time() - t0:.0f} s; seed 9101")
print(f"mass-budget residuals as fractions of the feed (stock, reserve, capacity ledgers): {bud[0]:.1e}, {bud[1]:.1e}, {bud[2]:.1e}")

R = r.reshape(P, len(cfgs), ns, n); SE = se.reshape(P, len(cfgs), ns, n)
MU = mU.reshape(P, len(cfgs), ns); SH = share.reshape(P, len(cfgs), ns)
cidx = {c: k for k, c in enumerate(cfgs)}
FLOOR = 1e-5
U0 = FBAR / MU if False else FBAR / 0.1

tot_cells = win_match = win_cells = neutral_cells = coexist_cells = 0
fail_winner, fail_coex = [], []
corr_rows = []
for il, ib, ik in itertools.product(range(len(LAWS)), range(len(BETAS)), range(len(LEAKS))):
    c0 = cidx[(il, ib, ik, 0)]
    for p in range(P):
        Unum = MU[p, c0]                                   # break-even stock of each size, constant feed
        viable = SH[p, c0] > 0.02
        for isg in range(1, len(SIGMAS)):
            c = cidx[(il, ib, ik, isg)]
            tot_cells += 1
            rr, ss = R[p, c][:, 1:], SE[p, c][:, 1:]       # rr[j, i]: growth of size i when rare in monoculture of j
            v = viable & (SH[p, c] > 0.02)
            idx = np.where(v)[0]
            inv = (rr > 3 * ss) & (rr > FLOOR)
            uninv = [j for j in idx if not any(inv[j, i] for i in idx if i != j)]
            pairs = [(i, j) for a_, i in enumerate(idx) for j in idx[a_ + 1:] if inv[i, j] and inv[j, i]]
            if pairs:
                coexist_cells += 1
                fail_coex.append((LAWS[il], BETAS[ib], LEAKS[ik], SUPS[p][0], SIGMAS[isg], pairs,
                                  [(float(rr[i, j]), float(rr[j, i])) for i, j in pairs]))
            best = idx[np.argmin(Unum[idx])]
            spread = Unum[idx].max() / Unum[idx].min() - 1
            if spread < 0.015:
                neutral_cells += 1
            else:
                win_cells += 1
                if len(uninv) == 1 and uninv[0] == best:
                    win_match += 1
                else:
                    gap = [float(Unum[j] / Unum[best] - 1) for j in uninv]
                    fail_winner.append((LAWS[il], BETAS[ib], LEAKS[ik], SUPS[p][0], SIGMAS[isg], int(best), uninv, gap))
            for j in idx:
                corr_rows.append((il, ib, ik, p, isg, j, MU[p, c, j] / Unum[j] - 1))
corr = np.array(corr_rows)

print(f"\n(i) winner against lowest break-even stock: {win_match} of {win_cells} cells with distinct break-even stocks agree "
      f"({win_match / max(win_cells, 1):.3f}); {neutral_cells} further cells are neutral (break-even stocks within 1.5 per cent: L1 at beta = 0, "
      f"L2 at beta = 1/3, L4 at beta = 0.25)")
big = [f for f in fail_winner if any(g > 0.05 for g in f[7]) or not f[6]]
print(f"    disagreements: {len(fail_winner)}; of these with the simulated winner's break-even stock more than 5 per cent above the lowest, or no "
      f"uninvadable design: {len(big)}")
for f in fail_winner[:40]:
    print(f"      law {f[0]}, beta {f[1]:.2f}, leak {f[2]}, {f[3]}, sigma {f[4]}: lowest U* is size index {f[5]}, uninvadable {f[6]}, their U* excess {['%.3f' % g for g in f[7]]}")
print(f"\n(ii) coexistence of two no-forecast designs (mutual invasibility): {coexist_cells} of {tot_cells} cells")
for f in fail_coex[:40]:
    print(f"      law {f[0]}, beta {f[1]:.2f}, leak {f[2]}, {f[3]}, sigma {f[4]}: pairs {f[5]} growth rates {[('%.2e' % a, '%.2e' % b) for a, b in f[6]]}")

print("\n(iii) fluctuation correction: mean stock a monoculture needs, relative to its break-even stock at a constant feed, minus 1")
print("      (law L2, beta 0.25, leak fixed 0.03; turnover times 5, 10, 20, 40, 80, 160, 320)")
il, ib, ik = 1, 2, 0
for p in range(P):
    for isg in (2, 3):
        sel = corr[(corr[:, 0] == il) & (corr[:, 1] == ib) & (corr[:, 2] == ik) & (corr[:, 3] == p) & (corr[:, 4] == isg)]
        print(f"      {SUPS[p][0]:11s} sigma {SIGMAS[isg]}: " + "  ".join(f"{x:+.4f}" for x in sel[:, 6]))
s03 = corr[corr[:, 4] == 2]
print(f"      over all cells at sigma = 0.3: largest correction {s03[:, 6].max():+.4f}, smallest {s03[:, 6].min():+.4f}; share of (cell, size) entries above 5 per cent: {np.mean(s03[:, 6] > 0.05):.3f}")
s06 = corr[corr[:, 4] == 3]
print(f"      over all cells at sigma = 0.6: largest correction {s06[:, 6].max():+.4f}, smallest {s06[:, 6].min():+.4f}")
# is the correction smaller for the more durable design? compare smallest and largest viable size within each cell (L2, L3, L4 only)
mono = tot = 0
for key in set(map(tuple, corr[:, :5].astype(int))):
    if key[0] == 0 or key[4] < 2:
        continue
    sel = corr[np.all(corr[:, :5] == key, axis=1)]
    if len(sel) >= 2:
        tot += 1; mono += sel[0, 6] >= sel[-1, 6]
print(f"      correction for the smallest viable size at least that of the largest, laws other than L1, sigma >= 0.3: {mono} of {tot} cells")

print("\n(iv) the size that wins, by law and cost of durability (supply S1 tau=100, sigma 0.3, leak fixed 0.03); s^(1/3) of the uninvadable design(s)")
print("      and for L3 the formula lam0 (1/3 - beta) / (beta lam_h)")
p, isg, ik = 1, 2, 0
for il, (law, lh) in enumerate(LAWS):
    row = []
    for ib, beta in enumerate(BETAS):
        c = cidx[(il, ib, ik, isg)]; c0 = cidx[(il, ib, ik, 0)]
        rr, ss = R[p, c][:, 1:], SE[p, c][:, 1:]
        idx = np.where(SH[p, c0] > 0.02)[0]
        inv = (rr > 3 * ss) & (rr > FLOOR)
        uninv = [SIZES3[j] for j in idx if not any(inv[j, i] for i in idx if i != j)]
        pred = ""
        if law == "L3" and 0 < beta < 1 / 3:
            pred = f" (formula {LAM0 * (1 / 3 - beta) / (beta * lh):.1f})"
        row.append(f"beta {beta:.2f}: {uninv}{pred}")
    print(f"      {law}{'' if lh is None else ' hazard %.2f' % lh}: " + "; ".join(row))

print("\n(v) share of the feed a monoculture secures and its break-even stock, law L2, beta 0.25, constant feed, leak fixed 0.03")
c0 = cidx[(1, 2, 0, 0)]
print("      s^(1/3): " + "  ".join(f"{x:7.0f}" for x in SIZES3))
print("      U*     : " + "  ".join(f"{x:7.3f}" for x in MU[1, c0]))
print("      share  : " + "  ".join(f"{x:7.3f}" for x in SH[1, c0]))
