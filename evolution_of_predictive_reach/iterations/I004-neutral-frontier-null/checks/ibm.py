"""Individual-based Wright-Fisher population with shadow traits, for checks
9 and 10 (added after review). Trait 0 is capacity; traits 1..S are shadows
that start equal to it, pass through the same births and vary by the same
rule, and affect nothing.

Parent choice. Each offspring is, with probability f, born into a contested
niche where the parent is chosen with weight exp(s x); otherwise the parent
is chosen with weight exp(-c x). f = 1, c = 0 is the uniformly driven
alternative of check 7; s = c = 0 is null (a); f = 0 is null (b); 0 < f < 1
with c > 0 is the 'minority climbs, most stay simple' alternative.
"""
import numpy as np


def _weighted_parents(x, coef, rng):
    R, N = x.shape
    ar = np.arange(R)[:, None]
    ref = x.max(1, keepdims=True) if coef > 0 else x.min(1, keepdims=True)
    cw = np.cumsum(np.exp(coef * (x - ref)), axis=1); cw /= cw[:, -1:]
    flat = np.searchsorted((cw + ar).ravel(), (rng.random((R, N)) + ar).ravel())
    return np.minimum(flat.reshape(R, N) - ar * N, N - 1)


def run(N, mu, T, R, rng, S=19, f=1.0, s=0.0, c=0.0, ceiling=None, k=5):
    """Returns mk (R, S+1, T+1): k-th largest of each trait at each
    generation; mean (R, S+1, T+1); zeros (R, T+1): number at capacity 0."""
    z = np.zeros((R, S + 1, N), dtype=np.int32)
    mk = np.zeros((R, S + 1, T + 1), dtype=np.int16)
    mean = np.zeros((R, S + 1, T + 1), dtype=np.float32)
    zeros = np.zeros((R, T + 1), dtype=np.int16)
    for t in range(T + 1):
        mk[:, :, t] = np.partition(z, N - k, axis=2)[:, :, N - k]
        mean[:, :, t] = z.mean(2)
        zeros[:, t] = (z[:, 0, :] == 0).sum(1)
        if t == T:
            break
        x = z[:, 0, :]
        if s == 0.0 and c == 0.0:
            par = rng.integers(0, N, size=(R, N))
        else:
            parA = _weighted_parents(x, -c, rng) if c != 0.0 else rng.integers(0, N, size=(R, N))
            if f > 0.0:
                parB = _weighted_parents(x, s, rng) if s != 0.0 else rng.integers(0, N, size=(R, N))
                par = np.where(rng.random((R, N)) < f, parB, parA)
            else:
                par = parA
        z = np.take_along_axis(z, par[:, None, :], 2)
        r = rng.random(z.shape)
        up = r < mu / 2
        if ceiling is not None:
            up &= z < ceiling
        z = z + up - ((r >= mu / 2) & (r < mu) & (z >= 1))
    return mk, mean, zeros
