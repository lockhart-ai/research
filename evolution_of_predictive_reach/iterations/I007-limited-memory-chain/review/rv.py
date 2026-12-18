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


def sim_crowd(Fin, e, r0, g, Uref, b=None, rho=None, w=None, cn=0.0, damp=None, block=5000, until=0,
              full_known=None, rng=None):
    """One position, C chains in parallel (Fin of shape (T, C)); nothing is linearised:
        U_t = r0 X_{t-1} + F_t;  E_t = max(0, Ebar + g p_t / Uref);  H_t = U_t (1 - exp(-E_t));  X_t = U_t - H_t.
    The crowd's forecast (or, for a lagged responder, simply its response) is
        p_t = sum_i b_i (U_{t-i} - Uref) + sum_i w_i (y_i,t-1 + xi_i,t),
        y_i,t = rho_i y_i,t-1 + (1 - rho_i)(U_t - Uref)      (exponential averages with FIXED retentions rho_i),
    b of shape (kmax, C), rho and w of shape (mmax, C); entries equal to NaN are not held by that
    chain (and are never fitted).  xi: read-out noise common to the crowd, sd = cn x the running
    sd of that average.  g = 0 with all weights absent is the passive chain.
    full_known (T, C): if given, chains flagged in it (not NaN) are full-information forecasters,
        p_t = r0 X_{t-1} + known part of F_t - Uref.
    damp (C,): adjustment during the first `until` steps.  Every `block` steps each chain with
        damp > 0 moves its held weights a fraction damp of the way to the least-squares weights
        fitted on that block (damp = 1 is batch replacement, small damp is slow continual
        adjustment), and its reference mean a fraction min(damp, 0.3) of the way to the block mean.
    Returns U, E, H (T, C), dict(Uref, b, w) at the end, and the history of weights after each block."""
    T, C = Fin.shape
    Ebar = -np.log(1 - e)
    U = np.empty((T, C)); E = np.empty((T, C)); H = np.empty((T, C))
    Uref = np.array(Uref, float).copy(); x = Uref * (1 - e)
    b = np.zeros((0, C)) if b is None else np.array(b, float).copy()
    rho = np.zeros((0, C)) if rho is None else np.array(rho, float)
    w = np.zeros((0, C)) if w is None else np.array(w, float).copy()
    k, m = b.shape[0], w.shape[0]
    bmask, wmask = ~np.isnan(b), ~np.isnan(w)
    b = np.nan_to_num(b); w = np.nan_to_num(w); rho = np.nan_to_num(rho)
    hist = np.tile(Uref, (max(k, 1), 1)); y = np.zeros((max(m, 1), C)); sdy = np.zeros((max(m, 1), C))
    damp = np.zeros(C) if damp is None else np.asarray(damp, float)
    until = np.broadcast_to(np.asarray(until), (C,)).copy()
    adapting = np.any((until > 0) & (damp > 0)); umax = int(until.max())
    cn = np.broadcast_to(np.asarray(cn, float), (C,)); anycn = bool(np.any(cn > 0))
    Yb = np.zeros((block, max(m, 1), C)) if adapting and m else None
    log = []
    fullmask = None if full_known is None else ~np.isnan(full_known[0])
    for t in range(T):
        u = r0 * x + Fin[t]
        p = np.zeros(C)
        if k:
            p += (b * (hist - Uref)).sum(0)
        if m:
            p += (w * (y + cn * sdy * rng.normal(size=(m, C)))).sum(0) if anycn else (w * y).sum(0)
        if fullmask is not None:
            p = np.where(fullmask, r0 * x + np.nan_to_num(full_known[t]) - Uref, p)
        ee = np.maximum(Ebar + g * p / Uref, 0.0)
        hh = u * -np.expm1(-ee); x = u - hh
        U[t] = u; E[t] = ee; H[t] = hh
        if adapting and m and t < umax:
            Yb[t % block] = y
        if k:
            if k > 1:
                hist[1:] = hist[:-1]
            hist[0] = u
        if m:
            y = rho * y + (1 - rho) * (u - Uref)
        if adapting and t < umax and (t + 1) % block == 0:
            seg = U[t + 1 - block:t + 1]; mu = seg.mean(0); act = (damp > 0) & (t < until)
            for q in np.nonzero(act)[0]:
                yc = seg[:, q] - mu[q]; cols = []
                kq = int(bmask[:, q].sum()); mq = int(wmask[:, q].sum()); o = max(kq, 1)
                for i in range(kq):
                    cols.append(yc[o - 1 - i:block - 1 - i])
                tgt = yc[o:]
                if mq:
                    Yq = Yb[o:, :mq, q]
                    Yq = Yq - Yq.mean(0)
                    sdy[:mq, q] = Yq.std(0)
                    for i in range(mq):
                        cols.append(Yq[:, i])
                if not cols:
                    continue
                X = np.column_stack(cols); A = X.T @ X
                if cn[q] and mq:
                    dd = np.zeros(kq + mq); dd[kq:] = cn[q] ** 2 * np.diag(A)[kq:]; A = A + np.diag(dd)
                sol = np.linalg.lstsq(A, X.T @ tgt, rcond=None)[0]
                b[:kq, q] += damp[q] * (sol[:kq] - b[:kq, q]); w[:mq, q] += damp[q] * (sol[kq:] - w[:mq, q])
            dm = np.where(act, np.minimum(damp, 0.3), 0.0)
            Uref = Uref + dm * (mu - Uref)
            log.append((b.copy(), w.copy(), Uref.copy()))
    return U, E, H, dict(Uref=Uref, b=np.where(bmask, b, np.nan), w=np.where(wmask, w, np.nan)), log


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


