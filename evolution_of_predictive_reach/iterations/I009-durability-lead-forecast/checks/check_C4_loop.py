"""C4. Is there a loop? Heredity on size and on forecast strength, against the ablation
and against shadow traits (question 4).

N lineages share one stock (same equations and integrator as common.py; every lineage
acts on the stock). A lineage carries a size class a (s^(1/3) = 2^a, a = 0..6) and a
strength class b (g = 0, 1, 2, 4; b = 0 holds no forecast and pays no cost of memory).
Its rule is F: build rate modulated on the forecast of the log-feed at its own lead.
Every 10 time units the `nrep` lineages with least wealth (reserve + capacity / eta) are
replaced: each by a child of a parent drawn in proportion to wealth, which hands over a
fifth of its reserve and capacity; the replaced lineage's reserve goes to the child and
its capacity is written off as loss (mass ledger kept). The child's size class and,
independently, its strength class move one step up or down with probability `up` each
(suppressed at the ends). 19 shadow copies of each trait are carried down the same lines
of descent with the same variation rule (lib/frontier_null.Shadows); nothing reads them.

Arms, on the same feed: FORECAST (true signal) and ABLATION (every forecast replaced by
its matched removal: same rule on an independent feed of the same law; same costs).

Pre-registered expectation E4 and WHAT WOULD CONTRADICT IT:
 - no loop of the conjectured kind in this class: the mean size class with forecasts is
   not above the ablation's by more than the spread across runs, under a cost of memory
   proportional to capacity (xi = 1).
 - forecast strength ranks above its shadows (it is selected) where the population's
   leads are short against the supply's timescales, not where they are long.
 CONTRADICTED (loop supported in this class) if, under xi = 1, the mean size class with
 forecasts exceeds the ablation's by more than twice the pooled standard error across
 runs AND the strength trait ranks above its shadows (summed-rank p < 0.05) in that arm.
 A rising mean or frontier in one arm alone is not evidence either way (X21).

Run: python3 check_C4_loop.py > out_C4_loop.txt     (about 10 minutes)
"""
import sys, time
import numpy as np
sys.path.insert(0, "../../../lib")
from frontier_null import Shadows, shadow_rank, summed_rank_pvalue, sustained_max
from common import *

H = 0.5
RHO_ = 5.0
GS = np.array([0.0, 1.0, 2.0, 4.0])
NCL = len(SIZES3)
TOTAL = float(sys.argv[1]) if len(sys.argv) > 1 else 40_000.0
NRUN = int(sys.argv[2]) if len(sys.argv) > 2 else 8
ONLY = sys.argv[3] if len(sys.argv) > 3 else None
NLIN, NREP, EVERY, UP = 200, 10, 10.0, 0.05
S_SH = 19


