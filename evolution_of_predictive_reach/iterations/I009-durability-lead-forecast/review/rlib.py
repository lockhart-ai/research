"""Reviewer's own model code for the review of I009. Nothing is imported from the
theorist's checks/common.py; the equations are those of prereg.md, with one extension
(uptake that saturates in the stock) used only where a script says so.

    dU/dt   = F - mu U - sum_i phi_i K_i g_i(U),     g_i(U) = U / (1 + U / H_i)   (H = inf: mass action)
    dS_i/dt = phi_i K_i g_i(U) - rho m_i S_i - delta_i S_i
    dK_i/dt = eta rho m_i S_i - lam_i K_i

Integrator (step h), the same for designs that act on the stock and for rare ones, so
that a rare copy of a resident has exactly the resident's growth: half a step of loss
and leak (exact); the stock relaxed exactly over half the step with the removal rate
c = mu + sum phi K / (1 + U0/H) frozen at the stock U0 at the start of that half, uptake
credited as phi K / (1 + U0/H) x integral of U; ONE build (fraction 1 - exp(-rho m h));
the second half of the stock's relaxation and uptake with the new capacities; half a
step of loss and leak. Symmetric, mass conserving to rounding by construction, every
amount non-negative. (A first version relaxed the stock once per step between two half
builds, as the theorist's integrator does, for residents, and used the one-build step
for rare designs; a rare copy of the fastest resident then grew at 1 to 2 per cent of
its loss rate, a mismatch of schemes of the size of the effects under study. The
reviewer's control with mass action in R2 showed it; all outputs are from the
consistent version.)

Symbols: U stock; F feed (mean 1, log-amplitude sigma); K capacity; S reserve;
lam loss rate of capacity (T = 1/lam, turnover time and lead); phi uptake coefficient;
delta leak rate of the reserve; rho build rate; eta yield; m the build decision;
H half-saturation stock (uptake per unit capacity is phi U / (1 + U/H)).
"""
import numpy as np

MU, FBAR, ETA, PHI0, LAM0 = 0.1, 1.0, 0.5, 0.1, 0.2
S3 = np.array([1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0])           # s^(1/3)


def loss_rate(law, s3, lam_h=0.03):
    s3 = np.asarray(s3, float)
    if law == "L1":
        return np.full_like(s3, LAM0)
    if law == "L2":
        return LAM0 / s3
    if law == "L3":
        return lam_h + LAM0 / s3
    if law == "L4":
        return LAM0 * s3 ** (-0.75)
    raise ValueError(law)


def supply(kind, **kw):
    if kind == "S1":
        return np.array([kw["tau"]], float), np.array([1.0])
    if kind == "S2":
        return np.array([3.0, 100.0]), np.array(kw.get("shares", (0.5, 0.5)), float)
    if kind == "S3":
        taus = np.array([1.0, 3.16, 10.0, 31.6, 100.0, 316.0])
        w = taus ** (2 * kw["d"] - 1.0)
        return taus, w / w.sum()
    raise ValueError(kind)


def breakeven_linear(lam, phi, delta, rho):
    """Break-even constant stock of a no-forecast design with mass-action uptake."""
    return lam * (rho + delta) / (ETA * rho * phi)


def breakeven_sat(lam, phi, delta, rho, H):
    """The same with saturating uptake: g(U*) = lam (rho + delta) / (eta rho phi)."""
    g = lam * (rho + delta) / (ETA * rho * phi)
    with np.errstate(divide="ignore", invalid="ignore"):
        u = np.where(np.isinf(H), g, g / (1.0 - g / H))
    return np.where(g < H, u, np.inf)


