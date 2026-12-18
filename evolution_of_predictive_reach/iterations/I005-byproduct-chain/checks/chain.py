"""Linear Gaussian by-product chain for the I005 checks.

Built for I005; the stock-with-carry-over model and notation follow I003's
checks/common.py (not imported: the chain needs its own state space).

Deviations from means, absolute units.  Position j = 1..J.
  f1_{t+1} = a f1_t + eps_{t+1}                       external feed, AR(1), Var(eps)=s2
  x^j_t    = (1-e_j)(u^j_t - g_j p^j_t)                residual after harvest
  h^j_t    = u^j_t - x^j_t = e u + (1-e) g p           uptake
  u^j_{t+1}= r0_j x^j_t + f^j_{t+1}                    stock before harvest
  b^j_{t+1}= (1-mu_j) b^j_t + h^j_t                    pool (mu=1: instantaneous conversion)
  f^{j+1}_{t+1} = kappa_j mu_j b^j_{t+1} + eta^{j+1}_{t+1}
  p^j_{t+1}= E[u^j_{t+1} | whole chain state at t]     forecast of full-information consumers
State s = (f1, u^1, p^1, b^1, u^2, p^2, b^2, ...).  Noise w = (eps, eta^2, ..., eta^J).
"""
import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from scipy.optimize import minimize


class Chain:
    def __init__(self, J, a=0.5, s2=1.0, e=0.3, r0=0.9, kappa=0.5, mu=1.0, g=0.0, nu2=0.0):
        """nu2: variance of conversion noise eta^j (absolute), scalar or list of length J (first ignored)."""
        self.J = J
        self.a, self.s2 = a, s2
        ar = lambda v: np.full(J, float(v)) if np.isscalar(v) else np.asarray(v, float)
        self.e, self.r0, self.kappa, self.mu, self.g, self.nu2 = map(ar, (e, r0, kappa, mu, g, nu2))
        self._build()

    def idx(self, name, j=None):
        return 0 if name == 'f1' else 1 + 3 * (j - 1) + {'u': 0, 'p': 1, 'b': 2}[name]

    def _build(self):
        J = self.J
        n, nw = 1 + 3 * J, J
        # each quantity is a row over [s_t (n), w_{t+1} (nw)]
        Z = lambda: np.zeros(n + nw)
        def unit(i):
            v = Z(); v[i] = 1.0; return v
        rows = [None] * n
        f1n = self.a * unit(0); f1n[n + 0] = 1.0
        rows[0] = f1n
        f_next, f_next_pred = f1n, self.a * unit(0)       # f^j_{t+1} and its conditional mean given s_t
        for j in range(1, J + 1):
            e, r0, k, mu, g = self.e[j-1], self.r0[j-1], self.kappa[j-1], self.mu[j-1], self.g[j-1]
            u, p, b = unit(self.idx('u', j)), unit(self.idx('p', j)), unit(self.idx('b', j))
            x = (1 - e) * (u - g * p)
            h = u - x
            rows[self.idx('u', j)] = r0 * x + f_next
            rows[self.idx('p', j)] = r0 * x + f_next_pred
            bn = (1 - mu) * b + h
            rows[self.idx('b', j)] = bn
            if j < J:
                f_next_pred = k * mu * bn                # deterministic given s_t
                f_next = f_next_pred.copy(); f_next[n + j] = 1.0   # + eta^{j+1}_{t+1}
        R = np.array(rows)
        self.M, self.N = R[:, :n], R[:, n:]
        q = np.concatenate([[self.s2], self.nu2[1:]])
        self.Q = np.diag(q)
        self.W = self.N @ self.Q @ self.N.T
        rho = max(abs(np.linalg.eigvals(self.M)))
        assert rho < 1, "unstable chain (spectral radius %.3f)" % rho
        self.S = solve_discrete_lyapunov(self.M, self.W)

    # ---- observables -------------------------------------------------
    def cvec(self, name, j=None):
        c = np.zeros(self.M.shape[0]); c[self.idx(name, j)] = 1.0; return c

    def acov(self, c, H):
        """Autocovariances gamma_0..gamma_H of y = c.s"""
        out, v = [], self.S @ c
        for _ in range(H + 1):
            out.append(c @ v); v = self.M @ v
        return np.array(out)

    def var_avail(self, c):
        """Var(y_{t+1} | whole chain state at t): what no reader can predict."""
        return c @ self.W @ c

    def var_given_present(self, c, obs):
        """Var(y_{t+1} | present values of the observables in list obs (vectors))."""
        C = np.array(obs)
        Syy = c @ self.M @ self.S @ self.M.T @ c + c @ self.W @ c
        Sxy = C @ self.S @ self.M.T @ c
        Sxx = C @ self.S @ C.T
        return Syy - Sxy @ np.linalg.lstsq(Sxx, Sxy, rcond=1e-13)[0]

    # ---- means (per unit external mean feed) ---------------------------
    def means(self):
        """Mean flux F_j into stock j and mean stock Ubar_j, for unit external mean feed (g=0 means)."""
        F, U, f = [], [], 1.0
        for j in range(self.J):
            c0 = self.r0[j] * (1 - self.e[j])
            F.append(f); U.append(f / (1 - c0))
            f = self.kappa[j] * self.e[j] * f / (1 - c0)
        return np.array(F), np.array(U)


