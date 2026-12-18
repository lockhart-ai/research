"""Reviewer check R1 (I003): the whitening result (theory 3a, 3b) outside the Gaussian case.

(0) Result 3a for full-information consumers by direct simulation (the theorist's check (a) compares
    two evaluations of Var(p) and does not test the covariance): Cov(x_t, p_t)/Var(p_t) against 1 - g.
(a) Readers of k symbols of the record, linear dynamics, innovations that are iid but NOT Gaussian
    (centred exponential, uniform, two-point). Claim tested: the residual is still independent of the
    k symbols its maker held, not merely uncorrelated (the interleaved-chain argument in review.md).
    Statistics: linear and three nonlinear correlations at lags 1..k and at lag k+1.
(b) A feed that is not a linear autoregression: a hidden two-state (telegraph) signal plus white noise.
    The makers use the best LINEAR forecast from k symbols at g = 1 (self-consistent weights found by
    damped iteration on simulated regressions). Claim tested: the residual is linearly unpredictable
    from the k held symbols, but a NONLINEAR reader of the same k symbols still predicts it.
One process, fixed seeds."""
import numpy as np
from scipy.signal import lfilter

rng = np.random.default_rng(20261218)

# ---------- (0) ----------
print("(0) full-information consumers, simulated: Cov(x,p)/Var(p) against 1-g")
n = 400000
for a, r, g in ((0.5, 0.9, 0.5), (0.5, 0.9, 1.0), (0.9, 0.9, 1.7), (0.3, 0.6, 0.8)):
    eps = rng.standard_normal(n)
    f = lfilter([1.0], [1.0, -a], eps)                       # f_t = a f_{t-1} + eps_t
    c = r * (1 - g)
    w = r * eps + a * f                                      # p_{t+1} = c p_t + w_t
    p = np.concatenate(([0.0], lfilter([1.0], [1.0, -c], w)[:-1]))
    x = (1 - g) * p + eps
    p, x = p[2000:], x[2000:]
    ratio = np.cov(x, p)[0, 1] / p.var()
    se = np.sqrt(1.0 / (len(p) * p.var()))                   # s.e. of the slope of eps on p
    print(f"   a={a} r={r} g={g}: {ratio:+.4f} against {1-g:+.4f} (s.e. about {se:.4f})")

# ---------- (a) ----------
def innov(kind, n):
    if kind == 'gaussian':    return rng.standard_normal(n)
    if kind == 'exponential': return rng.exponential(1.0, n) - 1.0            # skewed, unit variance
    if kind == 'uniform':     return rng.uniform(-np.sqrt(3), np.sqrt(3), n)  # bounded, unit variance
    if kind == 'two-point':   return rng.choice([-1.0, 1.0], n)               # bounded, discrete

def dep_stats(x, lags):
    z = (x - x.mean()) / x.std(); L = max(lags) + 1; t = z[L:]
    rows = []
    for j in lags:
        l = z[L - j:len(z) - j]
        rows.append((j, np.mean(t * l), np.corrcoef(t, l * l)[0, 1], np.corrcoef(t * t, l)[0, 1],
                     np.corrcoef(t * t, l * l)[0, 1]))
    return rows, 1 / np.sqrt(len(t))

print("\n(a) k-symbol readers, linear dynamics, iid non-Gaussian innovations; a = 0.8, k = 2 (so a^3 = 0.512)")
print("    columns: lag j; corr(x_t, x_t-j); corr(x_t, x_t-j^2); corr(x_t^2, x_t-j); corr(x_t^2, x_t-j^2)")
a, k, n = 0.8, 2, 400000
worst = 0.0
for kind in ('gaussian', 'exponential', 'uniform', 'two-point'):
    eps = innov(kind, n)
    f = lfilter([1.0], [1.0, -a], eps)
    x = lfilter([1.0], np.concatenate(([1.0], a ** np.arange(1, k + 1))), f)[2000:]   # equilibrium weights b_j = a^j
    rows, se = dep_stats(x, (1, 2, 3))
    print(f"   {kind:<12} (s.e. about {se:.4f})")
    for j, c1, c2, c3, c4 in rows:
        tag = "held by maker" if j <= k else "lag k+1"
        print(f"      j={j} ({tag}): {c1:+.4f}  {c2:+.4f}  {c3:+.4f}  {c4:+.4f}")
        if j <= k: worst = max(worst, abs(c1) / se, abs(c2) / se, abs(c3) / se, abs(c4) / se)
print(f"   largest |statistic| at held lags, in white-noise standard errors: {worst:.2f}")

# ---------- (b) ----------
print("\n(b) telegraph feed (hidden two-state signal + white noise), linear k-symbol makers at g = 1")
def equilibrium(F, r, k, iters=80, damp=0.3):
    beta = np.zeros(k)
    for _ in range(iters):
        b = beta.copy(); b[0] -= r                            # x_t = F_t - sum_j b_j x_{t-j}
        x = lfilter([1.0], np.concatenate(([1.0], b)), F)
        u = F[1:] + r * x[:-1]                                # u_t = r x_{t-1} + F_t, for t >= 1
        X = np.column_stack([x[k - j:len(x) - j] for j in range(1, k + 1)])   # x_{t-1..t-k}, t >= k
        y = u[k - 1:]
        new = np.linalg.lstsq(X, y, rcond=None)[0]
        beta = (1 - damp) * beta + damp * new
    b = beta.copy(); b[0] -= r
    return beta, lfilter([1.0], np.concatenate(([1.0], b)), F)

def feats(x, k, nonlinear):
    cols = [x[k - j:len(x) - j] for j in range(1, k + 1)]
    out = list(cols)
    if nonlinear:
        s = x.std()
        for c in cols:
            out += [c ** 3, np.tanh(c / s), np.tanh(2 * c / s), np.sign(c) * c * c]
        if k >= 2: out += [cols[0] * cols[1], np.tanh((cols[0] + cols[1]) / s)]
    return np.column_stack(out + [np.ones(len(cols[0]))])

n = 600000
for amp, sd_noise, pflip, r, k in ((1.0, 0.5, 0.05, 0.6, 1), (1.0, 0.5, 0.05, 0.6, 2), (1.0, 1.0, 0.05, 0.6, 2), (1.0, 0.5, 0.05, 0.0, 2)):
    flips = rng.random(n) < pflip
    s = np.where(np.cumsum(flips) % 2 == 0, 1.0, -1.0)
    F = amp * s + sd_noise * rng.standard_normal(n)
    beta, x = equilibrium(F, r, k)
    x = x[5000:]
    y = x[k:]; h = len(y) // 2
    res = {}
    for nl in (False, True):
        Z = feats(x, k, nl)
        w = np.linalg.lstsq(Z[:h], y[:h], rcond=None)[0]     # fit on the first half
        pred = Z[h:] @ w                                     # score on the second half
        res[nl] = 1 - np.mean((y[h:] - pred) ** 2) / np.var(y[h:])
    lin = [np.corrcoef(y, x[k - j:len(x) - j])[0, 1] for j in range(1, k + 1)]
    print(f"   signal +-{amp}, noise sd {sd_noise}, flip prob {pflip}, r={r}, k={k}: linear weights {np.round(beta, 4)};"
          f" corr(x_t, held symbols) = {np.round(lin, 4)};")
    print(f"      out-of-sample R^2 of x_t on the SAME k symbols: linear features {res[False]:+.5f}; nonlinear features {res[True]:+.5f}"
          f"  (scored on {len(y)-h} steps not used for fitting)")
print("R1 DONE")
