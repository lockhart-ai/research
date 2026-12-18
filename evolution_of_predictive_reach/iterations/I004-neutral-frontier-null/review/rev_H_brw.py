"""Reviewer check H. Case (c). The report says the mean of the maximum
matches v t - (3/(2 theta*)) ln t 'to 0.1 step with no fitted constant' and
that the spread is under 1.2 steps. The theory allows an O(1) constant, and
the pre-registration named Poisson offspring as well as binary splitting;
only binary splitting was run. Here: other m and mu, and Poisson offspring
(conditioned on survival). Seed 4008.
"""
import numpy as np
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(4008)
out = []
def say(s):
    print(s, flush=True); out.append(s)

def speed(mu, m):
    f = lambda th: (np.log(m) + np.log(1 - mu + mu * np.cosh(th))) / th
    r = minimize_scalar(f, bounds=(1e-3, 60), method='bounded')
    return r.fun, r.x

def brw(mu, m, T, R, L, rng, poisson):
    n = np.zeros((R, L), dtype=np.int64); n[:, L // 2] = 1
    M = np.full((R, T + 1), -10 ** 6, dtype=np.int64)
    for t in range(T + 1):
        alive = n.sum(1) > 0
        M[alive, t] = (L - 1 - np.argmax(n[:, ::-1] > 0, axis=1) - L // 2)[alive]
        if t == T:
            break
        kids = rng.poisson(m * n) if poisson else int(m) * n
        up = rng.binomial(kids, mu / 2); dn = rng.binomial(kids - up, (mu / 2) / (1 - mu / 2))
        n = kids - up - dn; n[:, 1:] += up[:, :-1]; n[:, :-1] += dn[:, 1:]
    return M, n.sum(1) > 0

for (mu, m, T, poisson) in [(0.1, 2, 50, False), (0.02, 2, 50, False), (0.3, 3, 34, False), (0.9, 2, 50, False),
                            (0.1, 2, 50, True), (0.1, 1.3, 120, True)]:
    v, th = speed(mu, m)
    M, alive = brw(mu, m, T, 400, 200, rng, poisson)
    M = M[alive]
    s = f"mu={mu} m={m} {'Poisson' if poisson else 'fixed'} offspring (survived {alive.mean():.2f}): v={v:.4f} theta*={th:.3f}; mean M - (v t - 1.5/theta* ln t), sd M at t = "
    for t in (T // 4, T // 2, 3 * T // 4, T):
        s += f"{t}: {M[:, t].mean() - (v*t - 1.5/th*np.log(t)):+.2f}, {M[:, t].std():.2f};  "
    say(s)
open("out/rev_H.txt", "w").write("\n".join(out) + "\n")