def residents(sup, sigma, lam, phi, delta, rho, h, total, burn, seed, H=None, K0=None, S0=None,
              keep_K=0, x0=None, g=None, lagsteps=0):
    """C independent worlds on ONE feed realisation, each with n coupled designs.
    g is None: no signal (m = 1). g (C, n): design i builds at m = max(0, 1 + g_i z),
    z = (ln U - a slow running mean of ln U, time constant 1000) / 0.3, the present
    stock (the theorist's stock signal of C4 and C8); lagsteps > 0 feeds the signal as
    it was that many steps earlier (matched removal). lam, phi, delta, H: arrays (C, n). Returns a dict with the stock
    integrated over each step (IU, shape (nst, C); IUa, IUb its two halves), the stock at the start of each half (U0a, U0b),
    the feed's Gaussian state (X), mean capacities, the share of the feed taken up, the
    mass-budget residual, and (keep_K > 0) capacities sampled every keep_K steps."""
    taus, w = sup
    rng = np.random.default_rng(seed)
    lam = np.asarray(lam, float); C, n = lam.shape
    phi = np.broadcast_to(phi, (C, n)).astype(float); delta = np.broadcast_to(delta, (C, n)).astype(float)
    H = np.full((C, n), np.inf) if H is None else np.broadcast_to(H, (C, n)).astype(float)
    a = np.exp(-h / taus); b = np.sqrt(1 - a * a); sw = np.sqrt(w)
    x = rng.standard_normal(len(taus)) if x0 is None else np.array(x0, float)
    us = breakeven_sat(lam, phi, delta, rho, H)
    ubest = np.minimum(us.min(1), 0.95 * FBAR / MU)
    if K0 is None:
        E = np.maximum(FBAR / ubest - MU, 1e-4)                 # uptake rate needed to hold the stock at ubest
        K = (E[:, None] / (phi / (1 + ubest[:, None] / H))) / n * np.ones((C, n))
    else:
        K = np.array(K0, float) * np.ones((C, n))
    S = (phi * K * ubest[:, None] / (1 + ubest[:, None] / H) / (rho + delta)) if S0 is None else np.array(S0, float) * np.ones((C, n))
    U = ubest.copy()
    el2 = np.exp(-lam * h / 2); ed2 = np.exp(-delta * h / 2); bf = 1 - np.exp(-rho * h)
    nb = int(burn / h); nst = int(total / h)
    IUa = np.empty((nst, C)); IUb = np.empty((nst, C)); U0a = np.empty((nst, C)); U0b = np.empty((nst, C)); X = np.empty((nst, len(taus)))
    Kh = [] ; sK = np.zeros((C, n)); feed = np.zeros(C); dec = np.zeros(C); upt = np.zeros((C, n))
    Ustart = None
    if g is not None:
        g = np.broadcast_to(g, (C, n)).astype(float); lref = np.log(U).copy()
        ring = np.zeros((max(lagsteps, 1), C))

    def half(U, K, F):
        sat = phi / (1 + U[:, None] / H)                         # per unit capacity and unit stock, frozen
        c = MU + (sat * K).sum(1)
        ueq = F / c; ex = np.exp(-c * h / 2)
        iu = ueq * h / 2 + (U - ueq) * (1 - ex) / c
        return iu, ueq + (U - ueq) * ex, sat * K * iu[:, None]

    for t in range(-nb, nst):
        x = a * x + b * rng.standard_normal(len(taus))
        F = FBAR * np.exp(sigma * (x @ sw) - 0.5 * sigma ** 2)
        K = K * el2; S = S * ed2
        if g is not None:
            lref += (h / 1000.0) * (np.log(U) - lref)
            z = (np.log(U) - lref) / 0.3
            if lagsteps:
                k_ = (t + nb) % lagsteps
                z, ring[k_] = ring[k_].copy(), z
            bf = 1 - np.exp(-rho * h * np.maximum(0.0, 1.0 + g * z[:, None]))
        iu1, U1, up1 = half(U, K, F)
        S = S + up1
        bb = S * bf; S = S - bb; K = K + ETA * bb
        iu2, U2, up2 = half(U1, K, F)
        S = S + up2
        K = K * el2; S = S * ed2
        if t >= 0:
            if t == 0:
                Ustart = U.copy()
            IUa[t] = iu1; IUb[t] = iu2; U0a[t] = U; U0b[t] = U1; X[t] = x
            sK += K; feed += F * h; dec += MU * (iu1 + iu2); upt += up1 + up2
            if keep_K and t % keep_K == 0:
                Kh.append(K.copy())
        U = U2
    IU = IUa + IUb
    resid = np.abs((feed - dec - upt.sum(1) - (U - Ustart)) / feed).max()
    return dict(IU=IU, IUa=IUa, IUb=IUb, U0a=U0a, U0b=U0b, X=X, sw=sw, taus=taus, Kmean=sK / nst, share=upt.sum(1) / feed, share_i=upt / feed[:, None],
                resid=resid, Kh=np.array(Kh) if keep_K else None, K=K, S=S, U=U, x=x)


def kernel_average(Uavg, lam, h):
    """Oracle: the true future stock averaged over a design's own turnover kernel,
    J(t) = sum_k (1 - a) a^k U(t + k), a = exp(-lam h). Uavg (nst, C); lam (D,).
    Returns (nst, C, D) float32."""
    nst, C = Uavg.shape
    a = np.exp(-np.asarray(lam) * h)
    J = np.empty((nst, C, len(a)), np.float32)
    acc = Uavg[-2000:].mean(0)[:, None] * np.ones(len(a))
    for t in range(nst - 1, -1, -1):
        acc = (1 - a) * Uavg[t][:, None] + a * acc
        J[t] = acc
    return J


