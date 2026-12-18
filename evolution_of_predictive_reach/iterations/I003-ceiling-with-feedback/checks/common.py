"""Shared closed forms for the I003 checks (linear Gaussian stock with harvest feedback).

Model (deviations from means, sigma^2 = innovation variance of the feed):
  f_t = a f_{t-1} + eps_t                    feed, AR(1)
  u_t = r x_{t-1} + f_t = p_t + eps_t        stock before harvest; p_t = r x_{t-1} + a f_{t-1}
  x_t = u_t - g * uhat_t                     residual after harvest (the record)
Full-information consumers: uhat_t = p_t, so p_{t+1} = c p_t + a^2 f_{t-1} + (r+a) eps_t, c = r(1-g).
"""
import numpy as np
from scipy.linalg import solve_discrete_lyapunov


def Vp_closed(a, r, g, s2=1.0):
    """Predictable variance of the stock, Var(p), closed form (theory eq. 2.2)."""
    c = r * (1.0 - g)
    sf2 = s2 / (1 - a * a)
    varw = r * r * s2 + a * a * sf2 + 2 * r * a * s2
    return (varw + 2 * c * a * a * (r * s2 + a * sf2) / (1 - a * c)) / (1 - c * c)


def Vp_lyap(a, r, g, s2=1.0):
    """Same quantity from the state-space model by a discrete Lyapunov solve."""
    c = r * (1.0 - g)
    M = np.array([[c, a * a], [0.0, a]])
    b = np.array([[r + a], [1.0]])
    S = solve_discrete_lyapunov(M, s2 * (b @ b.T))
    return S[0, 0]


def A_avail(a, r, g):
    """Information available about the next stock, nats: I(u_{t+1}; whole past)."""
    return 0.5 * np.log(1.0 + Vp_closed(a, r, g))


def theta_mass_action(Ebar):
    """Crowding coefficient for mass-action uptake over a window with mean total effort Ebar."""
    Ebar = np.asarray(Ebar, dtype=float)
    small = Ebar < 1e-6
    out = np.empty_like(Ebar)
    out[small] = 0.5 - Ebar[small] / 12.0
    E = Ebar[~small]
    out[~small] = 1.0 / E - 1.0 / np.expm1(E)
    return out
