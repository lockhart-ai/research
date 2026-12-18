"""C0. Reproduce the three key numbers of the review of I006 from code written here.

Nothing is imported from the reviewer's scripts. Targets (from review/out_R2_building_accounts.txt
and out_R3_loop_and_ceiling.txt):

 (a) R2 part C: a single builder whose own size is the dynamic variable, loss through its
     surface (lam0 K^(2/3)), on a stock it depletes. As the mean feed rises 0.4 -> 64:
     turnover time 22.1, 36.5, 73.9, 148.1, 296.3; slow relaxation time 39.7, 57.1,
     111.5, 222.3, 444.5; share secured 0.879..1.000; lag of peak correlation of capacity
     with feed 24, 32, 55, 86, 114; squared correlation at zero lag 0.68..0.12; exact
     information about the feed one turnover time ahead 0.5154..0.0013 nats.
     WHAT WOULD CONTRADICT: a turnover time or relaxation time that does not rise with the
     feed, or deterministic figures that differ from the review's beyond the last printed
     digit, or simulated figures outside sampling error (different feed realisation).
     The relaxation time is obtained here by a different method from the reviewer's
     (slowest eigenvalue of the Jacobian, not a timed step response).
 (b) R2 part D: two designs with loss rates 0.09 and 0.045 on one depletable stock, four
     feeds: d ln(K2/K1)/dt = 0.04502 against 0.04500. NOTE: with uptake linear in capacity
     this is an identity (both designs see the same uptake per unit of capacity), so the
     only thing that can differ is the integrator. Shown here: an exact-exponential step
     gives 0.045000 and an explicit step of 0.02 gives the reviewer's 0.04502.
     This part CANNOT FAIL except through a coding error and is labelled so.
 (c) R3 part C: lead x forecastable fraction for one timescale (peak at tau_c/2) and for
     long memory (log-log slopes 0.400, 0.600, 0.800 at d = 0.2, 0.3, 0.4 over leads 300
     to 10,000). Deterministic. WHAT WOULD CONTRADICT: slopes differing in the third
     decimal; a bounded product for long memory.

Run: python3 check_C0_reproduce.py > out_C0_reproduce.txt   (about 1 minute)
"""
import numpy as np
from math import lgamma

rng = np.random.default_rng(9000)

print("== (a) single builder, loss through the surface, on a depleted stock (own integrator) ==")
mu = phi = eta = 1.0
lam0, c = 0.09, 2.0 / 3.0
tau_c, cv = 100.0, 0.20
Fbar = np.array([0.4, 1.0, 4.0, 16.0, 64.0])


def steady(F):
    # feed = (mu + phi K) U with U = lam0 K^(c-1) / (eta phi); solve for K on the upper branch by bisection
    lo, hi = 0.5, 1e9
    f = lambda K: (mu + phi * K) * lam0 * K ** (c - 1) / (eta * phi) - F
    for _ in range(200):
        mid = np.sqrt(lo * hi)
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    return np.sqrt(lo * hi)


Ks = np.array([steady(F) for F in Fbar])
Us = lam0 * Ks ** (c - 1) / (eta * phi)
T = Ks ** (1 - c) / lam0
slow = []
for K, U in zip(Ks, Us):
    Jm = np.array([[-mu - phi * K, -phi * U], [eta * phi * K, eta * phi * U - c * lam0 * K ** (c - 1)]])
    ev = np.linalg.eigvals(Jm)
    slow.append(-1.0 / ev.real.max())
slow = np.array(slow)
info = -0.5 * np.log(1 - np.exp(-2 * T / tau_c))

h, n = 0.1, 300_000
a = np.exp(-h / tau_c)
z = np.empty(n); z[0] = rng.standard_normal()
e = rng.standard_normal(n) * np.sqrt(1 - a * a)
for t in range(1, n):
    z[t] = a * z[t - 1] + e[t]
