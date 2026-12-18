"""Reviewer check R2 (I006, Result 3): does securing more shorten the lead in every reasonable account of building?

The theorist's account B1: dK/dt = eta H(K, U) - lam K, loss PROPORTIONAL to capacity at a
fixed specific rate lam, uptake H = U (1 - exp(-phi K)). Result: response time
1/(lam (1 - beta)), beta = d ln H / d ln K, falling as more is secured.

General form (derived here, two lines). Let the loss be ell(K), with local exponent
c = d ln ell / d ln K, and T = K / ell(K) the turnover (residence) time of what is built.
At a steady state eta H = ell, and a small deviation relaxes at rate
        (1/T) (c - beta),         so   tau_r = T / (c - beta).                      (R2.1)
B1 is c = 1, T = 1/lam. The sign of "scale against lead" is then set by two things the
theorist fixed by assumption: how the specific loss rate changes with size (c), and how
the returns to scale of uptake change with size (d beta / d K).

Accounts tried. No consumer uses a forecast.
 A. Loss through the surface: ell = lam0 K^(2/3) (erosion, leakage or attack at a
    boundary; specific loss falls as K^(-1/3)); uptake mass action as in B1a. Nothing is
    set per consumer: the same lam0 for all sizes. WOULD SUPPORT THE THEORIST if the
    measured turnover time and relaxation time fell (or stayed) as the supply and the
    amount secured rise along the stable branch.
 B. Power-law uptake H = U K^b (boundary-limited or diffusion-limited uptake, b < 1)
    with proportional loss: (R2.1) gives tau_r = 1/(lam (1 - b)) at every scale.
    WOULD SUPPORT THE THEORIST if tau_r fell with what is secured.
 B'. Uptake curves with a minimum size or cooperativity and proportional loss, where I
    expected the opposite sign and did not find it (reported as a failed attempt).
 C. Mass-conserving nonlinear version of A on a stock the builder depletes:
        dU/dt = F - mu U - phi K U,   dK/dt = eta phi K U - lam0 K^(2/3),
    feed F constant (step response) and fluctuating (first-order Gaussian, correlation
    time tau_c, 20 per cent). Mass budget checked. Reported with EXACT information: the
    information the exogenous Gaussian feed's present state holds about the feed one
    turnover time ahead, -(1/2) ln(1 - exp(-2 T / tau_c)) nats.
 D. Durability under heredity in the theorist's own B1b: two designs that differ only in
    the loss rate lam share one depletable stock. ln(K2/K1) changes at exactly
    lam1 - lam2 whatever the stock does, so the more durable design excludes the other
    under any feed. WOULD SUPPORT "nothing in the account moves durability" if the less
    durable design persisted under some feed.

Run: python3 R2_building_accounts.py > out_R2_building_accounts.txt
"""
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(7002)


def relax(f, K0, K1, dt=0.01, tmax=2e5):
    """Time for K to cover 1 - 1/e of the way from K0 to K1 under dK/dt = f(K)."""
    K, t = K0, 0.0
    target = K0 + (K1 - K0) * (1 - np.exp(-1))
    sgn = np.sign(K1 - K0)
    while (K - target) * sgn < 0:
        K += dt * f(K); t += dt
        if t > tmax:
            return np.nan
    return t


print("== A. loss through the surface, ell = lam0 K^(2/3); uptake U (1 - exp(-K)); eta = phi = 1 ==")
lam0, c = 0.09, 2.0 / 3.0
g = lambda K: lam0 * K ** c / (-np.expm1(-K))            # supply needed to hold K
Kfold = brentq(lambda K: (np.log(g(K * 1.0001)) - np.log(g(K))), 0.05, 20)   # minimum of g: the fold
Ufold = g(Kfold)
print(f"   fold (smallest supply that supports any builder): U = {Ufold:.4f} at K = {Kfold:.3f}; below it capacity decays to zero")
print("   U/Ufold   K* (scale)   secured H   share taken   turnover T = K/ell   beta    tau_r (R2.1)   measured: step +0.01 pc   step +30 pc   step -20 pc")
rows = []
for m in (1.02, 1.1, 1.3, 2.0, 4.0, 10.0, 30.0, 100.0):
    U = m * Ufold
    Ks = brentq(lambda K: U * (-np.expm1(-K)) - lam0 * K ** c, Kfold, 1e7)
    H = U * (-np.expm1(-Ks)); T = Ks / (lam0 * Ks ** c); beta = Ks / np.expm1(Ks)
    th = T / (c - beta)
    out = []
    for step in (1e-4, 0.3, -0.2):
        U1 = U * (1 + step)
        if U1 <= Ufold:
            out.append(np.nan); continue
        K1 = brentq(lambda K: U1 * (-np.expm1(-K)) - lam0 * K ** c, Kfold, 1e7)
        out.append(relax(lambda K: U1 * (-np.expm1(-K)) - lam0 * K ** c, Ks, K1, dt=0.02))
    rows.append((H, T, out[0]))
    print(f"   {m:6.2f}   {Ks:9.3f}   {H:8.4f}     {-np.expm1(-Ks):.3f}        {T:8.1f}        {beta:.3f}   {th:9.1f}        {out[0]:9.1f}         {out[1]:9.1f}     {out[2]:9.1f}")
