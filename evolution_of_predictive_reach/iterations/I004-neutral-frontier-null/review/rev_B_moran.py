"""Reviewer check B. Overlapping generations (Moran scheme): one birth and
one death per event, N events per generation, variation at birth only.
(i)  Does the many-to-one identity survive? Expected count >= x against
     N P(Y'_n >= x), Y' the line-of-descent walk for the Moran scheme
     (per event: with probability 1/N the line passes through a birth).
(ii) Does the report's fixed-size formula, read with the census N, predict
     the frontier? Or with the coalescent size N/2 (offspring-number
     variance 2 against 1)?
Seed 4002.
"""
import numpy as np
from math import sqrt
from revlib import step_matrix_apply

rng = np.random.default_rng(4002)
out = []
def say(s):
    print(s, flush=True); out.append(s)

def moran(N, mu, G, R, rng, k=5):
    x = np.zeros((R, N), dtype=np.int32); rows = np.arange(R)
    M = np.zeros((R, G + 1), dtype=np.int32); Mk = np.zeros((R, G + 1), dtype=np.int32)
    mean = np.zeros((R, G + 1)); var = np.zeros((R, G + 1)); mn = np.zeros((R, G + 1), dtype=np.int32)
    for g in range(G + 1):
        M[:, g] = x.max(1); Mk[:, g] = np.partition(x, N - k, axis=1)[:, N - k]
        mean[:, g] = x.mean(1); var[:, g] = x.var(1); mn[:, g] = x.min(1)
        if g == G:
            break
        par = rng.integers(0, N, size=(N, R)); dead = rng.integers(0, N, size=(N, R)); u = rng.random((N, R))
        for e in range(N):
            c = x[rows, par[e]]
            ue = u[e]
            c = c + (ue < mu / 2) - ((ue >= mu / 2) & (ue < mu) & (c >= 1))
            x[rows, dead[e]] = c
    return M, Mk, mean, var, mn, x

for (N, mu, GN, R) in [(100, 0.1, 50, 400), (300, 0.1, 15, 200)]:
    G = GN * N; th = N * mu; L = int(4.6 * sqrt(mu * G) + 9 * sqrt(th) + 25)
    M, Mk, mean, var, mn, x = moran(N, mu, G, R, rng)
    # line-of-descent law per generation: ((1 - 1/N) I + K / N)^N
    I = np.eye(L)
    K = np.vstack([step_matrix_apply(I[i:i + 1].copy(), {1: mu / 2, -1: mu / 2})[0] for i in range(L)])
    Kg = np.linalg.matrix_power((1 - 1 / N) * I + K / N, N)
    p = np.zeros(L); p[0] = 1; xs = np.arange(L); laws = {}
    times = [G // 5, G // 2, G]
    for g in range(G + 1):
        if g in times:
            laws[g] = p.copy()
        p = p @ Kg
    say(f"\n== Moran N={N} mu={mu} (N mu={th:g}) R={R}")
    cnt = (x[:, :, None] >= xs[None, None, :60]).sum(1)           # (R, 60) at G
    pred = N * laws[G][::-1].cumsum()[::-1][:60]
    se = cnt.std(0, ddof=1) / sqrt(R); sel = (pred > 0.05) & (se > 0) & (xs[:60] >= 1)
    zsc = (cnt.mean(0)[sel] - pred[sel]) / se[sel]
    say(f" identity at t={G} generations: max |z| over {sel.sum()} levels = {np.abs(zsc).max():.2f}, mean z = {zsc.mean():+.2f}")
    late = slice(G // 2, G + 1)
    say(f" cloud variance, mean over the second half: {var[:, late].mean():.2f}; mu (N-1) = {mu*(N-1):.2f}; mu N / 2 = {mu*N/2:.2f}")
    for g in times:
        EY = laws[g] @ xs; VY = laws[g] @ xs ** 2 - EY ** 2
        say(f" t={g} (t/N={g/N:g}): E[Y']={EY:.2f}; population mean {mean[:, g].mean():.2f} +- {mean[:, g].std(ddof=1)/sqrt(R):.2f}; "
            f"M mean {M[:, g].mean():.2f} +- {M[:, g].std(ddof=1)/sqrt(R):.2f}; formula with census N: {EY+1.9*sqrt(th):.2f}; with N/2: {EY+1.9*sqrt(th/2):.2f}; "
            f"implied h (census N) {(M[:, g].mean()-EY)/sqrt(th):.2f}; sd {M[:, g].std(ddof=1):.2f} (formula census N {sqrt(VY+0.5*th):.2f}); "
            f"capacity 0 present in {(mn[:, g]==0).mean():.2f}")
open("out/rev_B.txt", "w").write("\n".join(out) + "\n")
