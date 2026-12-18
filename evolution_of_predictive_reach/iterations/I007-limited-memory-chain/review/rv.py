"""Reviewer's own library for the review of I007 (written afresh; nothing imported from the
theorist's lm.py or nl.py).

Linear model in the frequency domain.  z = exp(-i w) is the one-step lag.  A signal is a complex
array of shape (NS, N): its transfer from each of NS independent white sources (source 0 is the
feed's innovation, source j >= 1 the conversion noise entering position j + 1, the last sources are
spare for read-out noise).  `var` holds the sources' variances.

Stage (deviations from means; u stock before harvest, crowd's effort modulation K(z) u with at
least one lag in K, residual x = (1 - e)(u - K u), uptake h = u - x, u_{t+1} = r0 x_t + f_{t+1}):
    u = f / (1 - c0 z (1 - K)),   h = [e + (1 - e) K] u,   c0 = r0 (1 - e).
A crowd that holds a set of linear features G_i(z) of its own stock (window lags z^i, exponential
filters (1 - rho)/(1 - rho z), ...) and commits one step ahead has K = g z sum_i w_i G_i.

Readers: regression of u_{t+lead} on any set of linear features of u_t, optionally each read with
independent noise.  The exact forecast from the whole own record is taken from the spectral
factorisation (Kolmogorov-Szego), not from a long window, as an independent route.
"""
import itertools
import numpy as np

NS = 16


class Grid:
    def __init__(self, logn=12):
        self.N = 1 << logn
        self.W = 2 * np.pi * np.arange(self.N) / self.N
        self.Z = np.exp(-1j * self.W)


G = Grid(12)


def set_grid(logn):
    global G
    G = Grid(logn)


def theta_of(e):
    Eb = -np.log(1 - e)
    return 1 / Eb - 1 / (np.exp(Eb) - 1)


def zeros():
    return np.zeros((NS, G.N), complex)


def feed_ar1(a):
    f = zeros(); f[0] = 1 / (1 - a * G.Z); return f


def feed_mix(aa, ww):
    """Sum of AR(1) components driven by independent sources placed in the spare slots NS-1, NS-2, ...
    (a feed with several time scales; with many log-spaced components a stand-in for long memory)."""
    f = zeros()
    for i, (a, w) in enumerate(zip(aa, ww)):
        f[NS - 1 - i] = w / (1 - a * G.Z)
    return f


def spec(sig, var):
    return (var[:, None] * np.abs(sig) ** 2).sum(0)


def acov(S, H):
    return np.real(np.fft.ifft(S))[:H + 1]


def winding(D):
    ph = np.unwrap(np.angle(np.concatenate([D, D[:1]])))
    return int(np.round((ph[-1] - ph[0]) / (2 * np.pi)))


def stage(f, e, r0, K=0.0, n_eff=None):
    """Returns u, h, stable?  n_eff: optional additive noise in the crowd's effort modulation (a
    signal array), e.g. common read-out noise of the crowd."""
    c0 = r0 * (1 - e)
    D = 1 - c0 * G.Z * (1 - K) * np.ones(G.N)
    ok = winding(D) == 0 and np.min(np.abs(D)) > 1e-9
    num = f if n_eff is None else f - c0 * G.Z * n_eff
    u = num / D
    h = (e + (1 - e) * K) * u
    if n_eff is not None:
        h = h + (1 - e) * n_eff
    return u, h, ok


def convert(h, kappa, j=None, pool=1.0):
    """Feed of the next position.  pool = 1: f'_{t+1} = kappa h_t.  pool = d < 1: the by-product
    passes through a well-mixed pool that releases a fraction d per step,
    f'_{t+1} = d P_t, P_t = (1 - d) P_{t-1} + kappa h_t.  j: slot for white conversion noise."""
    f = kappa * G.Z * h * (pool / (1 - (1 - pool) * G.Z))
    if j is not None:
        f = f.copy(); f[j] = f[j] + 1.0
    return f


# ---------------------------------------------------------------- features
def feat_window(k, first=0):
    return [G.Z ** i for i in range(first, first + k)]


def feat_exp(taus):
    out = []
    for tau in taus:
        rho = 1 - 1 / tau
        out.append((1 - rho) / (1 - rho * G.Z))
    return out


