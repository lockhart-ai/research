"""I007 linear model of the by-product chain, in the frequency domain.  Written afresh for I007
(the reviewer's I005 `review/rlib.py` uses the same idea; it is used here only as the thing to
compare against, in `check_00_reproduce.py`).

A signal is a dict {source name: complex transfer on N frequencies}; sources are independent and
white with variances in a dict `var`.  z = exp(-i w) is the one-step lag.

Stage (theory note, assumptions 1, 3, 6): stock deviation u, crowd's effort modulation written
as K(z) u (K has at least one lag), residual x = (1-e)(u - K u), uptake h = u - x,
u_{t+1} = r0 x_t + f_{t+1}:
    u = f / (1 - c0 z (1 - K)),   h = [e + (1-e) K] u,   c0 = r0 (1-e).
Window exploiters with k symbols: K = g z B(z), B = sum_i b_i z^(i-1)  (p_t = sum b_i u_{t-i}).
"""
import numpy as np
from scipy.linalg import solve_toeplitz

N = 1 << 14
W = 2 * np.pi * np.arange(N) / N
Z = np.exp(-1j * W)


def theta_of(e):
    Eb = -np.log(1 - e)
    return 1 / Eb - 1 / (np.exp(Eb) - 1)


def phi_of(e):
    Eb = -np.log(1 - e)
    return e / Eb


def spec(sig, var):
    S = np.zeros(N)
    for s, T in sig.items():
        S = S + var[s] * np.abs(T) ** 2
    return S


def xcov(sa, sb, var, H):
    """Cov(a_t, b_{t-tau}) for tau = -H..H, returned as array c with c[H+tau]."""
    C = np.zeros(N, complex)
    for s in sa:
        if s in sb:
            C = C + var[s] * sa[s] * np.conj(sb[s])
    c = np.real(np.fft.ifft(C))            # c[tau] = Cov(a_t, b_{t+tau}) convention check below
    # with z = exp(-iw) meaning lag, a = z^d eps gives Cov(a_t, eps_{t-d}) = var; ifft(C)[n] = mean C exp(+i w n)
    # C = z^d -> ifft nonzero at n = -d (mod N).  So Cov(a_t, b_{t-tau}) = ifft(C)[-tau].
    out = np.array([c[(-tau) % N] for tau in range(-H, H + 1)])
    return out


def acov(sig, var, H):
    return np.real(np.fft.ifft(spec(sig, var)))[:H + 1]


def add(*sigs):
    out = {}
    for sg in sigs:
        for s, T in sg.items():
            out[s] = out.get(s, 0) + T
    return out


def mul(T, sig):
    return {s: T * v for s, v in sig.items()}


def win_fit(gam, k, lead=1):
    """Regression of y_{t+lead} on y_t..y_{t-k+1}: weights and forecast variance."""
    if k == 0:
        return np.zeros(0), 0.0
    r = gam[lead:lead + k]
    try:
        b = solve_toeplitz(gam[:k], r)
    except Exception:
        G = np.array([[gam[abs(i - m)] for m in range(k)] for i in range(k)])
        b = np.linalg.lstsq(G, r, rcond=1e-13)[0]
    return b, float(r @ b)


def Bpoly(b):
    out = np.zeros(N, complex)
    for i, bi in enumerate(b):
        out = out + bi * Z ** i
    return out


# ---------------------------------------------------------------- stages
def stage_kernel(f, e, r0, K):
    c0 = r0 * (1 - e)
    u = mul(1 / (1 - c0 * Z * (1 - K)), f)
    return u, mul(e + (1 - e) * K, u)


def stage_window(f, e, r0, g, b):
    return stage_kernel(f, e, r0, g * Z * Bpoly(b) if len(b) else 0.0)


def loop_poles(e, r0, g, b):
    """Poles (in the lag-inverse plane) of 1 - c0 z + c0 g z^2 B(z); stable iff all moduli < 1."""
    c0 = r0 * (1 - e)
    poly = np.concatenate([[1.0, -c0], c0 * g * np.asarray(b, float)])   # ascending in z
    if len(b) == 0:
        return np.array([c0])
    return 1 / np.roots(poly[::-1])


def stage_slope(f, e, r0, s):
    """C1: consumers who respond to the stock they meet with uptake slope s and no memory."""
    u = mul(1 / (1 - r0 * (1 - s) * Z), f)
    return u, mul(s, u)


