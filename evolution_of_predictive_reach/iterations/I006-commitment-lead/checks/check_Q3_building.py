"""I006 check for question 3: where the lead comes from.

Accounts of building under test (theory note, Result 3). No consumer here
uses a forecast.

 B1a. Self-financed builder alone on a stock with no carry-over, mass action
      over a window:
          dK/dt = eta U (1 - exp(-phi K)) - lam K.
      With E = phi K and return number R0 = eta phi Ubar / lam, the steady
      state solves (1 - exp(-E))/E = 1/R0, and capacity relaxes to it at rate
          lam (1 - beta(E*)),   beta(E) = E/(exp(E) - 1) = d ln H / d ln K,
      so the response time is tau_r = 1/(lam (1 - beta)).               (3.1)
 B1b. Self-financed builder on a stock that it depletes (chemostat form):
          dU/dt = F - mu U - phi K U,   dK/dt = eta phi K U - lam K.
      Return number R0 = eta phi (F/mu)/lam; share of the supply secured
      s = 1 - 1/R0. Linearised: x'' + (F/U*) x' + lam phi K* x = 0; when the
      stock is fast the slow rate is lam s, so tau_r = 1/(lam s).        (3.2)
 Consequence stated in the note: at fixed loss rate lam the response time
 FALLS as the return number (what is secured) rises, towards 1/lam, and
 diverges at the threshold R0 = 1.

What would contradict them.
 A. A fitted relaxation time of the nonlinear model after a 1 per cent step
    in supply differing from (3.1) by more than 2 per cent, or from the slow
    root of (3.2) by more than 2 per cent.
 B. A relaxation time (small or large step, either direction, either model)
    that RISES with the return number at fixed lam. That would support the
    brief's conjecture (more secured, longer lead) against the pre-registered
    expectation E3.
 C. With a fluctuating first-order supply (correlation time tau_c), a
    squared correlation between capacity and supply differing from
    tau_c/(tau_c + tau_r) by more than 0.03 at a supply fluctuation of 5 per
    cent.

Amended after the first run (kept as out_Q3_building_first_run.txt). As
first written, A used only the 1 per cent step and failed in four rows: two
of B1a near the threshold (R0 = 1.02 and 1.10, 15 and 4 per cent off) and
two of B1b (R0 = 1.05, 6 per cent; R0 = 2, 2.0 per cent). Cause: close to
the threshold the steady state moves by 1/(1 - beta) times the relative
step (50 times at R0 = 1.02), so a 1 per cent step is not small; and in B1b
the time to cover 1 - 1/e of the gap is not the inverse slow rate when the
fast root is not far away. A is now tested with a step of 0.01 per cent
(B1a) and with the rate fitted to the late decay (B1b), same 2 per cent
tolerance. The 1 per cent column is still printed. B was not changed and
did not fail.

Amended after the independent review (review.md, Result 3(b)): part B could
NOT have supported the conjecture. Both models here have a loss proportional
to capacity at a rate that does not depend on size and an uptake whose
returns to scale fall with size; within that class beta falls monotonically
as the return number rises, so the sign is algebra and no parameter value
could have produced a rise. What B does test is that the sign survives large
steps. The test of the conjecture is the choice of loss law: the reviewer's
R2 (loss through a surface) reverses the sign. General form (reviewer's
R2.1): with loss ell(K), c = d ln ell / d ln K and turnover time
T = K/ell(K), the response time is T/(c - beta); here c = 1, T = 1/lam.

Also tabulated, not checks (they are identities or definitions): the build
time of a unit of size S, and scale against loss rate across designs.

Run: python3 check_Q3_building.py > out_Q3_building.txt
"""
import numpy as np
from scipy.optimize import brentq
from lead_common import beta_returns

lam = 0.09        # loss rate; 1/lam = 11 (M01's autocatalyst decay time, for orientation only)
dt = 0.01


def Estar(R0):
    return brentq(lambda E: -np.expm1(-E) / E - 1 / R0, 1e-9, 200)


def relax_time_B1a(R0, step, T=None):
    """Time for E to cover 1 - 1/e of the way to the new steady state after U -> U (1 + step)."""
    if R0 * (1 + step) <= 1.0:
        return np.nan          # below the threshold after the step: capacity decays to zero
    E0 = Estar(R0)
    E1 = Estar(R0 * (1 + step))
    E = E0
    target = E0 + (E1 - E0) * (1 - np.exp(-1))
    t = 0.0
    while (E - target) * np.sign(E1 - E0) < 0:
        E += dt * lam * (R0 * (1 + step) * (-np.expm1(-E)) - E)
        t += dt
        if t > 1e5:
            return np.nan
    return t


print("== A/B. account B1a: alone on a stock without carry-over ==")
print(f"  R0     E*    share taken  beta    tau_r theory  step +1 pc  step +50 pc  step -33 pc  step +0.01 pc   (1/lam = {1 / lam:.1f})")
bad = 0
prev = [np.inf, np.inf, np.inf]
for R0 in (1.02, 1.1, 1.3, 2.0, 4.0, 10.0, 30.0):
    E = Estar(R0)
    th = 1 / (lam * (1 - float(beta_returns(E))))
    ts = [relax_time_B1a(R0, s) for s in (0.01, 0.5, -1 / 3)]
    tiny = relax_time_B1a(R0, 1e-4)
    flag = abs(tiny / th - 1) > 0.02 or any(t > p * 1.001 for t, p in zip(ts, prev) if np.isfinite(t) and np.isfinite(p))
    bad += flag
    prev = ts
    print(f"{R0:6.2f} {E:6.3f}   {-np.expm1(-E):.3f}      {float(beta_returns(E)):.3f}   {th:9.1f}    {ts[0]:9.1f}  {ts[1]:9.1f}  {ts[2]:9.1f}   {tiny:9.1f}"
          + ("  FAIL" if flag else ""))
