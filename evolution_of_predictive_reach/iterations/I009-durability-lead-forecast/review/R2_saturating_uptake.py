"""R2 (reviewer). The one assumption behind the report's answers 1 and 3: uptake LINEAR
in the stock. With uptake per unit capacity phi U / (1 + U/H) (H: half-saturation
stock; H = infinity is the theorist's class), consumer-resource theory (Armstrong and
McGehee 1980; Chesson's relative nonlinearity) says two consumers of one fluctuating
resource can coexist with no signal at all, if their responses differ in curvature and
each, as resident, leaves a stock that favours the other. The theorist's own Result 3a
(a slow resident leaves the stock's variation, a fast one removes it) predicts WHICH
arrangement: the SLOW design saturating with the lower break-even stock, the FAST design
(nearly) linear with the higher one. No design holds any signal (m = 1 throughout).

Part A. Mutual invasibility of two no-forecast designs, and joint runs.
  slow: T = 80 (s^(1/3) = 16 under L2), saturating with H;  fast: T = 5, mass action.
  The fast design's break-even stock U*_fast is fixed (4.02); the slow design's uptake
  coefficient is set so that its break-even stock is U*_fast / (1 + gap): the slow
  design is the SUPERIOR one at a constant stock by `gap`. Scanned: gap, H, supply,
  amplitude. Control arrangement: the saturating design is the FAST one (and superior at
  a constant stock by `gap`), the slow one linear. Control: H = infinity (must give no
  coexistence: the theorist's Question 1).
Part B. What a resident leaves in the stock (the report's 3.1): variance of the log
  stock as a fraction of the log feed's, simulated against T'/(T' + tau), T' = T/(share
  of the feed secured), at amplitudes 0.1 to 1.0, for mass action and for a saturating
  resident.
Part C. With a no-forecast fast and slow pair coexisting through saturation, what does
  a signal (the present stock, the theorist's rule m = max(0, 1 + g z), g = 2) do to
  the slow design's share when held by the slow only, the fast only, or both? Compared
  with the same signal lagged 5,000 time units (matched removal).

WHAT WOULD CONTRADICT:
 - the report's "fast and slow coexist only when one holds a signal the other lacks", as
   a statement beyond linear uptake: any mutually invasible pair in Part A with H finite,
   confirmed by a joint run in which both keep more than 1 per cent of uptake capacity
   on average over each of the last three fifths of the run.
 - the reviewer's own prediction (coexistence needs the SLOW design to be the saturating
   one): coexistence in the control arrangement (fast saturating).
 - the theorist's Question 1 (and the reviewer's code): any mutually invasible pair at
   H = infinity.
 - Part B: simulated variance fraction off the formula by more than 20 per cent in the
   theorist's class at amplitude 0.6.

Run: python3 R2_saturating_uptake.py > out_R2_saturating_uptake.txt     (about 6 minutes)
"""
import time
import numpy as np
from rlib import *

RHO, H_, EPS = 5.0, 0.5, 0.1
t0 = time.time()
SUPS = [("S1 tau=100", supply("S1", tau=100.0)), ("S1 tau=10", supply("S1", tau=10.0)), ("S2 (3,100)", supply("S2")), ("S3 d=0.4", supply("S3", d=0.4))]   # joint runs index this list
GAPS = np.array([0.02, 0.05, 0.10, 0.20, 0.35, 0.50, 0.80])
HS = [np.inf, 20.0, 8.0, 4.0, 2.0]
N0 = Rules(); N0.add("N")
lam_f, lam_s = LAM0 / 1.0, LAM0 / 16.0
dl_f, dl_s = EPS * lam_f, EPS * lam_s


def pair(arr, gap, Hsat):
    """Parameters (lam, phi, delta, H) of [slow, fast]. arr 'slow-sat': the slow design
    saturates and has the lower break-even stock; 'fast-sat': the fast one does."""
    if arr == "slow-sat":
        phi_f = PHI0; us_f = breakeven_linear(lam_f, phi_f, dl_f, RHO)
        us_s = us_f / (1 + gap)
        gneed = us_s / (1 + us_s / Hsat)
        phi_s = lam_s * (RHO + dl_s) / (ETA * RHO * gneed)
        return np.array([lam_s, lam_f]), np.array([phi_s, phi_f]), np.array([dl_s, dl_f]), np.array([Hsat, np.inf]), (us_s, us_f)
    phi_s = PHI0 * 16.0 ** (-1.0)                                # slow, linear: break-even stock equal to the fast design's at beta = 1/3
    us_s = breakeven_linear(lam_s, phi_s, dl_s, RHO)
    us_f = us_s / (1 + gap)
    gneed = us_f / (1 + us_f / Hsat)
    phi_f = lam_f * (RHO + dl_f) / (ETA * RHO * gneed)
    return np.array([lam_s, lam_f]), np.array([phi_s, phi_f]), np.array([dl_s, dl_f]), np.array([np.inf, Hsat]), (us_s, us_f)


