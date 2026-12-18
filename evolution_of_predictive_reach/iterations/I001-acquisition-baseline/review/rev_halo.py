"""Review I001, check 4: how far from a pulse is the 'passive medium between
pulses'? For every narrow-gap row the distance from the gap midpoint to the
nearest pulse centroid is computed from the stored tables, and the
information the gap window holds about the feed is estimated in bins of that
distance (rows pooled over runs; cross floor from the next run's drive).
Substrate diffusion length sqrt(Du/F): 4.5 (F_hi) to 10 (F_lo).

Usage: rev_halo.py D1|D3|D2
"""
import sys
import numpy as np
from rev_common import load, names, mi_dc, WIN

cond = sys.argv[1]
EDGES = (0, 3, 4, 5, 7, 10, 15, 1e9)
runs = names(cond)
D, Xs, Y, Yo, Ym1, Ym1o = [], [], [], [], [], []
for i, name in enumerate(runs):
    z, meta, feed = load(name)
    _, _, feed_o = load(runs[(i + 1) % len(runs)])
    ts = meta["sw_steps"] * meta["dt"]; L = meta["N"] * meta["dx"]
    G = np.stack([z["h_" + k] for k in WIN], axis=1).astype(float)
    pk, px, hk, hx = z["p_k"], z["p_x"].astype(float), z["h_k"], z["h_x"].astype(float)
    d = np.full(len(hx), np.nan)
    for k in np.unique(hk):
        ip, ih = np.flatnonzero(pk == k), np.flatnonzero(hk == k)
        if len(ip):
            dd = np.abs(hx[ih][:, None] - px[ip][None, :]); dd = np.minimum(dd, L - dd)
            d[ih] = dd.min(axis=1)
    t = z["sample_t"][hk].astype(float)
    keep = np.isfinite(d)
    if meta["drive"] == 2:
        keep &= (hx >= feed.c * 4 * ts + feed.Lr_len) & (hx <= L - feed.Lr_len)
    D.append(d[keep]); Xs.append(G[keep])
    Y.append(feed.level(hx, t)[keep]); Yo.append(feed_o.level(hx, t)[keep])
    Ym1.append(feed.level(hx, t - ts)[keep]); Ym1o.append(feed_o.level(hx, t - ts)[keep])
D, Xs, Y, Yo, Ym1, Ym1o = map(np.concatenate, (D, Xs, Y, Yo, Ym1, Ym1o))
q = np.percentile(D, [5, 25, 50, 75, 95])
print(f"{cond}: {len(D)} gap rows pooled over {len(runs)} runs. Distance from gap midpoint to nearest pulse centroid: "
      f"5/25/50/75/95 percentiles {q[0]:.1f} / {q[1]:.1f} / {q[2]:.1f} / {q[3]:.1f} / {q[4]:.1f}")
print("| distance to nearest pulse | rows | share of rows | H(Y_0) | I(G; Y_0) | share of H | cross floor | I(G; Y_-1) | cross floor |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for a, b in zip(EDGES[:-1], EDGES[1:]):
    m = (D >= a) & (D < b)
    if m.sum() < 300 or min(Y[m].mean(), 1 - Y[m].mean()) * m.sum() < 30:
        print(f"| {a} to {b:g} | {m.sum()} | {m.mean():.3f} | too few | | | | | |"); continue
    p = Y[m].mean(); H = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
    i0, c0 = mi_dc(Xs[m], Y[m]), mi_dc(Xs[m], Yo[m])
    i1, c1 = mi_dc(Xs[m], Ym1[m]), mi_dc(Xs[m], Ym1o[m])
    print(f"| {a} to {b:g} | {m.sum()} | {m.mean():.3f} | {H:.3f} | {i0:.3f} | {i0 / H:.2f} | {c0:.3f} | {i1:.3f} | {c1:.3f} |")
