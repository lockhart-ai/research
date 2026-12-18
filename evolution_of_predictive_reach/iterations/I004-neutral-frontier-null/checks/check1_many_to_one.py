"""Check 1. Result R1 (theory section 2): in the neutral fixed-size model
the expected number of individuals with capacity >= x at time t equals
N * P(Y_t >= x), Y the single-lineage reflected lazy walk; and the bound
P(F(t; w, k) >= x) <= (N / k) * P(Y_{t-w} >= x) on the sustained maximum.
Exact walk law against simulated counts. Seed 1001. Runtime about 20 s.
"""
import numpy as np
from common import simulate_wf, walk_dist, tail, sustained

rng = np.random.default_rng(1001)
lines = []
for (N, mu, T, R, L) in [(200, 0.1, 1000, 4000, 80), (1000, 0.02, 400, 2000, 40), (50, 0.5, 300, 4000, 120)]:
    times = [T // 10, T // 2, T]
    # simulate, keeping final counts at each time by re-running to each time is wasteful;
    # instead use top-k series: count(>= x) >= k  <=>  M_k >= x, and check the
    # expectation identity on final counts at T.
    o = simulate_wf(N, mu, T, R, L, ks=(1, 2, 5), rng=rng)
    exact = walk_dist(mu, T, L, times=times + [t - w for t in times for w in (0, 10, 50) if t - w >= 0])
    cnt = o['final'][:, ::-1].cumsum(1)[:, ::-1]            # (R, L): number >= x at T
    mean_cnt = cnt.mean(0); se = cnt.std(0, ddof=1) / np.sqrt(R)
    pred = N * tail(exact[T])
    sel = (pred > 0.05) & (np.arange(L) >= 1) & (se > 0)   # level 0 always holds all N
    z = (mean_cnt[sel] - pred[sel]) / se[sel]
    lines.append(f"N={N} mu={mu} T={T} R={R}: identity E[count>=x] = N P(Y_T>=x): "
                 f"max |z| over {sel.sum()} levels = {np.abs(z).max():.2f}; "
                 f"mean z = {z.mean():+.2f}; max rel. dev. where N P >= 5: "
                 f"{np.abs(mean_cnt[pred >= 5] / pred[pred >= 5] - 1).max():.4f}")
    # tail bound for the sustained maximum
    worst = 0.0; viol = 0; ntest = 0; tight = []
    for ki, k in enumerate(o['ks']):
        for t in times:
            for w in (0, 10, 50):
                if t - w < 0:
                    continue
                F = sustained(o['top'][ki], t, w)
                bound = np.minimum(1.0, N / k * tail(exact[t - w]))
                for x in range(1, L):
                    emp = (F >= x).mean()
                    if emp == 0:
                        break
                    ntest += 1
                    se_emp = np.sqrt(max(emp * (1 - emp), 1e-12) / R)
                    if emp - bound[x] > 3 * se_emp:
                        viol += 1
                    if bound[x] < 1:
                        tight.append(emp / bound[x])
    lines.append(f"   bound P(F>=x) <= (N/k) P(Y_(t-w)>=x): {viol} violations beyond 3 s.e. in {ntest} (t, w, k, x) cells; "
                 f"ratio empirical/bound where bound<1: median {np.median(tight):.3f}, max {np.max(tight):.3f}")
print("\n".join(lines))
open("out/check1.txt", "w").write("\n".join(lines) + "\n")
