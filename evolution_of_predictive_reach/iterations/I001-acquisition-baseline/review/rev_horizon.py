"""Review I001, check 8: direct test of the spatial-horizon argument (C3).

The theory note predicts that information about the feed that will arrive
decays as exp(-2 d / l_s) with the distance d from the system to the region
carrying it, l_s <= sqrt(Du/F) = 5.8, and tests this only through ratios of
whole-lead averages. Here rows are binned by the actual distance d from the
row's position to the upstream edge of its present region (the near edge of
the region that arrives next), pooled over runs, and the information about
THAT region's level is estimated per bin, minus the mean of 12 shift
surrogates (target taken 10 or more regions away in the same sequence).
A least-squares line through log(excess) against d gives the decay length.

Usage: rev_horizon.py D2|D2h
"""
import sys
import numpy as np
from rev_common import load, names, mi_dc, SUB, WIN

cond = sys.argv[1]
runs = names(cond)
EDGES = (0, 1, 2, 3, 4, 6, 8, 10, 14, 25) if cond == "D2" else (0, 1, 2, 3, 4, 5, 6, 8, 10)
SHIFTS = (-21, -18, -16, -14, -12, -10, 10, 12, 14, 16, 18, 21)
data = {s: dict(X=[], d=[], y=[], nul=[]) for s in ("sub", "patch", "gap")}
for name in runs:
    z, meta, feed = load(name)
    ts = meta["sw_steps"] * meta["dt"]; L = meta["N"] * meta["dx"]; st = z["sample_t"]
    for system, X, x, t in (("sub", np.stack([z["p_" + k] for k in SUB], 1), z["p_x"], st[z["p_k"]]),
                            ("patch", np.stack([z["g_" + k] for k in WIN], 1), z["g_x"], st[z["g_k"]]),
                            ("gap", np.stack([z["h_" + k] for k in WIN], 1), z["h_x"], st[z["h_k"]])):
        X, x, t = X.astype(float), x.astype(float), t.astype(float)
        keep = (x >= feed.c * 4 * ts + feed.Lr_len) & (x <= L - feed.Lr_len)
        X, x, t = X[keep], x[keep], t[keep]
        s = (x - feed.c * t) / feed.Lr_len
        n0 = np.floor(s).astype(int) - feed.g_min
        D = data[system]
        D["X"].append(X); D["d"].append((s - np.floor(s)) * feed.Lr_len); D["y"].append(feed.g[n0 - 1])
        D["nul"].append(np.stack([feed.g[(n0 + q) % len(feed.g)] for q in SHIFTS], axis=1))
print(f"{cond}: rows pooled over {len(runs)} runs; information (bits) about the level of the region immediately upstream, by distance d to its edge")
print("| system | d | rows | estimate | shift-null mean (s.d.) | excess |")
print("| --- | --- | --- | --- | --- | --- |")
for system, D in data.items():
    X, d, y, nul = (np.concatenate(D[k]) for k in ("X", "d", "y", "nul"))
    mid, exc, sds = [], [], []
    for a, b in zip(EDGES[:-1], EDGES[1:]):
        m = (d >= a) & (d < b)
        e = mi_dc(X[m], y[m]); nn = np.array([mi_dc(X[m], nul[m, j]) for j in range(nul.shape[1])])
        mid.append(0.5 * (a + b)); exc.append(e - nn.mean()); sds.append(nn.std(ddof=1))
        print(f"| {system} | {a} to {b} | {m.sum()} | {e:.3f} | {nn.mean():.3f} ({nn.std(ddof=1):.3f}) | {e - nn.mean():.3f} |", flush=True)
    mid, exc, sds = map(np.array, (mid, exc, sds))
    ok = exc > 2 * sds
    if ok.sum() >= 3:
        sl, ic = np.polyfit(mid[ok], np.log(exc[ok]), 1)
        print(f"| {system} | fit over {ok.sum()} bins with excess > 2 s.d. of null | | | | I = {np.exp(ic):.2f} exp(-d / {-1 / sl:.1f}); in the note's form exp(-2d/l_s): l_s = {-2 / sl:.1f} |")
