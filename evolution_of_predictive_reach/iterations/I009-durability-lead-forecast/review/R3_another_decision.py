"""R3 (reviewer). Is "no loop" a property of the one decision the designs were given?

In the report a design decides only WHEN to build its one kind of capacity. A consumer
with a reserve has at least one more decision of the same standing: WHAT to build. Here
a rare design ("plastic") holds one reserve and may build either of two kinds of
capacity, a FAST kind (turnover T_a, uptake coefficient phi_a) and a DURABLE kind
(turnover T_b, phi_b), with the SAME break-even stock (beta = 1/3: neither kind is
better at a constant stock). Building the durable kind is a commitment for T_b, so this
is the decision whose value should depend on what is known about the stock at the long
lead, which the timing of one kind's building is not.

    dS/dt = (phi_a K_a + phi_b K_b) U - rho (m_a + m_b) S - delta S
    dK_j/dt = eta rho m_j S - lam_j K_j,       delta = 0.1 x lam_a (the reserve of the unit)

On the recorded stock of a no-forecast resident (rare designs do not act on it) the
following are computed, each a long-run growth rate per unit time:
  pure a, pure b:   one kind only; no forecast (m = 1), and the perfect-foresight
                    optimum of the timing of building (the theorist's decision at its best).
  information-free: either kind alone at m = 1 and m = 4; constant shares q of the
                    build going to the durable kind, q in {0.25, 0.5, 0.75}, m = 1, 4;
                    and every signal rule below fed its signal half a run away.
  causal, timing:   the fast kind only, built (m = 4) when z > c, else nothing.
  causal, kind:     "fast if z > c, else durable" and "durable if z > c, else fast"
                    (m = 4 throughout). z = the present stock, or the oracle J_b (the
                    true future stock averaged over the DURABLE kind's turnover
                    kernel); c in {-0.5, 0, 0.5}; the best of each family per cell.
  plastic optimum:  perfect foresight over timing AND kind (exact: one backward pass).

A caution built into the parameters: the reserve leaks at 0.1 x the FAST kind's loss
rate, which is faster than the durable kind's loss, so durable capacity is also a
better store than the reserve. Part of what the choice of kind is worth is therefore
storage, with no information; the information-free mixes measure that part.

WHAT WOULD SHOW THE DECISION DOES NOT MATTER (the report's class statement would then
lose nothing by omitting it): the plastic optimum no better than the better pure
optimum, and no causal kind rule better than every information-free rule and than the
best causal timing rule, beyond 3 standard errors, in every cell.
WHAT WOULD SHOW ANTICIPATION AT THE LONG LEAD HAS VALUE FOR IT: the best kind rule on
J_b beats the best kind rule on the present stock by more than 3 standard errors.
Either outcome is possible; the output says which occurred, cell by cell.

This is an existence probe by the reviewer for the nearest class not covered. It is a
rare design with supplied signals, it is not a loop, and it is not offered as a result.

Run: python3 R3_another_decision.py > out_R3_another_decision.txt     (about 1.5 minutes)
"""
import time, itertools
import numpy as np
from rlib import *

RHO, H_, TOTAL, EPS = 5.0, 0.5, 60_000.0, 0.1
t0 = time.time()
SUPS = [("S1 tau=100", supply("S1", tau=100.0)), ("S2 (3,100)", supply("S2")), ("S3 d=0.4", supply("S3", d=0.4))]
RES = [1, 3, 5]                                   # resident sizes: T = 10, 40, 160
PAIRS = [(0, 4), (1, 5)]                          # (fast kind, durable kind): T = 5/80, 10/160
lam_s = LAM0 / S3; phi_s = PHI0 / S3; T = 1 / lam_s
CS = [-0.5, 0.0, 0.5]; QS = [0.25, 0.5, 0.75]
bN = 1 - np.exp(-RHO * H_ * 1.0); b4 = 1 - np.exp(-RHO * H_ * 4.0)


