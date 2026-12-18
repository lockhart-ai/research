"""I008, secondary description (unadjusted): where the pulses of the near
arms stand, by the recent history of the region they are in.

Usage: describe.py <configs.json> <runs/out> <analysis/out>

For every arm, every time bin after the first and every region, the region
is classed by its level in the previous interval and in the present one:
newly high (low then high), staying high, newly low, staying low. Half the
regions change at every switch under every jump, so each class holds a
quarter of the region-intervals in every arm. For each class the mean pulse
count per region is given in the edge zone that faces the region holding
this region's next level under a jump of one region ("advance side"), in
the middle, and in the edge zone that faces the region holding its previous
level ("retrospective side"); for the far arms the two edges are named by
the same geometric rule (in arm +3 the low-x edge is called the advance
side, as in arm +1), so that the far columns are the reference for both.

Also: the relation of each history's first contrast to the number of
unequal pairs of its pattern at separations 4 and 12 (levels four switches
apart, which the pattern law does not match between jumps).
"""
import glob
import json
import os
import sys

import numpy as np
from scipy import stats

cfg_path, rundir, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
with open(cfg_path) as f:
    cfg = json.load(f)
gen = cfg["general"]
NEAR, FAR = gen["near"], gen["far"]
CLASSES = (("newly high", 0, 1), ("staying high", 1, 1), ("newly low", 1, 0), ("staying low", 0, 0))


def load(cname):
    files = sorted(glob.glob(os.path.join(rundir, f"{cname}_h*.npz")), key=lambda p: int(p.split("_h")[-1][:-4]))
    return [dict(np.load(p)) for p in files]


def table(H, sgn_set):
    """Mean pulse count per region-interval, (class, side) with side 0 advance, 1 middle, 2 retrospective,
    over the arms whose jump is +s or -s for s in sgn_set, bins 1 and later."""
    acc = np.zeros((4, 3)); cnt = np.zeros(4)
    for i, s in enumerate(H["arm_s"]):
        if abs(int(s)) not in sgn_set or (int(s) == gen["far2"] and gen["far2"] not in sgn_set):
            continue
        z = H["zone"][i][:, :, :, 0]                      # (bin, region, zone)
        lev = H["levels"][i]                              # (interval, region); interval q is time bin q
        order = (0, 1, 2) if s > 0 else (2, 1, 0)         # which zone is the advance side
        for b in range(1, z.shape[0]):
            for c, (_, p, q) in enumerate(CLASSES):
                sel = (lev[b - 1] == p) & (lev[b] == q)
                acc[c] += z[b][sel][:, order].sum(axis=0); cnt[c] += sel.sum()
    return acc / cnt[:, None], cnt / cnt.sum()


def ci(x):
    x = np.asarray(x, float); m = x.mean(); h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return m, m - h, m + h


L = ["# I008: where the pulses stand, by the region's recent history (secondary, unadjusted)\n",
     "Mean pulse count per region and interval, bins after the first; 95% intervals over histories for the difference.\n"]
out = {}
for cname, label in ((gen["far_condition"], "histories under the far jump"), (gen["near_condition"], "histories under the near jump")):
    hs = load(cname)
    near = np.array([table(H, {NEAR})[0] for H in hs]); far = np.array([table(H, {FAR})[0] for H in hs])
    share = table(hs[0], {NEAR})[1]
    L.append(f"## {cname}: {label} ({len(hs)} histories)\n")
    L.append("| Region class | Side | Near arms | Far arms | Near minus far | 95% interval |")
    L.append("| --- | --- | --- | --- | --- | --- |")
    out[cname] = {}
    for c, (name, _, _) in enumerate(CLASSES):
        for z, side in enumerate(("advance side edge", "middle", "retrospective side edge")):
            m, lo, hi = ci(near[:, c, z] - far[:, c, z])
            L.append(f"| {name} | {side} | {near[:, c, z].mean():.3f} | {far[:, c, z].mean():.3f} | {m:+.3f} | [{lo:+.3f}, {hi:+.3f}] |")
            out[cname][f"{name}|{side}"] = dict(near=float(near[:, c, z].mean()), far=float(far[:, c, z].mean()), diff=m, lo=lo, hi=hi)
    tot_n, tot_f = near.sum(axis=2), far.sum(axis=2)
    L.append("")
    L.append("| Region class | Whole region, near | far | Near minus far | 95% interval | Share of region-intervals |")
    L.append("| --- | --- | --- | --- | --- | --- |")
    for c, (name, _, _) in enumerate(CLASSES):
        m, lo, hi = ci(tot_n[:, c] - tot_f[:, c])
        L.append(f"| {name} | {tot_n[:, c].mean():.3f} | {tot_f[:, c].mean():.3f} | {m:+.3f} | [{lo:+.3f}, {hi:+.3f}] | {share[c]:.3f} |")
        out[cname][f"{name}|whole"] = dict(near=float(tot_n[:, c].mean()), far=float(tot_f[:, c].mean()), diff=m, lo=lo, hi=hi)
    L.append("")

