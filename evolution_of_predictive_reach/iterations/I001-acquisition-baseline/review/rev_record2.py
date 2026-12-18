"""Review I001, checks 5 and 7: the record, conditioned on what could explain
it without any trace of the departed pulse.

Rows as in rev_record.py (probes free now), pooled over the runs of a
condition. Target A_s = a pulse covered the probe a time s earlier.
    I(R; A_s)               pooled, for reference
    I(R; A_s | feed hist)   average over the 16 classes of the local feed
                            level in the present and previous three switch
                            intervals of the estimate within the class: what
                            the profile says about past occupation BEYOND the
                            drive's recent history (pulses live where the feed
                            was high, and the substrate remembers the feed)
    I(R; A_s | probe)       average over the 50 probes of the estimate within
                            one probe: removes every fixed spatial structure
    null                    the same conditional estimates with A_s permuted
                            WITHIN each class (keeps the class marginals)

Usage: rev_record2.py D1|D3|D2
"""
import sys
import numpy as np
from rev_common import load, names, mi_dc, mi_dd

cond = sys.argv[1]
LAGS_USE = (80, 160, 320, 640)
runs = names(cond)
R, FH, PR, A = [], [], [], {s: [] for s in LAGS_USE}
for name in runs:
    z, meta, feed = load(name)
    ts = meta["sw_steps"] * meta["dt"]
    st = z["sample_t"].astype(float); ns, npr = len(st), len(z["probes_x"])
    rx = np.tile(z["probes_x"].astype(float), ns); rk = np.repeat(np.arange(ns), npr)
    free = z["r_occ"] == 0
    fh = np.zeros(len(rx), dtype=int)
    for q in range(4):
        fh = fh * 2 + feed.level(rx, st[rk] - q * ts)
    R.append(np.stack([z["r_mean"], z["r_slope"], z["r_curv"]], axis=1).astype(float)[free])
    FH.append(fh[free]); PR.append(np.tile(np.arange(npr), ns)[free])
    lags = z["record_lags"].tolist()
    for s in LAGS_USE:
        A[s].append(((z["r_past"] >> lags.index(s)) & 1)[free])
R, FH, PR = np.concatenate(R), np.concatenate(FH), np.concatenate(PR)
rng = np.random.default_rng(7)


def cond_mi(X, a, cls):
    tot, nul, w = 0.0, 0.0, 0
    for c in np.unique(cls):
        m = cls == c
        if m.sum() < 200 or min(a[m].sum(), (1 - a[m]).sum()) < 20:
            continue
        tot += m.sum() * mi_dc(X[m], a[m]); nul += m.sum() * mi_dc(X[m], rng.permutation(a[m])); w += m.sum()
    return tot / w, nul / w, w / len(a)


print(f"{cond}: {len(R)} free probe rows pooled over {len(runs)} runs; bits")
print("| lag s | H(A_s) | I(R; A_s) | I(feed history, 4 intervals; A_s) | I(R; A_s given feed history) | its null | rows used | I(R; A_s given probe) | its null | rows used |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for s in LAGS_USE:
    a = np.concatenate(A[s]); p = a.mean(); H = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
    cf, nf, wf = cond_mi(R, a, FH); cp, npp, wp = cond_mi(R, a, PR)
    print(f"| {s} | {H:.3f} | {mi_dc(R, a):.3f} | {mi_dd(FH, a):.3f} | {cf:.3f} | {nf:.3f} | {wf:.2f} | {cp:.3f} | {npp:.3f} | {wp:.2f} |", flush=True)
