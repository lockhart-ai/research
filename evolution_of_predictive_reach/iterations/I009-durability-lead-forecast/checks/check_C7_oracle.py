"""C7. The nearest class not covered, tried: a forecast of the STOCK, up to an oracle.

C2 found that the feed forecast at a design's own lead is the wrong thing to hold among
its own kind. A reviewer could fairly say the direction found in C3 (signals rescue the
shorter-lead design, never an inferior longer-lead one) belongs to that supplied signal,
and that C3's grid had no longer-lead design inferior by a SMALL margin (its costs of
durability give a gap of zero or of 27 per cent and more), so that part of E2f could
not have failed there. Here both are put right. Rare designs are given the two feed
signals of the other checks (R, F) and also (a) the present stock, and (b) an ORACLE: the true future
stock averaged over the design's own turnover kernel, J(t) = sum_k (1 - a) a^k U(t + k),
a = exp(-lam h), computed from the recorded stock of the resident's world. No forecast
of the stock at the design's lead can be better informed than (b). The rule is the same
(m = max(0, 1 + g z), g = 1 or 4, z standardised); matched removal uses the same series
shifted by half the run. Rare designs do not act on the stock, so the oracle is causal
in the model's sense (it is information about the residents' world, not about itself).

Law L2; nine costs of durability from 0.30 (slower designs superior at the mean by 7 per
cent of break-even stock per size step) through 1/3 (neutral) to 0.36 (faster designs
superior by 6 per cent per step), so that inferior designs of both kinds are tried at
the same gaps; leak 0.1 x loss; sigma 0.6; supplies S1 (tau 100), S2, S3 (d 0.4);
no-forecast residents of turnover 10, 40, 160; rare designs of all seven sizes.

WHAT WOULD CONTRADICT the report's direction (principles 3 and 4): at equal gaps in
break-even stock, longer-lead inferior designs are rescued by the oracle (invade, with
the matched removal failing) as often as shorter-lead inferior designs. What would
contradict the stronger statement "an inferior longer-lead design is never rescued":
any such rescue at a gap above 1 per cent. Also checked: no oracle growth rate
exceeds the ceiling of Result 2a (it must not, whatever the information).

Run: python3 check_C7_oracle.py > out_C7_oracle.txt    (about 1 minute)
"""
import time, itertools
import numpy as np
from common import *

RHO_, H, TOTAL, EPS = 5.0, 0.5, 60_000.0, 0.1
SUPS = [("S1 tau=100", supply("S1", tau=100.0)), ("S2 (3,100)", supply("S2")), ("S3 d=0.4", supply("S3", d=0.4))]
BETAS = [0.30, 0.31, 0.32, 0.325, 1.0 / 3.0, 0.34, 0.345, 0.35, 0.36]; RES = [1, 3, 5]; SIG = 0.6
SHOW = [0, 4, 8]                                  # costs printed in the advantage table
ns, P = len(SIZES3), len(SUPS)
lam_s = loss_rate("L2", SIZES3); T = 1 / lam_s
cfgs = list(itertools.product(range(len(BETAS)), range(len(RES))))
W = len(cfgs)
# pass 1: the residents' worlds, stock recorded
lam = np.empty((1, W, 1)); phi = np.empty_like(lam); delta = np.empty_like(lam)
for w, (ib, ir) in enumerate(cfgs):
    lam[0, w, 0] = lam_s[RES[ir]]; phi[0, w, 0] = uptake_coeff(SIZES3[RES[ir]], BETAS[ib]); delta[0, w, 0] = EPS * lam_s[RES[ir]]
rep = lambda a: np.repeat(a, P, 0)
t0 = time.time()
B = Batch([s for _, s in SUPS], rep(lam), rep(phi), rep(delta), 0.0, np.zeros(1, int), np.zeros(1, bool), np.ones(1), np.ones((P, W, 1)), np.full((P, W), SIG),
          h=H, seed=9701, rho=RHO_)
B.step(int(4000 / H), stats=False)
nst = int(TOTAL / H)
IU = np.empty((nst, P, W))
XF = np.empty((nst,) + B.x.shape)                  # the feed's Gaussian state, for the feed-based rules
B.reset_stats()
for t in range(nst):
    B.step(1)
    IU[t] = B.last_intU
    XF[t] = B.x
