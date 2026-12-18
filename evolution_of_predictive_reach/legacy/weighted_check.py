"""Does the core result survive when sources need different amounts of memory?

Generalisation: unlocking source j takes m_j units of memory (m_j > 0, any size),
so a type that taps sources 1..k holds M_k = m_1 + ... + m_k units.

    growth_k = sum_{j<=k} (p_j - u*m_j) / (e*M_k)
    return number of source j:  R_j = S_j / (u*m_j)

Claimed equilibrium: pool adjacent sources until the block return numbers
(sum of S over sum of u*m) strictly decrease. The last type of each block with
return above 1 survives, with
    T_j = (rho/a) * max(R_block(j) - 1, 0),   p_j = S_j / (1 + (a/rho)*T_j).

This script checks that claim against direct integration of the dynamics on
random cases, and checks the three exact statements in the weighted form.

Run:  python weighted_check.py
"""
import numpy as np
from scipy.integrate import solve_ivp

C, E, D, RHO, AA = 0.5, 1.0, 0.5, 1.0, 1.0
U = C + E * D


def pool(S, m):
    blocks = []                                   # (sum S, sum m, count)
    for s, w in zip(S, m):
        ts, tw, n = float(s), float(w), 1
        while blocks and blocks[-1][0] * tw <= ts * blocks[-1][1]:
            ps, pw, pn = blocks.pop()
            ts, tw, n = ts + ps, tw + pw, n + pn
        blocks.append((ts, tw, n))
    return blocks


def equilibrium(S, m):
    R = np.empty(len(S))
    ends, start = [], 0
    for ts, tw, n in pool(S, m):
        R[start:start + n] = ts / (U * tw)
        start += n
        if ts / (U * tw) > 1:
            ends.append(start)
    tail = (RHO / AA) * np.maximum(R - 1.0, 0.0)
    x = -np.diff(tail, append=0.0)
    p = S / (1.0 + (AA / RHO) * tail)
    return x, p, ends


def integrate(S, m, t_end=6000.0):
    K = len(S)
    M = np.cumsum(m)

    def rhs(t, z):
        x, p = np.exp(z[:K]), z[K:]
        g = (np.cumsum(p) - C * M) / (E * M) - D
        loads = np.cumsum(x[::-1])[::-1]
        return np.r_[g, RHO * (S - p) - AA * p * loads]

    r = solve_ivp(rhs, [0, t_end], np.r_[np.log(0.2) * np.ones(K), S], method="LSODA",
                  rtol=1e-10, atol=1e-12)
    return np.exp(r.y[:K, -1]), r.y[K:, -1]


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    worst = 0.0
    n_cases = 40
    for case in range(n_cases):
        K = int(rng.integers(3, 9))
        m = rng.uniform(0.5, 4.0, K)              # memory needed per source
        S = rng.uniform(0.3, 6.0, K) * m          # so return numbers scatter around 1 to 6
        x, p, ends = equilibrium(S, m)
        xi, pi = integrate(S, m)
        err = max(np.abs(x - xi).max(), np.abs(p - pi).max())
        worst = max(worst, err)
    print(f"weighted pooling against direct integration, {n_cases} random cases: largest error {worst:.1e}")

    # the three exact statements, weighted form, on larger random ladders
    pin, mono, inv = 0.0, True, True
    for case in range(300):
        K = 40
        m = rng.uniform(0.5, 4.0, K)
        S = 12.0 * 0.92 ** np.arange(K) * np.exp(0.6 * rng.standard_normal(K)) * m
        x, p, ends = equilibrium(S, m)
        start = 0
        for ts, tw, n in pool(S, m):              # pinning
            if ts / (U * tw) > 1:
                pin = max(pin, abs(p[start:start + n].sum() / (U * m[start:start + n].sum()) - 1.0))
            start += n
        prev = set()
        for k in range(1, K + 1):                 # one-way displacement
            _, pk, ek = equilibrium(S[:k], m[:k])
            if not (set(ek) - {k}) <= prev:
                mono = False
            # invasion: resident top type breaks even -> next type grows iff R_{k+1} > 1
            if ek and ek[-1] == k and k < K:
                surplus = (pk - U * m[:k]).sum() + S[k] - U * m[k]
                if (surplus > 1e-12) != (S[k] / (U * m[k]) > 1 + 1e-12):
                    inv = False
            prev = set(ek)
    print(f"pinning: largest deviation of a claimed block's realized return from 1: {pin:.1e}")
    print(f"one-way displacement held at every depth of 300 ladders: {mono}")
    print(f"invasion condition equals 'untouched return above 1' in every case: {inv}")