Hs, Ts, taus = map(np.array, zip(*rows))
print(f"   turnover time rises with what is secured in every row: {bool(np.all(np.diff(Ts) > 0))}")
print(f"   measured relaxation time: falls over the first {int(np.argmin(taus))} rows (critical slowing at the fold), then rises: "
      f"{bool(np.all(np.diff(taus[np.argmin(taus):]) > 0))}")
print(f"   far from the fold tau_r -> T / c = K^(1/3) / (c lam0): scale K, secured flow H, and lead T obey K = H T, with T not a free parameter")

print("\n== B. power-law uptake H = U K^b, proportional loss lam = 0.09 ==")
lam = 0.09
print("   b      U      K*        secured H    tau_r (R2.1) = 1/(lam (1-b))    measured (step +0.01 pc)   (step +50 pc)")
for b in (0.5, 0.75):
    for U in (0.1, 1.0, 10.0, 100.0):
        Ks = (U / lam) ** (1 / (1 - b))
        f = lambda K, U1: U1 * K ** b - lam * K
        m1 = relax(lambda K: f(K, U * 1.0001), Ks, (U * 1.0001 / lam) ** (1 / (1 - b)), dt=0.01)
        m2 = relax(lambda K: f(K, U * 1.5), Ks, (U * 1.5 / lam) ** (1 / (1 - b)), dt=0.01)
        print(f"   {b:4.2f}  {U:6.1f}  {Ks:10.3g}  {U * Ks ** b:10.3g}        {1 / (lam * (1 - b)):8.1f}                       {m1:8.1f}               {m2:8.1f}")
print("   Reading: with boundary-limited uptake the response time is the same at every scale: no relation, of either sign.")

print("\n== B'. attempts that did NOT reverse the theorist's sign (proportional loss) ==")
print("   minimum size before anything functions, H = U (1 - exp(-(K - K0))) for K > K0, K0 = 1:")
for U in (0.2, 0.5, 2.0, 20.0):
    K0 = 1.0
    hh = lambda K: U * (-np.expm1(-(K - K0))) - lam * K
    grid = np.linspace(K0 + 1e-6, 400, 400001)
    v = hh(grid)
    idx = np.where((v[:-1] > 0) & (v[1:] <= 0))[0]
    if len(idx) == 0:
        print(f"     U={U}: no steady state"); continue
    Ks = brentq(hh, grid[idx[-1]], grid[idx[-1] + 1])
    beta = Ks * np.exp(-(Ks - K0)) / (-np.expm1(-(Ks - K0)))
    print(f"     U={U:5.1f}: K*={Ks:8.3f}  beta={beta:.3f}  tau_r={1 / (lam * (1 - beta)):7.1f}")
print("   cooperative (Hill, n = 3) uptake H = U K^3/(1 + K^3):")
for U in (0.2, 0.5, 2.0, 20.0):
    hh = lambda K: U * K ** 3 / (1 + K ** 3) - lam * K
    grid = np.linspace(1e-3, 400, 400001)
    v = hh(grid)
    idx = np.where((v[:-1] > 0) & (v[1:] <= 0))[0]
    if len(idx) == 0:
        print(f"     U={U}: no steady state"); continue
    Ks = brentq(hh, grid[idx[-1]], grid[idx[-1] + 1])
    beta = 3 / (1 + Ks ** 3)
    print(f"     U={U:5.1f}: K*={Ks:8.3f}  beta={beta:.3f}  tau_r={1 / (lam * (1 - beta)):7.1f}")
