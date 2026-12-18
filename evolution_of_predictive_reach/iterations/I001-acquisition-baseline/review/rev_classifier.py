"""Review I001, checks 4 and 5: an estimator-independent cross-check of the
pulse-against-gap comparison on identical rows.

Rows paired as in rev_matched.py (gap window with the pulse to its left, same
feed region). A k-nearest-neighbour classifier (k = 15, majority vote, in
rank-gaussianised coordinates) is trained on seven runs and tested on the
eighth, for every choice of test run. Reported: the out-of-run error rate and
the plug-in information I(Y_hat; Y) between prediction and truth, which by the
data-processing inequality is a LOWER bound on I(X; Y) and, being scored on a
run the classifier never saw, cannot be inflated by dependence between rows.

Usage: rev_classifier.py D1|D3
"""
import sys
import numpy as np
from scipy.spatial import cKDTree
from rev_common import load, names, ms, mi_dd, SUB, WIN
from mi import gaussianise

cond = sys.argv[1]
LEADS = (-2, -1, 0, 1)
runs = names(cond)
S, G, Y, RUN = [], [], {l: [] for l in LEADS}, []
for i, name in enumerate(runs):
    z, meta, feed = load(name)
    ts = meta["sw_steps"] * meta["dt"]; Lr = feed.Lr_len
    S_all = np.stack([z["p_" + k] for k in SUB], axis=1).astype(float)
    G_all = np.stack([z["h_" + k] for k in WIN], axis=1).astype(float)
    pk, px, hk, hx = z["p_k"], z["p_x"].astype(float), z["h_k"], z["h_x"].astype(float)
    si, gi = [], []
    for k in np.unique(hk):
        ip = np.flatnonzero(pk == k); ih = np.flatnonzero(hk == k)
        if len(ip) == 0:
            continue
        o = np.argsort(px[ip]); xs = px[ip][o]
        j = np.searchsorted(xs, hx[ih]) - 1
        ok = j >= 0; j = np.clip(j, 0, len(xs) - 1)
        ok &= (np.floor(xs[j] / Lr) == np.floor(hx[ih] / Lr)) & (hx[ih] - xs[j] < Lr)
        si += ip[o][j][ok].tolist(); gi += ih[ok].tolist()
    si, gi = np.array(si), np.array(gi)
    t = z["sample_t"][hk[gi]].astype(float)
    S.append(S_all[si]); G.append(G_all[gi]); RUN.append(np.full(len(si), i))
    for l in LEADS:
        Y[l].append(feed.level(hx[gi], t + l * ts))
S, G, RUN = gaussianise(np.concatenate(S)), gaussianise(np.concatenate(G)), np.concatenate(RUN)
print(f"{cond}: {len(RUN)} paired rows over {len(runs)} runs; leave-one-run-out; mean (s.e. over test runs)")
print("| lead | H(Y_l) | majority-class error | error: pulse S | error: gap G | error: S and G | I(Y_hat;Y): S | I(Y_hat;Y): G | I(Y_hat;Y): S and G |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for l in LEADS:
    y = np.concatenate(Y[l]); err = {k: [] for k in "SGB"}; inf = {k: [] for k in "SGB"}; base, Hs = [], []
    for i in range(len(runs)):
        te, tr = RUN == i, RUN != i
        p = y[te].mean(); Hs.append(-(p * np.log2(p) + (1 - p) * np.log2(1 - p))); base.append(min(p, 1 - p))
        for key, X in (("S", S), ("G", G), ("B", np.concatenate([S, G], axis=1))):
            _, nn = cKDTree(X[tr]).query(X[te], k=15)
            yh = (y[tr][nn].mean(axis=1) > 0.5).astype(int)
            err[key].append((yh != y[te]).mean()); inf[key].append(mi_dd(yh, y[te]) if yh.min() != yh.max() else 0.0)
    print(f"| {l:+d} | {np.mean(Hs):.3f} | {np.mean(base):.3f} | " + " | ".join(ms(err[k]) for k in "SGB") + " | " + " | ".join(ms(inf[k]) for k in "SGB") + " |", flush=True)
