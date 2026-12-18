"""I008: measures of one forked continuation of M01 under the jump rotation.

Pure observation on written frames. A pulse is a maximal run of cells with
v > theta (lib/subsystems.py, the rule of I001). The lineage bookkeeping is
that of I002's analysis/extract.py (a lineage of a pulse present at the fork
is that pulse and everything that descends from it by division or merger; it
survives to horizon H if a member is present in the frame at H).

Zones. Each region of Lr cells is split into the edge zone on its low-x
side (the first `edge` cells), the middle (the cells between) and the edge
zone on its high-x side (the last `edge` cells). A pulse is counted in the
zone that holds the middle cell of its run.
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


def measures(prefix, theta, horizons, Lr, edge, bin_len, track_until):
    """Read one continuation written with init_frame=1. Returns a dict:

    t      frame times since the fork
    n, V, cons   whole-ring pulse count, integral of v, integral of u v^2, per frame
    zone   array (bin, region, zone, measure): mean over the frames of each
           time bin (lo, lo + bin_len] of pulse count, integral of v and
           integral of u v^2 in each zone (0 low-x edge, 1 middle, 2 high-x
           edge) of each region
    surv   fraction of the fork-time pulses with a live descendant at each horizon
    n0     number of pulses at the fork
    levels array (interval, region): the feed level of every region in every
           interval of the continuation, from the drive log
    """
    meta = m01io.load_meta(prefix)
    t, u, v = m01io.load_fields(prefix, meta, mmap=False)
    u = u.astype(float); v = v.astype(float)
    N, dx = meta["N"], meta["dx"]
    nreg = N // Lr
    rel = np.round(t - t[0], 6)
    nf = len(t)
    cons_cell = u * v * v * dx
    out = dict(t=rel, n=np.zeros(nf), V=v.sum(axis=1) * dx, cons=cons_cell.sum(axis=1))
    zone_of = np.full(Lr, 1); zone_of[:edge] = 0; zone_of[Lr - edge:] = 2
    cnt = np.zeros((nf, nreg, 3))
    tr = subsystems.Tracker(theta, N)
    roots, alive_roots = [], []
    for k in range(nf):
        if rel[k] <= track_until + 1e-9:
            seg, ids = tr.step(t[k], v[k])
            while len(roots) < len(tr.tracks):
                j = len(roots)
                par = tr.tracks[j]["parents"]
                roots.append(frozenset([j]) if k == 0 else frozenset().union(*[roots[p] for p in par]) if par else frozenset())
            alive = set()
            for i in ids:
                alive |= roots[i]
            alive_roots.append(alive)
        else:
            seg = subsystems.segments(v[k], theta)
        out["n"][k] = len(seg)
        if len(seg):
            c = ((seg[:, 0] + seg[:, 1] // 2) % N).astype(int)       # middle cell of each run
            np.add.at(cnt[k], (c // Lr, zone_of[c % Lr]), 1.0)

    def zones(a):
        a = a.reshape(nf, nreg, Lr)
        return np.stack([a[:, :, :edge].sum(axis=2), a[:, :, edge:Lr - edge].sum(axis=2), a[:, :, Lr - edge:].sum(axis=2)], axis=2)
    vz, cz = zones(v * dx), zones(cons_cell)
    nb = int(round(rel[-1] / bin_len))
    zb = np.zeros((nb, nreg, 3, 3), dtype=np.float32)
    for b in range(nb):
        sel = (rel > b * bin_len + 1e-9) & (rel <= (b + 1) * bin_len + 1e-9)
        zb[b, :, :, 0] = cnt[sel].mean(axis=0)
        zb[b, :, :, 1] = vz[sel].mean(axis=0)
        zb[b, :, :, 2] = cz[sel].mean(axis=0)
    out["zone"] = zb
    n0 = int(out["n"][0]); out["n0"] = n0
    surv = np.full(len(horizons), np.nan)
    for a, H in enumerate(horizons):
        k = np.flatnonzero(np.isclose(rel, H))
        if len(k) and n0 and k[0] < len(alive_roots):
            surv[a] = np.mean([j in alive_roots[k[0]] for j in range(n0)])
    out["surv"] = surv
    out["levels"] = np.fromfile(prefix + ".drive", dtype=np.int8).reshape(-1, nreg)
    out["checksum"] = meta["final_checksum"]
    return out
