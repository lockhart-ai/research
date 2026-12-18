"""Reviewer's own simulators for I004 (written without reusing checks/common.py).

wf_counts: Wright-Fisher population held as counts per capacity class, with a
general step kernel {step: probability}; a step that would take capacity
below 0 is suppressed (the individual stays), as in assumption A3.
walk_law: exact law of one line of descent under the same kernel.
"""
import numpy as np


def step_matrix_apply(p, kern):
    """p: (R, L) class probabilities; kern: dict step -> prob (prob of no step is the rest).
    Steps below 0 are suppressed. Mass stepping past the top stays put (caller checks)."""
    L = p.shape[1]
    stay = 1.0 - sum(kern.values())
    q = stay * p
    for d, pr in kern.items():
        if d > 0:
            q[:, d:] += pr * p[:, :-d]
            q[:, L - d:] += pr * p[:, L - d:]
        else:
            a = -d
            q[:, :-a] += pr * p[:, a:]
            q[:, :a] += pr * p[:, :a]          # suppressed: cannot go below 0
    return q


def walk_law(kern, T, L, times):
    p = np.zeros((1, L)); p[0, 0] = 1.0
    out = {}; times = set(times)
    for t in range(T + 1):
        if t in times:
            out[t] = p[0].copy()
        if t < T:
            p = step_matrix_apply(p, kern)
    return out


def tail(p):
    return p[::-1].cumsum()[::-1]


def kth_top(n, k):
    rc = np.cumsum(n[:, ::-1], axis=1)
    return n.shape[1] - 1 - np.argmax(rc >= k, axis=1)


def kth_bot(n, k):
    return np.argmax(np.cumsum(n, axis=1) >= k, axis=1)


def wf_counts(N, kern, T, R, L, rng, sel=0.0, ks=(1, 5), keep_final_at=()):
    """Returns top[k] (R, T+1), bot[k] (R, T+1), mean (R, T+1), finals {t: counts}."""
    n = np.zeros((R, L), dtype=np.int64); n[:, 0] = N
    xs = np.arange(L, dtype=float)
    w = np.exp(sel * xs)
    top = {k: np.zeros((R, T + 1), dtype=np.int32) for k in ks}
    bot = {k: np.zeros((R, T + 1), dtype=np.int32) for k in ks}
    mean = np.zeros((R, T + 1))
    finals = {}
    for t in range(T + 1):
        for k in ks:
            top[k][:, t] = kth_top(n, k); bot[k][:, t] = kth_bot(n, k)
        mean[:, t] = n @ xs / N
        if t in keep_final_at:
            finals[t] = n.copy()
        if t == T:
            break
        p = n * w
        p = p / p.sum(1, keepdims=True)
        q = step_matrix_apply(p, kern)
        q = np.clip(q, 0, None); q /= q.sum(1, keepdims=True)
        n = rng.multinomial(N, q)
    assert n[:, -1].sum() == 0, "reached top of array"
    return top, bot, mean, finals


def sustained(series, t, w):
    return series[:, max(0, t - w): t + 1].min(axis=1)


def ibm(N, T, R, rng, kern, times, sel=0.0, S=0, w=10, k=5, sel2=0.0, mu2=0.0,
        tempo=None, track_record=False):
    """Individual-based Wright-Fisher, R replicates in parallel.

    Trait 0 is the real capacity; traits 1..S are shadows (same births, same
    step rule, read by nothing). Parent weight exp(sel * capacity + sel2 * y),
    y a second heritable trait with its own +-1 steps at rate mu2 (for the
    hitch-hiking check). tempo(mean_capacity) -> probability that a time step
    is a generation at all (for the 'capacity changes what everyone meets'
    check); None means every step is a generation.
    Returns {t: dict(F (R,S+1), G (R,), mean, min, max)} and the record high of
    the real trait if track_record.
    """
    T = int(T); times = list(times)
    z = np.zeros((R, S + 1, N), dtype=np.int32)
    y = np.zeros((R, N), dtype=np.int32)
    need = set()
    for t in times:
        need.update(range(max(0, t - w), t + 1))
    topk = {}; botk = {}; res = {}
    ar = np.arange(R)[:, None]
    ident = np.broadcast_to(np.arange(N), (R, N))
    rec = np.zeros(R, dtype=np.int32)
    steps = sorted(kern.items())
    for t in range(T + 1):
        if t in need:
            topk[t] = np.partition(z, N - k, axis=2)[:, :, N - k].copy()
            botk[t] = np.partition(z[:, 0, :], k - 1, axis=1)[:, k - 1].copy()
        if track_record:
            rec = np.maximum(rec, z[:, 0, :].max(1))
        if t in times:
            F = np.min([topk[u] for u in range(max(0, t - w), t + 1)], axis=0)
            G = np.max([botk[u] for u in range(max(0, t - w), t + 1)], axis=0)
            x = z[:, 0, :]
            res[t] = dict(F=F, G=G, mean=x.mean(1), min=x.min(1), max=x.max(1), rec=rec.copy())
        if t == T:
            break
        x = z[:, 0, :]
        if sel == 0.0 and sel2 == 0.0:
            par = rng.integers(0, N, size=(R, N))
        else:
            lw = sel * x + sel2 * y
            wgt = np.exp(lw - lw.max(1, keepdims=True))
            cw = np.cumsum(wgt, axis=1); cw /= cw[:, -1:]
            idx = np.searchsorted((cw + ar).ravel(), (rng.random((R, N)) + ar).ravel())
            par = np.clip(idx.reshape(R, N) - ar * N, 0, N - 1)
        if tempo is not None:
            act = rng.random(R) < tempo(x.mean(1))
            par = np.where(act[:, None], par, ident)
        z = np.take_along_axis(z, par[:, None, :], 2)
        r = rng.random(z.shape)
        if tempo is not None:
            r = np.where(act[:, None, None], r, 2.0)       # no variation without a birth
        lo = 0.0; dz = np.zeros(z.shape, dtype=np.int32)
        for d, pr in steps:
            m = (r >= lo) & (r < lo + pr)
            if d < 0:
                m &= (z + d >= 0)
            dz += d * m
            lo += pr
        z = z + dz
        if sel2 != 0.0 or mu2 != 0.0:
            y = np.take_along_axis(y, par, 1)
            r2 = rng.random((R, N))
            y = y + (r2 < mu2 / 2) - ((r2 >= mu2 / 2) & (r2 < mu2))
    return res
