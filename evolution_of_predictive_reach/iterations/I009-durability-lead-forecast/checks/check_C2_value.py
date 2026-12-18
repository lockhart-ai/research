"""C2. What a forecast is worth to a design of each size, by matched removal (question 2).

A monoculture of no-forecast designs of one size holds the stock. Rare designs of the SAME
size are added that do not change the stock: reacting (R: build rate modulated on the
present log-feed) and forecasting (F: modulated on the conditional mean of the log-feed
weighted by the design's own turnover kernel, from the feed's full state), each at four
strengths g, each with its matched removal (the same rule fed an independent feed of the
same law). Value = growth rate with the true signal minus growth rate with the
independent one. Nonlinear, mass-conserving; the information figures are exact.

Pre-registered expectations (E2) and WHAT WOULD CONTRADICT EACH:
 (b) PROVED before the run: where capacity is at least as durable as the reserve
     (lam <= delta) no rule beats building at once. AS FIRST WRITTEN this was tested on
     value by matched removal, which the first (smoke) run showed to be the wrong test:
     a rule that withholds loses less with a true signal than with an independent one
     and still loses to no forecast. The test is now: advantage over the no-forecast
     design at most lam delta / rho (what that design loses by building at the finite
     rate rho). Contradicted (proof or code wrong) by an advantage above that bound by
     more than three standard errors in any such cell.
 The build rate is rho = 5 (pre-registered: 1; changed before the main runs because at
 rho = 1 the no-forecast design is not the best design without a signal; see report,
 Deviations). Two quantities are printed everywhere: value by MATCHED REMOVAL and
 ADVANTAGE OVER NO FORECAST (same size, rule N). Cells whose no-forecast resident is
 not viable are excluded.
 (c) value per unit of capacity is positive for lam > delta, greatest where the turnover
     time is below the supply's timescale, and falls with size: under S1 with the reserve
     leaking through the surface (leak = eps x lam), value at T = 16 tau_c is under a tenth
     of value at T = tau_c / 2. Contradicted by a value that rises with size across the
     range under S1, or by a ratio above 0.1.
 (d) under S2 (timescales 3 and 100, equal shares) with the turnover time between them,
     F is worth more than R by a factor above 1.2. Contradicted by a factor below 1.05.
 (e) under S3 the value per turnover falls with size more slowly than under S1, and more
     slowly at d = 0.4 than at d = 0.2. Contradicted by the opposite ordering of the
     ratios (largest size to size of greatest value).
 Under S1 the rules F and R are the same rule (P27): the two columns must agree to
 rounding. That is an identity, printed as a code check, NOT offered as evidence.

Run: python3 check_C2_value.py L2 > out_C2_value_L2.txt ; python3 check_C2_value.py L3 > out_C2_value_L3.txt   (about 2.5 minutes each)
     python3 check_C2_value.py L2 0.5 60000 "" 5.0 load     re-analyses the saved run without simulating
"""
import sys, time, itertools
import numpy as np
from common import *

LAW = sys.argv[1] if len(sys.argv) > 1 else "L2"
H = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
TOTAL = float(sys.argv[3]) if len(sys.argv) > 3 else 60_000.0
TAG = sys.argv[4] if len(sys.argv) > 4 else ""
RHO_ = float(sys.argv[5]) if len(sys.argv) > 5 else 5.0
LAMH = 0.03

SUPS = [("S1 tau=10", supply("S1", tau=10.0)), ("S1 tau=100", supply("S1", tau=100.0)),
        ("S2 (3,100)", supply("S2")), ("S3 d=0.2", supply("S3", d=0.2)), ("S3 d=0.4", supply("S3", d=0.4))]
LEAKS = [("fixed", 0.003), ("fixed", 0.01), ("fixed", 0.03), ("fixed", 0.1), ("eps", 0.03), ("eps", 0.1), ("eps", 0.3)]
SIGMAS = [0.1, 0.3, 0.6]
BETAS = [0.25, 0.0]
GS = [0.5, 1.0, 2.0, 4.0]
ns, nsup = len(SIZES3), len(SUPS)
lam_s = loss_rate(LAW, SIZES3, lam_h=LAMH)

# designs in a world: 0 resident (N), 1 rare N, then for sig in (R, F), g in GS, abl in (False, True)
sig = [0, 0]; g = [0.0, 0.0]; abl = [False, False]
for sg in (1, 2):
    for gg in GS:
        for ab in (False, True):
            sig.append(sg); g.append(gg); abl.append(ab)
