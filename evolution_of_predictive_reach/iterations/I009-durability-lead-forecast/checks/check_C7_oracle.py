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

REVISED AFTER THE REVIEW (required changes 4, 5, 8, 9). (i) The measure is the value of
information with both sides optimised: best rule that uses the signal minus best of
eleven information-free rules (no forecast, the eight rules fed a lagged signal, two
constant build rates). A design is "rescued" if no information-free rule invades and a
rule that uses the signal does. (ii) The invasion criterion is printed with standard
errors from which the resident's own wobble has been removed (a rare no-forecast copy of
the resident as a control), which gives slow and fast designs equal power, and with the
raw ones. (iii) The ceiling check has no tolerance and is paired block by block.
(iv) How much of what the oracle rescues the present stock already rescues is counted
directly. The first version's output is kept as out_C7_oracle_first_run.txt.

Law L2; nine costs of durability from 0.30 (slower designs superior at the mean by 7 per
cent of break-even stock per size step) through 1/3 (neutral) to 0.36 (faster designs
superior by 6 per cent per step), so that inferior designs of both kinds are tried at
the same gaps; leak 0.1 x loss; sigma 0.6; supplies S1 (tau 100), S2, S3 (d 0.4);
no-forecast residents of turnover 10, 40, 160; rare designs of all seven sizes.

WHAT WOULD CONTRADICT the report's direction (principles 3 and 4): at equal gaps in
break-even stock, longer-lead inferior designs are rescued by the oracle (invade, with
the matched removal failing) as often as shorter-lead inferior designs. What would
contradict the stronger statement "an inferior longer-lead design is never rescued":
any such rescue at a gap above 1 per cent. What would contradict the proof of the
ceiling or the code: a growth rate above the ceiling by three (paired) standard errors. Also checked: no oracle growth rate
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
# pass 2: rare designs of every size on the recorded stock.
# rules: 0 N; 1,2 present stock; 3,4 oracle; 5,6 present feed (R of the other checks); 7,8 feed forecast at own lead (F);
#        9..16 their matched removals; 17, 18 constant rules that build at a quarter of and at four times the base rate
RULE = ["N", "U1", "U4", "O1", "O4", "R1", "R4", "F1", "F4", "U1'", "U4'", "O1'", "O4'", "R1'", "R4'", "F1'", "F4'", "c1/4", "c4"]
g = np.array([0] + [1, 4] * 8 + [0, 0], float); base = np.array([1.0] * 17 + [0.25, 4.0]); nr = len(RULE); NS_ = 8
UNF = [0] + list(range(9, 19))                                     # the information-free rules run (eleven)
SIGS = [("present feed", (5, 6)), ("feed forecast", (7, 8)), ("present stock", (1, 2)), ("oracle", (3, 4))]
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
blocks = np.empty((nb,) + shp); cblocks = np.empty((nb, P, W, ns))
z = np.zeros(shp)
tt = burn
for k in range(nb):
    l0 = logw.copy(); ceil = np.zeros((P, W, ns))
    for _ in range(per):
        ts = (tt + half) % nst
        for off, tx in ((0, tt), (NS_, ts)):
            z[..., 1 + off] = z[..., 2 + off] = zU[tx][..., None]; z[..., 3 + off] = z[..., 4 + off] = zJ[tx]
            z[..., 5 + off] = z[..., 6 + off] = zR[tx][:, None, None]; z[..., 7 + off] = z[..., 8 + off] = zF[tx][:, None, :]
        m = np.maximum(0.0, base + g * z)
        bf = 1.0 - np.exp(-0.5 * RHO_ * H * m)
        K *= el2; S *= ed2
        b = S * bf; S -= b; K += ETA * b
        S += phir * K * IU[tt][..., None, None]
        b = S * bf; S -= b; K += ETA * b
        K *= el2; S *= ed2
        x = ETA * phir[..., 0] * Uavg[tt][..., None] - lamr[..., 0]
        ceil += np.maximum(x, -dlr[..., 0])
        tt += 1
        if tt % 20 == 0:
            tot = S + K / ETA; logw += np.log(tot); S /= tot; K /= tot
    blocks[k] = (logw - l0) / (per * H); cblocks[k] = ceil / per
