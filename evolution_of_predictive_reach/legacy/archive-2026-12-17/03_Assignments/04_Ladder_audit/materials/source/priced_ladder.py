"""Priced ladder: which memory depths does a given signal sustain?

Second pass at the ladder model. The rungs are no longer assumed. They are
computed from the environment's entropy-convergence curve.

Environment
    A stationary binary process. An agent that conditions on the last k symbols
    faces conditional entropy h_k = H[y_t | y_{t-1..t-k}], non-increasing in k.

Harvest (upper bound, reversible limit)
    W_k = 1 - h_k / ln 2   in units of kT ln 2 per symbol read.
    The increment W_k - W_{k-1} is the structure visible only at depth k.

Cost
    A k-symbol context is k bits of memory. Each bit costs e to build and c per
    unit time to keep, with turnover d, so break-even power per bit is
    u = c + e*d. This is a modelling choice: no physical law fixes it.

Two limits for how agents share the signal
    rival      one shared resource; a cell read by anyone is used up.
               growth_k = (A * R * W_k - c*k) / (e*k) - d
               -> one winner, the depth that maximises W_k / k.
    separable  the depth-j structure is its own renewable source, shared by all
               agents of depth >= j (the nested ladder).
               -> survivors are the corners of the least concave majorant of
                  W_k whose face slope, times A, exceeds u.

Both predictions are checked here against direct integration of the dynamics.
Run:  python priced_ladder.py out.json
"""
import json
import sys

import numpy as np
from scipy.integrate import solve_ivp

LN2 = np.log(2.0)


# ---------------------------------------------------------------- environment
def mtd_process(weights, L=8):
    """Order-L binary chain: P(y_t = 1 | past) = noise/2 + sum_l w_l * y_{t-l}.

    `weights` maps lag -> weight; the remainder 1 - sum(w) is unbiased noise.
    State s encodes the last L symbols, bit (l-1) holding y_{t-l}.
    Returns p1[s] = P(next symbol = 1 | s).
    """
    noise = 1.0 - sum(weights.values())
    assert noise > 0
    s = np.arange(2 ** L)
    p1 = np.full(2 ** L, noise / 2.0)
    for lag, w in weights.items():
        p1 += w * ((s >> (lag - 1)) & 1)
    return p1


def stationary(p1, L):
    n = 2 ** L
    mask = n - 1
    s = np.arange(n)
    nxt1 = ((s << 1) & mask) | 1
    nxt0 = (s << 1) & mask
    pi = np.full(n, 1.0 / n)
    for _ in range(20000):
        new = np.zeros(n)
        np.add.at(new, nxt1, pi * p1)
        np.add.at(new, nxt0, pi * (1 - p1))
        if np.abs(new - pi).max() < 1e-15:
            pi = new
            break
        pi = new
    return pi


def entropy(p):
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())


def conditional_entropies(p1, L, kmax):
    """h_k for k = 0..kmax (nats). Exact for k <= L; constant beyond L."""
    pi = stationary(p1, L)
    s = np.arange(2 ** L)
    h = []
    for k in range(0, L + 1):
        ctx = s & ((1 << k) - 1)                     # most recent k symbols
        joint1 = np.bincount(ctx, weights=pi * p1, minlength=1 << k)
        joint0 = np.bincount(ctx, weights=pi * (1 - p1), minlength=1 << k)
        h.append(entropy(np.r_[joint0, joint1]) - entropy(joint0 + joint1))
    while len(h) <= kmax:
        h.append(h[L])
    return np.array(h[: kmax + 1])


# ------------------------------------------------------------------- ecology
def majorant_blocks(supply):
    """Pool adjacent rungs until block means strictly decrease.

    Returns a list of (mean, last_rung_index_1_based). These are the faces of
    the least concave majorant of cumulative supply, starting at the origin.
    """
    blocks = []
    for value in supply:
        total, count = float(value), 1
        while blocks and blocks[-1][0] * count <= total * blocks[-1][1]:
            t, c = blocks.pop()
            total += t
            count += c
        blocks.append((total, count))
    out, end = [], 0
    for total, count in blocks:
        end += count
        out.append((total / count, end))
    return out


def predict_separable(supply, u):
    return [end for mean, end in majorant_blocks(supply) if mean > u]


