"""Shared model code for I009 (durability, lead and forecasting under competition).

Written for this iteration; no code is taken from I003, I006 or the reviewer's scripts
(their numbers are reproduced from this code in check_C0_reproduce.py).

The model (prereg.md, "System"). One well-mixed stock U with an exogenous feed F(t),
decay mu and mass-action uptake; designs i with capacity K_i and reserve S_i:

    dU/dt   = F - mu U - U sum_i phi_i K_i
    dS_i/dt = phi_i K_i U - rho m_i(t) S_i - delta_i S_i
    dK_i/dt = eta rho m_i(t) S_i - lam_i K_i            (lam_i includes any memory cost)

m_i = max(0, 1 + g_i z_i(t)) is the design's only decision (how fast it builds).
z_i is a standardised linear function of the feed's Gaussian state (true signal) or of an
independent copy of that state (matched removal).

Integrator (step h), a symmetric splitting: half a step of loss and leak (exact
exponentials); the stock relaxed exactly over the step with capacities held (uptake =
phi K x integral of U) and the uptake added to the reserve, between two half steps of
building (each builds the fraction 1 - exp(-rho m h / 2) of the reserve); half a step of
loss and leak again. Each sub-step is the exact flow of one term, so the composition is
second order in h, keeps every amount non-negative and conserves mass to rounding. The
signal and the feed are held over the step.
Every amount stays non-negative and the mass budget closes to rounding by construction;
`Batch.budget()` returns the residual so that a coding error would show.

Layout: arrays have shape (P, W, n): P supplies (each with its own feed realisation,
shared by its W worlds, so that worlds are compared on the same feed), W independent
worlds per supply, n designs per world. `cpl` marks designs that act on the stock
(residents); the others are rare: they see the stock and do not change it, and are
renormalised so that only their long-run growth rate is kept.
"""
import numpy as np

MU, FBAR, ETA, PHI0, RHO, LAM0 = 0.1, 1.0, 0.5, 0.1, 1.0, 0.2
SIZES3 = np.array([1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0])      # s^(1/3)


def loss_rate(law, s3, lam_h=0.03, lam0=LAM0):
    """Specific loss rate of capacity for unit size s = s3^3 under loss law A1."""
    s3 = np.asarray(s3, float)
    if law == "L1":
        return np.full_like(s3, lam0)
    if law == "L2":
        return lam0 / s3
    if law == "L3":
        return lam_h + lam0 / s3
    if law == "L4":
        return lam0 * s3 ** (-0.75)
    raise ValueError(law)


def uptake_coeff(s3, beta, phi0=PHI0):
    """A2: phi(s) = phi0 s^(-beta), s = s3^3."""
    return phi0 * np.asarray(s3, float) ** (-3.0 * beta)


def breakeven(lam, phi, delta, rho=RHO, eta=ETA):
    """Constant stock at which a no-forecast design neither grows nor shrinks."""
    return lam * (rho + delta) / (eta * rho * phi)


def growth_const(U, lam, phi, delta, rho=RHO, eta=ETA):
    """Growth rate of a no-forecast design at a constant stock U: dominant eigenvalue of
    [[-(rho+delta), phi U], [eta rho, -lam]]."""
    a = rho + delta + lam
    return 0.5 * (-a + np.sqrt((rho + delta - lam) ** 2 + 4 * eta * rho * phi * U))


# ------------------------------------------------------------------ supplies

def supply(kind, **kw):
    """Timescales and variance shares of the log-feed's first-order components."""
    if kind == "S1":
        return np.array([kw["tau"]], float), np.array([1.0])
    if kind == "S2":
        return np.array(kw.get("taus", (3.0, 100.0)), float), np.array(kw.get("shares", (0.5, 0.5)), float)
    if kind == "S3":
        taus = np.array(kw.get("taus", (1.0, 3.16, 10.0, 31.6, 100.0, 316.0)), float)
        w = taus ** (2 * kw["d"] - 1.0)
        return taus, w / w.sum()
    raise ValueError(kind)


def info_at_lead(lam, taus, w):
    """Exact (Gaussian) quantities for the kernel-weighted future log-feed
    J = int lam exp(-lam x) f(t + x) dx of a design with loss rate lam.
    Returns varJ, P (fraction of Var J forecastable from the full state),
    rho2 (squared correlation of the present value with J)."""
    c = lam / (lam + 1.0 / np.asarray(taus))
    varJ = float(np.sum(w * c))
    P = float(np.sum(w * c * c)) / varJ
    rho2 = varJ                     # (sum w c)^2 / varJ
    return varJ, P, rho2


def nats(P):
    return -0.5 * np.log1p(-P)


# ------------------------------------------------------------------ simulator

