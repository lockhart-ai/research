"""Review I001, checks 5, 7 and 8: what carries the 'record in the substrate'?

Rows: the builder's record probes that no pulse covers now. Target: A_s = a
pulse covered the probe a time s earlier. Compared, per run:
    R      the substrate profile (mean, slope, curvature): the builder's record
    D      the present arrangement of LIVE pulses only: distances from the
           probe to the nearest pulse centroid on each side (computable from
           the stored tables; no substrate involved)
    R,D    both; (R,D) - D is what the substrate adds to the arrangement
    Fh     the feed levels at the probe over the present and the previous six
           switch intervals (drive only; plug-in estimator on 128 classes)
Nulls for I(R; A_s):
    cross  builder's: A_s of the next run at the same probe and sample
    shift  A_s of the SAME run and probe at a sample time shifted by 40 to 160
           intervals (10 shifts): keeps every fixed spatial structure of the
           run (region boundaries, probe positions), removes the history
Also I(R; A_s) restricted to probes with no live pulse within FAR length units.

Usage: rev_record.py D1|D3|D2
"""
import sys
import numpy as np
from rev_common import load, names, ms, mi_dc, mi_dd

cond = sys.argv[1]
FAR = 8.0
LAGS_USE = (80, 160, 320, 640)
runs = names(cond)
keys = ("H", "R", "D", "RD", "Fh", "cross", "shift", "shift_sd", "R_far", "H_far", "n_far", "Dc")
res = {s: {k: [] for k in keys} for s in LAGS_USE}
for i, name in enumerate(runs):
    z, meta, feed = load(name)
    zo = np.load(f"{__import__('rev_common').RUNS}/{runs[(i + 1) % len(runs)]}.npz")
    L = meta["N"] * meta["dx"]; ts = meta["sw_steps"] * meta["dt"]
    st = z["sample_t"].astype(float); ns, npr = len(st), len(z["probes_x"])
    px_all, pk = z["p_x"].astype(float), z["p_k"]
    rx = np.tile(z["probes_x"].astype(float), ns); rk = np.repeat(np.arange(ns), npr)
    dl, dr = np.full(len(rx), L), np.full(len(rx), L)
    for k in range(ns):
        xs = np.sort(px_all[pk == k])
        if len(xs) == 0:
            continue
        sl = slice(k * npr, (k + 1) * npr)
        j = np.searchsorted(xs, rx[sl])
        dl[sl] = (rx[sl] - xs[(j - 1) % len(xs)]) % L
        dr[sl] = (xs[j % len(xs)] - rx[sl]) % L
    free = z["r_occ"] == 0
    R = np.stack([z["r_mean"], z["r_slope"], z["r_curv"]], axis=1).astype(float)
    D = np.stack([dl, dr], axis=1)
    fh = np.zeros(len(rx), dtype=int)
    for q in range(7):
        fh = fh * 2 + feed.level(rx, st[rk] - q * ts)
    lags = z["record_lags"].tolist()
    rng = np.random.default_rng(1000 + i)
    far = free & (np.minimum(dl, dr) > FAR)
    for s in LAGS_USE:
        A = (z["r_past"] >> lags.index(s)) & 1
        Ao = (zo["r_past"] >> lags.index(s)) & 1
        a = A[free]; p = a.mean(); r = res[s]
        r["H"].append(-(p * np.log2(p) + (1 - p) * np.log2(1 - p)))
        r["R"].append(mi_dc(R[free], a)); r["D"].append(mi_dc(D[free], a)); r["RD"].append(mi_dc(np.concatenate([R, D], 1)[free], a))
        r["Fh"].append(mi_dd(fh[free], a)); r["cross"].append(mi_dc(R[free], Ao[free])); r["Dc"].append(mi_dc(D[free], Ao[free]))
        A2 = A.reshape(ns, npr); sh = []
        for _ in range(10):
            d = int(rng.integers(40, min(160, ns - 40)))
            sh.append(mi_dc(R[free], np.roll(A2, d, axis=0).reshape(-1)[free]))
        r["shift"].append(np.mean(sh)); r["shift_sd"].append(np.std(sh, ddof=1))
        af = A[far]; pf = af.mean(); r["n_far"].append(int(far.sum()))
        ok = min(af.sum(), (1 - af).sum()) >= 20
        r["H_far"].append(-(pf * np.log2(pf) + (1 - pf) * np.log2(1 - pf)) if ok else np.nan)
        r["R_far"].append(mi_dc(R[far], af) if ok else np.nan)
    print("done", name, flush=True)
print(f"\n{cond}: {len(runs)} runs; mean (s.e. over runs); bits. 'far' = no live pulse centroid within {FAR:g}")
print("| lag s | H(A_s) | R: profile | D: live arrangement | R and D | profile adds to arrangement | arrangement adds to profile | Fh: feed history alone | cross-run floor (R) | cross-run floor (D) | time-shift null (R), mean / s.d. | far rows | H(A_s), far | R, far |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for s in LAGS_USE:
    a = {k: np.array(v, dtype=float) for k, v in res[s].items()}
    print(f"| {s} | {a['H'].mean():.3f} | {ms(a['R'])} | {ms(a['D'])} | {ms(a['RD'])} | {ms(a['RD'] - a['D'])} | {ms(a['RD'] - a['R'])} | {ms(a['Fh'])} | "
          f"{a['cross'].mean():.3f} | {a['Dc'].mean():.3f} | {a['shift'].mean():.3f} / {a['shift_sd'].mean():.3f} | {int(a['n_far'].mean())} | {np.nanmean(a['H_far']):.3f} | {ms(a['R_far'][np.isfinite(a['R_far'])])} |")
