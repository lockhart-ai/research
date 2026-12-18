"""Review I001, check 4: is the pulse-against-gap comparison an artefact of
unlike row sets?

Each narrow-gap row is paired with the pulse immediately to its left when
both lie in the same feed region, so both systems are scored on IDENTICAL
rows and targets. On those rows, per run:
    I(S; Y_l)   pulse descriptors (mass, width, vel, skew)
    I(G; Y_l)   gap-window statistics (mean, slope, curv, dudt)
    I(S,G; Y_l) both (8-d), from which what each adds to the other follows
each also with the target taken from the next run's drive (cross floor).
Also: pulse descriptors extended by stored extras: Sa = S + age of the track
(observer bookkeeping, not an instantaneous state), Sp = S + peak + capture
(instantaneous state); and the gap statistics extended by the spacing of the
two neighbouring pulses, Gw = G + spacing.

Usage: rev_matched.py D1|D3 [nruns]
"""
import sys
import numpy as np
from rev_common import load, names, ms, mi_dc, mi_dd, SUB, WIN

cond = sys.argv[1]
nr = int(sys.argv[2]) if len(sys.argv) > 2 else 8
LEADS = (-4, -3, -2, -1, 0, 1, 2)
runs = names(cond)[:nr]
res = {k: {l: [] for l in LEADS} for k in ("S", "G", "SG", "Sa", "Sp", "Gw", "S_c", "G_c", "SG_c", "Sa_c", "Sp_c", "Gw_c", "H", "B")}
nrow = []
for i, name in enumerate(runs):
    z, meta, feed = load(name)
    _, _, feed_o = load(runs[(i + 1) % len(runs)])
    ts = meta["sw_steps"] * meta["dt"]
    Lr = feed.Lr_len
    S_all = np.stack([z["p_" + k] for k in SUB], axis=1).astype(float)
    Ex = np.stack([z["p_" + k] for k in ("age", "peak", "capture")], axis=1).astype(float)
    G_all = np.stack([z["h_" + k] for k in WIN], axis=1).astype(float)
    pk, px, hk, hx = z["p_k"], z["p_x"].astype(float), z["h_k"], z["h_x"].astype(float)
    si, gi, gw = [], [], []
    for k in np.unique(hk):
        ip = np.flatnonzero(pk == k); ih = np.flatnonzero(hk == k)
        if len(ip) == 0:
            continue
        o = np.argsort(px[ip]); xs = px[ip][o]
        j = np.searchsorted(xs, hx[ih]) - 1            # left neighbour
        ok = (j >= 0)
        j = np.clip(j, 0, len(xs) - 1)
        ok &= (np.floor(xs[j] / Lr) == np.floor(hx[ih] / Lr)) & (hx[ih] - xs[j] < Lr)
        jr = np.clip(j + 1, 0, len(xs) - 1)
        ok &= (j + 1 < len(xs))
        si += ip[o][j][ok].tolist(); gi += ih[ok].tolist(); gw += (xs[jr] - xs[j])[ok].tolist()
    si, gi = np.array(si), np.array(gi)
    S, G, X = S_all[si], G_all[gi], hx[gi]
    Sa = np.concatenate([S, Ex[si][:, :1]], axis=1)
    Sp = np.concatenate([S, Ex[si][:, 1:]], axis=1)
    Gw = np.concatenate([G, np.array(gw)[:, None]], axis=1)
    SG = np.concatenate([S, G], axis=1)
    t = z["sample_t"][hk[gi]].astype(float)
    nrow.append(len(si))
    y0 = feed.level(X, t)
    for l in LEADS:
        y, yo = feed.level(X, t + l * ts), feed_o.level(X, t + l * ts)
        for key, A in (("S", S), ("G", G), ("SG", SG), ("Sa", Sa), ("Sp", Sp), ("Gw", Gw)):
            res[key][l].append(mi_dc(A, y)); res[key + "_c"][l].append(mi_dc(A, yo))
        p = y.mean(); res["H"][l].append(float(-(p * np.log2(p) + (1 - p) * np.log2(1 - p))))
        res["B"][l].append(mi_dd(y0, y))
    print("done", name, len(si), flush=True)
print(f"\n{cond}: paired rows per run {int(np.mean(nrow))}; mean (s.e. over {len(runs)} runs), bits")
print("| lead | H(Y_l) | I(Y_0;Y_l) | pulse S | gap G | S and G | S + age | S + peak, capture | G + spacing | pulse adds to gap | gap adds to pulse | largest mean cross floor |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for l in LEADS:
    a = {k: np.array(v[l]) for k, v in res.items()}
    print(f"| {l:+d} | {a['H'].mean():.3f} | {a['B'].mean():.3f} | {ms(a['S'])} | {ms(a['G'])} | {ms(a['SG'])} | {ms(a['Sa'])} | {ms(a['Sp'])} | {ms(a['Gw'])} | "
          f"{ms(a['SG'] - a['G'])} | {ms(a['SG'] - a['S'])} | {max(a[k].mean() for k in a if k.endswith('_c')):.3f} |")