def std_(z):
    return (z - z.mean(0)) / z.std(0)


class Rules:
    """A table of build rules for rare designs. Each rule gives m from a standardised
    signal z:   linear   m = max(0, base + g z)        (the theorist's form; const: g = 0)
                threshold m = mhi if z > c else 0
    src: 'U' present stock (the step just ended), 'J' oracle at own lead, '-' none.
    lag: the same signal half a run away (matched removal: same law, no relation)."""

    def __init__(self):
        self.name, self.src, self.lag, self.thr, self.g, self.base, self.c, self.mhi = [], [], [], [], [], [], [], []

    def add(self, name, src="-", lag=False, thr=False, g=0.0, base=1.0, c=0.0, mhi=0.0):
        self.name.append(name); self.src.append(src); self.lag.append(lag); self.thr.append(thr)
        self.g.append(g); self.base.append(base); self.c.append(c); self.mhi.append(mhi)
        return len(self.name) - 1

    def arrays(self):
        f = lambda v: np.array(v, float)
        src = np.array(self.src); lag = np.array(self.lag)
        return dict(thr=np.array(self.thr), g=f(self.g), base=f(self.base), c=f(self.c), mhi=f(self.mhi),
                    iU=np.where((src == "U") & ~lag)[0], iUl=np.where((src == "U") & lag)[0],
                    iJ=np.where((src == "J") & ~lag)[0], iJl=np.where((src == "J") & lag)[0])