def stage_full(fk, fresh, e, r0, g):
    """C2: full-information exploiters.  fk: part of the feed known one step ahead (signal dict);
    fresh: the white part arriving unannounced (signal dict, possibly empty).
    p_{t+1} = c0 (1-g) p_t + c0 fresh_t + fk_{t+1};  u = p + fresh;  h = e u + (1-e) g p."""
    c0 = r0 * (1 - e)
    p = mul(1 / (1 - c0 * (1 - g) * Z), add(fk, mul(c0 * Z, fresh)))
    u = add(p, fresh)
    return u, add(mul(e, u), mul((1 - e) * g, p)), p


def feed_ar1(a):
    return {'eps': 1 / (1 - a * Z)}


def convert(h, kappa, noise_name=None):
    """f'_{t+1} = kappa h_t (+ white conversion noise as its own source)."""
    known = mul(kappa * Z, h)
    if noise_name is None:
        return known, {}
    return known, {noise_name: np.ones(N, complex)}


# ---------------------------------------------------------------- self-consistent weights
def reg_map(f, var, e, r0, g, b, k):
    """One round of plain adjustment: the regression weights of the closed-loop stock when the
    crowd uses b.  Returns None if the loop with b is unstable (no stationary state)."""
    if len(b) and np.max(np.abs(loop_poles(e, r0, g, b))) >= 1 - 1e-9:
        return None
    u, _ = stage_window(f, e, r0, g, b)
    return win_fit(acov(u, var, k + 1), k)[0]


def _jac(f, var, e, r0, g, b, k, h=1e-6):
    J = np.zeros((k, k))
    for i in range(k):
        d = np.zeros(k); d[i] = h
        up, dn = reg_map(f, var, e, r0, g, b + d, k), reg_map(f, var, e, r0, g, b - d, k)
        if up is None or dn is None:
            return None
        J[:, i] = (up - dn) / (2 * h)
    return J


def self_consistent(f, var, e, r0, g, k, starts=None, seed=0, nrand=2):
    """All stable fixed points found of b -> regression weights (the plain-adjustment map), from
    several starts (zero, the passive stock's weights, random), by Newton's method with step
    halving, falling back on heavily damped iteration.  For each: weights, largest pole modulus,
    spectral radius of the Jacobian of the plain-adjustment map at the fixed point (plain
    adjustment converges locally iff it is below 1), and whether plain adjustment started from
    b = 0 actually reaches it.  Returns a list of dicts, empty if no stable fixed point is found."""
    if k == 0:
        return [dict(b=np.zeros(0), pole=r0 * (1 - e), rho=0.0, plain=True, its=0)]
    rng = np.random.default_rng(seed)
    if starts is None:
        b_pass = win_fit(acov(stage_window(f, e, r0, 0.0, [])[0], var, k + 1), k)[0]
        starts = [np.zeros(k), b_pass] + [rng.uniform(-0.6, 0.6, k) for _ in range(nrand)]
    found = []
    for b0 in starts:
        b = np.array(b0, float); ok = False
        R = reg_map(f, var, e, r0, g, b, k)
        if R is None:
            continue
        for it in range(60):
            F = R - b
            if np.max(np.abs(F)) < 1e-11:
                ok = True; break
            J = _jac(f, var, e, r0, g, b, k)
            if J is None:
                step = 0.2 * F
            else:
                try:
                    step = np.linalg.solve(np.eye(k) - J, F)
                except np.linalg.LinAlgError:
                    step = 0.2 * F
            lam = 1.0
            while lam > 1e-4:
                Rn = reg_map(f, var, e, r0, g, b + lam * step, k)
                if Rn is not None and np.max(np.abs(Rn - b - lam * step)) < np.max(np.abs(F)):
                    break
                lam *= 0.5
            if lam <= 1e-4:
                break
            b = b + lam * step; R = Rn
        if not ok:                                   # fall back: heavily damped iteration
            b = np.array(b0, float)
            for it in range(1500):
                bn = reg_map(f, var, e, r0, g, b, k)
                if bn is None:
                    b = 0.5 * b; continue
                if np.max(np.abs(bn - b)) < 1e-11:
                    ok = True; break
                b = 0.85 * b + 0.15 * bn
        if not ok or any(np.max(np.abs(b - fd['b'])) < 1e-6 for fd in found):
            continue
        J = _jac(f, var, e, r0, g, b, k)
        rho = float(np.max(np.abs(np.linalg.eigvals(J)))) if J is not None else np.nan
        found.append(dict(b=b, pole=float(np.max(np.abs(loop_poles(e, r0, g, b)))), rho=rho, its=it))
    for fd in found:                                 # does plain adjustment from zero get there?
        b = np.zeros(k); plain = False
        for it in range(300):
            bn = reg_map(f, var, e, r0, g, b, k)
            if bn is None:
                break
            if np.max(np.abs(bn - b)) < 1e-9:
                plain = np.max(np.abs(bn - fd['b'])) < 1e-5; break
            b = bn
        fd['plain'] = bool(plain)
    return found