def fit(S, feats, lead=1, noise=0.0):
    """Regression of u_{t+lead} on features G_i u_t.  noise: relative standard deviation of
    independent read-out noise on each feature (relative to that feature's own standard deviation).
    Returns weights, forecast variance."""
    if len(feats) == 0:
        return np.zeros(0), 0.0
    F = np.array(feats)
    C = ((F * S) @ F.conj().T).real / G.N
    c = ((S * G.Z ** (-lead)) @ F.conj().T).real / G.N
    if noise:
        C = C + np.diag(noise ** 2 * np.diag(C))
    w = np.linalg.lstsq(C, c, rcond=1e-12)[0]
    return w, float(c @ w)


def whole_record(S, lead=1):
    """Exact forecast variance of u_{t+lead} from the whole own past, by spectral factorisation:
    error = s2 sum_{i<lead} psi_i^2, with log S = sum c_k e^{-iwk}, psi(z) = exp(sum_{k>0} c_k z^k)."""
    c = np.real(np.fft.ifft(np.log(np.maximum(S, 1e-300))))
    s2 = np.exp(c[0])
    if lead == 1:
        return float(S.mean() - s2), float(s2)
    half = G.N // 2
    cp = np.zeros(G.N); cp[1:half] = c[1:half]
    psi = np.real(np.fft.ifft(np.exp(np.fft.fft(cp))))
    err = s2 * np.sum(psi[:lead] ** 2)
    return float(S.mean() - err), float(err)


def n_at(shares, ks, level):
    for k, s in zip(ks, shares):
        if s >= level:
            return k
    return None


def window_profile(S, ks=range(1, 21), lead=1, noise=0.0, full=None):
    full = whole_record(S, lead)[0] if full is None else full
    return np.array([fit(S, feat_window(k), lead, noise)[1] for k in ks]) / full


def best_subset(S, bank, m, lead=1, noise=0.0):
    best = (-1.0, None)
    for idx in itertools.combinations(range(len(bank)), m):
        v = fit(S, [bank[i] for i in idx], lead, noise)[1]
        if v > best[0]:
            best = (v, idx)
    return best


# ---------------------------------------------------------------- self-consistent crowd
def crowd_kernel(g, w, feats):
    K = np.zeros(G.N, complex)
    for wi, Gi in zip(w, feats):
        K = K + wi * Gi
    return g * G.Z * K


def reg_map(f, var, e, r0, g, w, feats, noise=0.0):
    u, _, ok = stage(f, e, r0, crowd_kernel(g, w, feats))
    if not ok:
        return None
    return fit(spec(u, var), feats, 1, noise)[0]


def jac(f, var, e, r0, g, w, feats, noise=0.0, h=1e-6):
    m = len(w); Jm = np.zeros((m, m))
    for i in range(m):
        d = np.zeros(m); d[i] = h
        up = reg_map(f, var, e, r0, g, w + d, feats, noise); dn = reg_map(f, var, e, r0, g, w - d, feats, noise)
        if up is None or dn is None:
            return None
        Jm[:, i] = (up - dn) / (2 * h)
    return Jm


def self_consistent(f, var, e, r0, g, feats, noise=0.0, w0=None, tol=1e-10):
    """Fixed point of w -> regression weights of the closed-loop stock on the crowd's own features.
    Newton with step halving from w0 (default zero), falling back on heavily damped iteration.
    Returns dict(w, ok, eig) with eig the eigenvalues of the plain-adjustment map's Jacobian:
    batch replacement converges locally iff max |eig| < 1; slow continual adjustment (dw/dt =
    R(w) - w) converges locally iff max Re(eig) < 1."""
    m = len(feats)
    if m == 0:
        return dict(w=np.zeros(0), ok=True, eig=np.zeros(0))
    w = np.zeros(m) if w0 is None else np.array(w0, float)
    R = reg_map(f, var, e, r0, g, w, feats, noise)
    if R is None:
        w = np.zeros(m); R = reg_map(f, var, e, r0, g, w, feats, noise)
    ok = False
    for it in range(80):
        F = R - w
        if np.max(np.abs(F)) < tol:
            ok = True; break
        Jm = jac(f, var, e, r0, g, w, feats, noise)
        try:
            step = np.linalg.solve(np.eye(m) - Jm, F) if Jm is not None else 0.2 * F
        except np.linalg.LinAlgError:
            step = 0.2 * F
        lam = 1.0; Rn = None
        while lam > 1e-4:
            Rn = reg_map(f, var, e, r0, g, w + lam * step, feats, noise)
            if Rn is not None and np.max(np.abs(Rn - w - lam * step)) < np.max(np.abs(F)):
                break
            lam *= 0.5
        if lam <= 1e-4:
            break
        w = w + lam * step; R = Rn
    if not ok:
        w = np.zeros(m)
        for it in range(3000):
            R = reg_map(f, var, e, r0, g, w, feats, noise)
            if R is None:
                w = 0.5 * w; continue
            if np.max(np.abs(R - w)) < tol:
                ok = True; break
            w = 0.9 * w + 0.1 * R
    Jm = jac(f, var, e, r0, g, w, feats, noise) if ok else None
    eig = np.linalg.eigvals(Jm) if Jm is not None else np.array([np.nan])
    return dict(w=w, ok=ok, eig=eig)


