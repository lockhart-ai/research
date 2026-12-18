"""R4. Nonlinear, mass-conserving simulations with non-negative stocks, away from small fluctuations.

Part A (aimed at Results 1 and 2).  A passive chain whose consumers take a SATURATING share
(uptake Vm U/(Kh + U), Vm <= Kh so uptake never exceeds the stock), fed by a hidden two-state
signal times log-normal noise (feed coefficient of variation about 0.6; not autoregressive, not
Gaussian).  By-product kappa x uptake arrives one step later times log-normal conversion noise
of 2 per cent.  Nothing is linearised and nothing can go negative.
  - exact information available about the next stock: A_j = h(next stock) - E[ln(kappa H)] -
    h(unit log-normal), because given the chain's state the next stock is a constant plus a
    known multiple of the noise (h from a 400-bin histogram, tested on a Gaussian);
  - held and valued: out-of-sample share of the next stock's variance forecast from the last k
    values of the own record, by a linear reader and by a cubic-polynomial reader (the latter is
    the "nonlinear forecast" the theorist did not try).
  Could contradict the report: a one-symbol share well below one at one-step lead; relative
  variance not falling; a nonlinear reader gaining much over a linear one deep in the chain.

Part B (aimed at Result 3 and the exclusion).  The theorist's own mass-action chain (effort
Ebar + g (forecast - mean)/mean, clipped at zero; a = 0.5, e = 0.3, r0 = 0.9, kappa = 0.5,
conversion noise 2 per cent of mean flux), but the forecasters at every position hold only the
last k values of their own stock, with weights found self-consistently by regression in the
running chain.  Reported per position: relative variance, fraction of steps with effort at zero,
share of the own record's forecastable variance captured by 1, 2 and 4 symbols (linear readers,
window of 12 as the whole), and the value BY MATCHED REMOVAL of a lone reader's forecast with 1,
2 and 4 symbols (theorist's method: mean of modulation x stock x catch factor, minus the same
with the forecast shifted by half the run).
  Could contradict the reviewer's linear result R3(c): the one-symbol share might stay near one.
"""
import numpy as np, itertools
np.set_printoptions(linewidth=170, precision=4, suppress=True)

def h_hist(x, bins=400):
    c, edges = np.histogram(x, bins=bins); w = edges[1] - edges[0]; p = c[c > 0] / c.sum()
    return -(p * np.log(p)).sum() + np.log(w) + (np.count_nonzero(c) - 1) / (2 * len(x))

def lagmat(y, k):
    """rows t: (y_{t-1},...,y_{t-k}), target y_t"""
    T = len(y)
    return np.column_stack([y[k - i - 1:T - i - 1] for i in range(k)]), y[k:]

def poly_features(X, deg):
    k = X.shape[1]; cols = [np.ones(len(X))]
    for d in range(1, deg + 1):
        for idx in itertools.combinations_with_replacement(range(k), d):
            cols.append(np.prod(X[:, idx], axis=1))
    return np.column_stack(cols)

def oos_r2(y, k, deg):
    X, t = lagmat(y, k); m, s = X.mean(), X.std(); X = (X - m) / s
    P = poly_features(X, deg); n = len(t) // 2
    w = np.linalg.lstsq(P[:n], t[:n], rcond=None)[0]
    res = t[n:] - P[n:] @ w
    return 1 - res.var() / t[n:].var()

print("== estimator test: entropy of a unit Gaussian by histogram", end=" ")
rng = np.random.default_rng(0); print(f"{h_hist(rng.normal(size=300_000)):.4f} (exact {0.5*np.log(2*np.pi*np.e):.4f})")

# ---------------- Part A ------------------------------------------------------
print("\n== Part A: passive chain with saturating uptake, hidden two-state feed, large fluctuations")
T, J, r0, kap, sc = 300_000, 6, 0.9, 0.5, 0.02
rng = np.random.default_rng(20261218)
s = np.empty(T); s[0] = 1.0; flips = rng.random(T) < 0.05
for t in range(1, T): s[t] = -s[t-1] if flips[t] else s[t-1]
feed = (1 + 0.5 * s) * np.exp(rng.normal(0, 0.3, T) - 0.045)
print(f"   feed: mean {feed.mean():.3f}, coefficient of variation {feed.std()/feed.mean():.3f}, lag-1 correlation {np.corrcoef(feed[:-1],feed[1:])[0,1]:.3f}")
Fin, B = feed, 5000
print("   j  mean supply  cv^2 of stock  uptake/supply  share of steps above half-saturation |  A exact (nats)  |  share of next stock's variance forecast out of sample, by window k")
print("                                                                                                        |  linear k=1  k=2  k=3  k=6 |  cubic k=1  k=2  k=3  k=4")
for j in range(J):
    Fbar = Fin.mean(); Kh = 2.0 * Fbar; Vm = 0.9 * Kh
    U = np.empty(T); H = np.empty(T); x = Fbar
    for t in range(T):
        u = r0 * x + Fin[t]; h = Vm * u / (Kh + u); U[t] = u; H[t] = h; x = u - h
    assert U.min() >= 0 and (U - H).min() >= 0
    y = U[B:]
    lin = [oos_r2(y, k, 1) for k in (1, 2, 3, 6)]; cub = [oos_r2(y, k, 3) for k in (1, 2, 3, 4)]
    if j == 0: Aex = np.nan
    else: Aex = h_hist(U[B:]) - np.mean(np.log(kap * Hprev[B - 1:-1])) - (-sc * sc / 2 + 0.5 * np.log(2 * np.pi * np.e * sc * sc))
    print(f"   {j+1}  {Fbar:10.5f}  {y.var()/y.mean()**2:12.4f}  {H[B:].mean()/Fbar:12.4f}  {np.mean(y > Kh):20.3f}               |  {Aex:8.3f}        |  "
          + "  ".join(f"{v:.4f}" for v in lin) + " |  " + "  ".join(f"{v:.4f}" for v in cub), flush=True)
    Hprev = H
    eta = np.exp(rng.normal(0, sc, T) - sc * sc / 2)
    Fin = np.concatenate([[kap * H[0]], kap * H[:-1]]) * eta