r, se = mean_se(blocks); C = cblocks.mean(0)
# equal-power standard errors (review, required change 4): subtract, block by block, the growth rate of a rare no-forecast copy of the
# resident on the same stock. Its long-run value is zero, and it carries the resident's own wobble, which every design on that stock shares.
# The control is scaled by the ratio of uptake coefficients, phi_i / phi_resident: to first order a design's growth rate moves with the
# stock as eta phi_i U, the control's as eta phi_resident U (a coefficient fixed in advance, not fitted).
ctl = np.empty((nb, P, W)); coef = np.empty((W, ns))
for w, (ib, ir) in enumerate(cfgs):
    ctl[:, :, w] = blocks[:, :, w, RES[ir], 0]
    pc = uptake_coeff(SIZES3, BETAS[ib]); coef[w] = pc / pc[RES[ir]]
rc, sec = mean_se(blocks - ctl[..., None, None] * coef[None, None, :, :, None])
print(f"C7 oracle, law L2, rho = {RHO_}, leak eps = {EPS}, sigma {SIG}: {P} supplies x {W} cells (beta, resident) x {ns} rare sizes x {nr} rules; {TOTAL:.0f} time units; "
      f"{time.time() - t0:.0f} s; seed 9701; residents' shares of the feed {share.min():.2f} to {share.max():.2f}")
print(f"standard error of a growth rate per turnover, raw / with the resident's wobble removed: T = 5: {np.median(se[:, :, 0] / lam_s[0]):.4f} / {np.median(sec[:, :, 0] / lam_s[0]):.4f}; "
      f"T = 320: {np.median(se[:, :, 6] / lam_s[6]):.4f} / {np.median(sec[:, :, 6] / lam_s[6]):.4f}; largest |mean of the control| per turnover of the resident {np.abs(ctl.mean(0) / lam_s[RES][None, np.array([c[1] for c in cfgs])]).max():.4f}")
FLOOR = 1e-5
pos = lambda x, s_: (x > 3 * s_) & (x > FLOOR)
d_b = blocks - cblocks[..., None]; dm, ds = mean_se(d_b)
viol = dm > 3 * ds
print(f"\n(1) the ceiling of Result 2a, with NO tolerance (the first version allowed 2 per cent of the loss rate, which the review showed could have hidden")
print(f"    the one way a two-half-build step can exceed the bound): growth rate minus ceiling, paired block by block, above three standard errors in "
      f"{int(viol.sum())} of {viol.size}; positive at all in {int((dm > 0).sum())}; largest (r - C)/lam = {(dm / lamr).max():+.5f}")
print("\n(2) per turnover, by rare size (columns T = " + ", ".join(f"{x:.0f}" for x in T) + "): VALUE OF INFORMATION of the present stock / of the oracle (best of the two")
print("    strengths minus best of the eleven information-free rules) / room under the ceiling above the best information-free rule")
bu = r[..., UNF].max(-1)
voi = {nm: r[..., list(ks)].max(-1) - bu for nm, ks in SIGS}
for p in range(P):
    for w, (ib, ir) in enumerate(cfgs):
        if ib not in SHOW:
            continue
        row = [f"{voi['present stock'][p, w, i] / lam_s[i]:+.3f}/{voi['oracle'][p, w, i] / lam_s[i]:+.3f}/{(C[p, w, i] - bu[p, w, i]) / lam_s[i]:.3f}" for i in range(ns)]
        print(f"   {SUPS[p][0]:11s} beta {BETAS[ib]:.2f} resident T={T[RES[ir]]:.0f}: " + "  ".join(row))
room = (C - bu) / lam_s
for nm, _ in SIGS:
    v = voi[nm] / lam_s
    print(f"   value of information of the {nm:13s}: positive in {int((v > 0).sum())} of {v.size}; median {np.median(v):+.4f}, largest {v.max():+.4f} per turnover; "
          f"share of the room under the ceiling: median {np.median(v / np.maximum(room, 1e-9)):+.3f}, largest {(v / np.maximum(room, 1e-9)).max():+.3f}")