# ---------------------------------------------------------------- chains
def chain(a, e, r0, crowd, J, g=1.0, kappa=0.5, nu=0.02, sigma=0.1, pool=1.0, f1=None, var1=None,
          wnoise=0.0, cnoise=0.0, warm=True, fresh1=None):
    """Feeds and stocks down a chain in which every position holds the same kind of crowd.
    crowd: None (passive, constant fraction), ('feats', list of features), ('kernel', K) for a
    hand-set kernel, ('slope', s), ('full',) for full-information forecasters.
    wnoise: independent read-out noise on each of the crowd members' features (enters their
    regression only: it averages out over a large crowd).  cnoise: read-out noise common to the
    crowd, relative to each feature's standard deviation (it is written into the stock).
    Returns a list over positions j = 1..J of dicts: f (feed), var, u (the crowd's stock), probe
    (the stock a lone reader would meet if its own position were constant-fraction), w, ok, eig."""
    c0 = r0 * (1 - e); gamma = kappa * e / (1 - c0)
    f = feed_ar1(a) if f1 is None else f1
    var = np.zeros(NS) if var1 is None else var1.copy()
    if var1 is None:
        var[0] = sigma ** 2
    out = []; w_prev = None; fk = None
    for j in range(1, J + 1):
        probe, _, _ = stage(f, e, r0, 0.0)
        rec = dict(f=f, var=var.copy(), probe=probe, ok=True, w=None, eig=None)
        if crowd is None:
            u, h, ok = stage(f, e, r0, 0.0)
        elif crowd[0] == 'kernel':
            u, h, ok = stage(f, e, r0, crowd[1]); rec['ok'] = ok
        elif crowd[0] == 'slope':
            s = crowd[1]
            u = f / (1 - r0 * (1 - s) * G.Z); h = s * u; ok = True
        elif crowd[0] == 'full':
            # full information: p_t = E[u_t | chain state at t-1] = u_t minus the part of the feed
            # that arrives unannounced (the feed's innovation at position 1, conversion noise below).
            fresh = zeros()
            src = 0 if j == 1 else j - 1
            if j == 1:
                if fresh1 is None:
                    fresh[0] = 1.0
                else:
                    fresh = fresh1.copy()
            elif nu > 0:
                fresh[src] = 1.0
            # u = p + fresh; p_{t+1} = c0 (u_t - g p_t) + (f_{t+1} - fresh_{t+1})
            p = (c0 * G.Z * fresh + (f - fresh)) / (1 - c0 * (1 - g) * G.Z)
            u = p + fresh; h = e * u + (1 - e) * g * p; ok = True
        else:
            feats = crowd[1]
            sc = self_consistent(f, var, e, r0, g, feats, noise=np.hypot(wnoise, cnoise), w0=w_prev if warm else None)
            rec.update(w=sc['w'], ok=sc['ok'], eig=sc['eig'])
            K = crowd_kernel(g, sc['w'], feats)
            n_eff = None
            if cnoise and sc['ok']:
                u0, _, _ = stage(f, e, r0, K)
                S0 = spec(u0, var); n_eff = zeros()
                # common read-out noise: one spare source per feature, scaled by that feature's sd
                # (computed without the noise; a first-order treatment)
                for i, Gi in enumerate(feats):
                    sd = np.sqrt(np.mean(S0 * np.abs(Gi) ** 2))
                    slot = NS - 1 - i
                    var[slot] = 1.0
                    n_eff[slot] = n_eff[slot] + g * sc['w'][i] * cnoise * sd * G.Z
            u, h, ok = stage(f, e, r0, K, n_eff)
            w_prev = sc['w']
            rec['var'] = var.copy()
        rec['u'] = u; rec['stable'] = ok
        out.append(rec)
        if not (rec['ok'] and ok):
            break
        f = convert(h, kappa, j if nu > 0 else None, pool)
        if nu > 0:
            var[j] = (nu * gamma ** j) ** 2
    return out