def levinson(gam):
    """Levinson-Durbin. Returns (mse[0..K], pacf[1..K], list of weight vectors)."""
    K = len(gam) - 1
    mse, pac, phis = [gam[0]], [], []
    phi = np.zeros(0)
    for k in range(1, K + 1):
        num = gam[k] - phi @ gam[k-1:0:-1][:k-1] if k > 1 else gam[1]
        kk = num / mse[-1] if mse[-1] > 1e-300 else 0.0
        phi = np.concatenate([phi - kk * phi[::-1], [kk]])
        mse.append(mse[-1] * (1 - kk * kk)); pac.append(kk); phis.append(phi.copy())
    return np.array(mse), np.array(pac), phis


def recursive_mse(ch, c, m, phi_start=None, restarts=6, seed=0):
    """Least one-step MSE over linear recursive readers keeping m numbers:
         z_t = A z_{t-1} + B y_t,   yhat_{t+1} = C z_t,   (A companion, B = e_1)
    optimised numerically (BFGS, several starts incl. the m-symbol window)."""
    n = ch.M.shape[0]
    M, W, cM = ch.M, ch.W, c @ ch.M
    scale = np.sqrt(c @ ch.S @ c)

    def unpack(th):
        A = np.zeros((m, m)); A[0, :] = th[:m]
        if m > 1: A[1:, :-1] = np.eye(m - 1)
        B = np.zeros(m); B[0] = 1.0
        return A, B, th[m:]

    def cost(th):
        A, B, C = unpack(th)
        if max(abs(np.linalg.eigvals(A))) >= 0.999: return 1e6
        # joint (s_t, z_t): z_{t+1} = A z_t + B c (M s_t + N w)
        Mj = np.block([[M, np.zeros((n, m))], [np.outer(B, cM), A]])
        G = np.vstack([np.eye(n), np.outer(B, c)])
        Sj = solve_discrete_lyapunov(Mj, G @ W @ G.T)
        d = np.concatenate([cM, -C])
        return (d @ Sj @ d + c @ W @ c) / scale**2

    rng = np.random.default_rng(seed)
    starts = []
    if phi_start is not None:                      # the window reader as a shift register
        starts.append(np.concatenate([np.zeros(m), phi_start]))
    for _ in range(restarts):
        starts.append(np.concatenate([rng.uniform(-0.5, 0.5, m), rng.normal(0, 1, m)]))
    best = np.inf
    for th0 in starts:
        res = minimize(cost, th0, method='BFGS', options={'gtol': 1e-10, 'maxiter': 400})
        res = minimize(cost, res.x, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-14, 'maxiter': 4000})
        best = min(best, res.fun)
    return best * scale**2
