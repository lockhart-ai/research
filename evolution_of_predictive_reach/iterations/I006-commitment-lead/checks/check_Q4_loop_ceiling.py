"""I006 check for question 4: whether the lead closes a loop, and the greatest viable lead.

Statements under test (theory note, Result 4).

 (4.1) For a reader of the whole past, the predictable fraction P(L) is
       non-increasing in the lead L (nested information). For a reader of a
       FIXED finite window this need not hold: a supply with a periodic
       component is the control in which it fails.
 (4.2) The part of the value that needs more than the present value,
       M(L) = P(L) - rho(L)^2, is zero at L = 0, rises to a maximum and
       falls. For two components seen separately the maximum is at
           L* = ln(ln a_s / ln a_f) / ln(a_f / a_s)
       (continuous time: tau_f ln(tau_s/tau_f) / (1 - tau_f/tau_s)).
 (4.3) A builder with a store. Supply two-state, U = Ubar (1 +- eps), stays
       with probability p (a = 2p - 1). Material taken up goes to a store
       without loss; material built at t becomes capacity at t + D + 1 and
       then decays at rate lam. A unit built when the supply is high repays,
       in expectation,
           R0 [1 + eps rhobar],   rhobar = lam a^(D+1) / (1 - (1 - lam) a),
       R0 = eta phi Ubar / lam. So a builder that builds only when the supply
       is high has its expected-return threshold at
           R0c = 1 / (1 + eps rhobar)   instead of 1,
       and for R0 < 1 the greatest viable pure lead (lam = 1, L = D + 1) is
           L_max = ln(eps R0 / (1 - R0)) / ln(1/a).                      (4.4)

What would contradict them.
 A. P(L+1) > P(L) + 1e-9 for the long window (400 symbols) for any supply
    tried; or NO rise with L of the one-symbol value for the periodic supply
    (the control must be able to show the failure).
 B. A numerical maximiser of M(L) differing from L* by more than 0.01.
 C. A Monte Carlo mean repayment of units built in the high state differing
    from R0 (1 + eps rhobar) by more than 4 standard errors.
 D. The long-run growth threshold of the store-and-capacity dynamics
    (simulated, almost-sure growth rate) lying outside the interval from
    R0c to 1, or more than 5 per cent above R0c; or, for a white supply
    (a = 0), a threshold below 0.99 (the control: nothing to forecast, no
    lowering); or the always-building consumer's threshold differing from 1
    by more than 2 per cent in the low-fluctuation case (eps = 0.1).
 E. A greatest viable lead in the simulation exceeding the value from (4.4)
    or falling short of it by more than 2 steps.

Amended after the first run (kept as out_Q4_loop_ceiling_first_run.txt).
 1. A timing error in the simulation: capacity built at t was first used at
    t + D + 2, one step later than the formulas assume. Corrected (parts D,
    E, F). With the error, D passed and E failed in two of four cases.
 2. E failed for a second, substantive reason: (4.4) is the condition for a
    positive EXPECTED repayment; a consumer that commits its whole store each
    time grows or shrinks by the almost-sure rate, which is lower. For a pure
    lead and a one-step lifetime the exact almost-sure condition is
        ln R0 + (1 + a^L)/2 ln(1 + eps) + (1 - a^L)/2 ln(1 - eps) > 0,    (4.5)
    that is a^L > [-2 ln R0 - ln(1 - eps^2)] / ln((1 + eps)/(1 - eps)).
    E now tests the simulation against (4.5) (within one step) and requires
    it not to exceed (4.4), which stands as an upper bound.

Amended after the independent review (review.md, "The three rewritten
checks" and Result 4).
 - The labels of (4.4) and (4.5) are exchanged. (4.4) is the condition for
   the BEST rule under a lossless store: a consumer that commits a small
   fraction of its store each time reaches it (reviewer's R3 part A: greatest
   viable lead 6, 7, 7, 8, 9 as the committed fraction falls from 1 to 0.01,
   against 6.7 from (4.5) and 9.4 from (4.4)). (4.5) is exact for the one
   rule simulated here, the whole store committed each time. It was derived
   after the first run failed and is tested on the same four cases that
   prompted it, so part E is a fit confirmed on its own data.
 - (4.4) and (4.5) are defined only for 1/(1 + eps) < R0 < 1: consumers that
   could not persist without the forecast.
 - Parts D and E run in the regime where uptake is linear in capacity, so
   uptake there is not bounded by the supply; this is harmless for a
   threshold. Part F has the saturating uptake and the fixed supply.
 - The store here loses nothing. With a store that loses 2 per cent per step
   the forecaster's threshold rises from 0.850 to 0.923, and at 10 per cent
   it is above the always-builder's (reviewer's R3 part B).

Run: python3 check_Q4_loop_ceiling.py > out_Q4_loop_ceiling.txt
"""
import numpy as np
from scipy.optimize import minimize_scalar
from lead_common import acov_components, acov_arfima, rho2, P_window, P_state