def run_cell(w, zU, zJ, la, pa, lb, pb, dl):
    """All rules for one (fast kind, durable kind) on the stocks IU (nst, C). Returns names, r, se (R, C)."""
    IUa, IUb = w["IUa"], w["IUb"]
    nst, C = IUa.shape; half = nst // 2
    ea, eb, ed = np.exp(-la * H_ / 2), np.exp(-lb * H_ / 2), np.exp(-dl * H_ / 2)
    nb0 = int(2000 / H_); nbl = 20; per = (nst - nb0 - int(4 / lb / H_)) // nbl // 20 * 20; nend = nb0 + per * nbl
    # backward passes: (i) pure a timing, (ii) pure b timing, (iii) plastic
    ctl = {}
    for key in ("a", "b", "ab"):
        vS = np.ones(C); vA = np.ones(C) / ETA; vB = np.ones(C) / ETA
        ca = np.zeros((nend, C), bool); cb = np.zeros((nend, C), bool)
        for t in range(nend - 1, -1, -1):
            vA = vA * ea; vB = vB * eb; vS = vS * ed
            vA = vA + vS * pa * IUb[t]; vB = vB + vS * pb * IUb[t]
            ta = ETA * vA; tb = ETA * vB
            if key == "a":
                tb = np.zeros(C)
            if key == "b":
                ta = np.zeros(C)
            best = np.maximum(ta, tb); on = best > vS
            ca[t] = on & (ta >= tb); cb[t] = on & (tb > ta)
            vS = np.where(on, vS * (1 - b4) + best * b4, vS)
            vA = vA + vS * pa * IUa[t]; vB = vB + vS * pb * IUa[t]
            vA = vA * ea; vB = vB * eb; vS = vS * ed
            if t % 50 == 0:
                s_ = vS + vA + vB; vS, vA, vB = vS / s_, vA / s_, vB / s_
        ctl[key] = (ca, cb)
    names = ["pure a, no forecast", "pure b, no forecast", "pure a, optimum timing", "pure b, optimum timing", "pure a, m=4", "pure b, m=4"]
    names += [f"mix q={q} m={m}" for q in QS for m in (1, 4)]
    spec = [(kd, sr, c, lg) for lg in (0, 1) for kd in ("F0", "FD", "DF") for sr in (0, 1) for c in CS]
    kdn = {"F0": "fast if {s} > {c}, else nothing", "FD": "fast if {s} > {c}, else durable", "DF": "durable if {s} > {c}, else fast"}
    names += [kdn[kd].format(s=("present stock", "oracle J_b")[sr], c=c) + (" (lagged)" if lg else "") for kd, sr, c, lg in spec]
    names += ["plastic optimum"]
    R = len(names)
    S = np.full((R, C), 0.5); KA = np.full((R, C), 0.5); KB = np.full((R, C), 0.5); logw = np.zeros((R, C))
    fa = np.zeros((R, C)); fb = np.zeros((R, C))                # fractions of the reserve built into each kind this step
    fa[0] = bN; fb[1] = bN; fa[4] = b4; fb[5] = b4
    k = 6
    for q in QS:
        for b_ in (bN, b4):
            fa[k] = b_ * (1 - q); fb[k] = b_ * q; k += 1
    k0 = k
    snaps = np.empty((nbl + 1, R, C))
    durable_share = np.zeros(C); built = np.zeros(C)
    for t in range(nend):
        if t == nb0:
            snaps[0] = logw
        tl = (t + half) % nst
        fa[2] = b4 * ctl["a"][0][t]; fb[3] = b4 * ctl["b"][1][t]
        zz = ((zU[t], zJ[t]), (zU[tl], zJ[tl]))
        k = k0
        for kd, sr, c, lg in spec:
            hi = zz[lg][sr] > c
            if kd == "F0":
                fa[k] = b4 * hi; fb[k] = 0.0
            elif kd == "FD":
                fa[k] = b4 * hi; fb[k] = b4 * ~hi
            else:
                fa[k] = b4 * ~hi; fb[k] = b4 * hi
            k += 1
        fa[k] = b4 * ctl["ab"][0][t]; fb[k] = b4 * ctl["ab"][1][t]
        KA *= ea; KB *= eb; S *= ed
        S += (pa * KA + pb * KB) * IUa[t]
        ba = S * fa; bb = S * fb
        if t >= nb0:
            durable_share += bb[-1] / np.maximum(S[-1], 1e-300) > 0; built += (ba[-1] + bb[-1]) / np.maximum(S[-1], 1e-300) > 0
        S -= ba + bb; KA += ETA * ba; KB += ETA * bb
        S += (pa * KA + pb * KB) * IUb[t]
        KA *= ea; KB *= eb; S *= ed
        if (t + 1) % 20 == 0:
            tot = S + (KA + KB) / ETA; logw += np.log(tot); S /= tot; KA /= tot; KB /= tot
        if t >= nb0 and (t + 1 - nb0) % per == 0:
            snaps[(t + 1 - nb0) // per] = logw
    run_cell.dshare = durable_share / np.maximum(built, 1); run_cell.bshare = built / (nend - nb0)
    bl = np.diff(snaps, axis=0) / (per * H_)
    return names, bl.mean(0), bl.std(0, ddof=1) / np.sqrt(nbl), bl


print("R3: a rare design that chooses WHICH kind of capacity to build (fast or durable, equal break-even stocks), on the stock of a no-forecast resident")
print(f"    rho = {RHO}, leak 0.1 x the fast kind's loss, sigma 0.6, beta 1/3, {TOTAL:.0f} time units; growth rates are per unit time, in units of 1e-4; (se)")
print("    information-free rules: either kind alone at m = 1 or 4; constant mixes; every signal rule fed its signal half a run away")
tot = dict(n=0, plastic_gt_pure=0, kind_gt_free=0, kind_gt_timing=0, J_gt_U=0, U_gt_J=0)
for (ia, ib) in PAIRS:
    print(f"\n  kinds: fast T_a = {T[ia]:.0f}, durable T_b = {T[ib]:.0f}; reserve leak {EPS * lam_s[ia]:.4f} per unit time against the durable kind's loss {lam_s[ib]:.4f}")
    for p, (sname, sup) in enumerate(SUPS):
        lam = lam_s[RES][:, None]; phi = phi_s[RES][:, None]; dl = EPS * lam
        w = residents(sup, 0.6, lam, phi, dl, RHO, H_, TOTAL, 4000.0, 7600 + p)
        Uavg = w["IU"] / H_
        zU = std_(Uavg); zU = np.concatenate([zU[:1], zU[:-1]])
        zJ = std_(kernel_average(Uavg, [lam_s[ib]], H_)[:, :, 0])
        names, r, se, bl = run_cell(w, zU, zJ, lam_s[ia], phi_s[ia], lam_s[ib], phi_s[ib], EPS * lam_s[ia])
        nm = {n: k for k, n in enumerate(names)}
        free = [k for k, n in enumerate(names) if n.startswith("mix") or n.endswith("no forecast") or n.endswith("m=4") or "lagged" in n]
        sel = lambda cond: [k for k, n in enumerate(names) if "lagged" not in n and cond(n)]
        iT = sel(lambda n: n.endswith("else nothing") and "present stock" in n)                       # timing only, causal, present stock
        iKU = sel(lambda n: ("else durable" in n or "else fast" in n) and "present stock" in n)       # kind rules on the present stock
        iKJ = sel(lambda n: ("else durable" in n or "else fast" in n) and "oracle" in n)              # kind rules on the oracle at the durable lead
        for c, j in enumerate(RES):
            pick = lambda ks: max(ks, key=lambda k: r[k, c])
            kf, kt, ku, kj = pick(free), pick(iT), pick(iKU), pick(iKJ)
            po = nm["plastic optimum"]; pp = max(nm["pure a, optimum timing"], nm["pure b, optimum timing"], key=lambda k: r[k, c])
            dse = lambda k1, k2: (bl[:, k1, c] - bl[:, k2, c]).std(ddof=1) / np.sqrt(bl.shape[0])      # paired over blocks
            f = lambda k: f"{1e4 * r[k, c]:+7.2f} ({1e4 * se[k, c]:.2f})"
            kk = max(ku, kj, key=lambda k: r[k, c])
            d1 = r[po, c] - r[pp, c]; d2 = r[kj, c] - r[ku, c]; d3 = r[kk, c] - r[kf, c]; d4 = r[kk, c] - r[kt, c]
            tot["n"] += 1; tot["plastic_gt_pure"] += d1 > 3 * dse(po, pp); tot["J_gt_U"] += d2 > 3 * dse(kj, ku); tot["U_gt_J"] += -d2 > 3 * dse(kj, ku)
            tot["kind_gt_free"] += d3 > 3 * dse(kk, kf); tot["kind_gt_timing"] += d4 > 3 * dse(kk, kt)
            print(f"    {sname:11s} resident T={T[j]:4.0f}: best information-free [{names[kf]}] {f(kf)} | causal, timing only [{names[kt]}] {f(kt)} | causal, kind, present stock [{names[ku]}] {f(ku)} | "
                  f"causal, kind, oracle at the durable lead [{names[kj]}] {f(kj)}")
            print(f"    {'':11s}                  perfect foresight: timing only, fast kind {f(2)}, durable kind {f(3)}; timing and kind (PLASTIC OPTIMUM) {f(po)}, which builds in {run_cell.bshare[c]:.2f} of steps, the durable kind in {run_cell.dshare[c]:.2f} of those")
            print(f"    {'':11s}                  differences (paired se): plastic optimum - better pure optimum {1e4 * d1:+.2f} ({1e4 * dse(po, pp):.2f}); best causal kind rule - best information-free {1e4 * d3:+.2f} ({1e4 * dse(kk, kf):.2f}); "
                  f"best causal kind rule - best causal timing rule {1e4 * d4:+.2f} ({1e4 * dse(kk, kt):.2f}); kind rule on oracle J_b - on present stock {1e4 * d2:+.2f} ({1e4 * dse(kj, ku):.2f})")
print(f"\nSUMMARY over {tot['n']} cells (differences beyond 3 paired standard errors):")
print(f"  perfect foresight: choosing the kind as well as the timing beats the better single kind with optimal timing: {tot['plastic_gt_pure']}")
print(f"  causal: the best rule that chooses the kind on a signal beats every information-free rule: {tot['kind_gt_free']};  beats the best causal timing-only rule of the fast kind: {tot['kind_gt_timing']}")
print(f"  causal: for the choice of kind, the oracle at the DURABLE kind's lead beats the present stock: {tot['J_gt_U']};  the present stock beats that oracle: {tot['U_gt_J']}")
print(f"({time.time() - t0:.0f} s)")