# edge zones by the present configuration at the boundary they touch: (this region's level, the facing neighbour's level)
def table2(H, sgn_set):
    acc = np.zeros((2, 2, 2)); cnt = np.zeros((2, 2, 2))     # side (0 advance, 1 retrospective), own level, neighbour's level
    for i, s in enumerate(H["arm_s"]):
        if abs(int(s)) not in sgn_set or (int(s) == gen["far2"] and gen["far2"] not in sgn_set):
            continue
        z = H["zone"][i][:, :, :, 0]; lev = H["levels"][i]
        for b in range(1, z.shape[0]):
            for side, zone, shift in ((0, 0, 1), (1, 2, -1)) if s > 0 else ((0, 2, -1), (1, 0, 1)):
                nb = np.roll(lev[b], shift)                   # shift +1: the neighbour on the low-x side
                np.add.at(acc[side], (lev[b], nb), z[b][:, zone]); np.add.at(cnt[side], (lev[b], nb), 1.0)
    return acc / cnt


L.append("## Edge zones by the present levels at the boundary they touch\n")
L.append("Mean pulse count per edge zone and interval. The present configuration is equally frequent in every arm; a difference between near and far arms can only come from what preceded it.\n")
for cname in (gen["far_condition"], gen["near_condition"]):
    hs = load(cname)
    near = np.array([table2(H, {NEAR}) for H in hs]); far = np.array([table2(H, {FAR}) for H in hs])
    L.append(f"### {cname}\n")
    L.append("| Edge | This region | Facing neighbour | Near arms | Far arms | Near minus far | 95% interval |")
    L.append("| --- | --- | --- | --- | --- | --- | --- |")
    for side, sname in enumerate(("advance side", "retrospective side")):
        for own in (1, 0):
            for nb in (1, 0):
                m, lo, hi = ci(near[:, side, own, nb] - far[:, side, own, nb])
                L.append(f"| {sname} | {'high' if own else 'low'} | {'high' if nb else 'low'} | {near[:, side, own, nb].mean():.3f} | {far[:, side, own, nb].mean():.3f} | {m:+.3f} | [{lo:+.3f}, {hi:+.3f}] |")
                out.setdefault(cname + "_boundary", {})[f"{sname}|{own}|{nb}"] = dict(near=float(near[:, side, own, nb].mean()), far=float(far[:, side, own, nb].mean()), diff=m, lo=lo, hi=hi)
    L.append("")

# Is the near arms' edge-zone count what the far arms give for the same two-interval history of the two regions
# at a boundary? (Added after the pre-registration and before any production output was analysed; post hoc.)
def cells(H, i):
    """For arm i: per (bin >= 1, region, side), the history cell 8*own_prev + 4*own_cur + 2*nb_prev + nb_cur and the
    pulse count of the edge zone; side 0 is the low-x edge (neighbour j - 1), side 1 the high-x edge (neighbour j + 1)."""
    z = H["zone"][i][:, :, :, 0]; lev = H["levels"][i].astype(int)
    code, val = [], []
    for b in range(1, z.shape[0]):
        row = []
        for zone, shift in ((0, 1), (2, -1)):
            row.append(8 * lev[b - 1] + 4 * lev[b] + 2 * np.roll(lev[b - 1], shift) + np.roll(lev[b], shift))
        code.append(np.stack(row, axis=1)); val.append(z[b][:, [0, 2]])
    return np.array(code), np.array(val)                      # (bin, region, side)


L.append("## Edge zones of the near arms against the far arms at the same recent history of the boundary (post hoc)\n")
L.append("For each edge zone the history cell is (this region's previous and present level, the facing neighbour's previous and present level). "
         "The far arms give a mean pulse count for each of the 16 cells. 'Expected' is that mean averaged over the cells the near arms' "
         "edge zones are in; 'observed' is the near arms' own count. Per edge zone and interval; 95% intervals over histories.\n")