print("== A. monotonicity in the lead ==")
bad = 0
supplies = {
    "two timescales": acov_components([0.5, 0.5], [0.3, 0.97], 1200),
    "three timescales": acov_components([0.6, 0.3, 0.1], [0.2, 0.9, 0.995], 1200),
    "long memory d=0.3": acov_arfima(0.3, 1200),
}
# periodic control: narrow-band second-order process with period 12, plus a little white noise
r, w0 = 0.98, 2 * np.pi / 12
s = np.arange(1200)
Cper = r ** s * (np.cos(w0 * s) + 0.05 * np.sin(w0 * s))
Cper[0] += 0.1
supplies["periodic control (period 12)"] = Cper
for name, C in supplies.items():
    Ls = list(range(0, 61))
    Pinf = [P_window(C, L, 400) if L else 1.0 for L in Ls]
    P1 = [rho2(C, L) for L in Ls]
    P2 = [P_window(C, L, 2) if L else 1.0 for L in Ls]
    viol_inf = sum(Pinf[i + 1] > Pinf[i] + 1e-9 for i in range(60))
    rise1 = sum(P1[i + 1] > P1[i] + 1e-9 for i in range(60))
    rise2 = sum(P2[i + 1] > P2[i] + 1e-9 for i in range(60))
    flag = viol_inf > 0 or (name.startswith("periodic") and rise1 == 0)
    bad += flag
    print(f"{name:32s} rises with L in 60 steps: whole record {viol_inf}, one symbol {rise1}, two symbols {rise2}"
          f" | one symbol at L=3,6,12: {P1[3]:.3f} {P1[6]:.3f} {P1[12]:.3f}; whole record: {Pinf[3]:.3f} {Pinf[6]:.3f} {Pinf[12]:.3f}"
          + ("  FAIL" if flag else ""))
print("failures:", bad)

print("\n== B. the value of memory beyond one symbol, M(L) = P(L) - rho(L)^2 ==")
bad = 0
for (v, a) in (([0.5, 0.5], [0.3, 0.97]), ([0.8, 0.2], [0.5, 0.99]), ([0.3, 0.7], [0.6, 0.9])):
    w = np.array(v) / sum(v)
    af, as_ = a
    M = lambda L: -(w[0] * w[1] * (af ** L - as_ ** L) ** 2)
    num = minimize_scalar(M, bounds=(0, 400), method="bounded", options={"xatol": 1e-8}).x
    th = np.log(np.log(as_) / np.log(af)) / np.log(af / as_)
    tf, ts = -1 / np.log(af), -1 / np.log(as_)
    cont = tf * np.log(ts / tf) / (1 - tf / ts)
    C = acov_components(v, a, 1500)
    Mrec = [(P_window(C, L, 400) if L else 1.0) - rho2(C, L) for L in range(0, 200)]
    Lrec = int(np.argmax(Mrec))
    flag = abs(num - th) > 0.01
    bad += flag
    print(f"shares {w} a={a}: components seen: L* numerical {num:.3f}, formula {th:.3f} (tau form {cont:.3f}),"
          f" peak value {-M(num):.4f} = {-M(num) / (w[0] * w[1]):.3f} x w_f w_s"
          f" | own record: peak at L={Lrec}, value {Mrec[Lrec]:.4f}; at L=50: {Mrec[50]:.4f}; at L=150: {Mrec[150]:.5f}"
          + ("  FAIL" if flag else "  ok"))
