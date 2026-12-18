"""I007 nonlinear, mass-conserving simulator of the by-product chain, vectorised over an ensemble
of C chains ("configs") that share the same random numbers.  Written afresh for I007; the model is
the one of the I005 reviewer's `R4_nonlinear.py` part B (which is used only for comparison).

Per step and per chain, at one position:
    U_t   = r0 X_{t-1} + F_t                         stock before harvest (F >= 0 by construction)
    E_t   = max(0, Ebar + modulation_t)              total effort, never negative
    H_t   = U_t (1 - exp(-E_t))                      mass-action uptake, 0 <= H <= U
    X_t   = U_t - H_t                                residual, >= 0
    F'_{t+1} = max(0, kappa H_t + nu * (mean flux) * xi)     by-product feed of the next position
Nothing is linearised.  Modes of the crowd at a position:
  'win'    modulation = g * sum_i b_i (U_{t-i} - Uref) / Uref   (k-symbol exploiters; g = 0 passive;
           a lagged responder is the same with b fixed by hand)
  'slope'  modulation = gs * (U_t - Uref) / Uref                 (C1: responds to the stock met)
  'full'   modulation = g * (r0 X_{t-1} + known part of F_t - Uref) / Uref   (C2: full information)
  'refuge' H = max(0, U - Xbar)                                   (C1': fixed residual)
"""
import numpy as np


def make_feed(a, sigma, T, eps):
    """External feed, shape (T, C); a, sigma arrays (C,); eps shared standard normal (T,)."""
    C = len(a); F = np.empty((T, C)); F[0] = 1.0
    for t in range(1, T):
        F[t] = np.maximum(0.0, 1.0 + a * (F[t - 1] - 1.0) + sigma * eps[t])
    return F


def run_stage(Fin, e, r0, mode, g, b=None, Uref=None, Fknown=None, Xbar=None, T=None):
    """One position for C chains.  Returns U, E, H of shape (T, C)."""
    T = Fin.shape[0] if T is None else T
    C = Fin.shape[1]
    Ebar = -np.log(1 - e)
    U = np.empty((T, C)); E = np.empty((T, C)); H = np.empty((T, C))
    x = Uref * (1 - e) if Uref is not None else Fin[:T].mean(0) * (1 - e) / (1 - r0 * (1 - e))
    if mode == 'win':
        K = b.shape[0]                       # b has shape (K, C); unused rows are zero
        hist = np.tile(Uref, (max(K, 1), 1))  # hist[i] = stock i+1 steps back
        gb = g * b / Uref
        cst = (gb * Uref).sum(0) if K else 0.0
        one_m_exp = np.empty(C)
        for t in range(T):
            u = r0 * x + Fin[t]
            ee = Ebar + (gb * hist).sum(0) - cst if K else Ebar + 0.0
            np.maximum(ee, 0.0, out=ee)
            h = u * -np.expm1(-ee); x = u - h
            U[t] = u; E[t] = ee; H[t] = h
            if K > 1:
                hist[1:] = hist[:-1]
            if K:
                hist[0] = u
    elif mode == 'slope':
        gs = g / Uref
        for t in range(T):
            u = r0 * x + Fin[t]
            ee = np.maximum(0.0, Ebar + gs * (u - Uref))
            h = u * (1 - np.exp(-ee)); x = u - h
            U[t] = u; E[t] = ee; H[t] = h
    elif mode == 'full':
        gs = g / Uref
        for t in range(T):
            p = r0 * x + Fknown[t]
            u = r0 * x + Fin[t]
            ee = np.maximum(0.0, Ebar + gs * (p - Uref))
            h = u * (1 - np.exp(-ee)); x = u - h
            U[t] = u; E[t] = ee; H[t] = h
    elif mode == 'refuge':
        for t in range(T):
            u = r0 * x + Fin[t]
            h = np.maximum(0.0, u - Xbar); x = u - h
            U[t] = u; H[t] = h
            E[t] = -np.log(np.maximum(1 - h / np.maximum(u, 1e-300), 1e-300))
    return U, E, H