print("failures:", bad)

print("\n== A/B. account B1b: a stock the builder depletes ==")
mu, phi, eta = 1.0, 1.0, 1.0
print("  R0    share s   tau_r = 1/(lam s)  slow root of (3.2)   time to 1-1/e, step +1%   step +50%   fitted late decay time, step +0.01%")
bad = 0
prev = [np.inf, np.inf, np.inf]
for R0 in (1.05, 1.2, 1.5, 2.0, 4.0, 10.0):
    Ustar = lam / (eta * phi)
    F = R0 * mu * Ustar
    Kstar = (F / Ustar - mu) / phi
    s = 1 - 1 / R0
    a_, b_ = F / Ustar, lam * phi * Kstar
    disc = a_ * a_ - 4 * b_
    slow = (a_ - np.sqrt(disc)) / 2 if disc > 0 else np.nan
    out = []
    for step in (0.01, 0.5):
        F1 = F * (1 + step)
        K1 = (F1 / Ustar - mu) / phi
        U, K, t = Ustar, Kstar, 0.0
        target = Kstar + (K1 - Kstar) * (1 - np.exp(-1))
        h = 0.002
        while K < target and t < 1e5:
            U, K = U + h * (F1 - mu * U - phi * K * U), K + h * (eta * phi * K * U - lam * K)
            t += h
        out.append(t)
    # late decay after a 0.01 per cent step: rate between 70 and 95 per cent of the way
    F1 = F * 1.0001
    K1 = (F1 / Ustar - mu) / phi
    U, K, t, h = Ustar, Kstar, 0.0, 0.002
    marks = {}
    while len(marks) < 2 and t < 1e5:
        U, K = U + h * (F1 - mu * U - phi * K * U), K + h * (eta * phi * K * U - lam * K)
        t += h
        frac = (K - Kstar) / (K1 - Kstar)
        for lev in (0.70, 0.95):
            if lev not in marks and frac >= lev:
                marks[lev] = t
    fitted = (marks[0.95] - marks[0.70]) / np.log(0.30 / 0.05)
    out.append(fitted)
    flag = (np.isfinite(slow) and abs(fitted * slow - 1) > 0.02) or any(o > p * 1.001 for o, p in zip(out, prev))
    bad += flag
    prev = out
    print(f"{R0:6.2f}  {s:.3f}     {1 / (lam * s):9.1f}        {1 / slow:9.1f}          {out[0]:9.1f}        {out[1]:9.1f}      {out[2]:9.1f}"
          + ("  FAIL" if flag else ""))
print("failures:", bad)

print("\n== C. B1a under a fluctuating supply: how well capacity tracks ==")
rng = np.random.default_rng(606)
bad = 0
print("  R0   tau_c  tau_r   cv    Corr^2(K, U) simulated   tau_c/(tau_c+tau_r)   mean uptake / mean supply")
for R0, tau_c in ((1.3, 100.0), (4.0, 100.0), (4.0, 450.0), (30.0, 100.0), (4.0, 10.0)):
    E0 = Estar(R0)
    tau_r = 1 / (lam * (1 - float(beta_returns(E0))))
    for cv in (0.05, 0.3):
        h = 0.1
        n = 2_000_000
        a = np.exp(-h / tau_c)
        z = np.empty(n)
        z[0] = rng.standard_normal()
        e = rng.standard_normal(n) * np.sqrt(1 - a * a)
        for t in range(1, n):
            z[t] = a * z[t - 1] + e[t]
        U = np.clip(1 + cv * z, 0.02, None)
        E = np.empty(n)
        E[0] = E0
        x = E0
        for t in range(1, n):
            x += h * lam * (R0 * U[t - 1] * (-np.expm1(-x)) - x)
            E[t] = x
        c2 = np.corrcoef(E[n // 10:], U[n // 10:])[0, 1] ** 2
        th = tau_c / (tau_c + tau_r)
        share = np.mean(U * (-np.expm1(-E))) / np.mean(U)
        flag = cv == 0.05 and abs(c2 - th) > 0.03
        bad += flag
        print(f"{R0:5.1f} {tau_c:6.0f} {tau_r:6.1f}  {cv:.2f}        {c2:.3f}                  {th:.3f}                 {share:.4f}"
              + ("  FAIL" if flag else ""))
print("failures:", bad)

print("\n== Tabulation (not a check): build time of one unit of size S for a builder of n finished units ==")
print("   uptake H = U (1 - exp(-phi n S)), build time = S / (eta H); eta = phi = U = 1")
print("   n   S      total scale nS   build time    build time / S")
for n, S in ((1, 0.05), (1, 0.5), (1, 5.0), (10, 0.05), (10, 0.5), (10, 5.0), (100, 0.05)):
    H = -np.expm1(-n * S)
    print(f"{n:5d} {S:5.2f}   {n * S:8.2f}       {S / H:9.3f}     {1 / H:9.3f}")

print("\n== Tabulation (not a check): scale and response time across designs that differ in loss rate ==")
print("   eta phi Ubar = 0.36 fixed; lam varies (durability)")
print("   lam    1/lam    R0     E* (scale)   tau_r")
for l in (0.3, 0.18, 0.09, 0.045, 0.02, 0.01):
    R0 = 0.36 / l
    E = Estar(R0)
    print(f"{l:6.3f} {1 / l:7.1f} {R0:6.1f}   {E:8.3f}    {1 / (l * (1 - float(beta_returns(E)))):8.1f}")
