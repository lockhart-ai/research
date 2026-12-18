"""Reviewer check R3 (I006, Result 4): the greatest viable lead, the threshold, and what "value falls with lead" covers.

 A. Is (4.4) only an upper bound, and is (4.5) "the exact condition"? The theorist's
    simulated consumer commits its WHOLE store whenever the supply is high. Under the
    theorist's own assumption 13 (a lossless store, built at will) a consumer may commit
    a fraction f of the store. To first order in f its growth rate per step is
        f x Prob(high) x [R0 (1 + eps a^L) - 1],
    positive exactly when (4.4) holds. So (4.4) should be ATTAINED as f becomes small,
    and (4.5) should describe f = 1 only. Independent implementation, pure lead L,
    one-step lifetime, two-state supply, linear regime as in the theorist's part E.
    WOULD SUPPORT THE THEORIST'S WORDING if the greatest viable lead stayed at the
    (4.5) value for every f.
 B. The persistence threshold with a store that leaks (theorist's stop 3, "not derived").
    Same dynamics as the theorist's part D (lam = 0.2, D = 0, p = 0.95, eps = 0.3),
    store multiplied by (1 - delta) each step. Reported, not tested.
 C. Value per unit of supply variance falls with the lead (4a). But the theorist's own
    3d makes scale proportional to lead across designs (K = eta H x lead), and the value
    of a forecast to a consumer is its scale times the forecastable part. Tabulated:
    L x P(L) and L x sqrt(P(L)) for one timescale and for long memory, exact from
    P(L) = 1 - sum_{k<L} psi_k^2 / sum_k psi_k^2. WOULD SUPPORT "no quantity that a loop
    could feed on rises with the lead beyond the supply's correlation times" if these
    products were bounded for long memory.

Run: python3 R3_loop_and_ceiling.py > out_R3_loop_and_ceiling.txt
"""
import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(7003)


def two_state(n, p, rng):
    flips = rng.random(n) > p
    s = np.where(np.cumsum(flips) % 2 == 0, 1.0, -1.0)
    return s if rng.random() < 0.5 else -s


def growth_all_leads(R0, s, eps, f, Lmax):
    """Almost-sure growth rate per step, for every pure lead 1..Lmax at once.
    Store M (lossless). When the supply is high a fraction f of the store is committed; what is
    committed at t is capacity at t + L for one step and returns R0 x U_{t+L} per unit."""
    T = len(s)
    Ls = np.arange(1, Lmax + 1)
    M = np.ones(Lmax)
    pipe = np.zeros((Lmax + 1, Lmax))           # circular buffer in time, one column per lead
    logsum = np.zeros(Lmax)
    cols = np.arange(Lmax)
    for t in range(T):
        U = 1 + eps * s[t]
        slot = (t - Ls) % (Lmax + 1)            # what was committed at t - L
        K = pipe[slot, cols]
        M = M + R0 * K * U
        pipe[slot, cols] = 0.0
        b = f * M if s[t] > 0 else np.zeros(Lmax)
        M = M - b
        pipe[t % (Lmax + 1), :] = b
        if t % 64 == 63:
            tot = M + pipe.sum(0)
            logsum += np.log(tot)
            M = M / tot
            pipe = pipe / tot
    return logsum / T


print("== A. greatest viable pure lead against the fraction of the store committed ==")
T = 300_000
Lmax = 20
for p, eps, R0 in ((0.95, 0.3, 0.9), (0.95, 0.3, 0.8), (0.98, 0.2, 0.9), (0.8, 0.3, 0.85)):
    a = 2 * p - 1
    s = two_state(T, p, rng)
    L44 = np.log(eps * R0 / (1 - R0)) / np.log(1 / a)
    need = (-2 * np.log(R0) - np.log(1 - eps * eps)) / np.log((1 + eps) / (1 - eps))
    L45 = np.log(need) / np.log(a) if 0 < need < 1 else 0.0
    # sample version of the expected-repayment condition on this realisation of the supply
    emp = [R0 * (1 + eps * np.mean(s[L:][s[:-L] > 0])) - 1 for L in range(1, Lmax + 1)]
    Lemp = max([L for L in range(1, Lmax + 1) if emp[L - 1] > 0], default=0)
    row = []
    for f in (1.0, 0.5, 0.2, 0.05, 0.01):
        gr = growth_all_leads(R0, s, eps, f, Lmax)
        viable = [L for L in range(1, Lmax + 1) if gr[L - 1] > 0]
        row.append(f"f={f}: {max(viable) if viable else 0}")
    print(f"p={p} eps={eps} R0={R0}: (4.4) gives {L44:.2f} (floor {int(np.floor(L44))}); (4.5) gives {L45:.2f};"
          f" expected repayment positive on this sample up to L = {Lemp};  greatest viable lead  " + ",  ".join(row))