def run_scenario(name, law, lam_h, beta, leak, sup, sigma, c_m, xi, a0, seed):
    """Both arms (index 0 forecast, 1 ablation) x NRUN runs, batched: arrays (2, NRUN, NLIN)."""
    rng = np.random.default_rng(seed)
    taus, wts = sup
    J = len(taus); sw = np.sqrt(wts)
    lam_c = loss_rate(law, SIZES3, lam_h=lam_h)                 # by size class
    phi_c = uptake_coeff(SIZES3, beta)
    del_c = np.full(NCL, leak[1]) if leak[0] == "fixed" else leak[1] * lam_c
    kap_c = c_m * (SIZES3 ** 3) ** (xi - 1.0)
    A = np.empty((NCL, J))
    for a in range(NCL):
        v = sw * lam_c[a] / (lam_c[a] + 1.0 / taus); A[a] = v / np.sqrt(np.sum(v * v))
    infn = np.array([nats(info_at_lead(lam_c[a], taus, wts)[1]) for a in range(NCL)])
    shape = (2, NRUN, NLIN)
    a_tr = np.full(shape, a0); b_tr = np.zeros(shape, int)
    # each run uses the same feed and the same initial state in both arms
    x = np.tile(rng.standard_normal((1, NRUN, J)), (2, 1, 1)); xi_ = np.tile(rng.standard_normal((1, NRUN, J)), (2, 1, 1))
    aa = np.exp(-H / taus); bb = np.sqrt(1 - aa * aa)
    Us0 = breakeven(lam_c[a0], phi_c[a0], del_c[a0], RHO_)
    K = np.full(shape, max(FBAR / min(Us0, 0.9 * FBAR / MU) - MU, 1e-3) / phi_c[a0] / NLIN)
    S = phi_c[a0] * K * Us0 / (RHO_ + del_c[a0])
    U = np.full((2, NRUN), min(Us0, FBAR / MU))
    sh_a = [[Shadows(a_tr[m, r_], S=S_SH, up=UP, down=UP, ceiling=NCL - 1) for r_ in range(NRUN)] for m in range(2)]
    sh_b = [[Shadows(b_tr[m, r_], S=S_SH, up=UP, down=UP, ceiling=len(GS) - 1) for r_ in range(NRUN)] for m in range(2)]
    nsteps = int(TOTAL / H); ev = int(EVERY / H)
    feed = dec = upt = built = leaked = lost = written = 0.0
    U_start = U.copy(); S_start = S.sum(); K_start = K.sum()
    hist = []                                                   # census of traits at each event after half the run
    snaps_a = [[[] for _ in range(NRUN)] for _ in range(2)]
    births = 0
    arm_abl = np.array([False, True])[:, None, None]
    for t in range(nsteps):
        rn = rng.standard_normal((2, NRUN, J))
        x = aa * x + bb * rn[0][None]; xi_ = aa * xi_ + bb * rn[1][None]
        lf = x @ sw
        F = FBAR * np.exp(sigma * lf - 0.5 * sigma ** 2)                                  # (2, NRUN)
        lam = lam_c[a_tr] + np.where(b_tr > 0, kap_c[a_tr], 0.0)
        phi = phi_c[a_tr]; dl = del_c[a_tr]
        el2 = np.exp(-lam * H / 2); ed2 = np.exp(-dl * H / 2)
        loss = K * (1 - el2); K = K - loss
        leak_ = S * (1 - ed2); S = S - leak_
        zt = x @ A.T; zi = xi_ @ A.T                                                      # (2, NRUN, NCL)
        z = np.where(arm_abl, np.take_along_axis(zi, a_tr, -1), np.take_along_axis(zt, a_tr, -1))
        m = np.maximum(0.0, 1.0 + GS[b_tr] * z)
        bf = 1.0 - np.exp(-0.5 * RHO_ * H * m)
        b1 = S * bf; S = S - b1; K = K + ETA * b1
        E = (phi * K).sum(-1); rr = MU + E; Ueq = F / rr; ex = np.exp(-rr * H)
        intU = Ueq * H + (U - Ueq) * (1 - ex) / rr
        U = Ueq + (U - Ueq) * ex
        up = phi * K * intU[..., None]; S = S + up
        b2 = S * bf; S = S - b2; K = K + ETA * b2
        loss2 = K * (1 - el2); K = K - loss2
        leak2 = S * (1 - ed2); S = S - leak2
        feed += (F * H).sum(); dec += (MU * intU).sum(); upt += up.sum(); built += (b1 + b2).sum()
        leaked += (leak_ + leak2).sum(); lost += (loss + loss2).sum()
        if (t + 1) % ev == 0:
            wealth = S + K / ETA
            for m_ in range(2):
                for r_ in range(NRUN):
                    w = wealth[m_, r_]
                    dead = np.argpartition(w, NREP)[:NREP]
                    alive = np.ones(NLIN, bool); alive[dead] = False
                    pw = np.where(alive, w, 0.0); pw = pw / pw.sum()
                    par = rng.choice(NLIN, size=NREP, p=pw)
                    parents = np.arange(NLIN); parents[dead] = par
                    written += K[m_, r_, dead].sum()
                    # hand over a fifth of reserve and capacity, sequentially so that a parent chosen twice is treated consistently
                    Sd = S[m_, r_, dead].copy()
                    for d_, p_ in zip(dead, par):
                        gs_, gk_ = 0.2 * S[m_, r_, p_], 0.2 * K[m_, r_, p_]
                        S[m_, r_, p_] -= gs_; K[m_, r_, p_] -= gk_
                        S[m_, r_, d_] = gs_; K[m_, r_, d_] = gk_
                    S[m_, r_, dead] += Sd
                    born = np.zeros(NLIN, bool); born[dead] = True
                    a_new = a_tr[m_, r_][parents]; b_new = b_tr[m_, r_][parents]
                    for tr, top in ((a_new, NCL - 1), (b_new, len(GS) - 1)):
                        u = rng.random(NLIN)
                        stepup = (u < UP) & (tr < top) & born
                        stepdn = (u >= UP) & (u < 2 * UP) & (tr >= 1) & born
                        tr += stepup.astype(int) - stepdn.astype(int)
                    a_tr[m_, r_] = a_new; b_tr[m_, r_] = b_new
                    sh_a[m_][r_].inherit(parents); sh_a[m_][r_].vary(rng, born)
                    sh_b[m_][r_].inherit(parents); sh_b[m_][r_].vary(rng, born)
                    if t > nsteps // 2:
                        snaps_a[m_][r_].append(a_tr[m_, r_].copy())
            births += NREP
            if t > nsteps // 2:
                wealth = S + K / ETA
                ww = wealth / wealth.sum(-1, keepdims=True)
                hist.append((a_tr.mean(-1), (ww * a_tr).sum(-1), b_tr.mean(-1), (ww * (b_tr > 0)).sum(-1), (ww * infn[a_tr] * (b_tr > 0)).sum(-1),
                             (ww * (1.0 / lam_c[a_tr])).sum(-1)))
    resid = (feed - dec - upt - (U - U_start).sum()) / feed
    resid2 = (upt - leaked - built - (S.sum() - S_start)) / feed
    resid3 = (ETA * built - lost - written - (K.sum() - K_start)) / feed
    hist = np.array(hist)                                        # (events, 6, 2, NRUN)
    mean_stats = hist.mean(0)                                    # (6, 2, NRUN)
    # shadow-trait rank tests on the final census: mean class over lineages, real against 19 shadows
    ranks = np.zeros((2, 2, NRUN), int)
    for m_ in range(2):
        for r_ in range(NRUN):
            ranks[0, m_, r_] = shadow_rank(a_tr[m_, r_].mean(), sh_a[m_][r_].values.mean(1))
            ranks[1, m_, r_] = shadow_rank(b_tr[m_, r_].mean(), sh_b[m_][r_].values.mean(1))
    fm = np.array([[sustained_max(snaps_a[m_][r_], w=20, k=5) for r_ in range(NRUN)] for m_ in range(2)])
    gens = births / NLIN
    print(f"\n-- {name}: law {law}{'' if law != 'L3' else ' hazard %.2f' % lam_h}, beta {beta:.2f}, leak {leak}, sigma {sigma}, cost of memory c_m = {c_m:g} with xi = {xi:g}, start class {a0}; "
          f"{NRUN} runs x {NLIN} lineages; {TOTAL:.0f} time units = {gens:.0f} generations (births / lineages); seed {seed}")
    print(f"   mass-budget residuals (stock, reserve, capacity ledgers): {resid:+.1e}, {resid2:+.1e}, {resid3:+.1e}")
    print(f"   turnover time by size class: " + ", ".join(f"{1 / l:.0f}" for l in lam_c) + "; exact nats at own lead by class: " + ", ".join(f"{v:.3f}" for v in infn))
    lab = ["mean size class (lineages)", "mean size class (by wealth)", "mean strength class", "share of wealth that forecasts", "nats held at own lead (by wealth)", "turnover time (by wealth)"]
    for q in range(6):
        f_, a_ = mean_stats[q, 0], mean_stats[q, 1]
        d = f_ - a_
        print(f"   {lab[q]:34s}: forecast {f_.mean():7.3f} (sd over runs {f_.std(ddof=1):.3f})   ablation {a_.mean():7.3f} ({a_.std(ddof=1):.3f})   "
              f"paired difference {d.mean():+.3f} (se {d.std(ddof=1) / np.sqrt(NRUN):.3f})")
    for q, nm in ((0, "size class"), (1, "strength class")):
        for m_, arm in ((0, "forecast"), (1, "ablation")):
            rk = ranks[q, m_]
            print(f"   shadow rank test, {nm:14s}, {arm:8s}: ranks {list(rk)} of {S_SH + 1}; sum {rk.sum()}; P(sum >= observed | neutral) = {summed_rank_pvalue(rk, S_SH):.4f}; "
                  f"P(sum <= observed) = {summed_rank_pvalue(S_SH + 2 - rk, S_SH):.4f}")
    print(f"   sustained maximum of size class (held by at least 5 lineages through the last 20 censuses): forecast {list(fm[0])}, ablation {list(fm[1])}")
    d0 = mean_stats[1, 0] - mean_stats[1, 1]
    return dict(name=name, dsize=d0.mean(), se=d0.std(ddof=1) / np.sqrt(NRUN), p_strength=summed_rank_pvalue(ranks[1, 0], S_SH), xi=xi,
                fore=mean_stats[3, 0].mean(), nats=mean_stats[4, 0].mean())


