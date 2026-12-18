"""Check 9 (added after review). Power when only a minority climbs and most
stay simple, and the mean against the frontier.

Alternative: a fraction f = 0.1 of births are into a contested niche where
the parent is chosen with weight exp(s x); the other births choose the
parent with weight exp(-c x), N c = 5 (cost and no return). Three strengths
of preference inside the niche: s = 0.05, 0.2 and 0.5 per unit of capacity
(N s = 5, 20, 50). The first was the only one planned; it produced no
climbing minority at all, so the two stronger ones were added. Compared
with the uniformly driven alternative of check 7 (every birth weighted
exp(s x), N s = 5, no cost), null (a) (no cost, no return) and null (b)
(cost, no return).

Statistics: F = sustained maximum (w = 10, k = 5) and the mean capacity.
Each is tested three ways at 5% one-sided: rank above all 19 shadows
(route A); above the 95% point of simulated null (a); above the 95% point
of simulated null (b). Any statistic can be ranked against its shadows;
the mean is included to show it.
N = 100, 200 runs per row. Seed 1010. Runtime about 2 minutes.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib"))
import frontier_null as fn
from ibm import run

rng = np.random.default_rng(1010)
out = []
def say(x):
    print(x, flush=True); out.append(x)

N, R, S, w = 100, 200, 19, 10
for mu in (0.1, 0.001):
    times = [N, 5 * N, 10 * N, 20 * N]
    T = max(times)
    say(f"\n== N={N} mu={mu} (N mu = {N*mu:g}); {R} runs; F with w={w}, k=5")
    cases = [("null (a)", dict()), ("null (b), N c=5", dict(f=0.0, c=5 / N)),
             ("minority: f=0.1, N s=5, N c=5", dict(f=0.1, s=5 / N, c=5 / N)),
             ("minority: f=0.1, N s=20, N c=5", dict(f=0.1, s=20 / N, c=5 / N)),
             ("minority: f=0.1, N s=50, N c=5", dict(f=0.1, s=50 / N, c=5 / N)),
             ("uniform drive, N s=5", dict(f=1.0, s=5 / N))]
    res = {}
    for name, kw in cases:
        mk, mean, zeros = run(N, mu, T, R, rng, S=S, **kw)
        res[name] = {t: dict(F=fn.sustained_from_series(mk, t, w), m=mean[:, :, t], z=zeros[:, t]) for t in times}
    for name, _ in cases:
        say(f"-- {name}")
        for t in times:
            a = res[name][t]; n0 = res["null (a)"][t]; nb = res["null (b), N c=5"][t]
            F, m = a['F'], a['m']
            rankF = (F[:, 0] > F[:, 1:].max(1)).mean(); rankM = (m[:, 0] > m[:, 1:].max(1)).mean()
            qa = (F[:, 0] > np.quantile(n0['F'][:, 0], .95)).mean(); qma = (m[:, 0] > np.quantile(n0['m'][:, 0], .95)).mean()
            qb = (F[:, 0] > np.quantile(nb['F'][:, 0], .95)).mean(); qmb = (m[:, 0] > np.quantile(nb['m'][:, 0], .95)).mean()
            say(f"   t={t//N:2d} N: F {F[:, 0].mean():6.2f}, mean {m[:, 0].mean():6.2f}, share at capacity 0: {a['z'].mean()/N:.2f}, runs with 5+ at 0: {(a['z'] >= 5).mean():.2f} | "
                f"reject, F: shadows {rankF:.2f}, null (a) {qa:.2f}, null (b) {qb:.2f} | mean: shadows {rankM:.2f}, null (a) {qma:.2f}, null (b) {qmb:.2f}")
open("out/check9.txt", "w").write("\n".join(out) + "\n")
