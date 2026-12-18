"""Shared code for the I004 checks.

Null model (theory/I004-neutral-frontier-null.md, section 1): Wright-Fisher,
N individuals, integer capacity x >= 0, parent chosen with weight
exp(sel * x) (sel = 0 neutral; sel = -c cost only; sel = s - c driven),
then with probability mu one step up or down with equal probability; a step
down from 0 is suppressed (reflecting bound) unless reflect=False.

The population is held as counts per capacity class, one row per replicate,
so one generation is one multinomial draw per replicate. This is the same
process as the individual-based model, not an approximation to it.
"""
import numpy as np
from scipy.stats import norm


def mutate_probs(p, mu, reflect=True):
    """Apply the step kernel to class probabilities p (R, L)."""
    q = (1.0 - mu) * p
    q[:, 1:] += 0.5 * mu * p[:, :-1]          # up
    q[:, :-1] += 0.5 * mu * p[:, 1:]          # down
    if reflect:
        q[:, 0] += 0.5 * mu * p[:, 0]         # suppressed step down from 0
    else:
        q[:, 0] += 0.5 * mu * p[:, 0]         # array edge; L must be large enough
    q[:, -1] += 0.5 * mu * p[:, -1]           # array edge; checked by caller
    return q


def kth_largest(n, k):
    """k-th largest capacity per replicate from counts n (R, L)."""
    rc = np.cumsum(n[:, ::-1], axis=1)
    return n.shape[1] - 1 - np.argmax(rc >= k, axis=1)


def kth_smallest(n, k):
    c = np.cumsum(n, axis=1)
    return np.argmax(c >= k, axis=1)


def simulate_wf(N, mu, T, R, L, sel=0.0, reflect=True, start=0, ks=(1, 5),
                rng=None, record_moments=False, recenter=False, moment_stride=1):
    """Run R replicates for T generations.

    Returns dict with 'top' (len(ks), R, T+1) int16: k-th largest capacity at
    each generation; 'bot' likewise for k-th smallest; optional 'mean',
    'var', 'skew' (R, T//moment_stride+1); 'final' counts (R, L); 'shift' (R,) total
    recentring shift (recenter=True is for the unbounded case only).
    """
    rng = np.random.default_rng() if rng is None else rng
    n = np.zeros((R, L), dtype=np.int64)
    n[:, start] = N
    xs = np.arange(L, dtype=float)
    w = np.exp(sel * (xs - start)) if sel != 0.0 else None
    top = np.zeros((len(ks), R, T + 1), dtype=np.int16)
    bot = np.zeros((len(ks), R, T + 1), dtype=np.int16)
    shift = np.zeros(R, dtype=np.int64)
    if record_moments:
        nm = T // moment_stride + 1
        mean = np.zeros((R, nm)); var = np.zeros((R, nm)); skew = np.zeros((R, nm))
    for t in range(T + 1):
        for i, k in enumerate(ks):
            top[i, :, t] = kth_largest(n, k) + shift
            bot[i, :, t] = kth_smallest(n, k) + shift
        if record_moments and t % moment_stride == 0:
            j = t // moment_stride
            m1 = n @ xs / N
            d = xs[None, :] - m1[:, None]
            v = (n * d ** 2).sum(1) / N
            mean[:, j] = m1 + shift; var[:, j] = v
            with np.errstate(divide='ignore', invalid='ignore'):
                skew[:, j] = np.where(v > 0, (n * d ** 3).sum(1) / N / v ** 1.5, 0.0)
        if t == T:
            break
        if recenter and t % 50 == 0:
            m1 = np.rint(n @ xs / N).astype(np.int64)
            dshift = m1 - L // 2
            idx = np.arange(L)[None, :] + dshift[:, None]
            ok = (idx >= 0) & (idx < L)
            n = np.where(ok, np.take_along_axis(n, np.clip(idx, 0, L - 1), axis=1), 0)
            assert (n.sum(1) == N).all(), "recentring lost individuals; increase L"
            shift += dshift
        p = n.astype(float)
        if w is not None:
            p = p * w[None, :]
        p /= p.sum(1, keepdims=True)
        q = mutate_probs(p, mu, reflect)
        n = rng.multinomial(N, q)
    if not recenter:
        assert n[:, -1].sum() == 0, "population reached the top of the array; increase L"
    out = dict(top=top, bot=bot, final=n, shift=shift, ks=ks)
    if record_moments:
        out.update(mean=mean, var=var, skew=skew)
    return out


def sustained(series, t, w):
    """Sustained value at time t with window w: min over [t-w, t] of a
    (R, T+1) series of k-th largest capacities."""
    return series[:, max(0, t - w): t + 1].min(axis=1)


def walk_dist(mu, T, L, reflect=True, start=0, times=None):
    """Exact law of the single-lineage walk Y_t (lazy, reflected at 0).
    Returns dict t -> probability vector for t in `times`."""
    p = np.zeros((1, L)); p[0, start] = 1.0
    times = set([T] if times is None else times)
    out = {}
    for t in range(T + 1):
        if t in times:
            out[t] = p[0].copy()
        p = mutate_probs(p, mu, reflect)
    return out


def tail(p):
    """P(Y >= x) for each x from a probability vector."""
    return p[::-1].cumsum()[::-1]


def halfnormal_mean(v):
    return np.sqrt(2.0 * v / np.pi)


def halfnormal_sd(v):
    return np.sqrt(v * (1.0 - 2.0 / np.pi))
