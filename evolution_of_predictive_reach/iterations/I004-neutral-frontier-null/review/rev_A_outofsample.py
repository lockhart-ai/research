"""Reviewer check A. Do the fixed-size formulas of R3 and R6 hold out of
sample? Wright-Fisher, steps of +-1, reviewer's own simulator, at population
sizes, variation rates, windows and occupancy thresholds the theorist did
not run. Formula under test (report, case (a), t > 5 N, N mu >= 10):
  mean F = E[Y_t] + h sqrt(N mu) - 0.9 sqrt(mu w), h = 1.9 (k = 1);
  sd F   = sqrt(Var Y_t + 0.5 N mu);
  95% point = 1.96 sqrt(mu t) + h sqrt(N mu) - 0.9 sqrt(mu w).
Also: how often the simplest form (capacity 0) is still present, against
erf(1.34 sqrt(N / t)). Seed 4001.
"""
import numpy as np
from math import erf, sqrt
from revlib import wf_counts, walk_law, sustained

rng = np.random.default_rng(4001)
out = []
def say(s):
    print(s, flush=True); out.append(s)

cfg = [  # N, mu, T/N, R
    (300, 0.03, 40, 200),      # N mu = 9
    (3000, 0.3, 8, 60),        # N mu = 900
    (500, 0.5, 40, 120),       # N mu = 250
    (2000, 0.0015, 20, 100),   # N mu = 3   (between the report's two rows)
    (400, 0.0025, 50, 200),    # N mu = 1   (between the report's two rows)
]
for (N, mu, TN, R) in cfg:
    T = TN * N; th = N * mu
    kern = {1: mu / 2, -1: mu / 2}
    L = int(4.6 * sqrt(mu * T) + 9 * sqrt(th) + 25)
    ks = (1, 5, 20, max(21, N // 10))
    top, bot, mean, _ = wf_counts(N, kern, T, R, L, rng, ks=ks)
    times = [T // 8, T // 4, T // 2, T]
    ex = walk_law(kern, T, L, times)
    xs = np.arange(L)
    say(f"\n== N={N} mu={mu} (N mu={th:g}) R={R}")
    for t in times:
        EY = ex[t] @ xs; VY = ex[t] @ xs ** 2 - EY ** 2
        p0 = (bot[1][:, t] == 0).mean()
        say(f" t={t} (t/N={t/N:g}): E[Y]={EY:.2f}; population mean {mean[:, t].mean():.2f} +- {mean[:, t].std(ddof=1)/sqrt(R):.2f}; "
            f"capacity 0 still present in {p0:.2f} of runs (erf(1.34 sqrt(N/t)) = {erf(1.34*sqrt(N/t)):.2f})")
        for k in ks:
            for w in (0, 10, N // 4, 2 * N):
                if w > t:
                    continue
                F = sustained(top[k], t, w)
                pm = EY + 1.9 * sqrt(th) - 0.9 * sqrt(mu * w)
                ps = sqrt(VY + 0.5 * th)
                pq = 1.96 * sqrt(mu * t) + 1.9 * sqrt(th) - 0.9 * sqrt(mu * w)
                say(f"   k={k:4d} w={w:5d}: F mean {F.mean():7.2f} +- {F.std(ddof=1)/sqrt(R):.2f} (formula, h=1.9: {pm:7.2f}; implied h {(F.mean()-EY+0.9*sqrt(mu*w))/sqrt(th):+.2f}) | "
                    f"sd {F.std(ddof=1):6.2f} (formula {ps:6.2f}) | q95 {np.quantile(F, .95):6.1f} (formula {pq:6.1f})")
    tt = np.arange(T // 2, T + 1, max(1, T // 40))
    for k in ks:
        s = f"   window loss E[M_k - F(w)] / sqrt(mu w), k={k}: "
        for w in (3, 10, 30, 100, 300, 1000, 3000):
            if w > T // 2:
                continue
            d = np.mean([(top[k][:, t] - sustained(top[k], t, w)).mean() for t in tt])
            s += f"w={w}: {d/sqrt(mu*w):.2f}  "
        say(s)
open("out/rev_A.txt", "w").write("\n".join(out) + "\n")