# ---------------------------------------------------------------- tuned recursive memory (free real poles)
def feat_poles(alphas):
    return [1 / (1 - al * G.Z) for al in alphas]


def best_poles(S, m, starts=None, quick=False):
    """Best forecast of the next value by m exponential averages whose retentions (real poles) are
    FREE: the optimal recursive filter with m real poles and fitted read-out.  Numerical optimum from
    several starts (a lower bound on what m recursively kept numbers with real poles can forecast).
    quick: polish from the given start only."""
    from scipy.optimize import minimize
    def neg(x):
        al = np.tanh(x)
        if m > 1 and np.min(np.abs(np.subtract.outer(al, al))[~np.eye(m, dtype=bool)]) < 1e-3:
            return 0.0
        return -fit(S, feat_poles(al))[1]
    cands = [] if (quick and starts is not None) else [np.linspace(-0.5, 0.8, m), np.linspace(-0.9, 0.3, m), np.linspace(0.0, 0.95, m)]
    if starts is not None:
        cands = [np.array(starts, float)] + cands
    best = None
    for c in cands:
        r = minimize(neg, np.arctanh(np.clip(c, -0.995, 0.995)), method='Nelder-Mead', options=dict(xatol=1e-5, fatol=1e-13, maxiter=400 * m))
        if best is None or r.fun < best.fun:
            best = r
    return np.tanh(best.x), -best.fun


def tuned_crowd(f, var, e, r0, g, m, al0=None, iters=80, damp=0.3, tol=3e-4):
    """Self-consistent crowd whose m real poles AND read-out are both the best for the loop the
    crowd itself creates (the theorist's assumption 15, restricted to real poles), by damped
    iteration on the poles.  Returns dict(al, w, u, h, ok)."""
    if al0 is None:
        u0, _, _ = stage(f, e, r0, 0.0)
        al0, _ = best_poles(spec(u0, var), m)
    al = np.sort(np.array(al0, float))
    ok = False; u = h = None; w = None
    for it in range(iters):
        feats = feat_poles(al)
        sc = self_consistent(f, var, e, r0, g, feats, w0=w)
        if not sc['ok']:
            break
        w = sc['w']
        u, h, st = stage(f, e, r0, crowd_kernel(g, w, feats))
        if not st:
            break
        aln, _ = best_poles(spec(u, var), m, starts=al, quick=(it % 10 != 0))
        aln = np.sort(aln)
        if np.max(np.abs(aln - al)) < tol:
            ok = True; break
        al = al + damp * (aln - al)
    return dict(al=al, w=w, u=u, h=h, ok=ok)


def window_readers(U, E, kmax=12, burn=0, lead=1, mi_ks=()):
    """Lone window readers with 1..kmax symbols on one series, fitted on the first half and valued
    on the second.  Returns arrays r2[k-1], G[k-1] (value by matched removal per unit of forecast
    sd and mean stock), v[k-1] = (G / mean catch factor)^2, and a dict of mutual information."""
    y = U[burn:]; Ec = E[burn:]; n = len(y) // 2; mean = y[:n].mean()
    X = design(y, 'win', kmax, mean); tgt = y - mean
    X1, t1 = X[kmax:n - lead], tgt[kmax + lead:n]
    A = X1.T @ X1; c = X1.T @ t1
    X2 = X[n:-lead]; uu = y[n + lead:]; ph_E = Ec[n + lead:]
    ph = np.where(ph_E > 1e-9, -np.expm1(-ph_E) / np.maximum(ph_E, 1e-9), 1.0)
    r2 = np.zeros(kmax); Gv = np.zeros(kmax); mi = {}
    for k in range(1, kmax + 1):
        wk = np.linalg.solve(A[:k, :k], c[:k]); q = X2[:, :k] @ wk
        r2[k - 1] = 1 - np.var(uu - mean - q) / np.var(uu)
        Gv[k - 1] = (np.mean(q * uu * ph) - np.mean(np.roll(q, len(q) // 2) * uu * ph)) / (q.std() * uu.mean())
        if k in mi_ks:
            mi[k] = mi_hist(q, uu)
    return dict(r2=r2, G=Gv, v=(Gv / ph.mean()) ** 2, mi=mi)


def least(v, level=0.95, ref=None):
    ref = v[-1] if ref is None else ref
    for k, x in enumerate(v, start=1):
        if x >= level * ref:
            return k
    return len(v) + 1
