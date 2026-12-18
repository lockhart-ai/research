"""Review I001, checks 3 and 4: do the passive-window descriptors amount to a
direct read-out of the present feed? Where v = 0 the model's own equation is
    du/dt = Du u_xx + F (1 - u),
and the window statistics are (mean, slope, curvature c with u_xx = 2c, du/dt).
So F_hat = (dudt - 2 Du c) / (1 - mean) is an algebraic estimate of the feed
over the last frame interval. This script scores that single number, and the
window statistics with dudt removed, against the feed level, per run.

Usage: rev_feedmeter.py D1|D3|D2 [gap|patch]
"""
import sys
import numpy as np
from rev_common import load, names, ms, mi_dc, WIN

cond = sys.argv[1]; which = sys.argv[2] if len(sys.argv) > 2 else "gap"
pre = "h_" if which == "gap" else "g_"
runs = names(cond)
R = {k: [] for k in ("H", "all4", "Fhat", "no_dudt", "mean", "dudt", "Fhat_c", "frac_right")}
for i, name in enumerate(runs):
    z, meta, feed = load(name)
    _, _, feed_o = load(runs[(i + 1) % len(runs)])
    ts = meta["sw_steps"] * meta["dt"]; L = meta["N"] * meta["dx"]
    G = np.stack([z[pre + k] for k in WIN], axis=1).astype(float)
    x = z[pre + "x"].astype(float); t = z["sample_t"][z[pre + "k"]].astype(float)
    keep = np.ones(len(x), bool)
    if meta["drive"] == 2:
        keep = (x >= feed.c * 4 * ts + feed.Lr_len) & (x <= L - feed.Lr_len)
    G, x, t = G[keep], x[keep], t[keep]
    y, yo = feed.level(x, t), feed_o.level(x, t)
    Fhat = (G[:, 3] - 2 * meta["Du"] * G[:, 2]) / np.maximum(1 - G[:, 0], 1e-6)
    p = y.mean(); R["H"].append(-(p * np.log2(p) + (1 - p) * np.log2(1 - p)))
    R["all4"].append(mi_dc(G, y)); R["Fhat"].append(mi_dc(Fhat, y)); R["Fhat_c"].append(mi_dc(Fhat, yo))
    R["no_dudt"].append(mi_dc(G[:, :3], y)); R["mean"].append(mi_dc(G[:, 0], y)); R["dudt"].append(mi_dc(G[:, 3], y))
    thr = 0.5 * (meta["F_lo"] + meta["F_hi"])
    R["frac_right"].append(float(((Fhat > thr).astype(int) == y).mean()))
print(f"{cond}, {which} window, {len(runs)} runs; mean (s.e.), bits")
print("| H(Y_0) | all four statistics | F_hat alone (1-d) | F_hat, cross floor | mean, slope, curvature (no dudt) | mean alone | dudt alone | rows where F_hat > (F_lo+F_hi)/2 names the level |")
print("| --- | --- | --- | --- | --- | --- | --- | --- |")
print("| " + " | ".join(ms(R[k]) for k in ("H", "all4", "Fhat", "Fhat_c", "no_dudt", "mean", "dudt", "frac_right")) + " |")
