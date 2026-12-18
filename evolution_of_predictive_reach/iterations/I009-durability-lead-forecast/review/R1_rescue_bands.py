"""R1 (reviewer). The rescue bands of the report's section 2.6, recomputed from the
reviewer's own code: (a) at the PRE-REGISTERED build rate rho = 1 as well as the rho = 5
the theorist switched to; (b) over another loss law (L3), another amplitude, another
leak; (c) with decision rules that are OPTIMISED and not fixed, up to the exact
perfect-foresight optimum (rlib.rare_growth: one backward pass; no rule with any
information can do better at the same cap on the build rate).

Setting: a no-forecast resident of one size holds the stock; rare designs of the other
six sizes are tried on its recorded stock. A rare design is INFERIOR at the mean when
its break-even stock U* exceeds the resident's; gap = U*_rare / U*_resident - 1.

Rules for the rare design (m = build decision, z = standardised signal):
  information-free: m = 1 (the no-forecast design N), m = 0.25, m = 4; and every signal
     rule below fed the same signal half a run away (matched removal).
  theorist's form  m = max(0, 1 + g z), g = 1, 4, on the present stock (U) and on the
     oracle J (the true future stock averaged over the design's own turnover kernel).
  optimised threshold: m = 4 if z > c else 0, c in {-1, -0.5, 0, 0.5, 1}, on U and on J;
     the best c is taken per case (a family optimised by the reviewer, in hindsight:
     this favours rescue, which is the direction that could overturn the report).
  perfect foresight: the exact optimum with m in [0, 4], and with m in [0, 1] (a design
     that can only withhold, never build faster than the no-forecast design).

RESCUED BY A RULE (reviewer's criterion, the decision-theoretic value of information):
the rule invades (growth rate > 3 standard errors and > 1e-5) and NO information-free
rule invades. Standard errors are taken after removing, as a control variate, the
block-to-block growth of a rare copy of the resident (rlib.rare_growth, ref): with raw
block standard errors the same criterion is several times harder to meet for a slow
design than for a fast one, which biases exactly the comparison at issue; both counts
are printed. This is stricter on the information-free side than the theorist's
three-part test (which compares with m = 1 and with the same rule's matched removal).

WHAT WOULD CONTRADICT THE REPORT:
 (i)  "long-lead designs are rescued only within about 4 to 6 per cent": a longer-lead
      inferior design rescued at a gap above 6 per cent, by any rule here, in any
      configuration.
 (ii) "the band is several times wider for the shorter-lead design": at the optimum the
      largest rescued gap on the shorter-lead side is less than twice that on the
      longer-lead side.
 (iii) departures: the bands at rho = 1 differ from those at rho = 5 by more than one bin.
This check can fail on each count, and the output says which did.

Run: python3 R1_rescue_bands.py > out_R1_rescue_bands.txt     (a few minutes)
"""
import sys, time, itertools
import numpy as np
from rlib import *

H_, TOTAL, BURN = 0.5, 40_000.0, 3000.0
BINS = [(0.0, 0.02), (0.02, 0.04), (0.04, 0.06), (0.06, 0.10), (0.10, 0.20), (0.20, 0.40), (0.40, 9.0)]
SUPS = [("S1 tau=100", supply("S1", tau=100.0)), ("S2 (3,100)", supply("S2")), ("S3 d=0.4", supply("S3", d=0.4))]
THR = [-1.0, -0.5, 0.0, 0.5, 1.0]