best_c = r[..., [17, 18]].max(-1) - r[..., 0]
print(f"   an information-free rule (constant build rate, or a rule fed the lagged signal) beats no forecast by up to {((bu - r[..., 0]) / lam_s).max():+.4f} per turnover "
      f"(the constant rules alone by up to {(best_c / lam_s).max():+.4f}); advantage over no forecast would have credited that to the signal")
print("\n(3) does INFORMATION turn failure into persistence? Criterion (value of information, both sides optimised): no information-free rule invades")
print("    (no forecast; the eight rules fed the signal as it was half the run earlier; two constant build rates), and a rule that uses the signal does.")
print("    'Invades' = growth rate above three standard errors and above 1e-5. Printed twice: with standard errors from which the resident's own wobble")
print("    has been removed (equal power for slow and fast designs), and with the raw ones used in the first version.")
print("    Cases are (rare size, resident size, supply, cost of durability) in which the rare design is INFERIOR at the mean: its break-even stock")
print("    exceeds the resident's by the stated fraction. Compared at equal gaps: shorter-lead rare designs against longer-lead ones.")
BINS = [(0.0, 0.02), (0.02, 0.04), (0.04, 0.06), (0.06, 0.10), (0.10, 0.20), (0.20, 9.0)]
for label, rr_, ss_ in (("standard errors with the resident's wobble removed (equal power)", rc, sec), ("raw standard errors (as in the first version)", r, se)):
    tally = {}; both = {"shorter": [0, 0, 0], "longer": [0, 0, 0]}; maxgap = {}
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
                if any(pos(rr_[p, w, i, k], ss_[p, w, i, k]) for k in UNF):
                    t_[1] += 1                               # some information-free rule invades
                    continue
                res = [any(pos(rr_[p, w, i, k], ss_[p, w, i, k]) for k in ks) for _, ks in SIGS]
                for q_ in range(4):
                    t_[2 + q_] += res[q_]
                    if res[q_]:
                        maxgap[(side, q_)] = max(maxgap.get((side, q_), 0.0), gap)
                both[side][0] += res[3]; both[side][1] += res[2]; both[side][2] += res[2] and res[3]
    print(f"\n    -- {label} --")
    print("    rescued by: present feed (R) / feed forecast at own lead (F) / present stock / oracle of the stock at own lead")
    print("    gap in break-even stock | rare design has the SHORTER lead than the resident | rare design has the LONGER lead")
    for bn, (lo, hi) in enumerate(BINS):
        a_ = tally.get((bn, "shorter"), [0] * 6); b_ = tally.get((bn, "longer"), [0] * 6)
        f = lambda t_: f"{t_[0]:3d} cases: " + " / ".join(f"{t_[k]:2d} ({t_[k] / max(t_[0], 1):.2f})" for k in (2, 3, 4, 5)) + (f" [{t_[1]} invade without information]" if t_[1] else "")
        print(f"    {lo:.2f} to {min(hi, 1.0):.2f}            | {f(a_)} | {f(b_)}")
    tot = {sd: [sum(tally.get((bn, sd), [0] * 6)[k] for bn in range(len(BINS))) for k in range(6)] for sd in ("shorter", "longer")}
    print(f"    all gaps                | " + " | ".join(f"{tot[sd][0]} cases: " + " / ".join(str(tot[sd][k]) for k in (2, 3, 4, 5)) for sd in ("shorter", "longer")))
    print("    largest gap at which a design is rescued, shorter / longer lead: " + "; ".join(
        f"{nm}: {maxgap.get(('shorter', q_), 0.0):.3f} / {maxgap.get(('longer', q_), 0.0):.3f}" for q_, (nm, _) in enumerate(SIGS)))
    for sd in ("shorter", "longer"):
        o_, u_, ou_ = both[sd]
        print(f"    tracking against anticipation, {sd} lead: rescued by the oracle {o_}; by the present stock {u_}; by both {ou_}; "
              f"so of what the oracle rescues the present stock already rescues {ou_ / max(o_, 1):.2f}, and anticipation adds {o_ - ou_} case(s)")
