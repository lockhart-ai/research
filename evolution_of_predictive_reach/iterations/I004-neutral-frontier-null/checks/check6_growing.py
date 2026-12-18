"""Check 6. Case (c), growing population (theory section 6).
(i)  Branching random walk, every individual leaves m = 2 offspring, each
     stepping with probability mu: the maximum advances as
     v t - (3 / (2 theta*)) ln t + O(1), with v = min_theta (ln m + Lambda(theta)) / theta,
     Lambda(theta) = ln(1 - mu + mu cosh(theta)) (published result; here only checked).
(ii) First-moment identity E[count >= x] = m^t P(Y_t >= x).
(iii) Growth to a ceiling K, then fixed size: the head start from growth
     against the later cloud.
(iv) added after review: Poisson offspring.
Seed 1006. Runtime about 30 s.
"""
import numpy as np
from scipy.optimize import minimize_scalar
from common import simulate_wf, walk_dist, tail, mutate_probs

rng = np.random.default_rng(1006)
out = []
def say(s):
    print(s, flush=True); out.append(s)

def brw_speed(mu, m=2.0):
    f = lambda th: (np.log(m) + np.log(1 - mu + mu * np.cosh(th))) / th
    r = minimize_scalar(f, bounds=(1e-3, 40), method='bounded')
    return r.fun, r.x

def brw(mu, T, R, L, rng):
    """Binary branching each generation; counts per class; no lower bound."""
    n = np.zeros((R, L), dtype=np.int64); n[:, L // 2] = 1
    M = np.zeros((R, T + 1), dtype=np.int64)
    for t in range(T + 1):
        rc = np.cumsum(n[:, ::-1], axis=1)
        M[:, t] = L - 1 - np.argmax(rc >= 1, axis=1) - L // 2
        if t == T:
            break
        kids = 2 * n
        up = rng.binomial(kids, mu / 2)
        dn = rng.binomial(kids - up, (mu / 2) / (1 - mu / 2))
        n = kids - up - dn
        n[:, 1:] += up[:, :-1]; n[:, :-1] += dn[:, 1:]
    return M, n

for mu in (0.1, 0.5):
    v, th = brw_speed(mu)
    T, R, L = 55, 300, 160
    M, n = brw(mu, T, R, L, rng)
    say(f"mu={mu}: v={v:.4f}, theta*={th:.3f}, sqrt(2 mu ln 2)={np.sqrt(2*mu*np.log(2)):.4f}, 3/(2 theta*)={1.5/th:.3f}")
    for t in (10, 20, 30, 40, 55):
        say(f"   t={t}: median M={np.median(M[:, t]):.1f} mean={M[:, t].mean():.2f} sd={M[:, t].std():.2f};  v t={v*t:.2f};  v t - (3/(2 theta*)) ln t={v*t-1.5/th*np.log(t):.2f}")
    # slope between t=30 and 55 with and without the log term
    d = M[:, 55].mean() - M[:, 30].mean()
    say(f"   advance from t=30 to 55: {d:.2f}; v*25={v*25:.2f}; with log correction {v*25 - 1.5/th*np.log(55/30):.2f}")
    # first-moment identity at t=20
    M20, n20 = brw(mu, 20, 2000, 80, rng)
    p = np.zeros((1, 80)); p[0, 40] = 1
    for _ in range(20):
        p = mutate_probs(p, mu, reflect=False)
    pred = 2.0 ** 20 * tail(p[0]); c20 = n20[:, ::-1].cumsum(1)[:, ::-1]
    cnt = c20.mean(0); se = c20.std(0, ddof=1) / np.sqrt(c20.shape[0])
    sel = (pred > 5) & (pred < 2.0 ** 20 - 5) & (se > 0)   # rare-event levels have unreliable s.e.
    z = (cnt[sel] - pred[sel]) / se[sel]
    say(f"   identity at t=20: mean count(>=x) against 2^t P(Y_t>=x) over {sel.sum()} levels: max |z| = {np.abs(z).max():.2f}, "
        f"max rel. dev. where the predicted count >= 100: {np.abs(cnt[pred >= 100]/pred[pred >= 100]-1).max():.4f}")

say("\nGrowth to ceiling K then fixed size (mu=0.1): mean M at times after the start; compared with fixed size N=K from the start")
mu = 0.1
for K in (1000, 100000):
    R, L, T = 200, 140, 3000
    # growth phase: doubling until K
    n = np.zeros((R, L), dtype=np.int64); n[:, 0] = 1
    Mg = np.zeros((R, T + 1)); size = 1
    for t in range(T + 1):
        rc = np.cumsum(n[:, ::-1], axis=1); Mg[:, t] = L - 1 - np.argmax(rc >= 1, axis=1)
        if t == T: break
        size = min(2 * size, K)
        p = n / n.sum(1, keepdims=True)
        n = rng.multinomial(size, mutate_probs(p, mu))   # numbers double until K, then stay at K
    o = simulate_wf(K, mu, T, R, L, ks=(1,), rng=rng)
    tg = int(np.ceil(np.log2(K)))
    for t in (tg, 3 * tg, 100, 300, 1000, 3000):
        say(f"   K={K} t={t}: grown {Mg[:, t].mean():.2f}   fixed-from-start {o['top'][0][:, t].mean():.2f}")
# added after review: Poisson offspring (pre-registered, not run in the first pass), conditioned on survival
say("\nPoisson offspring, start from one individual, runs that survive: mean M minus (v t - (3/(2 theta*)) ln t), and s.d.")
def brw_poisson(mu, m, T, R, L, rng):
    n = np.zeros((R, L), dtype=np.int64); n[:, L // 2] = 1
    M = np.zeros((R, T + 1))
    for t in range(T + 1):
        rc = np.cumsum(n[:, ::-1], axis=1)
        M[:, t] = L - 1 - np.argmax(rc >= 1, axis=1) - L // 2
        if t == T:
            break
        kids = np.where(n < 10**9, rng.poisson(m * np.minimum(n, 10**9)), np.rint(m * n + np.sqrt(m * n) * rng.standard_normal(n.shape)).astype(np.int64))
        up = rng.binomial(kids, mu / 2); dn = rng.binomial(kids - up, (mu / 2) / (1 - mu / 2))
        n = kids - up - dn
        n[:, 1:] += up[:, :-1]; n[:, :-1] += dn[:, 1:]
    alive = n.sum(1) > 0
    return M[alive], alive.mean()
for (mu, m, T) in [(0.1, 2.0, 45), (0.5, 2.0, 45), (0.1, 1.3, 100)]:
    v, th = brw_speed(mu, m)
    M, surv = brw_poisson(mu, m, T, 600, 2 * T + 20, rng)
    say(f"mu={mu} m={m}: v={v:.4f}, theta*={th:.3f}; survived {surv:.2f}; " +
        "; ".join(f"t={t}: {M[:, t].mean() - (v*t - 1.5/th*np.log(t)):+.2f} (s.d. {M[:, t].std():.2f})" for t in (T // 3, 2 * T // 3, T)))
open("out/check6.txt", "w").write("\n".join(out) + "\n")
