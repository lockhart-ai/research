"""Shared closed forms for the I006 checks (commitment lead).

Written for I006. `theta_mass_action` and the catch function `phi_catch` follow
I003's `checks/common.py` (same definitions, copied so that this folder runs
alone).

A stationary supply u_t (deviation from its mean) is described by its
autocovariance C(s), s = 0, 1, 2, ... Three families:

  ar1(a)                 C(s) = a^s / (1 - a^2)                (one timescale)
  components(v, a)       C(s) = sum_i v_i a_i^s                (independent first-order
                                                               components, variances v_i)
  arfima(d)              fractionally integrated noise, C(s) ~ s^(2d-1)  (long memory)

Three quantities, all as fractions of Var(u), for a pure lead L >= 0
(the consumer commits at t - L what is used at t):

  rho2(C, L)             one symbol, the present value:  (C(L)/C(0))^2
  P_window(C, L, k)      the last k values of the own record (best linear)
  P_state(v, a, L)       every component seen separately:  sum v_i a_i^(2L) / sum v_i
"""
import numpy as np
from scipy.linalg import solve_toeplitz


def acov_ar1(a, n):
    return a ** np.arange(n) / (1 - a * a)


def acov_components(v, a, n):
    v = np.asarray(v, float)
    a = np.asarray(a, float)
    s = np.arange(n)[:, None]
    return (v[None, :] * a[None, :] ** s).sum(axis=1)


def acov_arfima(d, n):
    """Autocovariance of (1-B)^(-d) eps, unit innovation variance, 0 < d < 1/2."""
    from scipy.special import gammaln
    c0 = np.exp(gammaln(1 - 2 * d) - 2 * gammaln(1 - d))
    C = np.empty(n)
    C[0] = c0
    for s in range(1, n):
        C[s] = C[s - 1] * (s - 1 + d) / (s - d)
    return C


def psi_arfima(d, n):
    """Moving-average weights of (1-B)^(-d) eps."""
    psi = np.empty(n)
    psi[0] = 1.0
    for k in range(1, n):
        psi[k] = psi[k - 1] * (k - 1 + d) / k
    return psi


def rho2(C, L):
    return (C[L] / C[0]) ** 2


def P_window(C, L, k):
    """Fraction of Var(u_t) predicted linearly from u_{t-L}, ..., u_{t-L-k+1}."""
    c = C[L:L + k]
    w = solve_toeplitz(C[:k], c)
    return float(c @ w) / C[0]


def window_weights(C, L, k):
    return solve_toeplitz(C[:k], C[L:L + k])


def P_state(v, a, L):
    v = np.asarray(v, float)
    a = np.asarray(a, float)
    return float((v * a ** (2 * L)).sum() / v.sum())


def phi_catch(E):
    """(1 - exp(-E))/E: uptake per unit effort, relative to the stock (I003 eq. 4.1)."""
    E = np.asarray(E, float)
    return np.where(E < 1e-8, 1 - E / 2, -np.expm1(-E) / np.where(E < 1e-8, 1, E))


def theta_mass_action(E):
    """Crowding coefficient 1/E - 1/(exp(E) - 1) (I003 eq. 4.1); 1/2 as E -> 0."""
    E = np.asarray(E, float)
    return np.where(E < 1e-6, 0.5 - E / 12, 1 / np.where(E < 1e-6, 1, E) - 1 / np.expm1(np.where(E < 1e-6, 1, E)))


def beta_returns(E):
    """Local returns to scale of uptake H = U (1 - exp(-E)) in capacity: d ln H / d ln E."""
    E = np.asarray(E, float)
    return np.where(E < 1e-8, 1 - E / 2, E / np.expm1(np.where(E < 1e-8, 1, E)))


def sim_components(v, a, n, rng):
    """Simulate independent first-order Gaussian components; returns array (n, len(v))."""
    v = np.asarray(v, float)
    a = np.asarray(a, float)
    x = np.empty((n, len(v)))
    x[0] = rng.standard_normal(len(v)) * np.sqrt(v)
    sd = np.sqrt(v * (1 - a * a))
    e = rng.standard_normal((n, len(v)))
    for t in range(1, n):
        x[t] = a * x[t - 1] + sd * e[t]
    return x
