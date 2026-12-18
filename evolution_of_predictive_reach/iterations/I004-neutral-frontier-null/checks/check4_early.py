"""Check 4. Result R4 (theory section 4.3): case (a) at t << N. The maximum
sits just below the first-moment level x1(t) = max{x : N P(Y_t >= x) >= 1},
and x1 is close to sqrt(2 mu t ln N) only when steps are frequent. Also the
crossover to the t >> N law near t ~ N. Seed 1004. Runtime about 30 s.
"""
import numpy as np
from common import simulate_wf, walk_dist, tail, sustained

rng = np.random.default_rng(1004)
out = []
def say(s):
    print(s, flush=True); out.append(s)

say("N mu t | median M  mean M  sd M | x1(t)  sqrt(2 mu t ln N) | F(w=10,k=5) mean | level with (N/5) P(Y_(t-10) >= x) >= 1")
for (N, mu, T, R) in [(10**4, 0.1, 300, 300), (10**6, 0.1, 300, 300), (10**6, 0.5, 300, 300), (10**5, 0.01, 1000, 300)]:
    L = int(np.sqrt(2 * mu * T * np.log(N)) * 1.6 + 15)
    o = simulate_wf(N, mu, T, R, L, ks=(1, 5), rng=rng)
    times = [T // 30, T // 10, T // 3, T]
    ex = walk_dist(mu, T, L, times=times + [max(0, t - 10) for t in times])
    for t in times:
        M = o['top'][0][:, t]
        x1 = np.max(np.nonzero(N * tail(ex[t]) >= 1)[0])
        F = sustained(o['top'][1], t, 10)
        xF = np.max(np.nonzero(N / 5 * tail(ex[max(0, t - 10)]) >= 1)[0])
        say(f"{N:g} {mu} {t} | {np.median(M):.0f} {M.mean():.2f} {M.std():.2f} | {x1} {np.sqrt(2*mu*t*np.log(N)):.1f} | {F.mean():.2f} | {xF}")

say("\nCrossover, N=1000 mu=0.1: t/N, mean M, x1(t), E[Y_t] + 1.9 sqrt(N mu)")
N, mu, T, R = 1000, 0.1, 5000, 200
L = 160
o = simulate_wf(N, mu, T, R, L, ks=(1,), rng=rng)
times = [10, 30, 100, 300, 1000, 2000, 5000]
ex = walk_dist(mu, T, L, times=times)
xs = np.arange(L)
for t in times:
    x1 = np.max(np.nonzero(N * tail(ex[t]) >= 1)[0])
    say(f" {t/N:g}  {o['top'][0][:, t].mean():.2f}  {x1}  {ex[t] @ xs + 1.9*np.sqrt(N*mu):.2f}")
open("out/check4.txt", "w").write("\n".join(out) + "\n")