share = B.stock_stats()[2]
Uavg = IU / H
# pass 2: rare designs of every size on the recorded stock. Rules: 0 N; 1,2 present stock g=1,4; 3,4 oracle g=1,4; 5..8 their matched removals
# rules: 0 N; 1,2 present stock; 3,4 oracle; 5,6 present feed (R of the other checks); 7,8 feed forecast at own lead (F); 9..16 matched removals
RULE = ["N", "U1", "U4", "O1", "O4", "R1", "R4", "F1", "F4", "U1'", "U4'", "O1'", "O4'", "R1'", "R4'", "F1'", "F4'"]
g = np.array([0] + [1, 4] * 8, float); nr = len(RULE); NS_ = 8
shp = (P, W, ns, nr)
lamr = np.broadcast_to(lam_s[None, None, :, None], shp); dlr = EPS * lamr
phir = np.empty(shp)
for w, (ib, ir) in enumerate(cfgs):
    phir[:, w] = uptake_coeff(SIZES3, BETAS[ib])[None, :, None]
# signals
a = np.exp(-lam_s * H)                                            # (ns,)
J = np.empty((nst, P, W, ns)); acc = Uavg[-1][..., None] * np.ones(ns)
for t in range(nst - 1, -1, -1):
    acc = (1 - a) * Uavg[t][..., None] + a * acc
    J[t] = acc
zJ = (J - J.mean(0)) / J.std(0)
zU = (Uavg - Uavg.mean(0)) / Uavg.std(0)
zU = np.concatenate([zU[:1], zU[:-1]])                             # the stock of the step just ended
zR = np.einsum("tpj,pj->tp", XF, B.sw)                              # present log-feed (unit variance)
zF = np.empty((nst, P, ns))
for p in range(P):
    for i in range(ns):
        v = B.sw[p] * lam_s[i] / (lam_s[i] + 1.0 / B.tau[p]); zF[:, p, i] = XF[:, p, :] @ (v / np.sqrt(np.sum(v * v)))
half = nst // 2
el2 = np.exp(-lamr * H / 2); ed2 = np.exp(-dlr * H / 2)
S = np.full(shp, 0.5); K = np.ones(shp); logw = np.zeros(shp)
burn = int(2000 / H); nb = 20; per = (nst - burn - int(4 * T.max() / H)) // nb // 20 * 20
blocks = np.empty((nb,) + shp); ceil = np.zeros((P, W, ns)); cnt = 0
z = np.zeros(shp)
tt = burn
for k in range(nb):
    l0 = logw.copy()
    for _ in range(per):
        ts = (tt + half) % nst
        for off, tx in ((0, tt), (NS_, ts)):
            z[..., 1 + off] = z[..., 2 + off] = zU[tx][..., None]; z[..., 3 + off] = z[..., 4 + off] = zJ[tx]
            z[..., 5 + off] = z[..., 6 + off] = zR[tx][:, None, None]; z[..., 7 + off] = z[..., 8 + off] = zF[tx][:, None, :]
        m = np.maximum(0.0, 1.0 + g * z)
        bf = 1.0 - np.exp(-0.5 * RHO_ * H * m)
        K *= el2; S *= ed2
        b = S * bf; S -= b; K += ETA * b
        S += phir * K * IU[tt][..., None, None]
        b = S * bf; S -= b; K += ETA * b
        K *= el2; S *= ed2
        x = ETA * phir[..., 0] * Uavg[tt][..., None] - lamr[..., 0]
        ceil += np.maximum(x, -dlr[..., 0]); cnt += 1
        tt += 1
        if tt % 20 == 0:
            tot = S + K / ETA; logw += np.log(tot); S /= tot; K /= tot
    blocks[k] = (logw - l0) / (per * H)
r, se = mean_se(blocks); C = ceil / cnt
print(f"C7 oracle, law L2, rho = {RHO_}, leak eps = {EPS}, sigma {SIG}: {P} supplies x {W} cells (beta, resident) x {ns} rare sizes x {nr} rules; {TOTAL:.0f} time units; "
      f"{time.time() - t0:.0f} s; seed 9701; residents' shares of the feed {share.min():.2f} to {share.max():.2f}")
FLOOR = 1e-5
pos = lambda x, s_: (x > 3 * s_) & (x > FLOOR)
viol = (r - C[..., None]) > 3 * se + 0.02 * lamr
print(f"\n(1) growth rates above the ceiling of Result 2a by more than three standard errors plus 2 per cent of the loss rate: {int(viol.sum())} of {viol.size}; "
      f"largest (r - C)/lam = {((r - C[..., None]) / lamr).max():+.4f}")