S2 = supply("S2"); S3 = supply("S3", d=0.4); S1 = supply("S1", tau=100.0)
scen = [
    # name, law, lam_h, beta, leak, supply, sigma, c_m, xi, start class, seed
    ("A  surface loss, largest wins at the mean, S2", "L2", 0.0, 0.25, ("eps", 0.1), S2, 0.6, 2e-4, 1.0, 2, 9401),
    ("B  surface loss, sizes neutral at the mean, S2", "L2", 0.0, 1 / 3, ("eps", 0.1), S2, 0.6, 2e-4, 1.0, 3, 9402),
    ("C  surface loss, sizes neutral at the mean, long memory", "L2", 0.0, 1 / 3, ("eps", 0.1), S3, 0.6, 2e-4, 1.0, 3, 9403),
    ("D  hazard, interior best size, S2", "L3", 0.01, 0.25, ("eps", 0.1), S2, 0.6, 2e-4, 1.0, 3, 9404),
    ("E  as B with a cost of memory per unit, not per capacity (xi = 0)", "L2", 0.0, 1 / 3, ("eps", 0.1), S2, 0.6, 2e-3, 0.0, 3, 9405),
    ("F  as B with one timescale (tau 100)", "L2", 0.0, 1 / 3, ("eps", 0.1), S1, 0.6, 2e-4, 1.0, 3, 9406),
]
t0 = time.time()
print(f"C4 loop: lineages with heritable size and forecast strength; rho = {RHO_}; step {H}; replacement of {NREP} of {NLIN} lineages every {EVERY:g} time units; "
      f"variation {UP} up and {UP} down per trait per birth")
out = []
for sc in scen:
    if ONLY and not sc[0].startswith(ONLY):
        continue
    out.append(run_scenario(*sc))
print(f"\nsummary ({time.time() - t0:.0f} s)")
for o in out:
    verdict = "LOOP CRITERION MET" if (o["xi"] == 1.0 and o["dsize"] > 2 * o["se"] and o["p_strength"] < 0.05) else "criterion not met"
    print(f"   {o['name']}: size class (by wealth), forecast minus ablation {o['dsize']:+.3f} (se {o['se']:.3f}); strength above shadows p = {o['p_strength']:.4f}; "
          f"share of wealth forecasting {o['fore']:.3f}; nats held {o['nats']:.3f}  ->  {verdict}")
