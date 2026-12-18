"""Review I001, checks 4 and 6: does the pulse-against-gap comparison depend
on WHEN in the switch interval the system is sampled, and on the threshold?

The builder samples only at the last frame before a switch, 100 time units
after the previous one: longer than the response times of pulse (1/kappa = 11)
and substrate (1/F = 20 to 100). This script re-extracts pulse descriptors and
gap-window statistics from regenerated frames (same config and seed as the
production run, so the fields are identical) at other phases of the interval
and other thresholds, with the builder's definitions otherwise:
    S     pulse: mass, width, velocity, skew          (v > theta)
    G     narrow gap window (0.8): mean, slope, curvature, du/dt of u
    U     the same four substrate statistics in a 0.8 window centred on the
          pulse (like-for-like descriptors at the pulse's own site)
Target: feed level at the row's position in the current interval (lag 0),
the previous one (-1) and the one before (-2). Cross floor: the same with the
drive of another run.

Usage: rev_phase.py <scratch dir with fields> <run> <other run (stored npz)> [theta ...]
"""
import os, sys
import numpy as np
from rev_common import load, mi_dc, m01io, ITER
sys.path.insert(0, os.path.join(ITER, "analysis"))
from extract import window_stats, GAP_W, PATCH_MARGIN  # noqa: E402
from subsystems import Tracker, describe  # noqa: E402

scratch, name, other = sys.argv[1:4]
thetas = [float(a) for a in sys.argv[4:]] or [0.1]
PHASES = (10, 20, 50, 100)
prefix = os.path.join(scratch, name)
m = m01io.load_meta(prefix)
t, U, V = m01io.load_fields(prefix, m)
feed = m01io.Feed(prefix, m)
_, _, feed_o = load(other)
N, dx = m["N"], m["dx"]; L = N * dx
ts = m["sw_steps"] * m["dt"]; t_out = m["out_steps"] * m["dt"]
hg = int(round(GAP_W / dx / 2))
print(f"{name} (cross floor from the drive of {other}); bits; n = rows")
print("| theta | phase after switch | rows S / G | S: lag 0 | G: lag 0 | U: lag 0 | S: -1 | G: -1 | U: -1 | S: -2 | G: -2 | U: -2 | largest cross floor |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for theta in thetas:
    for ph in PHASES:
        S, G, Us, xs, xg, tsub, tgap = [], [], [], [], [], [], []
        for f in range(1, len(t)):
            k = np.floor((t[f] - 1e-9) / ts)
            if abs(t[f] - (k * ts + ph)) > 1e-6 or t[f] < t[0] + 4 * ts or t[f] > t[-1] - 4 * ts:
                continue
            u, v, up, vp = np.asarray(U[f]), np.asarray(V[f]), np.asarray(U[f - 1]), np.asarray(V[f - 1])
            tr = Tracker(theta, N)
            seg0, id0 = tr.step(float(t[f - 1]), vp); seg, ids = tr.step(float(t[f]), v)
            if len(seg) < 2:
                continue
            d0, d = describe(up, vp, seg0, dx), describe(u, v, seg, dx)
            prev = dict(zip(id0.tolist(), d0["centroid"].tolist()))
            cont = np.array([i in prev for i in ids.tolist()])
            vel = np.array([((d["centroid"][j] - prev[i] + L / 2) % L - L / 2) / t_out if i in prev else 0.0 for j, i in enumerate(ids.tolist())])
            S.append(np.stack([d["mass"], d["width"], vel, d["skew"]], axis=1)[cont]); xs.append(d["centroid"][cont]); tsub.append(np.full(cont.sum(), t[f]))
            cidx = np.round(d["centroid"][cont] / dx).astype(int)
            mean, slope, curv, idx = window_stats(u, cidx, hg, dx)
            Us.append(np.stack([mean, slope, curv, (mean - up[idx].astype(float).mean(axis=1)) / t_out], axis=1))
            order = np.argsort(seg[:, 0]); s0 = seg[order, 0]; e0 = s0 + seg[order, 1]
            nxt = np.roll(s0, -1).copy(); nxt[-1] += N
            ok = (nxt - e0) * dx >= GAP_W + 2 * PATCH_MARGIN - 1e-9
            cidx = np.round((e0[ok] + nxt[ok]) / 2.0).astype(int)
            mean, slope, curv, idx = window_stats(u, cidx, hg, dx)
            G.append(np.stack([mean, slope, curv, (mean - up[idx].astype(float).mean(axis=1)) / t_out], axis=1)); xg.append((cidx * dx) % L); tgap.append(np.full(len(cidx), t[f]))
        S, G, Us, xs, xg, tsub, tgap = map(np.concatenate, (S, G, Us, xs, xg, tsub, tgap))
        cells, fl = [], []
        for lag in (0, -1, -2):
            for A, x, tt in ((S, xs, tsub), (G, xg, tgap), (Us, xs, tsub)):
                cells.append(mi_dc(A, feed.level(x, tt + lag * ts))); fl.append(mi_dc(A, feed_o.level(x, tt + lag * ts)))
        print(f"| {theta:g} | {ph} | {len(S)} / {len(G)} | " + " | ".join(f"{c:.3f}" for c in cells) + f" | {max(fl):.3f} |", flush=True)
