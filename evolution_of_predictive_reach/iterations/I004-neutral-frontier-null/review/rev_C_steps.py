"""Reviewer check C. Steps larger than one and unequal up and down rates
(the theory note, section 8, says these are 'not treated' but that 'unequal
rates only add a drift to Y_t'). Wright-Fisher, reviewer's simulator.
(i)   Many-to-one identity and the tail bound with a general step kernel
      (identity compared at levels holding 3% to 97% of the population; a
      first version that included rare tail levels gave meaningless z-scores
      because the sample standard error there rests on one or two runs).
(ii)  Does F = Y_t + 1.9 sqrt(N * step variance per birth) hold when the
      step variance replaces mu?
(iii) Under upward-biased variation and no advantage: growth exponent of the
      frontier and McShea's minimum test.
Seed 4003.
"""
import numpy as np
from math import sqrt
from revlib import wf_counts, walk_law, tail, sustained

rng = np.random.default_rng(4003)
out = []
def say(s):
    print(s, flush=True); out.append(s)

N, mu, R = 500, 0.1, 200
T = 10 * N
kerns = {
    "steps of 1 and 2, symmetric": {1: mu / 4, -1: mu / 4, 2: mu / 4, -2: mu / 4},
    "steps of 1, up 60% / down 40%": {1: 0.6 * mu, -1: 0.4 * mu},
    "steps of 1, up 40% / down 60%": {1: 0.4 * mu, -1: 0.6 * mu},
    "rare large jumps (+-5 at mu/10) plus +-1": {1: 0.45 * mu, -1: 0.45 * mu, 5: 0.05 * mu, -5: 0.05 * mu},
}
for name, kern in kerns.items():
    drift = sum(d * p for d, p in kern.items()); v2 = sum(d * d * p for d, p in kern.items()) - drift ** 2
    L = int(max(0, drift) * T + 5 * sqrt(v2 * T) + 9 * sqrt(N * v2) + 40)
    times = [N // 5, N, 5 * N, 10 * N]
    top, bot, mean, fin = wf_counts(N, kern, T, R, L, rng, ks=(1, 5), keep_final_at=times)
    ex = walk_law(kern, T, L, times + [t - 10 for t in times])
    xs = np.arange(L)
    say(f"\n== {name}: N={N}, variation rate {mu}, drift per birth {drift:+.3f}, step variance per birth {v2:.3f}")
    worst = 0.0; nlev = 0; viol = 0; ncell = 0
    for t in times:
        cnt = fin[t][:, ::-1].cumsum(1)[:, ::-1]; pred = N * tail(ex[t]); se = cnt.std(0, ddof=1) / sqrt(R)
        sel = (pred > 0.03 * N) & (pred < 0.97 * N) & (se > 0)   # mid-range only: in the tails the count is 0 in almost every run and the sample s.e. is not usable
        z = (cnt.mean(0)[sel] - pred[sel]) / se[sel]; worst = max(worst, np.abs(z).max()); nlev += sel.sum()
        F = sustained(top[5], t, 10); bound = np.minimum(1.0, N / 5 * tail(ex[t - 10]))
        for x in range(1, L):
            emp = (F >= x).mean()
            if emp == 0:
                break
            ncell += 1
            if emp - bound[x] > 3 * sqrt(max(emp * (1 - emp), 1e-12) / R):
                viol += 1
    say(f" identity E[count >= x] = N P(Y_t >= x): max |z| = {worst:.2f} over {nlev} (t, x) cells; tail bound (w=10, k=5): {viol} violations in {ncell} cells")
    for t in times:
        EY = ex[t] @ xs; VY = ex[t] @ xs ** 2 - EY ** 2
        M = top[1][:, t]; F = sustained(top[5], t, 10)
        say(f" t={t} (t/N={t/N:g}): E[Y]={EY:.2f}; M mean {M.mean():.2f} +- {M.std(ddof=1)/sqrt(R):.2f}, sd {M.std(ddof=1):.2f}; "
            f"E[Y]+1.9 sqrt(N v2) = {EY+1.9*sqrt(N*v2):.2f}; implied h = {(M.mean()-EY)/sqrt(N*v2):.2f}; sd formula {sqrt(VY+0.5*N*v2):.2f}; "
            f"F(w=10,k=5) mean {F.mean():.2f}; minimum > 0 in {(bot[1][:, t] > 0).mean():.2f} of runs")
    f1 = np.maximum(sustained(top[5], N, 10), 0.5); f2 = np.maximum(sustained(top[5], 10 * N, 10), 0.5)
    e = np.log(f2 / f1) / np.log(10.0)
    say(f" log-log slope of F between t=N and 10N under this null: median {np.median(e):.2f}, 5% {np.quantile(e,.05):.2f}, 95% {np.quantile(e,.95):.2f}")
open("out/rev_C.txt", "w").write("\n".join(out) + "\n")