def next_feed(H, kappa, nu_abs, xi):
    """F'_{t+1} = max(0, kappa H_t + nu_abs xi_{t+1}); first value set to kappa H_0."""
    Fk = np.concatenate([kappa * H[:1], kappa * H[:-1]])          # known part
    F = np.maximum(0.0, Fk + nu_abs * xi[:, None])
    return F, Fk


# ----------------------------------------------------------------- statistics on one series
def autocov(y, H):
    yc = y - y.mean(); n = len(yc)
    return np.array([yc[:n - h] @ yc[h:] / n for h in range(H + 1)])


def win_weights(y, k):
    from scipy.linalg import solve_toeplitz
    gam = autocov(y, k)
    return solve_toeplitz(gam[:k], gam[1:k + 1])


def win_forecast(y, w, mean):
    """q_t = sum_i w_i (y_{t-i} - mean), aligned with y (first len(w) entries set to 0)."""
    k = len(w); yc = y - mean; q = np.zeros(len(y))
    for i in range(k):
        q[k:] += w[i] * yc[k - 1 - i:len(y) - 1 - i]
    return q


def h_hist(x, bins=400):
    c, edges = np.histogram(x, bins=bins); w = edges[1] - edges[0]; p = c[c > 0] / c.sum()
    return -(p * np.log(p)).sum() + np.log(w) + (np.count_nonzero(c) - 1) / (2 * len(x))


def mi_hist(x, y, bins=48):
    """Mutual information (nats) of two scalars from an equal-occupancy two-dimensional histogram,
    with the Miller-Madow correction.  A lower bound up to bias (binning discards information)."""
    n = len(x)
    rx = np.searchsorted(np.sort(x), x, side='right') - 1
    ry = np.searchsorted(np.sort(y), y, side='right') - 1
    ix = np.minimum(rx * bins // n, bins - 1); iy = np.minimum(ry * bins // n, bins - 1)
    c = np.bincount(ix * bins + iy, minlength=bins * bins).astype(float)
    p = c[c > 0] / n
    mi = (p * np.log(p)).sum() + 2 * np.log(bins)
    return mi - (np.count_nonzero(c) - 2 * bins + 1) / (2 * n)


def reader_stats(U, E, Uref, ks=(1, 2, 3, 4, 6, 8, 12), burn=5000, mi=False):
    """Lone window readers on one chain's stock series.  Weights are fitted on the first half and
    everything is evaluated on the second half (out of sample).
    Returns dict: share[k] (forecast variance over that of 12 symbols), r2[k] (out-of-sample
    fraction of the stock's variance forecast), G[k] (gain by matched removal per unit of
    modulation coefficient, divided by the mean stock - the reviewer's figure), v[k]
    (assumption 11: (G/(phi mean stock))^2 / Var(modulation), with phi the mean catch factor),
    held[k] (mutual information of forecast and next stock, if mi)."""
    y = U[burn:]; Ecut = E[burn:]; n = len(y) // 2
    y1, y2, E2 = y[:n], y[n:], Ecut[n:]
    mean1 = y1.mean()
    phiE = np.where(E2 > 1e-9, (1 - np.exp(-E2)) / np.maximum(E2, 1e-9), 1.0)
    out = dict(share={}, r2={}, G={}, v={}, held={})
    kmax = max(ks)
    for k in ks:
        w = win_weights(y1, k)
        q = win_forecast(y2, w, mean1)[kmax:]
        uu = y2[kmax:]; ph = phiE[kmax:]
        res = uu - mean1 - q
        out['r2'][k] = 1 - res.var() / uu.var()
        m = q / Uref
        G = np.mean(m * uu * ph) - np.mean(np.roll(m, len(m) // 2) * uu * ph)
        out['G'][k] = G / uu.mean()
        out['v'][k] = (G / (ph.mean() * uu.mean())) ** 2 / max(m.var(), 1e-300)
        if mi and k in (1, 4, 12):
            out['held'][k] = mi_hist(q, uu)
    for k in ks:
        out['share'][k] = out['r2'][k] / out['r2'][kmax]
    return out
