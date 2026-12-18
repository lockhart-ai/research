"""Reviewer's own implementation of the linear by-product chain for I005 (review of 2026-12-18).

Independent of the theorist's checks/chain.py: that file builds a state space and solves a
Lyapunov equation; this one works in the frequency domain.  Every signal is a dict
{source name: transfer function sampled on N frequencies}; independent white sources of stated
variance.  Autocovariances come from an inverse FFT of the spectrum; window readers from the
normal equations.  L is the one-step lag, written z = exp(-i w).

Conventions (the theory note's): stock before harvest u, residual x = (1-e)(u - g p) with p the
consumers' forecast of u made one step before, uptake h = u - x, u_{t+1} = r0 x_t + f_{t+1},
by-product f'_{t+1} = kappa h_t (or through a pool of turnover mu), c0 = r0 (1-e).
"""
import numpy as np

N = 1 << 15
W = 2 * np.pi * np.arange(N) / N
Z = np.exp(-1j * W)


def spec(sig, var):
    """Spectrum on the grid of a signal given as {source: transfer}, var = {source: variance}."""
    S = np.zeros(N)
    for s, T in sig.items():
        S += var[s] * np.abs(T) ** 2
    return S


def acov(S, H):
    """Autocovariances gamma_0..gamma_H from a spectrum sampled on the grid."""
    return np.real(np.fft.ifft(S))[:H + 1]


def add(*sigs):
    out = {}
    for sg in sigs:
        for s, T in sg.items():
            out[s] = out.get(s, 0) + T
    return out


def mul(T, sig):
    return {s: T * v for s, v in sig.items()}


def levinson(gam):
    """One-step errors mse[0..K] and partial autocorrelations pac[1..K]."""
    K = len(gam) - 1
    mse, pac, phi = [gam[0]], [], np.zeros(0)
    for k in range(1, K + 1):
        num = gam[k] - (phi @ gam[k - 1:0:-1][:k - 1] if k > 1 else 0.0)
        kk = num / mse[-1] if mse[-1] > 1e-300 else 0.0
        phi = np.concatenate([phi - kk * phi[::-1], [kk]])
        mse.append(mse[-1] * (1 - kk * kk)); pac.append(kk)
    return np.array(mse), np.array(pac)


def window_weights(gam, k, lead=1):
    """Least-squares weights of y_{t+lead} on y_t .. y_{t-k+1}, and the forecast variance."""
    if k == 0:
        return np.zeros(0), 0.0
    G = np.array([[gam[abs(i - m)] for m in range(k)] for i in range(k)])
    r = np.array([gam[lead + i] for i in range(k)])
    b = np.linalg.lstsq(G, r, rcond=1e-13)[0]
    return b, float(r @ b)


def fvar(gam, k, lead=1):
    return window_weights(gam, k, lead)[1]


# ---- feeds -----------------------------------------------------------------
def feed_ar1(a):
    return {'eps': 1.0 / (1 - a * Z)}


def feed_spectrum_only(S):
    """A feed known only by its spectrum (for passive chains and window forecasters): one
    pseudo-source whose transfer is sqrt(S) (phase is irrelevant to an own-record reader)."""
    return {'eps': np.sqrt(S).astype(complex)}


# ---- stages ----------------------------------------------------------------
def stage_passive(f, e, r0):
    c0 = r0 * (1 - e)
    u = mul(1 / (1 - c0 * Z), f)
    return u, mul(e, u)


def stage_fullinfo_first(a, e, r0, g):
    """Position 1 with full-information forecasters (know the feed's state): AR(1) feed only."""
    c0 = r0 * (1 - e)
    P = Z * (c0 + a / (1 - a * Z)) / (1 - c0 * (1 - g) * Z)
    U = P + 1.0
    return {'eps': U}, {'eps': e * U + (1 - e) * g * P}


def stage_fullinfo(f_known, e, r0, g, fresh=None):
    """Position j >= 2 with full-information forecasters.  f_known: the part of the feed known
    one step ahead (kappa h of the stage above, or the pool's output); fresh = name of the white
    noise source added to this feed and not forecastable (None: no conversion noise)."""
    c0 = r0 * (1 - e)
    den = 1 - c0 * (1 - g) * Z
    f = dict(f_known)
    if fresh is None:
        u = mul(1 / den, f)
        return u, mul(e + (1 - e) * g, u)
    # u_{t+1} = c0 (1-g) u_t + c0 g eta_t + f_known_{t+1} + eta_{t+1};  h = [e+(1-e)g] u - (1-e) g eta
    u = add(mul(1 / den, f), {fresh: (1 + c0 * g * Z) / den})
    h = add(mul(e + (1 - e) * g, u), {fresh: -(1 - e) * g * np.ones(N, complex)})
    return u, h


def stage_window(f, e, r0, g, b):
    """Forecasters confined to the last k values of their own stock, p_t = sum_i b_i u_{t-i}."""
    c0 = r0 * (1 - e)
    Bk = sum(bi * Z ** i for i, bi in enumerate(b)) if len(b) else 0.0
    den = 1 - c0 * Z + c0 * g * Z ** 2 * Bk
    u = mul(1 / den, f)
    return u, mul(e + (1 - e) * g * Z * Bk, u)


def stage_window_selfconsistent(f, var, e, r0, g, k, iters=400, damp=0.3, tol=1e-12):
    """Weights b that are the regression of the stock on its own last k values in the closed loop
    (I003's self-consistent equilibrium for a crowd of k-symbol readers).  Damped iteration."""
    b = np.zeros(k)
    for it in range(iters):
        u, h = stage_window(f, e, r0, g, b)
        gam = acov(spec(u, var), k + 2)
        bn, _ = window_weights(gam, k, 1)
        if np.max(np.abs(bn - b)) < tol:
            b = bn; break
        b = (1 - damp) * b + damp * bn
    c0 = r0 * (1 - e)
    poly = np.concatenate([[1.0, -c0], c0 * g * b])        # 1 - c0 z + c0 g z^2 Bk(z), ascending in z
    roots = np.roots(poly[::-1])
    stable = bool(np.all(np.abs(roots) > 1 + 1e-9))        # zeros in z must lie outside the unit circle
    u, h = stage_window(f, e, r0, g, b)
    return u, h, b, stable, it


def convert(h, kappa, mu=1.0, fresh=None):
    """By-product stream f'_{t+1} from uptake h_t.  Returns (known part, full feed)."""
    T = kappa * mu * Z / (1 - (1 - mu) * Z)
    known = mul(T, h)
    if fresh is None:
        return known, known
    return known, add(known, {fresh: np.ones(N, complex)})


def hankel_sv(gam, n=8):
    """Singular values of the n x n Hankel matrix of gamma_1.. (their number above round-off is the
    least number of values a recursive linear reader must keep for the exact own-record forecast)."""
    Hk = np.array([[gam[1 + i + m] for m in range(n)] for i in range(n)])
    return np.linalg.svd(Hk, compute_uv=False)