for cname in (gen["far_condition"], gen["near_condition"]):
    hs = load(cname)
    rows = {k: [] for k in ("adv_obs", "adv_exp", "ret_obs", "ret_exp", "far")}
    for H in hs:
        num, den = np.zeros(16), np.zeros(16)
        for i in np.flatnonzero(np.abs(H["arm_s"]) == FAR):
            c, v = cells(H, i)
            np.add.at(num, c.ravel(), v.ravel()); np.add.at(den, c.ravel(), 1.0)
        far_mean = num / np.where(den > 0, den, np.nan)
        obs = {0: [], 1: []}; exp = {0: [], 1: []}
        for i in np.flatnonzero(np.abs(H["arm_s"]) == NEAR):
            c, v = cells(H, i)
            adv_side = 0 if H["arm_s"][i] > 0 else 1
            for side, name in ((adv_side, 0), (1 - adv_side, 1)):
                obs[name].append(v[:, :, side].mean()); exp[name].append(np.nanmean(far_mean[c[:, :, side]]))
        rows["adv_obs"].append(np.mean(obs[0])); rows["adv_exp"].append(np.mean(exp[0]))
        rows["ret_obs"].append(np.mean(obs[1])); rows["ret_exp"].append(np.mean(exp[1])); rows["far"].append(np.nansum(num) / den.sum())
    r = {k: np.array(v) for k, v in rows.items()}
    L.append(f"### {cname}\n")
    L.append("| Quantity | Mean | 95% interval |")
    L.append("| --- | --- | --- |")
    for name, x in (("far arms, any edge", r["far"]), ("advance side, observed", r["adv_obs"]), ("advance side, expected from the far arms at the same history", r["adv_exp"]),
                    ("advance side, observed minus expected", r["adv_obs"] - r["adv_exp"]),
                    ("retrospective side, observed", r["ret_obs"]), ("retrospective side, expected", r["ret_exp"]),
                    ("retrospective side, observed minus expected", r["ret_obs"] - r["ret_exp"]),
                    ("advance minus retrospective, observed (contrast 2 per edge zone)", r["adv_obs"] - r["ret_obs"]),
                    ("advance minus retrospective, expected from history alone", r["adv_exp"] - r["ret_exp"]),
                    ("advance minus retrospective, observed minus expected", (r["adv_obs"] - r["ret_obs"]) - (r["adv_exp"] - r["ret_exp"]))):
        m, lo, hi = ci(x)
        L.append(f"| {name} | {m:+.3f} | [{lo:+.3f}, {hi:+.3f}] |")
        out.setdefault(cname + "_history", {})[name] = dict(mean=m, lo=lo, hi=hi)
    L.append("")

# first contrast against the pattern's unmatched pair counts
hs = load(gen["far_condition"])
BIN, TC = gen["bin_len"], gen["T_cont"]
def win(H, s):
    t = H["t"]; sel = (t > BIN + 1e-9) & (t <= TC + 1e-9)
    return np.mean([H["n"][i][sel].mean() for i in np.flatnonzero(H["arm_s"] == s)])
k1 = np.array([100 * (0.5 * (win(H, NEAR) + win(H, -NEAR)) - 0.5 * (win(H, FAR) + win(H, -FAR))) / (0.5 * (win(H, FAR) + win(H, -FAR))) for H in hs])
d4 = np.array([(H["pattern"] != np.roll(H["pattern"], 4)).sum() for H in hs]); d12 = np.array([(H["pattern"] != np.roll(H["pattern"], 12)).sum() for H in hs])
r = float(np.corrcoef(k1, d4 - d12)[0, 1]) if np.std(d4 - d12) > 0 else float("nan")
L.append("## First contrast and the pattern's unmatched pair counts\n")
L.append(f"Per history: unequal pairs at separation 4: {d4.tolist()}; at separation 12: {d12.tolist()}.")
L.append(f"Correlation of the first contrast with their difference over {len(hs)} histories: {r:+.2f}.")
if len(hs) > 3 and np.std(d4 - d12) > 0:
    sl = stats.linregress(d4 - d12, k1)
    L.append(f"Regression: first contrast = {sl.intercept:+.2f}% (se {sl.intercept_stderr:.2f}) at equal pair counts, slope {sl.slope:+.3f}% per pair (se {sl.stderr:.3f}).")
    out["k1_vs_pairs"] = dict(r=r, intercept=sl.intercept, intercept_se=sl.intercept_stderr, slope=sl.slope, slope_se=sl.stderr)
with open(os.path.join(outdir, "describe.md"), "w") as f:
    f.write("\n".join(L) + "\n")
with open(os.path.join(outdir, "describe.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\n".join(L))