print("   Reading: a minimum size or cooperativity alone, with proportional loss and a supply that saturates, keeps the")
print("   theorist's sign: response time falls toward 1/lam as more is secured. The sign turns on the LOSS law (A) and on")
print("   whether uptake saturates (B), not on a threshold of function.")

print("\n== C. mass-conserving nonlinear version of A on a depleted stock; fluctuating feed; exact information ==")
# Integrator: over a step h with K held, the stock relaxes exactly, U -> Ueq + (U - Ueq) exp(-r h), r = mu + phi K,
# Ueq = F / r; uptake over the step is phi K x (integral of U), so that  F h = (change of U) + mu int U + phi K int U
# holds to rounding at every step whatever the size of K (the stock is very fast when capacity is large).
mu, phi, eta = 1.0, 1.0, 1.0
tau_c, cv = 100.0, 0.20
h = 0.05
n = 600_000                           # 30,000 time units, 300 correlation times of the feed
a = np.exp(-h / tau_c)
z = np.empty(n); z[0] = rng.standard_normal(); ee = rng.standard_normal(n) * np.sqrt(1 - a * a)
for t in range(1, n):
    z[t] = a * z[t - 1] + ee[t]


def step(U, K, F, hh):
    r = mu + phi * K
    Ueq = F / r
    ex = np.exp(-r * hh)
    intU = Ueq * hh + (U - Ueq) * (1 - ex) / r
    Un = Ueq + (U - Ueq) * ex
    up = phi * K * intU
    Kn = K + eta * up - lam0 * K ** c * hh
    return Un, (Kn if Kn > 1e-9 else 0.0), up, mu * intU