# ---------------------------------------------------------------- readers
def window_shares(gam, ks, whole=200, lead=1):
    full = win_fit(gam, whole, lead)[1]
    return np.array([win_fit(gam, k, lead)[1] for k in ks]) / full, full


def recursive_fit(S, m, gam, tries=6, seed=0):
    """Best linear recursive reader with m numbers: forecast q_{t+1} = [Nm(z)/D(z)] u_t with
    deg Nm <= m-1, D monic of degree m, D's zeros outside the unit circle.  Minimises the one-step
    error variance mean_w S |1 - z Nm/D|^2.  Returns the least error found (an upper bound on the
    true least error) - never worse than the m-symbol window, which is the case D = 1."""
    from scipy.optimize import minimize
    zp = np.array([Z ** i for i in range(m + 1)])

    def unpack(x):
        num = x[:m] @ zp[:m]
        den = 1 + x[m:] @ zp[1:m + 1]
        return num, den

    def stable(x):
        poly = np.concatenate([[1.0], x[m:]])          # ascending in z
        rts = np.roots(poly[::-1]) if np.any(np.abs(x[m:]) > 0) else np.array([np.inf])
        rts = rts[np.isfinite(rts)]
        return len(rts) == 0 or np.min(np.abs(rts)) > 1.0 + 1e-6

    def J(x):
        if not stable(x):
            return 1e6 * gam[0]
        num, den = unpack(x)
        return float(np.mean(S * np.abs(1 - Z * num / den) ** 2))

    bw = win_fit(gam, m)[0]
    best = (J(np.concatenate([bw, np.zeros(m)])), np.concatenate([bw, np.zeros(m)]))
    rng = np.random.default_rng(seed)
    starts = [np.concatenate([bw, np.zeros(m)])]
    # start from a long window predictor reduced by Prony's method (denominator from the tail)
    L = 60
    pi = win_fit(gam, L)[0]
    try:
        A = np.array([[pi[m + i - 1 - jx] for jx in range(m)] for i in range(L - m)])
        d = np.linalg.lstsq(A, -pi[m:], rcond=None)[0]
        numc = np.array([pi[i] + sum(d[jx] * pi[i - 1 - jx] for jx in range(min(i, m))) for i in range(m)])
        starts.append(np.concatenate([numc, d]))
    except Exception:
        pass
    for _ in range(tries):
        rr = rng.uniform(0.2, 0.9, m) * np.exp(1j * rng.uniform(0, np.pi, m))
        poly = np.array([1.0])
        i = 0
        while i < m:
            if i + 1 < m and rng.random() < 0.6:
                poly = np.convolve(poly, [1, -2 * rr[i].real, abs(rr[i]) ** 2]); i += 2
            else:
                poly = np.convolve(poly, [1, -rr[i].real * rng.choice([-1, 1])]); i += 1
        starts.append(np.concatenate([bw + 0.1 * rng.normal(size=m), poly[1:m + 1]]))
    for x0 in starts:
        if not stable(x0):
            continue
        for method in ('BFGS', 'Nelder-Mead'):
            try:
                r = minimize(J, x0, method=method, options=dict(maxiter=4000) if method == 'BFGS' else dict(maxiter=6000, xatol=1e-10, fatol=1e-16))
                if r.fun < best[0]:
                    best = (float(r.fun), r.x)
                x0 = r.x if stable(r.x) else x0
            except Exception:
                pass
    return best


def hankel_rank(gam, n=14, tol=1e-9):
    Hk = np.array([[gam[1 + i + m] for m in range(n)] for i in range(n)])
    sv = np.linalg.svd(Hk, compute_uv=False)
    return int(np.sum(sv > tol * sv[0])), sv