def make_rules():
    R = Rules(); idx = {}
    idx["N"] = R.add("N")
    idx["const"] = [R.add("m=0.25", base=0.25), R.add("m=4", base=4.0)]
    idx["U_lin"] = [R.add(f"U g={g}", "U", g=g) for g in (1, 4)]
    idx["J_lin"] = [R.add(f"J g={g}", "J", g=g) for g in (1, 4)]
    idx["U_thr"] = [R.add(f"U>{c}", "U", thr=True, c=c, mhi=4.0) for c in THR]
    idx["J_thr"] = [R.add(f"J>{c}", "J", thr=True, c=c, mhi=4.0) for c in THR]
    n0 = len(R.name)
    for k in range(idx["U_lin"][0], n0):                         # matched removals of every signal rule
        R.add(R.name[k] + "'", R.src[k], lag=True, thr=R.thr[k], g=R.g[k], base=R.base[k], c=R.c[k], mhi=R.mhi[k])
    idx["free"] = [idx["N"]] + idx["const"] + list(range(n0, len(R.name)))
    idx["opt4"] = len(R.name); idx["opt1"] = len(R.name) + 1
    return R, idx


def config(label, law, lam_h, betas, res, rho, sigma, leak, seed):
    t0 = time.time()
    lam_s = loss_rate(law, S3, lam_h); T = 1 / lam_s; ns = len(S3)
    dl_s = leak[1] * lam_s if leak[0] == "eps" else np.full(ns, leak[1])
    cells = list(itertools.product(range(len(betas)), res)); C = len(cells)
    R, idx = make_rules()
    groups = [("theorist: present stock", idx["U_lin"]), ("theorist: oracle", idx["J_lin"]), ("threshold, present stock", idx["U_thr"]),
              ("threshold, oracle", idx["J_thr"]), ("perfect foresight, withhold only (m<=1)", [idx["opt1"]]), ("perfect foresight (m<=4)", [idx["opt4"]])]
    tally = {}; worst = {}; nviol = 0; ntot = 0; frac = []; n_free_inv = 0; sepl = []; sepl_raw = []; raw_tally = {}
    for p, (sname, sup) in enumerate(SUPS):
        lam = np.array([[lam_s[j]] for _, j in cells]); phi = np.array([[PHI0 * S3[j] ** (-3 * betas[ib])] for ib, j in cells])
        dl = np.array([[dl_s[j]] for _, j in cells])
        w = residents(sup, sigma, lam, phi, dl, rho, H_, TOTAL, BURN, seed + p)
        assert w["resid"] < 1e-9, w["resid"]
        Uavg = w["IU"] / H_
        zU = std_(Uavg); zU = np.concatenate([zU[:1], zU[:-1]])
        zJ = std_(kernel_average(Uavg, lam_s, H_))
        lamr = np.tile(lam_s, (C, 1)); dlr = np.tile(dl_s, (C, 1))
        phir = np.array([PHI0 * S3 ** (-3 * betas[ib]) for ib, _ in cells])
        r, se, ceil = rare_growth(w, lamr, phir, dlr, rho, H_, R, zU=zU, zJ=zJ, burn=2000.0, tail=4 * T.max(), opt_caps=(4.0, 1.0),
                                  ref=dict(lam=lam[:, 0], phi=phi[:, 0], delta=dl[:, 0]))
        r_raw, se_raw = rare_growth.raw
        inv = (r > 3 * se) & (r > 1e-5)
        inv_raw = (r_raw > 3 * se_raw) & (r_raw > 1e-5)
        sepl.append(np.median(se / lamr[..., None], axis=(0, 2))); sepl_raw.append(np.median(se_raw / lamr[..., None], axis=(0, 2)))
        us = breakeven_linear(lamr, phir, dlr, rho)
        # the perfect-foresight optimum must not be below any other rule at the same cap, nor above the ceiling
        cap4 = [idx["N"]] + idx["const"] + idx["U_thr"] + idx["J_thr"]
        # (raw block means here: the control variate shifts each rule by its own slope times the resident copy's net drift, which is not a paired comparison)
        bl_raw = rare_growth.blocks_raw
        dmax = (bl_raw[..., cap4] - bl_raw[..., [idx["opt4"]]]).mean(0); dse = (bl_raw[..., cap4] - bl_raw[..., [idx["opt4"]]]).std(0, ddof=1) / np.sqrt(bl_raw.shape[0])
        nviol += int(((dmax > 3 * dse + 2e-5 * 0 + 0.002 * lamr[..., None])).any(-1).sum())
        nviol += int((r_raw[..., idx["opt4"]] - ceil > 1e-9).sum()); ntot += 2 * r[..., 0].size
        for c, (ib, j) in enumerate(cells):
            for i in range(ns):
                gap = us[c, i] / us[c, j] - 1
                if i == j or gap <= 1e-6:
                    continue
                side = "shorter" if T[i] < T[j] else "longer"
                bn = next(k for k, (lo, hi) in enumerate(BINS) if lo < gap <= hi)
                t_ = tally.setdefault((bn, side), np.zeros(2 + len(groups), int)); t_[0] += 1
                rt = raw_tally.setdefault(side, [0, 0, 0])              # cases, rescued by the optimum with raw standard errors, with the control variate
                rt[0] += 1; rt[1] += int(inv_raw[c, i, idx["opt4"]] and not inv_raw[c, i, idx["free"]].any())
                rt[2] += int(inv[c, i, idx["opt4"]] and not inv[c, i, idx["free"]].any())
                if inv[c, i, idx["free"]].any():
                    t_[1] += 1; n_free_inv += 1; continue
                for q, (gname, ks) in enumerate(groups):
                    if inv[c, i, ks].any():
                        t_[2 + q] += 1
                        key = (gname, side)
                        if gap > worst.get(key, (0,))[0]:
                            worst[key] = (gap, sname, betas[ib], T[j], T[i])
                room = ceil[c, i] - r[c, i, idx["N"]]
                if room > 0.02 * lam_s[i]:
                    frac.append((r[c, i, idx["opt4"]] - r[c, i, idx["N"]]) / room)
    print(f"\n=== {label}: law {law}{' hazard %.2f' % lam_h if law == 'L3' else ''}, rho = {rho:g}, sigma {sigma}, leak {leak}; turnover times "
          + ", ".join(f"{x:.0f}" for x in T) + f"; residents T = " + ", ".join(f"{T[j]:.0f}" for j in res)
          + f"; {len(betas)} costs of durability {betas[0]:.3f} to {betas[-1]:.3f}; 3 supplies; {TOTAL:.0f} time units; seed {seed}; {time.time() - t0:.0f} s")
    print(f"    consistency (could fail): optimum below another rule of the same cap by more than 3 paired standard errors and 0.2 per cent of the loss rate (finite run), or above the ceiling of Result 2a at all: {nviol} of {ntot} comparisons")
    print(f"    inferior rare designs that invade with an INFORMATION-FREE rule (not counted as rescued): {n_free_inv}")
    print("    median standard error of a growth rate per turnover, by rare size (T as above): raw blocks " + ", ".join(f"{x:.4f}" for x in np.mean(sepl_raw, 0))
          + ";  with the resident's own wobble removed " + ", ".join(f"{x:.4f}" for x in np.mean(sepl, 0)))
    print("    rescued by the perfect-foresight optimum, criterion on raw standard errors against the control-variate ones: "
          + "; ".join(f"{sd} lead {raw_tally[sd][1]} against {raw_tally[sd][2]} of {raw_tally[sd][0]}" for sd in ("shorter", "longer") if sd in raw_tally))
    frac = np.array(frac)
    print(f"    share of the room under the ceiling (ceiling minus no-forecast growth, where that exceeds 2 per cent of the loss rate) that the perfect-foresight optimum takes: median {np.median(frac):.2f}, "
          f"range {frac.min():.2f} to {frac.max():.2f} ({len(frac)} cases)")
    print("    share of inferior rare designs RESCUED, by gap in break-even stock; columns: " + " | ".join(g for g, _ in groups))
    for side in ("shorter", "longer"):
        print(f"    rare design has the {side.upper()} lead than the resident")
        for bn, (lo, hi) in enumerate(BINS):
            t_ = tally.get((bn, side))
            if t_ is None:
                continue
            print(f"      gap {lo:.2f} to {min(hi, 1.0):.2f}: {t_[0]:3d} cases [{t_[1]:2d} free]  " + "  ".join(f"{t_[2 + q]:3d} ({t_[2 + q] / max(t_[0], 1):.2f})" for q in range(len(groups))))
    out = {}
    for gname, _ in groups:
        a = worst.get((gname, "shorter"), (0,))[0]; b = worst.get((gname, "longer"), (0,))[0]
        out[gname] = (a, b)
        print(f"    largest gap rescued, {gname:40s}: shorter lead {a:.3f}   longer lead {b:.3f}   ratio {a / b if b > 0 else float('nan'):.1f}"
              + (f"   [longer: {worst[(gname, 'longer')][1]}, beta {worst[(gname, 'longer')][2]:.3f}, resident T {worst[(gname, 'longer')][3]:.0f}, rare T {worst[(gname, 'longer')][4]:.0f}]" if b > 0 else ""))
    return out