print("R2 part A: two NO-FORECAST designs, slow (T = 80) and fast (T = 5), one of them with saturating uptake; rho = 5, leak 0.1 x loss")
print("  mutual invasibility: each design, rare, has a positive growth rate (more than 3 standard errors and 1e-5) on the stock the other leaves; 40,000 time units")
print("  entries per gap: C = both invade (mutually invasible), S = only the saturating design invades, L = only the linear one, - = neither")
found = []
ARR = ("slow-sat", "fast-sat")
cells = [(arr, Hsat, g_) for arr in ARR for Hsat in HS for g_ in GAPS]
P = [pair(arr, g_, Hsat) for arr, Hsat, g_ in cells]
lam = np.array([p[0] for p in P]); phi = np.array([p[1] for p in P]); dl = np.array([p[2] for p in P]); HH = np.array([p[3] for p in P])
for sig in (0.3, 0.6):
    for sname, sup in SUPS:
        inv = np.zeros((len(cells), 2), bool)
        for res in (0, 1):                                       # resident: 0 slow, 1 fast; rare: the other
            w = residents(sup, sig, lam[:, [res]], phi[:, [res]], dl[:, [res]], RHO, H_, 40_000.0, 4000.0, 7200 + res, H=HH[:, [res]])
            assert w["resid"] < 1e-9
            o = 1 - res
            r, se, _ = rare_growth(w, lam[:, [o]], phi[:, [o]], dl[:, [o]], RHO, H_, N0, H=HH[:, [o]], burn=2000.0,
                                   ref=dict(lam=lam[:, res], phi=phi[:, res], delta=dl[:, res], H=HH[:, res]))
            inv[:, o] = (r[:, 0, 0] > 3 * se[:, 0, 0]) & (r[:, 0, 0] > 1e-5)
        for arr in ARR:
            sat = 0 if arr == "slow-sat" else 1
            row = []
            for Hsat in HS:
                code = ""
                for k, (a_, h_, g_) in enumerate(cells):
                    if a_ != arr or h_ != Hsat:
                        continue
                    x, y = inv[k, sat], inv[k, 1 - sat]
                    code += "C" if (x and y) else ("S" if x else ("L" if y else "-"))
                    if x and y:
                        found.append((arr, sig, sname, Hsat, g_))
                row.append(f"H={Hsat:<4g} {code}")
            print(f"    sigma {sig}  {sname:11s} {'SLOW saturates' if sat == 0 else 'FAST saturates'}: " + "   ".join(row))
print("    gaps, left to right: " + ", ".join(f"{g_:.2f}" for g_ in GAPS))
nlin = sum(1 for f in found if np.isinf(f[3])); nfast = sum(1 for f in found if f[0] == "fast-sat")
nslow = sum(1 for f in found if f[0] == "slow-sat" and not np.isinf(f[3]))
print(f"\n  mutually invasible pairs: slow saturating {nslow}; fast saturating {nfast}; with mass action (H infinite, control) {nlin}")
if nslow:
    mx = max(f[4] for f in found if f[0] == "slow-sat" and not np.isinf(f[3]))
    print(f"  widest gap in break-even stock with mutual invasibility and NO signal: {mx:.2f}  (the report's widest band WITH a signal: 0.04 to 0.06 for a long-lead reader, 0.10 to 0.20 for a short-lead one)")

