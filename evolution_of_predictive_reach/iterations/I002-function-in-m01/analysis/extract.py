"""I002: viability measures of one forked continuation of M01.

Pure observation on written frames. The measures are those fixed in
prereg.md: number of live pulses, total autocatalyst, substrate consumption
rate, and survival of the lineages of the pulses present at the fork.

A pulse is a maximal run of cells with v > theta (lib/subsystems.py, the rule
of I001). The lineage of a pulse present at the fork is that pulse and
everything that descends from it by division or merger, as linked by
lib/subsystems.Tracker. A lineage survives to horizon H if at least one of
its members is present in the frame at H after the fork.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, os.path.join(ROOT, "models", "M01-rd-spots"))
import m01io  # noqa: E402
import subsystems  # noqa: E402


def pulse_mask(v, theta):
    return np.asarray(v) > theta


def far_mask(v, theta, r_cells):
    """Cells farther than r_cells from every cell with v > theta (periodic).
    r_cells = 0 keeps only the above-threshold cells themselves."""
    near = pulse_mask(v, theta)
    if r_cells > 0:
        base = near.copy()
        for s in range(1, r_cells + 1):
            near |= np.roll(base, s) | np.roll(base, -s)
    return ~near


def measures(prefix, theta, horizons, level_at_fork=None, Lr=None, comb=None):
    """Read one continuation (written with init_frame=1) and return a dict.

    level_at_fork: array (nreg,) of 0/1, the feed level of each region in
    force just after the fork (drive 1), or None. comb: dict(W=cells,
    zone=cells, bins=[(a, b), ...]) for window-resolved measures (drive 2),
    or None."""
    meta = m01io.load_meta(prefix)
    t, u, v = m01io.load_fields(prefix, meta, mmap=False)
    u = u.astype(float); v = v.astype(float)
    N, dx = meta["N"], meta["dx"]
    t0 = t[0]
    rel = np.round(t - t0, 6)
    nf = len(t)
    out = dict(t=rel, n=np.zeros(nf), V=v.sum(axis=1) * dx, cons=(u * v * v).sum(axis=1) * dx, umean=u.mean(axis=1))
    if level_at_fork is not None:
        out["n_hi"] = np.zeros(nf); out["n_lo"] = np.zeros(nf)
        cell_level = np.repeat(np.asarray(level_at_fork), Lr)
        out["V_hi"] = (v * cell_level[None, :]).sum(axis=1) * dx
        out["V_lo"] = (v * (1 - cell_level)[None, :]).sum(axis=1) * dx
    tr = subsystems.Tracker(theta, N)
    roots = []            # per track: frozenset of fork-time pulses it descends from
    alive_roots = []      # per frame: set of fork-time pulses with a live descendant
    root_level = None
    cent = []
    for k in range(nf):
        seg, ids = tr.step(t[k], v[k])
        while len(roots) < len(tr.tracks):
            j = len(roots)
            par = tr.tracks[j]["parents"]
            roots.append(frozenset([j]) if k == 0 else frozenset().union(*[roots[p] for p in par]) if par else frozenset())
        out["n"][k] = len(seg)
        alive = set()
        for i in ids:
            alive |= roots[i]
        alive_roots.append(alive)
        c = (seg[:, 0] + 0.5 * seg[:, 1]) % N if len(seg) else np.zeros(0)   # mid-cell of each run
        cent.append(c)
        if level_at_fork is not None and len(seg):
            lev = cell_level[c.astype(int)]
            out["n_hi"][k] = lev.sum(); out["n_lo"][k] = len(seg) - lev.sum()
            if k == 0:
                root_level = lev.copy()
    n0 = int(out["n"][0])
    out["n0"] = n0
    surv = np.full(len(horizons), np.nan); surv_hi = surv.copy(); surv_lo = surv.copy()
    for a, H in enumerate(horizons):
        k = np.flatnonzero(np.isclose(rel, H))
        if len(k) == 0 or n0 == 0:
            continue
        ok = np.array([j in alive_roots[k[0]] for j in range(n0)])
        surv[a] = ok.mean()
        if root_level is not None:
            if (root_level == 1).any():
                surv_hi[a] = ok[root_level == 1].mean()
            if (root_level == 0).any():
                surv_lo[a] = ok[root_level == 0].mean()
    out["surv"] = surv
    if level_at_fork is not None:
        out["surv_hi"] = surv_hi; out["surv_lo"] = surv_lo
    if comb is not None:
        W, Z, bins = comb["W"], comb["zone"], comb["bins"]
        nw = N // W
        cons_cell = u * v * v * dx
        v_cell = v * dx
        # per frame, per window: whole, upstream zone (first Z cells), downstream zone (last Z cells)
        cnt = np.zeros((nf, nw, 3))
        for k in range(nf):
            ci = cent[k].astype(int)
            w = ci // W; off = ci % W
            np.add.at(cnt[k, :, 0], w, 1.0)
            np.add.at(cnt[k, :, 1], w[off < Z], 1.0)
            np.add.at(cnt[k, :, 2], w[off >= W - Z], 1.0)
        def zones(a):
            a = a.reshape(nf, nw, W)
            return np.stack([a.sum(axis=2), a[:, :, :Z].sum(axis=2), a[:, :, W - Z:].sum(axis=2)], axis=2)
        vz, cz = zones(v_cell), zones(cons_cell)
        wb = np.zeros((len(bins), nw, 3, 3))            # bin, window, zone, measure(n, V, cons)
        for b, (lo, hi) in enumerate(bins):
            sel = (rel > lo) & (rel <= hi) if hi > 0 else np.isclose(rel, 0)
            wb[b, :, :, 0] = cnt[sel].mean(axis=0)
            wb[b, :, :, 1] = vz[sel].mean(axis=0)
            wb[b, :, :, 2] = cz[sel].mean(axis=0)
        out["win"] = wb
    return out