print("\n(2) advantage over no forecast per turnover, by rare size (columns T = " + ", ".join(f"{x:.0f}" for x in T) + "): present stock (better of g = 1, 4) / oracle / ceiling")
for p in range(P):
    for w, (ib, ir) in enumerate(cfgs):
        if ib not in SHOW:
            continue
        row = []
        for i in range(ns):
            au = (max(r[p, w, i, 1], r[p, w, i, 2]) - r[p, w, i, 0]) / lam_s[i]; ao = (max(r[p, w, i, 3], r[p, w, i, 4]) - r[p, w, i, 0]) / lam_s[i]
            row.append(f"{au:+.3f}/{ao:+.3f}/{(C[p, w, i] - r[p, w, i, 0]) / lam_s[i]:.3f}")
        print(f"   {SUPS[p][0]:11s} beta {BETAS[ib]:.2f} resident T={T[RES[ir]]:.0f}: " + "  ".join(row))
ao = (np.maximum(r[..., 3], r[..., 4]) - r[..., 0]) / lam_s; room = (C - r[..., 0]) / lam_s
print(f"   share of the ceiling the oracle attains: median {np.median(ao / np.maximum(room, 1e-9)):.3f}, largest {(ao / np.maximum(room, 1e-9)).max():.3f}")
print("\n(3) does information turn failure into persistence (fails as N; invades under the rule; the rule's matched removal does not invade)?")
print("    Cases are (rare size, resident size, supply, cost of durability) in which the rare design is INFERIOR at the mean: its break-even stock")
print("    exceeds the resident's by the stated fraction. Compared at equal gaps: shorter-lead rare designs against longer-lead ones.")
BINS = [(0.0, 0.02), (0.02, 0.04), (0.04, 0.06), (0.06, 0.10), (0.10, 0.20), (0.20, 9.0)]
tally = {}
for p in range(P):
    for w, (ib, ir) in enumerate(cfgs):
        j = RES[ir]
        for i in range(ns):
            if i == j:
                continue
            gap = (uptake_coeff(SIZES3[j], BETAS[ib]) / lam_s[j]) / (uptake_coeff(SIZES3[i], BETAS[ib]) / lam_s[i]) - 1     # U*_i / U*_j - 1
            if gap <= 1e-6:
                continue
            side = "shorter" if i < j else "longer"
            bn = next(k for k, (lo, hi) in enumerate(BINS) if lo < gap <= hi)
            t_ = tally.setdefault((bn, side), [0, 0, 0, 0, 0, 0])
            t_[0] += 1
            if pos(r[p, w, i, 0], se[p, w, i, 0]):
                t_[1] += 1                                   # invades with no forecast although inferior at the mean (fluctuation alone)
                continue
            for q_, ks in enumerate(((5, 6), (7, 8), (1, 2), (3, 4))):       # present feed, feed forecast, present stock, oracle
                t_[2 + q_] += any(pos(r[p, w, i, k], se[p, w, i, k]) and not pos(r[p, w, i, k + NS_], se[p, w, i, k + NS_]) for k in ks)
print("    rescued by: present feed (R) / feed forecast at own lead (F) / present stock / oracle of the stock at own lead")
print("    gap in break-even stock | rare design has the SHORTER lead than the resident | rare design has the LONGER lead")
for bn, (lo, hi) in enumerate(BINS):
    a_ = tally.get((bn, "shorter"), [0] * 6); b_ = tally.get((bn, "longer"), [0] * 6)
    f = lambda t_: f"{t_[0]:3d} cases: " + " / ".join(f"{t_[k]:2d} ({t_[k] / max(t_[0], 1):.2f})" for k in (2, 3, 4, 5)) + (f" [{t_[1]} invade with no forecast]" if t_[1] else "")
    print(f"    {lo:.2f} to {min(hi, 1.0):.2f}            | {f(a_)} | {f(b_)}")
tot = {sd: [sum(tally.get((bn, sd), [0] * 6)[k] for bn in range(len(BINS))) for k in range(6)] for sd in ("shorter", "longer")}
print(f"    all gaps                | " + " | ".join(f"{tot[sd][0]} cases: " + " / ".join(str(tot[sd][k]) for k in (2, 3, 4, 5)) for sd in ("shorter", "longer")))
big = [bn for bn, (lo, hi) in enumerate(BINS) if lo >= 0.04]
print("    longer-lead inferior designs rescued at gaps above 4 per cent, by any of the four signals: "
      f"{sum(tally.get((bn, 'longer'), [0] * 6)[k] for bn in big for k in (2, 3, 4, 5))} of {sum(tally.get((bn, 'longer'), [0] * 6)[0] for bn in big)} cases")