def predict_rival(W, A, u):
    k = np.arange(1, len(W))
    ratio = A * W[1:] / k
    best = int(k[np.argmax(ratio)])
    return [best] if ratio.max() > u else []


def integrate_separable(supply, c, e, d, rho=1.0, a=1.0, t_end=20000.0):
    s = np.asarray(supply, float)
    k = np.arange(1, s.size + 1)

    def rhs(t, z):
        x, p = np.exp(z[: s.size]), z[s.size:]
        g = (np.cumsum(p) - c * k) / (e * k) - d
        loads = np.cumsum(x[::-1])[::-1]
        return np.r_[g, rho * (s - p) - a * p * loads]

    z0 = np.r_[np.log(0.2) * np.ones_like(s), s]
    r = solve_ivp(rhs, [0, t_end], z0, method="LSODA", rtol=1e-10, atol=1e-12)
    return np.exp(r.y[: s.size, -1])


def integrate_rival(W, A, c, e, d, rho=1.0, a=1.0, t_end=20000.0):
    w = np.asarray(W[1:], float)
    k = np.arange(1, w.size + 1)

    def rhs(t, z):
        x, R = np.exp(z[:-1]), z[-1]
        g = (A * R * w - c * k) / (e * k) - d
        return np.r_[g, rho * (1.0 - R) - a * R * x.sum()]

    z0 = np.r_[np.log(0.2) * np.ones_like(w), 1.0]
    r = solve_ivp(rhs, [0, t_end], z0, method="LSODA", rtol=1e-10, atol=1e-12)
    return np.exp(r.y[:-1, -1])


def survivors(x, tol=1e-6):
    return (np.flatnonzero(x > tol) + 1).tolist()


# ---------------------------------------------------------------------- main
PROCESSES = {
    "Shallow (lag 1)": {1: 0.8},
    "Hidden at depth 4": {4: 0.8},
    "Fading with depth": {1: 0.413, 2: 0.206, 3: 0.103, 4: 0.052, 5: 0.026},
    "Mostly deep (1, 3, 6)": {1: 0.15, 3: 0.25, 6: 0.40},
}

if __name__ == "__main__":
    L, K = 8, 8
    A, c, e, d = 20.0, 0.5, 1.0, 0.5          # u = c + e*d = 1
    u = c + e * d
    out = {"params": dict(A=A, c=c, e=e, d=d, u=u, K=K), "processes": {}}
    for name, weights in PROCESSES.items():
        h = conditional_entropies(mtd_process(weights, L), L, K)
        W = 1.0 - h / LN2
        supply = A * np.diff(W)
        supply = np.where(supply < 1e-12, 0.0, supply)
        ps, pr = predict_separable(supply, u), predict_rival(W, A, u)
        xs = integrate_separable(supply, c, e, d)
        xr = integrate_rival(W, A, c, e, d)
        out["processes"][name] = dict(
            W=W.round(5).tolist(), supply=supply.round(4).tolist(),
            separable_pred=ps, separable_ode=survivors(xs),
            rival_pred=pr, rival_ode=survivors(xr),
            separable_density=xs.round(4).tolist(),
        )
        print(f"\n{name}")
        print("  harvest W_k (bits/symbol), k=0..8:", W.round(3).tolist())
        print("  rung supply A*dW:", supply.round(2).tolist())
        print("  rival     predicted", pr, " integrated", survivors(xr))
        print("  separable predicted", ps, " integrated", survivors(xs))
        assert pr == survivors(xr), "rival mismatch"
        assert ps == survivors(xs), "separable mismatch"

    # Supply scale: how does the sustained depth move with total power A?
    print("\nSustained depths against supply scale A (process: Mostly deep)")
    h = conditional_entropies(mtd_process(PROCESSES["Mostly deep (1, 3, 6)"], L), L, K)
    W = 1.0 - h / LN2
    out["scale"] = []
    for A_ in (2.0, 5.0, 10.0, 20.0, 80.0, 320.0, 5000.0):
        sup = np.where(A_ * np.diff(W) < 1e-12, 0.0, A_ * np.diff(W))
        row = dict(A=A_, rival=predict_rival(W, A_, u), separable=predict_separable(sup, u))
        out["scale"].append(row)
        print("  A =", A_, " rival", row["rival"], " separable", row["separable"])
    if len(sys.argv) > 1:
        json.dump(out, open(sys.argv[1], "w"), indent=1)