# ---------------------------------------------------------------- nonlinear, mass-conserving simulation
def sim_feed(a, sigma, T, rng):
    F = np.empty(T); F[0] = 1.0; eps = rng.normal(size=T)
    for t in range(1, T):
        F[t] = max(0.0, 1.0 + a * (F[t - 1] - 1.0) + sigma * eps[t])
    return F


def sim_stage(Fin, e, r0, g, mode, par, Uref, adapt=None):
    """One position, C chains in parallel (Fin shape (T, C)), nothing linearised.
        U_t = r0 X_{t-1} + F_t;  E_t = max(0, Ebar + g p_t / Uref);  H_t = U_t (1 - exp(-E_t));  X_t = U_t - H_t.
    mode 'win': p_t = sum_i b_i (U_{t-i} - Uref), par = b of shape (k, C).
    mode 'exp': the crowd keeps m exponential averages of its own stock with fixed retentions
        rho (shape (m, C)); y_i,t = rho_i y_i,t-1 + (1 - rho_i)(U_t - Uref); p_t = sum_i w_i (y_i,t-1 + xi_i,t),
        par = dict(rho, w, cn) with cn the standard deviation of read-out noise common to the crowd.
    mode 'lag': p_t = beta (U_{t-d} - Uref), par = (beta (C,), d).
    mode 'slope': E_t = max(0, Ebar + s (U_t - Uref)/Uref) (responds to the stock met), par = s (C,).
    mode 'full': p_t = r0 X_{t-1} + known part of F_t - Uref, par = Fknown (T, C).
    adapt: None, or dict(block, damp, until): slow continual adjustment of the crowd's weights and
        reference mean during the first `until` steps: every `block` steps the weights move a
        fraction `damp` of the way to the regression fitted on that block, and Uref a fraction `damp`
        of the way to the block's mean.  (Modes 'win' and 'exp'.)
    Returns U, E, H (T, C), the final parameters and the history of the adjusted quantities."""
    T, C = Fin.shape
    Ebar = -np.log(1 - e)
    U = np.empty((T, C)); E = np.empty((T, C)); H = np.empty((T, C))
    Uref = np.array(Uref, float).copy()
    x = Uref * (1 - e)
    hist_log = []
    if mode == 'win':
        b = np.array(par, float).copy(); k = b.shape[0]
        hist = np.tile(Uref, (max(k, 1), 1))
    elif mode == 'exp':
        rho = par['rho']; w = np.array(par['w'], float).copy(); m = rho.shape[0]
        cn = par.get('cn', 0.0); rng = par.get('rng')
        y = np.zeros((m, C)); Y = np.empty((T, m, C)) if adapt else None
        sdy = np.ones((m, C))
    elif mode == 'lag':
        beta, d = par; hist = np.tile(Uref, (d, 1))
    for t in range(T):
        u = r0 * x + Fin[t]
        if mode == 'win':
            p = (b * (hist - Uref)).sum(0) if k else 0.0
            ee = Ebar + g * p / Uref
        elif mode == 'exp':
            if cn:
                p = (w * (y + cn * sdy * rng.normal(size=(m, C)))).sum(0)
            else:
                p = (w * y).sum(0)
            ee = Ebar + g * p / Uref
        elif mode == 'lag':
            ee = Ebar + beta * (hist[d - 1] - Uref) / Uref
        elif mode == 'slope':
            ee = Ebar + par * (u - Uref) / Uref
        elif mode == 'full':
            ee = Ebar + g * (r0 * x + par[t] - Uref) / Uref
        else:
            ee = Ebar + np.zeros(C)
        ee = np.maximum(ee, 0.0)
        hh = u * -np.expm1(-ee); x = u - hh
        U[t] = u; E[t] = ee; H[t] = hh
        if mode == 'win' and k:
            if k > 1:
                hist[1:] = hist[:-1]
            hist[0] = u
        elif mode == 'lag':
            if d > 1:
                hist[1:] = hist[:-1]
            hist[0] = u
        elif mode == 'exp':
            if adapt:
                Y[t] = y
            y = rho * y + (1 - rho) * (u - Uref)
        if adapt and t < adapt['until'] and (t + 1) % adapt['block'] == 0:
            B = adapt['block']; seg = U[t + 1 - B:t + 1]; mu = seg.mean(0)
            if mode == 'win' and k:
                for q in range(C):
                    yc = seg[:, q] - mu[q]
                    X = np.column_stack([yc[k - 1 - i:B - 1 - i] for i in range(k)])
                    bn = np.linalg.lstsq(X, yc[k:], rcond=None)[0]
                    b[:, q] += adapt['damp'] * (bn - b[:, q])
                hist_log.append(b.copy())
            elif mode == 'exp':
                for q in range(C):
                    yc = seg[:, q] - mu[q]
                    X = Y[t + 1 - B:t + 1, :, q] - Y[t + 1 - B:t + 1, :, q].mean(0)
                    A = X.T @ X
                    if cn:
                        A = A + np.diag(cn ** 2 * np.diag(A))
                    wn = np.linalg.lstsq(A, X.T @ yc, rcond=None)[0]
                    w[:, q] += adapt['damp'] * (wn - w[:, q])
                    sdy[:, q] = X.std(0)
                hist_log.append(w.copy())
            Uref = Uref + adapt['damp'] * (mu - Uref)
    final = dict(Uref=Uref)
    if mode == 'win':
        final['b'] = b
    if mode == 'exp':
        final['w'] = w
    return U, E, H, final, hist_log