def rare_growth(w, lam, phi, delta, rho, h, rules, H=None, zU=None, zJ=None, burn=2000.0, nblocks=20,
                tail=0.0, opt_caps=(), ref=None):
    """Long-run growth rates of rare designs (they see the stock and do not change it)
    on a recorded stock. w: the dict returned by residents(). lam, phi, delta, H: (C, D). rules: Rules.
    Returns r, se with shape (C, D, R + len(opt_caps)), and the ceiling of the
    theorist's Result 2a, < max(eta phi g(U) - lam, -delta) >, shape (C, D).

    ref = dict(lam, phi, delta, H), each (C,): the RESIDENT's own parameters. A rare copy
    of the resident with no signal is then run alongside. Its long-run growth rate is
    zero by construction (the resident holds the stock), but its growth over a block is
    not, and that block-to-block wobble is common to every design on the same stock. It
    is removed as a control variate: r = mean(b - beta b_ref), se from the residuals
    (beta: the regression slope over blocks). Without this the standard error of a
    growth rate, per turnover, rises with the turnover time (1.5 per cent of the loss
    rate at T = 320 against 0.2 at T = 5 in 40,000 time units), so a criterion of three
    standard errors is far harder to meet for a long-lead design than for a short-lead
    one. The raw block means and standard errors are left in rare_growth.raw.

    The step is the one residents() uses, so a rare copy of a resident grows at zero.
    With one build in the middle each half step is accounted exactly and no discrete
    rule can exceed the ceiling (a first version, with two builds per step around the
    whole step's uptake, let a bang-bang control collect a whole step's uptake against
    half a step of loss and exceeded the proved ceiling by up to 3.4 per cent of the
    loss rate; the consistency check in R1 found it)."""
    IUa, IUb, U0a, U0b = w["IUa"], w["IUb"], w["U0a"], w["U0b"]
    nst, C = IUa.shape
    lam = np.asarray(lam, float); D = lam.shape[1]
    phi = np.broadcast_to(phi, (C, D)).astype(float); delta = np.broadcast_to(delta, (C, D)).astype(float)
    H = np.full((C, D), np.inf) if H is None else np.broadcast_to(H, (C, D)).astype(float)
    A = rules.arrays(); R = len(rules.name); half = nst // 2
    el2 = np.exp(-lam * h / 2)[..., None]; ed2 = np.exp(-delta * h / 2)[..., None]
    nb0 = int(burn / h); per = (nst - nb0 - int(tail / h)) // nblocks // 20 * 20
    nend = nb0 + per * nblocks

    def effa(t):                                                # uptake per unit capacity over the first half of step t: (C, D)
        return phi / (1 + U0a[t][:, None] / H) * IUa[t][:, None]

    def effb(t):
        return phi / (1 + U0b[t][:, None] / H) * IUb[t][:, None]

    # ---- perfect-foresight optimum: backward pass for the controls
    ctrl = []
    for cap in opt_caps:
        bmax = 1 - np.exp(-rho * h * cap)
        vS = np.ones((C, D)); vK = np.ones((C, D)) / ETA
        c1 = np.zeros((nend, C, D), bool)
        e2 = el2[..., 0]; d2 = ed2[..., 0]
        for t in range(nend - 1, -1, -1):
            vK = vK * e2; vS = vS * d2
            vK = vK + vS * effb(t)
            on = ETA * vK > vS; c1[t] = on
            vS = np.where(on, vS * (1 - bmax) + ETA * vK * bmax, vS)
            vK = vK + vS * effa(t)
            vK = vK * e2; vS = vS * d2
            if t % 50 == 0:
                s_ = vS + vK; vS = vS / s_; vK = vK / s_
        ctrl.append((bmax, c1))
    RT = R + len(opt_caps)
    shp = (C, D, RT)
    S = np.full(shp, 0.5); K = np.ones(shp); logw = np.zeros(shp)
    Z = np.zeros((C, D, R)); bf1 = np.empty(shp)
    blocks = np.empty((nblocks + 1,) + shp); ceil = np.zeros((C, D)); cnt = 0
    if ref is not None:
        rl, rp, rd = (np.asarray(ref[k], float) for k in ("lam", "phi", "delta")); rH = np.asarray(ref.get("H", np.full(C, np.inf)), float)
        Sr = np.full(C, 0.5); Kr = np.ones(C); lwr = np.zeros(C); bref = np.empty((nblocks + 1, C))
        rel2 = np.exp(-rl * h / 2); red2 = np.exp(-rd * h / 2); rbf = 1 - np.exp(-rho * h)
    assert nb0 % 20 == 0 and per % 20 == 0
    thr, g, base, cc, mhi = A["thr"], A["g"], A["base"], A["c"], A["mhi"]
    for t in range(nend):
        if t == nb0:
            blocks[0] = logw
            if ref is not None:
                bref[0] = lwr
        if ref is not None:
            Kr *= rel2; Sr *= red2
            Sr += Kr * rp / (1 + U0a[t] / rH) * IUa[t]
            b_ = Sr * rbf; Sr -= b_; Kr += ETA * b_
            Sr += Kr * rp / (1 + U0b[t] / rH) * IUb[t]
            Kr *= rel2; Sr *= red2
            if (t + 1) % 20 == 0:
                tot_ = Sr + Kr / ETA; lwr += np.log(tot_); Sr /= tot_; Kr /= tot_
            if t >= nb0 and (t + 1 - nb0) % per == 0:
                bref[(t + 1 - nb0) // per] = lwr
        tl = (t + half) % nst
        if len(A["iU"]):
            Z[..., A["iU"]] = zU[t][:, None, None]
        if len(A["iUl"]):
            Z[..., A["iUl"]] = zU[tl][:, None, None]
        if len(A["iJ"]):
            Z[..., A["iJ"]] = zJ[t][..., None]
        if len(A["iJl"]):
            Z[..., A["iJl"]] = zJ[tl][..., None]
        m = np.where(thr, mhi * (Z > cc), np.maximum(0.0, base + g * Z))
        bf1[..., :R] = 1 - np.exp(-rho * h * m)
        for q, (bmax, c1) in enumerate(ctrl):
            bf1[..., R + q] = bmax * c1[t]
        ea_ = effa(t); eb_ = effb(t)
        K *= el2; S *= ed2
        S += K * ea_[..., None]
        b = S * bf1; S -= b; K += ETA * b
        S += K * eb_[..., None]
        K *= el2; S *= ed2
        if t >= nb0:
            ceil += 0.5 * (np.maximum(ETA * ea_ / (h / 2) - lam, -delta) + np.maximum(ETA * eb_ / (h / 2) - lam, -delta)); cnt += 1
        if (t + 1) % 20 == 0:
            tot = S + K / ETA; logw += np.log(tot); S /= tot; K /= tot
        if t >= nb0 and (t + 1 - nb0) % per == 0:
            blocks[(t + 1 - nb0) // per] = logw
    bl = np.diff(blocks, axis=0) / (per * h)
    r = bl.mean(0); se = bl.std(0, ddof=1) / np.sqrt(bl.shape[0])
    rare_growth.raw = (r, se); rare_growth.blocks = bl; rare_growth.blocks_raw = bl
    if ref is not None:
        br = (np.diff(bref, axis=0) / (per * h))[:, :, None, None]          # (nblocks, C, 1, 1)
        brc = br - br.mean(0)
        beta = ((bl - bl.mean(0)) * brc).sum(0) / np.maximum((brc * brc).sum(0), 1e-300)
        res = bl - beta * br
        rare_growth.blocks = res
        r = res.mean(0); se = res.std(0, ddof=2) / np.sqrt(bl.shape[0])
    return r, se, ceil / cnt