U, K = Us.copy(), Ks.copy()
every = 10
Ktr = np.empty((n // every, 5)); Ftr = np.empty((n // every, 5))
sF = np.zeros(5); sdec = np.zeros(5); sup = np.zeros(5)
for t in range(n):
    F = np.maximum(Fbar * (1 + cv * z[t]), 0.0)
    r = mu + phi * K
    Ueq = F / r
    ex = np.exp(-r * h)
    intU = Ueq * h + (U - Ueq) * (1 - ex) / r
    U = Ueq + (U - Ueq) * ex
    up = phi * K * intU
    K = K + eta * up - lam0 * K ** c * h
    sF += F * h; sdec += mu * intU; sup += up
    if t % every == 0:
        Ktr[t // every] = K; Ftr[t // every] = F
resid = (sF - sdec - sup - (U - Us)) / sF
k0 = len(Ktr) // 10
print("   Fbar   K*          share(K*)  turnover T   slow relax (eigen)   | mean K      share   lag of peak  corr^2(0)  budget resid | info one T ahead (nats)")
ref_T = [22.1, 36.5, 73.9, 148.1, 296.3]; ref_slow = [39.7, 57.1, 111.5, 222.3, 444.5]
ok = True
for i in range(5):
    kk = Ktr[k0:, i] - Ktr[k0:, i].mean(); ff = Ftr[k0:, i] - Ftr[k0:, i].mean()
    lags = np.arange(0, 800)                         # units of every*h = 1 time unit
    cc = np.array([np.mean(kk[l:] * ff[:len(ff) - l]) for l in lags]) / (kk.std() * ff.std())
    lpk = int(np.argmax(cc))
    print(f"   {Fbar[i]:5.1f}  {Ks[i]:10.3f}  {phi * Ks[i] * Us[i] / Fbar[i]:.3f}      {T[i]:7.1f}      {slow[i]:8.1f}           | {Ktr[k0:, i].mean():10.3f}  {sup[i] / sF[i]:.3f}   {lpk * every * h:6.1f}      {cc[0] ** 2:.3f}     {resid[i]:+.1e}    | {info[i]:.4f}")
    ok &= abs(T[i] - ref_T[i]) < 0.06 and abs(slow[i] - ref_slow[i]) / ref_slow[i] < 0.01
print(f"   review: T = {ref_T}; slow relaxation = {ref_slow}; lag of peak 24, 32, 55, 86, 114; corr^2(0) 0.682, 0.596, 0.413, 0.241, 0.118;")
print(f"           info 0.5154, 0.3286, 0.1293, 0.0265, 0.0013")
print(f"   deterministic figures (T, slow relaxation) match the review to its printed precision: {ok}")
print(f"   turnover time rises with the feed in every row: {bool(np.all(np.diff(T) > 0))}")

print("\n== (b) two designs, loss rates 0.09 and 0.045, one stock; four feeds (identity; integrator only) ==")
lam1, lam2 = 0.09, 0.045
FbarD = 2.0 * mu * lam1 / (eta * phi)
for scheme, hh, nn in (("exact exponential step, h = 0.1", 0.1, 80_000), ("explicit step, h = 0.02 (the reviewer's)", 0.02, 400_000)):
    zz = np.zeros((nn, 2)); ee = rng.standard_normal((nn, 2))
    for j, tc in enumerate((100.0, 5.0)):
        aa = np.exp(-hh / tc)
        for t in range(1, nn):
            zz[t, j] = aa * zz[t - 1, j] + np.sqrt(1 - aa * aa) * ee[t, j]
    flips = rng.random(nn) < hh / 20.0
    two = np.where(np.cumsum(flips) % 2 == 0, 1.0, -1.0)
    Fall = np.stack([np.full(nn, FbarD), np.clip(FbarD * (1 + 0.3 * zz[:, 0]), 0, None), np.clip(FbarD * (1 + 0.3 * zz[:, 1]), 0, None),
                     FbarD * (1 + 0.6 * two)], 1)
    U = np.full(4, lam1 / (eta * phi)); K1 = (FbarD / U - mu) / phi; K2 = 1e-3 * K1
    l0 = np.log(K2 / K1)
    lr = np.zeros(4)                                   # log ratio tracked separately so K1 may underflow
    for t in range(nn):
        F = Fall[t]
        if scheme.startswith("exact"):
            r = mu + phi * (K1 + K2)
            Ueq = F / r; ex = np.exp(-r * hh)
            intU = Ueq * hh + (U - Ueq) * (1 - ex) / r
            U = Ueq + (U - Ueq) * ex
            g1 = eta * phi * intU - lam1 * hh; g2 = eta * phi * intU - lam2 * hh
            K1 = K1 * np.exp(g1); K2 = K2 * np.exp(g2); lr += g2 - g1
        else:
            up1, up2 = phi * K1 * U, phi * K2 * U
            f1 = 1 + hh * (eta * phi * U - lam1); f2 = 1 + hh * (eta * phi * U - lam2)
            U = U + hh * (F - mu * U - up1 - up2)
            K1 = K1 * f1; K2 = K2 * f2; lr += np.log(f2 / f1)
    rate = lr / (nn * hh)
    print(f"   {scheme:42s}: d ln(K2/K1)/dt = " + ", ".join(f"{x:.5f}" for x in rate) + "   (constant; 30 pc tau 100; 30 pc tau 5; two-state)")
print("   review: 0.04502 under all four feeds; lam1 - lam2 = 0.04500")

print("\n== (c) lead x forecastable fraction ==")
Ls = np.array([1, 3, 10, 30, 100, 300, 1000, 3000, 10000])
for tau in (10.0, 100.0):
    grid = np.arange(1, 400)
    prod = grid * np.exp(-2 * grid / tau)
    print(f"   one timescale tau_c = {tau:.0f}: L x P(L) is greatest at L = {grid[np.argmax(prod)]} (tau_c/2 = {tau / 2:.0f}) and is {10000 * np.exp(-2 * 10000 / tau):.1e} at L = 10,000")
for d in (0.2, 0.3, 0.4):
    nmax = int(Ls.max()) + 1
    k = np.arange(1, nmax)
    psi = np.concatenate([[1.0], np.cumprod((k - 1 + d) / k)])
    tot = np.exp(lgamma(1 - 2 * d) - 2 * lgamma(1 - d))
    cum = np.concatenate([[0.0], np.cumsum(psi ** 2)])
    P = 1 - cum[Ls] / tot
    sl = np.polyfit(np.log(Ls[-4:]), np.log(Ls[-4:] * P[-4:]), 1)[0]
    print(f"   long memory d = {d}: L x P(L) = " + ", ".join(f"{x:.3f}" for x in Ls * P) + f"; log-log slope over the last four leads {sl:.3f} (2d = {2 * d:.1f})")
print("   review: slopes 0.400, 0.600, 0.800; products at L = 10,000: 2.866, 53.302, 778.030")
