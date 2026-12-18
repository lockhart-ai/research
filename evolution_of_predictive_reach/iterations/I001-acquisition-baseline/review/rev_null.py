"""Review I001, check 5: a better null for the travelling drive.

Under D2 the feed is F(x, t) = g[n], n = floor((x - c t)/R). A surrogate
target g[n + s] with |s| >= 10 regions (250 length units under D2, 100 under
D2h) keeps the descriptors, the rows, the block structure of the target (all
rows in one travelling region share one bit) and the very same drive
sequence, and removes only the physical coupling. Unlike the cross-run
surrogate (one value per run) it gives a null distribution of 40 values per
run from the run itself. The estimate at a whole lead l is the same statistic
at s = -l, so the comparison is exact.

Per system and lead: estimate; mean and s.d. of the 40 shift surrogates;
excess over the run's own surrogate mean (mean and s.e. over runs); the
fraction of all surrogate values (pooled over runs) that the mean estimate
exceeds; the builder's cross-run floor for comparison.

Usage: rev_null.py D2|D2h
"""
import sys
import numpy as np
from rev_common import load, names, mi_dc, SUB, WIN

cond = sys.argv[1]
LEADS = (1, 2, 3, 4)
SHIFTS = [s for s in range(-29, 30) if abs(s) >= 10]
runs = names(cond)
out = {}
for i, name in enumerate(runs):
    z, meta, feed = load(name)
    _, _, feed_o = load(runs[(i + 1) % len(runs)])
    ts = meta["sw_steps"] * meta["dt"]; L = meta["N"] * meta["dx"]
    st = z["sample_t"]
    for system, X, x, t in (("sub", np.stack([z["p_" + k] for k in SUB], 1), z["p_x"], st[z["p_k"]]),
                            ("patch", np.stack([z["g_" + k] for k in WIN], 1), z["g_x"], st[z["g_k"]]),
                            ("gap", np.stack([z["h_" + k] for k in WIN], 1), z["h_x"], st[z["h_k"]])):
        X, x, t = X.astype(float), x.astype(float), t.astype(float)
        keep = (x >= feed.c * 4 * ts + feed.Lr_len) & (x <= L - feed.Lr_len)
        X, x, t = X[keep], x[keep], t[keep]
        n0 = np.floor((x - feed.c * t) / feed.Lr_len).astype(int) - feed.g_min
        assert (feed.g[n0] == feed.level(x, t)).all()
        est = [mi_dc(X, feed.g[n0 - l]) for l in LEADS]
        assert all((feed.g[n0 - l] == feed.level(x, t + l * ts)).all() for l in LEADS)
        null = np.array([mi_dc(X, feed.g[(n0 + s) % len(feed.g)]) for s in SHIFTS])
        cross = [mi_dc(X, feed_o.level(x, t + l * ts)) for l in LEADS]
        out.setdefault(system, []).append(dict(est=est, null=null, cross=cross))
    print("done", name, flush=True)
print(f"\n{cond}: {len(runs)} runs, {len(SHIFTS)} shift surrogates per run and system; bits")
print("| system | lead | estimate | shift-null mean (s.d. within run) | excess over own shift-null mean (s.e. over runs) | excess / s.e. | share of pooled null values below the mean estimate | cross-run floor mean | excess over cross-run floor (s.e.) |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for system, rr in out.items():
    nm = np.array([r["null"].mean() for r in rr]); nsd = np.mean([r["null"].std(ddof=1) for r in rr])
    pooled = np.concatenate([r["null"] for r in rr])
    for j, l in enumerate(LEADS):
        e = np.array([r["est"][j] for r in rr]); c = np.array([r["cross"][j] for r in rr])
        ex = e - nm; se = ex.std(ddof=1) / np.sqrt(len(ex)); exc = e - c; sec = exc.std(ddof=1) / np.sqrt(len(exc))
        print(f"| {system} | +{l} | {e.mean():.3f} | {nm.mean():.3f} ({nsd:.3f}) | {ex.mean():.3f} ({se:.3f}) | {ex.mean() / se:.1f} | "
              f"{(pooled < e.mean()).mean():.3f} | {c.mean():.3f} | {exc.mean():.3f} ({sec:.3f}) |")