print("   Reading: committing the whole store is the worst case. As the committed fraction falls the greatest viable lead")
print("   rises from the (4.5) value to the (4.4) value. Under the lossless store of assumption 13, (4.4) is the condition")
print("   for the best rule and (4.5) is the condition for one rule (commit everything). The rewritten part E tested the")
print("   second and reports the first as 'an upper bound'; it is the attained limit.")

print("\n== B. the persistence threshold with a leaking store (p = 0.95, eps = 0.3, lam = 0.2, D = 0) ==")


def growth_store(R0, s, eps, lam, delta, forecaster):
    eta = R0 * lam
    M, K, pipe, logsum = 1.0, 0.0, 0.0, 0.0
    for t in range(len(s)):
        U = 1 + eps * s[t]
        K = (1 - lam) * K + pipe
        b = M if (s[t] > 0 or not forecaster) else 0.0
        pipe = b
        M = (M - b) * (1 - delta) + eta * K * U
        if t % 50 == 49:
            tot = M + K + pipe
            logsum += np.log(tot)
            M, K, pipe = M / tot, K / tot, pipe / tot
    return logsum / len(s)


def thr(s, eps, lam, delta, forecaster):
    lo, hi = 0.3, 1.6
    for _ in range(12):
        mid = 0.5 * (lo + hi)
        if growth_store(mid, s, eps, lam, delta, forecaster) > 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


s = two_state(100_000, 0.95, rng)
rhobar = 0.2 * 0.9 / (1 - 0.8 * 0.9)
print(f"   (4.3) gives 1/(1 + eps rhobar) = {1 / (1 + 0.3 * rhobar):.4f} for a lossless store")
for delta in (0.0, 0.02, 0.1, 0.3, 1.0):
    print(f"   store loses {delta:4.2f} per step: threshold of the consumer that builds only when the supply is high {thr(s, 0.3, 0.2, delta, True):.4f};"
          f" of the consumer that always builds {thr(s, 0.3, 0.2, delta, False):.4f}")
print("   Reading: reported for the record. If the forecaster's threshold rises toward or above the always-builder's as the")
print("   store leaks, the lowering of the threshold belongs to the lossless store as much as to the forecast.")

print("\n== C. value per unit variance falls with lead; scale times value need not ==")


def P_longmem(d, Ls):
    n = int(max(Ls)) + 1
    psi = np.empty(n); psi[0] = 1.0
    for k in range(1, n):
        psi[k] = psi[k - 1] * (k - 1 + d) / k
    c0 = np.exp(gammaln(1 - 2 * d) - 2 * gammaln(1 - d))
    cum = np.concatenate([[0.0], np.cumsum(psi ** 2)])
    return np.array([1 - cum[int(L)] / c0 for L in Ls])


Ls = np.array([1, 3, 10, 30, 100, 300, 1000, 3000, 10000])
print("   lead L:                         " + "  ".join(f"{L:8d}" for L in Ls))
for tau in (10.0, 100.0):
    P = np.exp(-2 * Ls / tau)
    print(f"   one timescale tau_c={tau:5.0f}: P(L)    " + "  ".join(f"{x:8.4f}" for x in P))
    print(f"                           L x P(L)   " + "  ".join(f"{x:8.3f}" for x in Ls * P) + f"   (greatest at L = tau_c/2 = {tau / 2:.0f})")
    print(f"                      L x sqrt(P(L))  " + "  ".join(f"{x:8.3f}" for x in Ls * np.sqrt(P)) + f"   (greatest at L = tau_c = {tau:.0f})")
for d in (0.2, 0.3, 0.4):
    P = P_longmem(d, Ls)
    sl = np.polyfit(np.log(Ls[-4:]), np.log(Ls[-4:] * P[-4:]), 1)[0]
    print(f"   long memory d={d}:      P(L)    " + "  ".join(f"{x:8.4f}" for x in P))
    print(f"                           L x P(L)   " + "  ".join(f"{x:8.3f}" for x in Ls * P) + f"   (log-log slope over the last four: {sl:.3f}; 2d = {2 * d:.1f})")
    print(f"                      L x sqrt(P(L))  " + "  ".join(f"{x:8.3f}" for x in Ls * np.sqrt(P)))
print("   Reading: with scale proportional to lead (the theorist's 3d: K = eta H x lead, across designs), the forecastable")
print("   part of the supply a consumer of that scale can act on is proportional to L x P(L) (cost on modulation) or to")
print("   L x sqrt(P(L)) (fixed modulation depth). For one timescale it peaks at a lead of the order of the supply's")
print("   correlation time, so the range IS bounded by the supply. For long memory it rises without bound, as L^(2d) or")
print("   L^(d + 1/2). Result 4a is a statement per unit of supply variance at fixed scale; it does not cover this product.")