print("\n  joint runs (both designs act on the stock; 200,000 time units; each starts with half the capacity needed to hold the stock); share of uptake capacity phi K held by the SLOW design")
sid = {n_: k for k, (n_, _) in enumerate(SUPS)}
pick = lambda arr: sorted([f for f in found if f[0] == arr and np.isfinite(f[3])], key=lambda f: -f[4])
JR = [(f[0], f[1], sid[f[2]], f[3], f[4]) for f in pick("slow-sat")[:3] + pick("slow-sat")[-1:] + pick("fast-sat")[:2]]
JR += [("slow-sat", 0.6, 0, np.inf, 0.02), ("fast-sat", 0.6, 0, np.inf, 0.02), ("slow-sat", 0.6, 0, 4.0, 0.50)]     # controls: mass action at the smallest gap; a gap outside the band
for arr, sig, isup, Hsat, gap in JR:
    lam, phi, dl, HH, us = pair(arr, gap, Hsat)
    w = residents(SUPS[isup][1], sig, lam[None], phi[None], dl[None], RHO, H_, 200_000.0, 0.0, 7300, H=HH[None], keep_K=2000)
    cap = w["Kh"][:, 0, :] * phi / (1 + np.array(us) / HH)       # uptake capacity at each design's own break-even stock
    sh = cap[:, 0] / cap.sum(1)
    n = len(sh); seg = [sh[int(n * a):int(n * b)].mean() for a, b in ((0.0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.0))]
    minor = np.minimum(sh, 1 - sh)[n // 5:]
    ok = min(min(x, 1 - x) for x in seg[2:]) > 0.01
    print(f"    {arr}, sigma {sig}, {SUPS[isup][0]}, H = {Hsat:g}, gap {gap:.2f}: slow share, means over five fifths of the run " + ", ".join(f"{x:.4f}" for x in seg)
          + f"; the scarcer design's share after the first fifth: median {np.median(minor):.4f}, least {minor.min():.1e}, below 0.001 in {np.mean(minor < 1e-3):.2f} of samples"
          + ("   -> BOTH PERSIST" if ok else "   -> one excluded"))
print("    (a design that persists here can pass through deep troughs: the equations have no floor, so a share of 1e-6 recovers; with finite numbers it might not)")

print("\nR2 part B: the stock's log-variance as a fraction of the log-feed's under a no-forecast resident: simulated / formula T'/(T'+tau), T' = T/share  (S1; 60,000 time units)")
for tau in (100.0, 10.0):
    for Hres, lab in ((np.inf, "mass action"), (4.0, "saturating, H = 4")):
        print(f"  tau = {tau:g}, resident {lab}; columns: resident T = 5, 20, 80, 320 (beta 1/3: equal break-even stocks)")
        for sig in (0.1, 0.3, 0.6, 1.0):
            Tr = np.array([5.0, 20.0, 80.0, 320.0]); lam = (1 / Tr)[:, None]
            s3 = LAM0 * Tr
            phi = (PHI0 / s3)[:, None] * (1 + (4.0 / Hres if np.isfinite(Hres) else 0.0))   # same break-even stock (about 4) with or without saturation
            dl = EPS * lam
            w = residents(supply("S1", tau=tau), sig, lam, phi, dl, RHO, H_, 60_000.0, 4000.0, 7400, H=np.full((4, 1), Hres))
            lu = np.log(w["IU"] / H_); fr = lu.var(0) / sig ** 2
            Tp = Tr / w["share"]; pred = Tp / (Tp + tau)
            print(f"    sigma {sig}: " + "   ".join(f"{a:.3f} / {b:.3f} ({a / b:.2f})" for a, b in zip(fr, pred)) + f"     shares {w['share'].min():.2f} to {w['share'].max():.2f}")

print("\nR2 part C: a pair that is mutually invasible with no signal (slow saturating H = 2, gap 0.10, S1 tau = 100, sigma 0.6); the present-stock signal (g = 2) given to one or both; 200,000 time units")
lam, phi, dl, HH, us = pair("slow-sat", 0.10, 2.0)
for lab, g, lag in (("no signal", (0.0, 0.0), 0), ("slow reads", (2.0, 0.0), 0), ("slow reads, lagged (matched removal)", (2.0, 0.0), 10000),
                    ("fast reads", (0.0, 2.0), 0), ("fast reads, lagged", (0.0, 2.0), 10000), ("both read", (2.0, 2.0), 0), ("both read, lagged", (2.0, 2.0), 10000)):
    w = residents(SUPS[0][1], 0.6, lam[None], phi[None], dl[None], RHO, H_, 200_000.0, 0.0, 7500, H=HH[None], keep_K=2000,
                  g=np.array(g)[None] if any(g) else None, lagsteps=lag)
    cap = w["Kh"][:, 0, :] * phi / (1 + np.array(us) / HH); sh = cap[:, 0] / cap.sum(1); n = len(sh)
    print(f"    {lab:38s}: slow design's share of uptake capacity after the first fifth: mean {sh[n // 5:].mean():.3f} (min {sh[n // 5:].min():.3f}, max {sh[n // 5:].max():.3f}); "
          f"share of the feed taken up: slow {w['share_i'][0, 0]:.3f}, fast {w['share_i'][0, 1]:.3f}")
print(f"\n({time.time() - t0:.0f} s)")