class Batch:
    """Simulate P x W worlds of n designs each.

    sup: list of P (taus, w) pairs. Per-design arrays (broadcastable to (P, W, n)):
    lam (total loss rate), phi, delta, g (signal strength). sig: (n,) codes 0 none,
    1 present value (R), 2 forecast at own lead (F). abl: (n,) bool, matched removal.
    lam_sig: (n,) loss rate used for the F kernel (the design's own).
    cpl: (P, W, n) 1.0 for designs that act on the stock, 0.0 for rare ones.
    sigma: (P, W) log-feed amplitude.
    """

    def __init__(self, sup, lam, phi, delta, g, sig, abl, lam_sig, cpl, sigma, h=0.5,
                 rho=RHO, eta=ETA, mu=MU, fbar=FBAR, seed=1, K0=None, S0=None, renorm=20):
        self.P = P = len(sup)
        shape = np.broadcast_shapes(np.shape(lam), np.shape(phi), np.shape(delta), np.shape(cpl))
        assert len(shape) == 3 and shape[0] == P
        self.shape = shape
        _, W, n = shape
        self.h, self.rho, self.eta, self.mu, self.fbar = h, rho, eta, mu, fbar
        self.rng = np.random.default_rng(seed)
        J = max(len(t) for t, _ in sup)
        self.tau = np.full((P, J), 1.0); self.sw = np.zeros((P, J))
        for p, (t, w) in enumerate(sup):
            self.tau[p, :len(t)] = t; self.sw[p, :len(t)] = np.sqrt(w)
        self.a = np.exp(-h / self.tau); self.b = np.sqrt(1 - self.a ** 2)
        self.x = self.rng.standard_normal((P, J)); self.xi = self.rng.standard_normal((P, J))
        lam_sig = np.broadcast_to(np.asarray(lam_sig, float), (P, n))      # may differ between supplies
        A = np.zeros((P, n, J))
        for p in range(P):
            for i in range(n):
                if sig[i] == 1:
                    A[p, i] = self.sw[p]
                elif sig[i] == 2:
                    c = lam_sig[p, i] / (lam_sig[p, i] + 1.0 / self.tau[p])
                    v = self.sw[p] * c
                    A[p, i] = v / np.sqrt(np.sum(v * v))
        self.A = A
        self.abl = np.asarray(abl, bool)
        self.anysig = bool(np.any(np.asarray(sig) > 0))
        self.g = np.broadcast_to(np.asarray(g, float), (n,)).copy()
        self.lam = np.broadcast_to(lam, shape).astype(float)
        self.phi = np.broadcast_to(phi, shape).astype(float)
        self.delta = np.broadcast_to(delta, shape).astype(float)
        self.cpl = np.broadcast_to(cpl, shape).astype(float)
        self.rare = self.cpl == 0.0
        self.sigma = np.broadcast_to(sigma, (P, W)).astype(float)
        self.el2 = np.exp(-self.lam * h / 2); self.ed2 = np.exp(-self.delta * h / 2)
        self.cphi = self.cpl * self.phi
        # start: residents near their break-even state, rare designs normalised
        Us = breakeven(self.lam, self.phi, self.delta, rho, eta)
        nres = np.maximum(self.cpl.sum(-1, keepdims=True), 1.0)
        Estar = np.maximum(fbar / np.minimum(Us, 0.999 * fbar / mu) - mu, 1e-6)
        Kres = Estar / self.phi / nres
        self.K = np.where(self.rare, 1.0, Kres) if K0 is None else np.array(K0, float)
        self.S = np.where(self.rare, 0.5, self.phi * Kres * Us / (rho + self.delta)) if S0 is None else np.array(S0, float)
        Umean = np.where(self.cpl.any(-1), np.min(np.where(self.rare, np.inf, Us), -1), fbar / mu)
        self.U = np.minimum(Umean, fbar / mu).astype(float)
        self.logw = np.zeros(shape)
        self.renorm = renorm
        self.t = 0
        self.reset_stats()

    def reset_stats(self):
        P, W, n = self.shape
        self.nst = 0
        self.sU = np.zeros((P, W)); self.sU2 = np.zeros((P, W)); self.sF = np.zeros((P, W))
        self.sK = np.zeros(self.shape); self.sKU = np.zeros(self.shape)
        self.sup_tot = np.zeros((P, W)); self.sdec = np.zeros((P, W)); self.sfeed = np.zeros((P, W))
        self.U_start = self.U.copy()
        self.logw0 = self.logw.copy()
        # ledger for reserves and capacity of residents (mass budget)
        self.sbuilt = np.zeros((P, W)); self.sleak = np.zeros((P, W)); self.sloss = np.zeros((P, W))
        self.S_start = (self.S * self.cpl).sum(-1); self.K_start = (self.K * self.cpl).sum(-1)
        lengths = list(getattr(self, 'win', {}).keys())
        self.win = {}
        for L in lengths:
            self.add_window_stat(L)

    def add_window_stat(self, length):
        """Track the variance of the stock's mean over windows of `length` steps."""
        P, W = self.shape[:2]
        self.win[length] = dict(acc=np.zeros((P, W)), k=0, s=np.zeros((P, W)), s2=np.zeros((P, W)), n=0)

    def step(self, nsteps, stats=True):
        h, rho, eta, mu = self.h, self.rho, self.eta, self.mu
        P, W, n = self.shape
        J = self.x.shape[1]
        rng = self.rng
        for _ in range(nsteps):
            r = rng.standard_normal((2, P, J))
            self.x = self.a * self.x + self.b * r[0]
            self.xi = self.a * self.xi + self.b * r[1]
            lf = np.einsum("pj,pj->p", self.x, self.sw)
            F = self.fbar * np.exp(self.sigma * lf[:, None] - 0.5 * self.sigma ** 2)       # (P, W)
            # symmetric splitting: half a step of loss and leak, uptake and building, half a step again
            loss = self.K * (1 - self.el2)
            self.K -= loss
            leak = self.S * (1 - self.ed2)
            self.S -= leak
            if self.anysig:
                zt = np.einsum("pnj,pj->pn", self.A, self.x)
                zi = np.einsum("pnj,pj->pn", self.A, self.xi)
                z = np.where(self.abl, zi, zt)
                m = np.maximum(0.0, 1.0 + self.g * z)
                bf = (1.0 - np.exp(-0.5 * rho * h * m))[:, None, :]
            else:
                bf = 1.0 - np.exp(-0.5 * rho * h)
            b = self.S * bf
            self.S -= b
            self.K += eta * b
            E = (self.cphi * self.K).sum(-1)
            rr = mu + E
            Ueq = F / rr
            ex = np.exp(-rr * h)
            intU = Ueq * h + (self.U - Ueq) * (1 - ex) / rr
            Unew = Ueq + (self.U - Ueq) * ex
            self.last_intU = intU                      # stock integrated over the step (read by check_C7)
            up = self.phi * self.K * intU[..., None]
            self.S += up
            b2 = self.S * bf
            self.S -= b2
            self.K += eta * b2
            b = b + b2
            loss2 = self.K * (1 - self.el2)
            self.K -= loss2
            leak2 = self.S * (1 - self.ed2)
            self.S -= leak2
            loss = loss + loss2; leak = leak + leak2
            if stats:
                self.nst += 1
                self.sU += intU / h; self.sU2 += (intU / h) ** 2; self.sF += F
                self.sK += self.K; self.sKU += up / (self.phi * h)
                self.sfeed += F * h; self.sdec += mu * intU; self.sup_tot += (self.cpl * up).sum(-1)
                self.sbuilt += (self.cpl * b).sum(-1); self.sleak += (self.cpl * leak).sum(-1)
                self.sloss += (self.cpl * loss).sum(-1)
                for L, d in self.win.items():
                    d["acc"] += intU / h; d["k"] += 1
                    if d["k"] == L:
                        mm = d["acc"] / L
                        d["s"] += mm; d["s2"] += mm * mm; d["n"] += 1
                        d["acc"][:] = 0.0; d["k"] = 0
            self.U = Unew
            self.t += 1
            if self.t % self.renorm == 0:
                tot = np.where(self.rare, self.S + self.K / eta, 1.0)
                self.logw += np.log(tot)
                self.S /= tot; self.K /= tot

    def run(self, burn, total, nblocks=20):
        """Burn in for `burn` time units, then run `total` time units in nblocks blocks.
        Returns growth rates per block, shape (nblocks, P, W, n), per unit time."""
        h = self.h
        self.step(int(burn / h), stats=False)
        self.reset_stats()
        per = int(total / h / nblocks / self.renorm) * self.renorm
        out = np.empty((nblocks,) + self.shape)
        for k in range(nblocks):
            l0 = self.logw.copy()
            self.step(per)
            out[k] = (self.logw - l0) / (per * h)
        return out

    def budget(self):
        """Mass-budget residuals as fractions of the feed over the statistics window:
        stock ledger (feed = change + decay + uptake) and residents' reserve ledger
        (uptake = change of reserve + leak + built), and capacity ledger."""
        r1 = (self.sfeed - self.sdec - self.sup_tot - (self.U - self.U_start)) / self.sfeed
        dS = (self.S * self.cpl).sum(-1) - self.S_start
        r2 = (self.sup_tot - self.sleak - self.sbuilt - dS) / self.sfeed
        dK = (self.K * self.cpl).sum(-1) - self.K_start
        r3 = (self.eta * self.sbuilt - self.sloss - dK) / self.sfeed
        return np.abs(r1).max(), np.abs(r2).max(), np.abs(r3).max()

    def stock_stats(self):
        mU = self.sU / self.nst
        sdU = np.sqrt(np.maximum(self.sU2 / self.nst - mU ** 2, 0.0))
        share = self.sup_tot / self.sfeed
        return mU, sdU, share

    def window_sd(self, length):
        d = self.win[length]
        m = d["s"] / d["n"]
        return np.sqrt(np.maximum(d["s2"] / d["n"] - m * m, 0.0))


def mean_se(blocks, axis=0):
    m = blocks.mean(axis)
    se = blocks.std(axis, ddof=1) / np.sqrt(blocks.shape[axis])
    return m, se