B_L2 = [0.30, 0.31, 0.32, 0.325, 1 / 3, 0.34, 0.345, 0.35, 0.36, 0.38, 0.40]
B_L3 = [0.10, 0.14, 0.17, 0.19, 0.21, 0.23, 0.25, 0.27, 0.29]
cfgs = [
    ("A  the theorist's C7 setting", "L2", 0.0, B_L2, [1, 3, 5], 5.0, 0.6, ("eps", 0.1), 7101),
    ("B  as A at the PRE-REGISTERED build rate", "L2", 0.0, B_L2, [1, 3, 5], 1.0, 0.6, ("eps", 0.1), 7101),
    ("C  as A at amplitude 0.3", "L2", 0.0, B_L2, [1, 3, 5], 5.0, 0.3, ("eps", 0.1), 7101),
    ("D  as A with a leakier reserve", "L2", 0.0, B_L2, [1, 3, 5], 5.0, 0.6, ("eps", 0.3), 7101),
    ("E  as A with one leak rate for all sizes (0.01)", "L2", 0.0, B_L2, [1, 3, 5], 5.0, 0.6, ("fixed", 0.01), 7101),
    ("F  surface plus hazard", "L3", 0.01, B_L3, [1, 3, 5], 5.0, 0.6, ("eps", 0.1), 7101),
    ("G  as A at amplitude 1.0 (beyond the pre-registered range, to see how the band scales)", "L2", 0.0, B_L2, [1, 3, 5], 5.0, 1.0, ("eps", 0.1), 7101),
    ("H  as B (rho = 1) at amplitude 0.3", "L2", 0.0, B_L2, [1, 3, 5], 1.0, 0.3, ("eps", 0.1), 7101),
]
only = sys.argv[1] if len(sys.argv) > 1 else None
print("R1: rescue bands with optimised rules, over build rates, amplitudes, leaks and loss laws (reviewer's code)")
res = {}
for c in cfgs:
    if only and not c[0].startswith(only):
        continue
    res[c[0][0]] = config(*c)
print("\nVERDICTS")
g_all = list(next(iter(res.values())).keys())
mx_long = max(v[g][1] for v in res.values() for g in g_all)
print(f" (i)  largest gap at which a LONGER-lead inferior design is rescued, any rule, any configuration: {mx_long:.3f}  ->  "
      + ("the report's '4 to 6 per cent' is CONTRADICTED as a statement about what a signal can do" if mx_long > 0.06 else "within the report's band"))
for k, v in res.items():
    a, b = v["perfect foresight (m<=4)"]
    print(f" (ii) configuration {k}: at the optimum, largest rescued gap shorter / longer = {a:.3f} / {b:.3f}, ratio {a / b if b > 0 else float('nan'):.1f}"
          + ("   <- the asymmetry is NOT 'several times'" if b > 0 and a / b < 2 else ""))
if "A" in res and "B" in res:
    for g in g_all:
        print(f" (iii) {g:40s}: rho = 5: {res['A'][g][0]:.3f} / {res['A'][g][1]:.3f}    rho = 1: {res['B'][g][0]:.3f} / {res['B'][g][1]:.3f}   (shorter / longer)")