n = len(sig)
cfgs = list(itertools.product(range(len(LEAKS)), range(len(SIGMAS)), range(len(BETAS))))
W = len(cfgs)
P = nsup * ns                                   # slot p = supply * ns + size
sup_list = [SUPS[p // ns][1] for p in range(P)]
lam = np.empty((P, W, n)); phi = np.empty_like(lam); delta = np.empty_like(lam); sigma = np.empty((P, W))
lam_sig = np.empty((P, n))
for p in range(P):
    j = p % ns
    lam_sig[p] = lam_s[j]
    for w, (ik, isg, ib) in enumerate(cfgs):
        lam[p, w] = lam_s[j]
        phi[p, w] = uptake_coeff(SIZES3[j], BETAS[ib])
        delta[p, w] = LEAKS[ik][1] if LEAKS[ik][0] == "fixed" else LEAKS[ik][1] * lam_s[j]
        sigma[p, w] = SIGMAS[isg]
cpl = np.zeros((P, W, n)); cpl[..., 0] = 1.0
LOAD = len(sys.argv) > 6 and sys.argv[6] == "load"       # re-analyse the saved run without simulating again
t0 = time.time()
if not LOAD:
    B = Batch(sup_list, lam, phi, delta, np.array(g), np.array(sig), np.array(abl), lam_sig, cpl, sigma, h=H, seed=9201, rho=RHO_)
    blocks = B.run(4000.0, TOTAL, nblocks=20)        # (20, P, W, n)
    mU, sdU, share = B.stock_stats()
    bud = B.budget()
    r, se = mean_se(blocks)
    # value by matched removal, paired within blocks: columns 2.. come in (true, ablated) pairs
    val, vse = mean_se(blocks[..., 2::2] - blocks[..., 3::2])
    adv, ase = mean_se(blocks[..., 2::2] - blocks[..., 1:2])     # advantage over the rare no-forecast copy of the same size, paired
    np.savez_compressed(f"../runs/C2_value_{LAW}{TAG}.npz", r=r.astype(np.float32), se=se.astype(np.float32), val=val, vse=vse, adv=adv, ase=ase,
                        mU=mU, sdU=sdU, share=share, cfgs=np.array(cfgs), bud=np.array(bud))
    note = f"{time.time() - t0:.0f} s"
else:
    d_ = np.load(f"../runs/C2_value_{LAW}{TAG}.npz")
    r, se, val, vse, share = d_["r"].astype(float), d_["se"].astype(float), d_["val"], d_["vse"], d_["share"]
    if "adv" in d_:
        adv, ase = d_["adv"], d_["ase"]
    else:                                            # first run saved no paired advantage: use unpaired standard errors (larger)
        adv = r[..., 2::2] - r[..., 1:2]; ase = np.hypot(se[..., 2::2], se[..., 1:2])
    bud = d_["bud"] if "bud" in d_ else (np.nan, np.nan, np.nan)
    note = "re-analysis of the saved run (see the _first_run output for the run's own header and mass budget)"
VIA = (share > 0.10) & (np.abs(r[..., 1]) < 2e-4)   # (P, W): the no-forecast resident of this size holds the stock and is stationary
print(f"C2 value, law {LAW}{' (hazard %.2f)' % LAMH if LAW == 'L3' else ''}: {nsup} supplies x {ns} sizes x {W} cells (leak rule, sigma, beta); build rate rho = {RHO_}; step {H}; "
      f"{TOTAL:.0f} time units; {note}; seed 9201")
print(f"mass-budget residuals (stock, reserve, capacity ledgers): {bud[0]:.1e}, {bud[1]:.1e}, {bud[2]:.1e}")
print(f"cells in which the no-forecast resident of the size secures under 10 per cent of the feed or is not stationary (not viable; excluded everywhere below, printed as nan): "
      f"{int((~VIA).sum())} of {VIA.size}")
print(f"growth rate of the rare no-forecast copy of the resident in viable cells (must be zero): largest |r| = {np.abs(r[..., 1][VIA]).max():.1e}")
val = np.where(VIA[..., None], val, np.nan); adv = np.where(VIA[..., None], adv, np.nan)
T = 1.0 / lam_s
print("turnover times T: " + ", ".join(f"{x:.1f}" for x in T))

V = val.reshape(nsup, ns, W, 2, len(GS)); VS = vse.reshape(nsup, ns, W, 2, len(GS))     # [..., 0 R / 1 F, g]
cidx = {c: k for k, c in enumerate(cfgs)}
FLOOR = 1e-5

print("\n== exact information at each design's own lead (nats): available from the feed's full state / held by the present value ==")
for k, (name, (taus, w)) in enumerate(SUPS):
    row = []
    for j in range(ns):
        vJ, Pf, r2 = info_at_lead(lam_s[j], taus, w)
        row.append(f"{nats(Pf):.3f}/{nats(r2):.3f}")
    print(f"   {name:11s}: " + "  ".join(row))

ADV = adv.reshape(nsup, ns, W, 2, len(GS)); AS = ase.reshape(nsup, ns, W, 2, len(GS))
print("\n== (b) the proved case: capacity at least as durable as the reserve (lam <= delta) ==")
print("   Statement: no rule beats building at once. The no-forecast design here builds at the finite rate rho, which costs it lam x delta / rho")
print("   against building at once (to first order), so the test is: advantage of any signal rule over the no-forecast design <= lam delta / rho.")
print("   (Matched removal is NOT the test: with a true signal a rule that withholds loses less than with an independent one, and both lose.)")
nb = viol = 0; worst = -1.0; mr_pos = 0
for k in range(nsup):
    for j in range(ns):
        for w, (ik, isg, ib) in enumerate(cfgs):
            d = LEAKS[ik][1] if LEAKS[ik][0] == "fixed" else LEAKS[ik][1] * lam_s[j]
            if lam_s[j] <= d and VIA[k * ns + j, w]:
                a_, s_ = ADV[k, j, w], AS[k, j, w]
                bound = lam_s[j] * d / RHO_
                nb += a_.size; viol += int(np.sum(a_ - bound > 3 * s_ + FLOOR)); worst = max(worst, float(((a_ - bound) / lam_s[j]).max()))
                mr_pos += int(np.sum((V[k, j, w] > 3 * VS[k, j, w]) & (V[k, j, w] > FLOOR)))
print(f"   entries (supply, size, cell, rule, strength) with lam <= delta: {nb}; advantage above the bound by more than three standard errors: {viol}; "
      f"largest (advantage - bound) / lam: {worst:+.2e}")
print(f"   of the same entries, matched-removal value above three standard errors: {mr_pos} (a rule that loses to no forecast can still show value by matched removal)")

def best(k, j, w, cls):
    """Value at the strength that gives the forecaster the highest growth rate (not the highest value)."""
    base = 2 + cls * 2 * len(GS)
    rr = r[k * ns + j, w, base:base + 2 * len(GS):2]
    if not VIA[k * ns + j, w]:
        return np.nan, np.nan, GS[0], np.nan
    ig = int(np.argmax(rr))
    return V[k, j, w, cls, ig], VS[k, j, w, cls, ig], GS[ig], ADV[k, j, w, cls, ig]

for (lk, lname) in ((5, "reserve leaks through the surface, eps = 0.1"), (1, "reserve leak fixed at 0.01")):
    for ib in (0,):
        print(f"\n== (c) value per turnover (value / lam), by size; {lname}; beta = {BETAS[ib]}; forecasting rule F at its best strength ==")
        print("   (value/lam is, to first order, the fraction by which the design's break-even stock is lowered)")
        for isg, sg in enumerate(SIGMAS):
            for k in range(nsup):
                w = cidx[(lk, isg, ib)]
                vals = [best(k, j, w, 1) for j in range(ns)]
                print(f"   sigma {sg} {SUPS[k][0]:11s} matched removal: " + "  ".join(f"{v / lam_s[j]:+.4f}({s / lam_s[j]:.4f})" for j, (v, s, _, _) in enumerate(vals))
                      + "   best g: " + ",".join(f"{gg:g}" for _, _, gg, _ in vals))
                print(f"   {'':9s} {'':11s} over no forecast: " + "  ".join(f"{a_ / lam_s[j]:+.4f}        " for j, (_, _, _, a_) in enumerate(vals)))

print("\n== (c) test: under S1 with leak = eps x lam, value per unit of capacity (not per turnover) at T >= 16 tau_c over value at T ~ tau_c/2 ==")
tot = ok = 0; rising = 0
for lk in (4, 5, 6):
    for isg in range(len(SIGMAS)):
        for ib in range(len(BETAS)):
            w = cidx[(lk, isg, ib)]
            for k, tauc in ((0, 10.0), (1, 100.0)):
                v = np.array([best(k, j, w, 1)[0] for j in range(ns)])
                jn = int(np.argmin(np.abs(T - tauc / 2))); jf = np.where(T >= 16 * tauc)[0]
                rising += bool(np.all(np.isfinite(v)) and np.all(np.diff(v) > 0))
                if len(jf) and np.isfinite(v[jf[0]]) and np.isfinite(v[jn]):
                    tot += 1; ratio = v[jf[0]] / v[jn]; ok += ratio < 0.1
                    print(f"   {LEAKS[lk]}, sigma {SIGMAS[isg]}, beta {BETAS[ib]}, {SUPS[k][0]}: value at T = {T[jn]:.0f}: {v[jn]:.2e}; at T = {T[jf[0]]:.0f}: {v[jf[0]]:.2e}; ratio {ratio:.3f}")
print(f"   ratio below 0.1 in {ok} of {tot} cells that have a size with T >= 16 tau_c; cells where value per unit of capacity rises with size across the whole range: {rising}")

print("\n== (d) forecasting against reacting under S2 (timescales 3 and 100): value of F over value of R, each at its own best strength ==")
k = 2
cnt = hi = lo = 0
for lk in range(len(LEAKS)):
    for isg in range(len(SIGMAS)):
        w = cidx[(lk, isg, 0)]
        row = []
        for j in range(ns):
            vf, sf, _, _ = best(k, j, w, 1); vr, sr, _, _ = best(k, j, w, 0)
            if np.isfinite(vf) and 3 < T[j] < 100 and vf > 5 * sf and vf > FLOOR:
                cnt += 1; hi += vf / max(vr, 1e-12) > 1.2; lo += vf / max(vr, 1e-12) < 1.05
            row.append(f"{vf / lam_s[j]:+.4f}/{vr / lam_s[j]:+.4f}")
        print(f"   {str(LEAKS[lk]):16s} sigma {SIGMAS[isg]}: F/R value per turnover by size: " + "  ".join(row))
print(f"   sizes with turnover time strictly between 3 and 100 and F's value above five standard errors: {cnt}; ratio F/R above 1.2 in {hi}; below 1.05 in {lo}")
print("   the same count on ADVANTAGE OVER NO FORECAST (the quantity that bears on persistence):")
cnt = hi = lo = rbetter = 0
for lk in range(len(LEAKS)):
    for isg in range(len(SIGMAS)):
        w = cidx[(lk, isg, 0)]
        for j in range(ns):
            af = best(k, j, w, 1)[3]; ar = best(k, j, w, 0)[3]
            if np.isfinite(af) and 3 < T[j] < 100 and max(af, ar) > 3 * AS[k, j, w].max() and max(af, ar) > FLOOR:
                cnt += 1; hi += af > 1.2 * ar; lo += af < 1.05 * ar; rbetter += ar > af
print(f"   sizes with turnover time between 3 and 100 where F or R beats no forecast by three standard errors: {cnt}; F's advantage above 1.2 x R's in {hi}; "
      f"below 1.05 x R's in {lo}; R's advantage the larger in {rbetter}")
print("   code check (identity, not evidence): under S1 the columns F and R must agree: largest |difference| in growth rate = "
      f"{np.abs(r.reshape(nsup, ns, W, n)[:2, :, :, 2:2 + 2 * len(GS)] - r.reshape(nsup, ns, W, n)[:2, :, :, 2 + 2 * len(GS):]).max():.1e}")

print("\n== (e) decline with size under long memory against one timescale: value per turnover at the largest size over its greatest value over sizes ==")
for lk in (4, 5, 6):
    for isg in (1, 2):
        w = cidx[(lk, isg, 0)]
        out = []
        for k in range(nsup):
            v = np.array([best(k, j, w, 1)[0] / lam_s[j] for j in range(ns)])
            v = v[np.isfinite(v)]
            out.append(f"{SUPS[k][0]}: {v[-1] / v.max():.3f}")
        print(f"   {LEAKS[lk]}, sigma {SIGMAS[isg]}: " + ";  ".join(out))

print("\n== value per unit of capacity and the largest cost of memory a design can bear, by size (leak eps = 0.1, sigma 0.3, beta 0.25) ==")
print("   cost of memory kappa(s) = c_m s^(xi - 1) added to the loss rate; the forecast pays (to first order) while kappa < value, so the")
print("   largest bearable c_m is value x s^(1 - xi). xi = 0: a cost per unit that does not scale with size; xi = 1: a cost per unit of capacity.")
w = cidx[(5, 1, 0)]
s = SIZES3 ** 3
for k in range(nsup):
    v = np.array([np.fmax(best(k, j, w, 1)[0], 0.0) if np.isfinite(best(k, j, w, 1)[0]) else np.nan for j in range(ns)])
    print(f"   {SUPS[k][0]:11s} value/capacity: " + " ".join(f"{x:9.2e}" for x in v))
    for xi in (0.0, 2.0 / 3.0, 1.0):
        print(f"   {'':11s} c_m max, xi={xi:.2f}: " + " ".join(f"{x:9.2e}" for x in v * s ** (1 - xi)))

print("\n== scale times forecastable fraction against lead, in this model's own terms (exact): T x P(T), P from the feed's full state ==")
for k, (name, (taus, wts)) in enumerate(SUPS):
    print(f"   {name:11s}: " + "  ".join(f"{T[j] * info_at_lead(lam_s[j], taus, wts)[1]:8.2f}" for j in range(ns)))
