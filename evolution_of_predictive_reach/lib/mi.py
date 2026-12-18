"""Mutual information estimators and surrogate floors.

All results are in bits.

mi_dc      I(X; Y) for continuous vector X and discrete Y, nearest-neighbour
           estimator of Ross (2014, PLoS ONE 9(2): e87357), which adapts the
           estimator of Kraskov, Stoegbauer and Grassberger (2004, Phys. Rev.
           E 69: 066138) to one discrete variable.
mi_dd      I(X; Y) for two discrete variables, plug-in with the Miller-Madow
           bias correction.
mi_binned  I(X; Y) for scalar continuous X and discrete Y, by quantile binning
           of X followed by mi_dd. Used as an independent cross-check of mi_dc.
perm_floor the same estimator applied to data in which Y has been permuted,
           at the same sample size.

Mutual information estimates are biased at finite sample size, and samples
taken from one trajectory are not independent. Every use must therefore be
reported with a surrogate floor at the same sample size (see perm_floor, and
the cross-realisation surrogates built in the analysis scripts), and the
estimator is tested against cases with known answers in test_mi.py.
"""
import numpy as np
from scipy.spatial import cKDTree
from scipy.special import digamma
from scipy.stats import norm, rankdata

LN2 = np.log(2.0)


def gaussianise(x):
    """Replace each column by normal scores of its ranks. Mutual information
    is invariant under invertible maps of each coordinate; this puts all
    descriptors on one scale before distances are taken. Ties get the average
    rank."""
    x = np.asarray(x, dtype=float)
    if x.ndim == 1:
        x = x[:, None]
    n = x.shape[0]
    out = np.empty_like(x)
    for j in range(x.shape[1]):
        out[:, j] = norm.ppf(rankdata(x[:, j]) / (n + 1.0))
    return out


def mi_dc(x, y, k=4, transform=True, jitter=1e-10, seed=0):
    """Ross (2014) estimator of I(X; Y), X continuous (n, d), Y discrete (n,).

    For each point: d_i = distance (max-norm) to its k-th nearest neighbour
    among points with the same label; m_i = number of other points of any
    label at distance <= d_i (so m_i >= k_i; it counts the k-th neighbour
    itself). Then
        I = psi(n) + <psi(k_i)> - <psi(n_{y_i})> - <psi(m_i)>      [nats]
    Classes with fewer than two members are dropped. A tiny jitter breaks
    exact ties."""
    x = np.asarray(x, dtype=float)
    if x.ndim == 1:
        x = x[:, None]
    y = np.asarray(y)
    if transform:
        x = gaussianise(x)
    if jitter:
        x = x + jitter * np.random.default_rng(seed).standard_normal(x.shape)
    n = x.shape[0]
    radius = np.empty(n)
    kk = np.empty(n)
    cnt = np.empty(n)
    keep = np.ones(n, dtype=bool)
    for lab in np.unique(y):
        idx = np.flatnonzero(y == lab)
        c = idx.size
        if c < 2:
            keep[idx] = False
            continue
        ki = min(k, c - 1)
        d, _ = cKDTree(x[idx]).query(x[idx], k=ki + 1, p=np.inf)
        radius[idx] = np.nextafter(d[:, -1], 0.0)
        kk[idx] = ki
        cnt[idx] = c
    x, radius, kk, cnt = x[keep], radius[keep], kk[keep], cnt[keep]
    n = x.shape[0]
    if n == 0:
        return 0.0
    tree = cKDTree(x)
    # points strictly closer than d_i, the point itself included: this equals
    # the number of other points at distance <= d_i when there are no ties
    m = tree.query_ball_point(x, radius, p=np.inf, return_length=True)
    m = np.maximum(m, 1)
    val = digamma(n) + digamma(kk).mean() - digamma(cnt).mean() - digamma(m).mean()
    return float(val / LN2)


def mi_dd(a, b):
    """Plug-in I(A; B) for discrete arrays with Miller-Madow correction."""
    a = np.unique(np.asarray(a), return_inverse=True)[1]
    b = np.unique(np.asarray(b), return_inverse=True)[1]
    n = a.size
    joint = np.zeros((a.max() + 1, b.max() + 1))
    np.add.at(joint, (a, b), 1)

    def H(c):
        p = c[c > 0] / n
        return -(p * np.log(p)).sum() + (np.count_nonzero(c) - 1) / (2.0 * n)

    return float((H(joint.sum(1)) + H(joint.sum(0)) - H(joint.ravel())) / LN2)


def mi_binned(x, y, bins=8):
    """I(X; Y) for scalar continuous X by equal-count binning, then mi_dd."""
    x = np.asarray(x, dtype=float).ravel()
    q = np.floor(rankdata(x, method="ordinal") * bins / (x.size + 1.0)).astype(int)
    return mi_dd(q, y)


def perm_floor(x, y, n_perm=20, seed=0, estimator=mi_dc, **kw):
    """Estimates with Y permuted: array of n_perm values, same sample size."""
    rng = np.random.default_rng(seed)
    y = np.asarray(y)
    return np.array([estimator(x, rng.permutation(y), **kw) for _ in range(n_perm)])


def h2(p):
    """Binary entropy in bits."""
    p = np.asarray(p, dtype=float)
    q = 1.0 - p
    with np.errstate(divide="ignore", invalid="ignore"):
        a = np.where(p > 0, p * np.log2(p), 0.0)
        b = np.where(q > 0, q * np.log2(q), 0.0)
    return -(a + b)


def markov_self_information(p_stay, lag):
    """I(S_t; S_{t+lag}) in bits for a symmetric two-state Markov chain that
    keeps its state with probability p_stay per step (stationary, fair)."""
    lam = (2.0 * p_stay - 1.0) ** abs(lag)
    return float(1.0 - h2(0.5 * (1.0 + lam)))
