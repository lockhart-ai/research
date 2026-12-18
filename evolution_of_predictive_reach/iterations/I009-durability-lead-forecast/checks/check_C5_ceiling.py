"""C5. The ceiling on what any signal can add (theory note Result 3), and the time step.

Result 3 (proved for the differential equations). Write w = S + K/eta for a design's
wealth and p for the fraction of it held as capacity. Then, whatever the rule m(t) and
whatever it knows, d ln w / dt = p (eta phi U - lam) - (1 - p) delta
<= max(eta phi U - lam, -delta). So the long-run growth rate of ANY rule obeys

    r  <=  C  =  time average of max(eta phi U(t) - lam, -delta),

on the stock as the community leaves it. A design that builds at once has
r_once = average of (eta phi U) - lam, so no signal can add more than
C - r_once = average of the shortfall (lam - delta - eta phi U)^+.

Checks and WHAT WOULD CONTRADICT EACH:
 (1) every simulated growth rate (no forecast, reacting, forecasting, any strength, any
     size, any resident) is at or below C. Tested with NO tolerance, on growth rate
     minus ceiling paired block by block (three standard errors). The first version
     allowed 2 per cent of the loss rate, which the review showed is the size of the
     one way a step built as two half builds around the uptake can exceed the bound
     (building in the first half only); the rules here use the same m in both halves.
     A growth rate above the ceiling is a counterexample to the proof for these rules
     or an error in the code. The first output is kept as out_C5_ceiling_first_run.txt.
 (2) no design invades (r > 0) where C <= 0. Follows from (1); counted separately.
 (3) how much of the ceiling the supplied feed forecast attains: (best r - r_N) over
     (C - r_N), by size and resident. Reported; no expectation was registered.
 (4) time step: the same batch at half the step. A headline quantity (advantage of the
     better forecasting rule over no forecast, per turnover) that moves by more than
     10 per cent of its value AND more than three standard errors of the difference is
     reported as failing the pre-registered criterion.

Run: python3 check_C5_ceiling.py > out_C5_ceiling.txt    (about 2 minutes)
"""
import sys, time, itertools
import numpy as np
from common import *

LAW = "L2"; RHO_ = 5.0
SUPS = [("S1 tau=100", supply("S1", tau=100.0)), ("S2 (3,100)", supply("S2")), ("S1 tau=10", supply("S1", tau=10.0))]
BETAS = [0.25, 1.0 / 3.0]; SIGMAS = [0.3, 0.6]; RES = [1, 3, 5]; EPS = 0.1
RULES = [(0, 0.0), (1, 1.0), (1, 4.0), (2, 1.0), (2, 4.0)]; RNAME = ["N", "R1", "R4", "F1", "F4"]
ns, nr, P = len(SIZES3), len(RULES), len(SUPS)
lam_s = loss_rate(LAW, SIZES3); T = 1 / lam_s
n = 1 + ns * nr                                              # slot 0: the resident (no forecast)
size_of = np.concatenate([[0], np.repeat(np.arange(ns), nr)])
sig = np.concatenate([[0], np.tile([r[0] for r in RULES], ns)]); g = np.concatenate([[0.0], np.tile([r[1] for r in RULES], ns)])
cfgs = list(itertools.product(range(len(BETAS)), range(len(SIGMAS)), range(len(RES))))
W = len(cfgs)


def run(h, total, seed):
    lam = np.empty((1, W, n)); phi = np.empty_like(lam); delta = np.empty_like(lam); sigma = np.empty((1, W))
    for w, (ib, isg, ir) in enumerate(cfgs):
        so = size_of.copy(); so[0] = RES[ir]
        lam[0, w] = lam_s[so]; phi[0, w] = uptake_coeff(SIZES3, BETAS[ib])[so]; delta[0, w] = EPS * lam_s[so]; sigma[0, w] = SIGMAS[isg]
    cpl = np.zeros((1, W, n)); cpl[..., 0] = 1.0
    rep = lambda a: np.repeat(a, P, 0)
    B = Batch([s for _, s in SUPS], rep(lam), rep(phi), rep(delta), g, sig, np.zeros(n, bool), lam_s[size_of], rep(cpl), rep(sigma), h=h, seed=seed, rho=RHO_)
    B.step(int(4000 / h), stats=False)
    nb = 20; per = int(total / h / nb / B.renorm) * B.renorm
    blocks = np.empty((nb,) + B.shape); cblocks = np.empty((nb,) + B.shape); once = np.zeros(B.shape); cnt = 0
    a_ = ETA * B.phi; l_ = B.lam; d_ = B.delta
    for k in range(nb):
        l0 = B.logw.copy(); ceil = np.zeros(B.shape)
        for _ in range(per):
            B.step(1, stats=False)
            x = a_ * (B.last_intU / h)[..., None] - l_          # the stock averaged over the step just taken
            ceil += np.maximum(x, -d_); once += x; cnt += 1
        blocks[k] = (B.logw - l0) / (per * h); cblocks[k] = ceil / per
    return blocks, cblocks, once / cnt