# ---------------- Part B ------------------------------------------------------
print("\n== Part B: the theorist's mass-action chain with forecasters confined to k symbols of their own stock")
a, e, r0, kap, J, NU = 0.5, 0.3, 0.9, 0.5, 6, 0.02
Ebar = -np.log(1 - e); c0 = r0 * (1 - e); gam_ = kap * e / (1 - c0)

def stage(Fin, g, b, Uref):
    T = len(Fin); k = len(b); U = np.empty(T); H = np.empty(T); E = np.empty(T)
    x = Uref * (1 - e); hist = [Uref] * max(k, 1)
    for t in range(T):
        u = r0 * x + Fin[t]
        p = 0.0
        for i in range(k): p += b[i] * (hist[i] - Uref)
        ee = Ebar + g * p / Uref
        if ee < 0: ee = 0.0
        h = u * (1 - np.exp(-ee)); U[t] = u; H[t] = h; E[t] = ee; x = u - h
        if k: hist = [u] + hist[:-1]
    return U, H, E

def fit(y, k):
    X, t = lagmat(y - y.mean(), k); w = np.linalg.lstsq(X, t, rcond=None)[0]; return w, X @ w

def run_chain(s, g, k, seed, T=300_000, Tset=60_000):
    rng = np.random.default_rng(seed)
    eps = rng.normal(0, s, T); F1 = np.empty(T); F1[0] = 1.0
    for t in range(1, T): F1[t] = max(0.0, 1.0 + a * (F1[t-1] - 1.0) + eps[t])
    Fin, rows = F1, []
    for j in range(J):
        Uref = Fin.mean() / (1 - c0); b = np.zeros(k)
        for it in range(10):                       # self-consistent weights and reference mean, damped
            U, H, E = stage(Fin[:Tset], g, b, Uref)
            bn, _ = fit(U[2000:], k) if k else (np.zeros(0), None)
            b = 0.5 * b + 0.5 * bn; Uref = 0.5 * Uref + 0.5 * U[2000:].mean()
        U, H, E = stage(Fin, g, b, Uref)
        y = U[5000:]; yc = y - y.mean(); Ecut = E[5000:]
        phiE = np.where(Ecut > 1e-9, (1 - np.exp(-Ecut)) / np.maximum(Ecut, 1e-9), 1.0)
        w12, f12 = fit(y, 12); full = f12.var()
        sh, val = [], []
        for kk in (1, 2, 4):
            w, fk = fit(y, kk); sh.append(fk.var() / full)
            uu = y[kk:]; ph = phiE[kk:]
            gain = np.mean(fk / Uref * uu * ph) - np.mean(np.roll(fk, len(fk) // 2) / Uref * uu * ph)
            val.append(gain / y.mean())
        rows.append((Fin.mean(), y.var() / y.mean() ** 2, np.mean(Ecut <= 0), np.corrcoef(y[:-1], y[1:])[0, 1], full / y.var(), sh, val, b.copy()))
        Fnext = np.concatenate([[kap * H[0]], kap * H[:-1]])
        Fin = np.maximum(0.0, Fnext + NU * gam_ ** (j + 1) * rng.normal(0, 1, T))
    return rows

for (s, g, k) in [(0.03, 0.0, 0), (0.03, 1.0, 1), (0.03, 1.0, 2), (0.10, 0.0, 0), (0.10, 1.0, 1), (0.10, 1.0, 2), (0.10, 2.0, 1)]:
    label = "constant-fraction chain (baseline)" if g == 0 else f"forecasters with k={k} symbol(s), activity g={g:.0f}"
    print(f"\n   feed innovation sd {s} (feed cv {s/np.sqrt(1-a*a):.3f}); {label}")
    print("    j  mean supply  cv^2 x1e4  effort=0  lag-1 corr  own record forecasts | share in 1 / 2 / 4 symbols | value by matched removal per unit mean stock, 1 / 2 / 4 symbols (ratio 4:1) | crowd's weights")
    for j, (ms, cv2, z0, rho, fr, sh, val, b) in enumerate(run_chain(s, g, k, 20261218)):
        print(f"    {j+1}  {ms:10.5f}  {cv2*1e4:9.2f}  {z0:8.4f}  {rho:+9.3f}  {fr:12.3f}        |  {sh[0]:.3f} / {sh[1]:.3f} / {sh[2]:.3f}  |"
              f"  {val[0]:.3e} / {val[1]:.3e} / {val[2]:.3e}  ({val[2]/val[0] if abs(val[0])>1e-12 else np.nan:7.2f}) | {b}", flush=True)