Ffold = lam0 * (mu * 0.5 ** (c - 1) + phi * 0.5 ** c)
print(f"   fold: the smallest constant feed that supports a builder is {Ffold:.4f} (at K = 0.5); feed fluctuation {cv:.0%}, tau_c = {tau_c:.0f}")
print("   Fbar    K* (scale)  share of feed   turnover   slow relaxation time   | fluctuating feed: mean K   share of feed   lag of peak     peak      corr^2 at   mass-budget      | exact information about the feed")
print("                       secured         T = K/ell  (late decay, +0.01 pc) |                            secured         corr(K, F)      corr^2    zero lag    residual / feed  | one turnover time ahead (nats)")
for Fbar in (0.4, 1.0, 4.0, 16.0, 64.0):
    ss = lambda K: mu * lam0 * K ** (c - 1) + phi * K * lam0 * K ** (c - 1) - Fbar
    Ks = brentq(ss, 0.5, 1e8)
    Us = lam0 * Ks ** (c - 1)
    T = Ks ** (1 - c) / lam0
    F1 = Fbar * 1.0001
    K1 = brentq(lambda K: mu * lam0 * K ** (c - 1) + phi * K * lam0 * K ** (c - 1) - F1, Ks * 0.9, Ks * 1.2)
    U, K, t, marks = Us, Ks, 0.0, {}
    while len(marks) < 2 and t < 5e4:
        U, K, _, _ = step(U, K, F1, 0.02)
        t += 0.02
        fr = (K - Ks) / (K1 - Ks)
        for lev in (0.70, 0.95):
            if lev not in marks and fr >= lev:
                marks[lev] = t
    slow = (marks[0.95] - marks[0.70]) / np.log(0.30 / 0.05) if len(marks) == 2 else np.nan
    F = np.clip(Fbar * (1 + cv * z), 0.0, None)
    U, K = Us, Ks
    Ktr = np.empty(n // 20)
    sF = sdecay = sup = 0.0
    dead = None
    for t in range(n):
        U, K, up, dec = step(U, K, F[t], h)
        sF += F[t] * h; sdecay += dec; sup += up
        if K == 0.0 and dead is None:
            dead = t * h
        if t % 20 == 0:
            Ktr[t // 20] = K
    resid = (sF - sdecay - sup - (U - Us)) / sF
    info = -0.5 * np.log(1 - np.exp(-2 * T / tau_c))
    if dead is not None:
        print(f"   {Fbar:5.1f}  {Ks:9.3f}     {phi * Ks * Us / Fbar:.3f}         {T:7.1f}       {slow:8.1f}            |   the builder collapsed at t = {dead:.0f} (capacity fell below the unstable state; zero is absorbing)"
              f"   {resid:+.1e}   | {info:.4f}")
        continue
    Fs = F[::20]
    k0 = len(Fs) // 10
    kk, ff = Ktr[k0:] - Ktr[k0:].mean(), Fs[k0:] - Fs[k0:].mean()
    lags = np.arange(0, 800)                    # in units of 20 h = 1 time unit
    cc = np.array([np.mean(kk[l:] * ff[:len(ff) - l]) for l in lags]) / (kk.std() * ff.std())
    lpk = int(np.argmax(cc))
    print(f"   {Fbar:5.1f}  {Ks:9.3f}     {phi * Ks * Us / Fbar:.3f}         {T:7.1f}       {slow:8.1f}            |   {Ktr[k0:].mean():10.3f}          {sup / sF:.3f}          {lpk * 20 * h:6.1f}         {cc[lpk] ** 2:.3f}     {cc[0] ** 2:.3f}       {resid:+.1e}        | {info:.4f}")
print("   Reading: in a mass-conserving nonlinear model with loss through the surface, a builder on a richer feed is")
print("   larger, secures a larger share, turns over more slowly, relaxes more slowly, lags the feed by more and tracks")
print("   less of it; the exact information available about the feed one turnover time ahead falls. This is the brief's")
print("   conjectured sign (more secured, longer lead), with durability tied to scale by the loss law and not set per consumer.")

print("\n== D. durability under heredity in the theorist's B1b: two designs on one depletable stock ==")
print("   dU/dt = F - mu U - phi (K1 + K2) U;  dKi/dt = eta phi Ki U - lam_i Ki;  lam1 = 0.09 (resident), lam2 = 0.045 (durable, rare)")
lam1, lam2 = 0.09, 0.045
hh_ = 0.02
for label, cvF, tc in (("constant feed", 0.0, 100.0), ("fluctuating, 30 pc, tau_c = 100", 0.3, 100.0), ("fluctuating, 30 pc, tau_c = 5", 0.3, 5.0),
                       ("two-state feed, +-60 pc, mean dwell 20", -0.6, 20.0)):
    nn = 400_000
    Fbar = 2.0 * mu * lam1 / (eta * phi)          # return number 2 for the resident
    if cvF >= 0:
        aa = np.exp(-hh_ / tc)
        zz = np.empty(nn); zz[0] = 0.0; e2 = rng.standard_normal(nn) * np.sqrt(1 - aa * aa)
        for t in range(1, nn):
            zz[t] = aa * zz[t - 1] + e2[t]
        F = np.clip(Fbar * (1 + cvF * zz), 0, None)
    else:
        flips = rng.random(nn) < hh_ / tc
        F = Fbar * (1 + (-cvF) * np.where(np.cumsum(flips) % 2 == 0, 1.0, -1.0))
    U = lam1 / (eta * phi); K1 = (Fbar / U - mu) / phi; K2 = 1e-3 * K1
    l0 = np.log(K2 / K1)
    for t in range(nn):
        up1, up2 = phi * K1 * U, phi * K2 * U
        U, K1, K2 = U + hh_ * (F[t] - mu * U - up1 - up2), K1 + hh_ * (eta * up1 - lam1 * K1), K2 + hh_ * (eta * up2 - lam2 * K2)
    rate = (np.log(K2 / K1) - l0) / (nn * hh_)
    print(f"   {label:38s}: d ln(K2/K1)/dt = {rate:+.5f}  (lam1 - lam2 = {lam1 - lam2:+.5f});  final K1 = {K1:.3e}, K2 = {K2:.3f}")
print("   resident after replacement: scale K* = (F/U* - mu)/phi with U* = lam/(eta phi), turnover 1/lam:")
for l in (0.09, 0.045, 0.0225, 0.01125):
    Us = l / (eta * phi); Fbar = 2.0 * mu * 0.09 / (eta * phi)
    print(f"     lam = {l:.5f}: K* = {(Fbar / Us - mu) / phi:7.2f}, share of feed secured = {1 - mu * Us / Fbar:.3f}, turnover time = {1 / l:6.1f}")
print("   Reading: once heredity is assumed (as the theorist's 3d, 4e and 5d do), the account itself moves durability:")
print("   the design with the lower loss rate displaces the other at the rate lam1 - lam2 under every feed tried, constant")
print("   or fluctuating, because both designs see the same uptake per unit of capacity. Successive replacements raise")
print("   scale and turnover time together. What the account lacks is a LIMIT on durability (a cost), not a pressure on it.")