print("failures:", bad)

rng = np.random.default_rng(404)


def supply_path(n, p, rng):
    flips = rng.random(n) > p
    s = np.where(np.cumsum(flips) % 2 == 0, 1, -1)
    return s if rng.random() < 0.5 else -s


print("\n== C. repayment of a unit built in the high state (Monte Carlo of the definition) ==")
bad = 0
n = 1_000_000
for p, eps, lam, D in ((0.95, 0.3, 0.2, 0), (0.95, 0.3, 0.2, 5), (0.8, 0.2, 0.05, 2), (0.95, 0.3, 1.0, 4), (0.5, 0.3, 0.2, 0)):
    a = 2 * p - 1
    s = supply_path(n, p, rng).astype(float)
    # discounted future supply J_t = sum_j (1-lam)^j U_{t+D+1+j}, by backward recursion
    U = 1 + eps * s
    J = np.zeros(n)
    acc = 0.0
    for t in range(n - 1, -1, -1):
        acc = U[t] + (1 - lam) * acc
        J[t] = acc
    Jf = np.full(n, np.nan)
    Jf[:n - D - 1] = J[D + 1:]
    ok = (s > 0) & np.isfinite(Jf)
    ok[-5000:] = False
    x = lam * Jf[ok]                      # repayment in units of R0
    blocks = x[:len(x) // 2000 * 2000].reshape(-1, 2000).mean(1)
    se = blocks.std(ddof=1) / np.sqrt(len(blocks))
    rhobar = lam * a ** (D + 1) / (1 - (1 - lam) * a)
    th = 1 + eps * rhobar
    flag = abs(x.mean() - th) > 4 * se
    bad += flag
    print(f"p={p} eps={eps} lam={lam} D={D}: rhobar {rhobar:.4f}; repayment/R0 simulated {x.mean():.4f} +- {se:.4f}, formula {th:.4f}"
          + ("  FAIL" if flag else "  ok"))
print("failures:", bad)


def growth_rate(R0, s, eps, lam, D, forecaster, T):
    """Almost-sure growth rate of (store, pipeline, capacity) in the linear regime (phi K << 1).
    Units: phi = 1, Ubar = 1, eta = R0 lam."""
    eta = R0 * lam
    M, K = 1.0, 0.0
    pipe = np.zeros(D + 1)
    logsum = 0.0
    for t in range(T):
        U = 1 + eps * s[t]
        K = (1 - lam) * K + pipe[t % (D + 1)]      # what was built at t - D - 1 is in use from now
        H = K * U
        b = M if (s[t] > 0 or not forecaster) else 0.0
        pipe[t % (D + 1)] = b
        M = M - b + eta * H
        if t % 50 == 49:
            tot = M + K + pipe.sum()
            logsum += np.log(tot)
            M, K, pipe = M / tot, K / tot, pipe / tot
    return logsum / T


def threshold(s, eps, lam, D, forecaster, T, lo=0.3, hi=1.5):
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        if growth_rate(mid, s, eps, lam, D, forecaster, T) > 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


print("\n== D. growth threshold of the store-and-capacity dynamics (linear regime, almost-sure growth) ==")
bad = 0
T = 120_000
print("  p     eps   lam   D   rhobar   R0c (4.3)   simulated: forecaster   always builds")
for p, eps, lam, D in ((0.95, 0.1, 0.2, 0), (0.95, 0.3, 0.2, 0), (0.95, 0.3, 0.2, 5), (0.95, 0.3, 0.05, 0),
                       (0.8, 0.3, 0.2, 0), (0.99, 0.3, 0.2, 5), (0.5, 0.3, 0.2, 0)):
    a = 2 * p - 1
    s = supply_path(T, p, rng)
    rhobar = lam * a ** (D + 1) / (1 - (1 - lam) * a)
    th = 1 / (1 + eps * rhobar)
    f = threshold(s, eps, lam, D, True, T)
    al = threshold(s, eps, lam, D, False, T)
    if a == 0:
        flag = f < 0.99
    else:
        flag = f < th - 0.01 or f > 1.0 + 0.01 or f > 1.05 * th
    if eps == 0.1:
        flag = flag or abs(al - 1) > 0.02
    bad += flag
    print(f"{p:5.2f} {eps:5.2f} {lam:5.2f} {D:3d}   {rhobar:.4f}    {th:.4f}            {f:.4f}              {al:.4f}"
          + ("  FAIL" if flag else ""))
print("failures:", bad)

print("\n== E. greatest viable pure lead (lam = 1, lead L = D + 1) at a return number below one ==")
bad = 0
for p, eps, R0 in ((0.95, 0.3, 0.9), (0.95, 0.3, 0.8), (0.98, 0.2, 0.9), (0.8, 0.3, 0.85)):
    a = 2 * p - 1
    s = supply_path(T, p, rng)
    Lth = np.log(eps * R0 / (1 - R0)) / np.log(1 / a)
    need = (-2 * np.log(R0) - np.log(1 - eps * eps)) / np.log((1 + eps) / (1 - eps))
    Las = np.log(need) / np.log(a) if 0 < need < 1 else 0.0
    viable = [L for L in range(1, 40) if growth_rate(R0, s, eps, 1.0, L - 1, True, T) > 0]
    Lsim = max(viable) if viable else 0
    contiguous = viable == list(range(1, Lsim + 1))
    flag = Lsim > np.floor(Lth) or abs(Lsim - np.floor(Las)) > 1 or not contiguous
    bad += flag
    print(f"p={p} (tau_c={-1 / np.log(a):.1f}) eps={eps} R0={R0}: (4.4), best rule, reached by fractional commitment: L_max = {Lth:.2f};"
          f" (4.5), whole store committed (the rule simulated): L_max = {Las:.2f}; simulated greatest viable lead {Lsim}"
          f" (viable leads contiguous from 1: {contiguous}); always-building growth rate at L=1:"
          f" {growth_rate(R0, s, eps, 1.0, 0, False, T):+.4f}" + ("  FAIL" if flag else "  ok"))
print("failures:", bad)

print("\n== F. beyond the linear regime: saturating uptake H = U (1 - exp(-phi K)), mass conserved ==")
# Same dynamics with the exact uptake of a consumer alone on its stock. Reported: mean capacity and
# the fraction of the supply taken, for the forecaster and for the always-building consumer.
print("  R0    forecaster: mean phi K, uptake/supply    always builds: mean phi K, uptake/supply   (p=0.95, eps=0.3, lam=0.2, D=0; R0c = %.3f)"
      % (1 / (1 + 0.3 * 0.2 * 0.9 / (1 - 0.8 * 0.9))))
p, eps, lam, D = 0.95, 0.3, 0.2, 0
s = supply_path(T, p, rng)
for R0 in (0.80, 0.86, 0.90, 0.95, 1.05, 1.5, 4.0):
    row = []
    for forecaster in (True, False):
        eta = R0 * lam
        M, K, pipe = 0.01, 0.01, 0.0
        Ks, Hs, Us = 0.0, 0.0, 0.0
        for t in range(T):
            U = 1 + eps * s[t]
            K = (1 - lam) * K + pipe                # built at t - 1, in use from now (D = 0)
            H = U * (-np.expm1(-K))
            b = M if (s[t] > 0 or not forecaster) else 0.0
            pipe = b
            M = M - b + eta * H
            if t > T // 2:
                Ks += K
                Hs += H
                Us += U
        row.append((Ks / (T - T // 2 - 1), Hs / Us))
    print(f"{R0:5.2f}       {row[0][0]:9.4f}   {row[0][1]:.4f}                    {row[1][0]:9.4f}   {row[1][1]:.4f}")