def sim_next_feed(H, kappa, nu_abs, rng, pool=1.0):
    T, C = H.shape
    Fk = np.empty_like(H)
    if pool >= 1.0:
        Fk[0] = kappa * H[0]; Fk[1:] = kappa * H[:-1]
    else:
        P = kappa * H[0] / pool
        for t in range(T):
            Fk[t] = pool * P
            P = (1 - pool) * P + kappa * H[t]
    F = np.maximum(0.0, Fk + nu_abs * rng.normal(size=T)[:, None])
    return F, Fk


def mi_hist(x, y, bins=40):
    """Mutual information (nats) of two scalars: equal-occupancy two-dimensional histogram with the
    Miller-Madow correction (tested on a bivariate Gaussian in the scripts that use it)."""
    n = len(x)
    ix = np.minimum(np.argsort(np.argsort(x)) * bins // n, bins - 1)
    iy = np.minimum(np.argsort(np.argsort(y)) * bins // n, bins - 1)
    c = np.bincount(ix * bins + iy, minlength=bins * bins).astype(float)
    p = c[c > 0] / n
    return float((p * np.log(p)).sum() + 2 * np.log(bins) - (np.count_nonzero(c) - 2 * bins + 1) / (2 * n))


def h_hist(x, bins=300):
    c, edges = np.histogram(x, bins=bins); wdt = edges[1] - edges[0]; p = c[c > 0] / c.sum()
    return float(-(p * np.log(p)).sum() + np.log(wdt) + (np.count_nonzero(c) - 1) / (2 * len(x)))


def design(y, kind, par, mean):
    """Feature matrix of a reader on series y (features at time t are functions of y_t, y_{t-1}, ...)."""
    yc = y - mean; n = len(yc)
    if kind == 'win':
        X = np.zeros((n, par))
        for i in range(par):
            X[i:, i] = yc[:n - i]
        return X
    if kind == 'exp':
        from scipy.signal import lfilter
        return np.column_stack([lfilter([1 - (1 - 1 / tau)], [1.0, -(1 - 1 / tau)], yc) for tau in par])
    raise ValueError(kind)


def reader_value(U, E, kind, par, burn, lead=1, noise=0.0, rng=None, mi=False):
    """A lone reader of negligible size on one position's stock.  Fitted on the first half after
    burn-in, evaluated on the second half.  Returns r2 (share of the next stock's variance forecast
    out of sample), G (value by matched removal: mean of modulation x stock x catch factor minus the
    same with the forecast shifted by half the evaluation run, per unit of forecast standard
    deviation and of mean stock), and optionally the mutual information of forecast and stock."""
    y = U[burn:]; Ec = E[burn:]; n = len(y) // 2
    mean = y[:n].mean()
    X = design(y, kind, par, mean)
    if noise:
        X = X + noise * X[:n].std(0) * rng.normal(size=X.shape)
    tgt = y - mean
    w = np.linalg.lstsq(X[50:n - lead], tgt[50 + lead:n], rcond=None)[0]
    q = X[n:-lead] @ w; uu = y[n + lead:]; ph_E = Ec[n + lead:]
    ph = np.where(ph_E > 1e-9, -np.expm1(-ph_E) / np.maximum(ph_E, 1e-9), 1.0)
    r2 = 1 - np.var(uu - mean - q) / np.var(uu)
    sd = q.std() if q.std() > 0 else 1.0
    Gv = (np.mean(q * uu * ph) - np.mean(np.roll(q, len(q) // 2) * uu * ph)) / (sd * uu.mean())
    out = dict(r2=float(r2), G=float(Gv), v=float((Gv / ph.mean()) ** 2))
    if mi:
        out['mi'] = mi_hist(q, uu)
    return out