t0 = time.time()
bl, cb, once = run(0.5, 40_000.0, 9501)
r, se = mean_se(bl); C = cb.mean(0)
dm, ds = mean_se(bl - cb)                         # growth rate minus ceiling, paired block by block
print(f"C5 ceiling, law {LAW}, rho = {RHO_}, leak eps = {EPS}: {P} supplies x {W} cells (beta, sigma, resident size) x {ns} sizes x {nr} rules; step 0.5; 40000 time units; {time.time() - t0:.0f} s; seed 9501")
shape = (P, W, ns, nr)
R_ = r[..., 1:].reshape(shape); S_ = se[..., 1:].reshape(shape); C_ = C[..., 1:].reshape(shape)[..., 0]; O_ = once[..., 1:].reshape(shape)[..., 0]
lam_b = lam_s[None, None, :]
excess = dm[..., 1:].reshape(shape); exs = ds[..., 1:].reshape(shape)
viol = excess > 3 * exs
print(f"\n(1) NO tolerance (the first version allowed 2 per cent of the loss rate; review, required change 9). Growth rate minus ceiling, paired block by")
print(f"    block: above three standard errors in {int(viol.sum())} of {viol.size}; positive at all in {int((excess > 0).sum())}; "
      f"largest (r - C) / lam = {(excess / lam_b[..., None]).max():+.5f}; smallest margin under the ceiling in standard errors: {(-excess / exs).min():.1f}")
inv = (R_ > 3 * S_) & (R_ > 1e-5)
print(f"(2) designs that invade where the ceiling is zero or negative: {int((inv & (C_[..., None] <= 0)).sum())}; designs with ceiling <= 0: {int((C_ <= 0).sum()) * nr}; "
      f"designs that invade at all: {int(inv.sum())}")
print("\n(3) how much of the ceiling the supplied forecast attains. Per cell: ceiling over no forecast (C - r_N)/lam, attained (best r - r_N)/lam, by rare size")
for p in range(P):
    for w, (ib, isg, ir) in enumerate(cfgs):
        if SIGMAS[isg] != 0.6:
            continue
        room = (C_[p, w] - R_[p, w, :, 0]) / lam_s
        got = (R_[p, w, :, 1:].max(-1) - R_[p, w, :, 0]) / lam_s
        which = [RNAME[1 + int(np.argmax(R_[p, w, i, 1:]))] for i in range(ns)]
        print(f"   {SUPS[p][0]:11s} beta {BETAS[ib]:.2f} resident T={T[RES[ir]]:.0f}: " + "  ".join(f"{a:.3f}/{b:+.3f}({c_})" for a, b, c_ in zip(room, got, which)))
room = (C_ - R_[..., 0]) / lam_b; got = (R_[..., 1:].max(-1) - R_[..., 0]) / lam_b
frac = got / np.maximum(room, 1e-9)
print(f"   over all {room.size} (supply, cell, size) entries: ceiling over no forecast has median {np.median(room):.3f} and largest {room.max():.3f} of the loss rate; "
      f"attained: median {np.median(got):+.4f}, largest {got.max():+.4f}; share of the ceiling attained: median {np.median(frac):+.3f}, largest {frac.max():+.3f}")
print(f"   building at once against the no-forecast design that builds at rate rho: (r_once - r_N)/lam has median {np.median((O_ - R_[..., 0]) / lam_b):+.4f} "
      f"(the cost of the finite build rate; to first order delta / rho = eps lam / rho, at most {EPS * lam_s.max() / RHO_:.4f})")

t1 = time.time()
bl2, cb2, once2 = run(0.25, 40_000.0, 9501)
r2, se2 = mean_se(bl2)
R2 = r2[..., 1:].reshape(shape); S2 = se2[..., 1:].reshape(shape)
adv1 = R_[..., 3:].max(-1) - R_[..., 0]; adv2 = R2[..., 3:].max(-1) - R2[..., 0]
sed = np.sqrt(S_[..., 3:].max(-1) ** 2 + S2[..., 3:].max(-1) ** 2 + S_[..., 0] ** 2 + S2[..., 0] ** 2)
big = np.abs(adv1) > 5 * sed
moved = (np.abs(adv2 - adv1) > 0.1 * np.abs(adv1)) & (np.abs(adv2 - adv1) > 3 * sed)
print(f"\n(4) time step halved (0.25; {time.time() - t1:.0f} s; different feed realisation at the finer step). Advantage of the better forecasting rule over no forecast:")
print(f"   entries: {adv1.size}; moved by more than 10 per cent and more than three standard errors of the difference: {int(moved.sum())}; "
      f"among the {int(big.sum())} entries larger than five standard errors, median |relative change| = {np.median(np.abs(adv2[big] / adv1[big] - 1)):.3f}")
p, w = 0, cfgs.index((0, 1, 1))
print(f"   example ({SUPS[p][0]}, beta 0.25, sigma 0.6, resident T=40), per turnover by size: step 0.5: " + " ".join(f"{x:+.4f}" for x in adv1[p, w] / lam_s)
      + "; step 0.25: " + " ".join(f"{x:+.4f}" for x in adv2[p, w] / lam_s))
r0a = R_[..., 0] / lam_b; r0b = R2[..., 0] / lam_b
print(f"   no-forecast growth rates per turnover (the baseline's invasion rates): largest |difference between steps| = {np.abs(r0a - r0b).max():.4f}; median {np.median(np.abs(r0a - r0b)):.4f}")
