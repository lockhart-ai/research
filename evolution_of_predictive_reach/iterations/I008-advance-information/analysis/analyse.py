"""I008: calibrations, primary contrasts and secondary analyses.

Usage: analyse.py <configs.json> <runs/out> <analysis/out>

Everything is computed per history (forks of a history are averaged first)
and intervals are over histories: Student t at 95% and, for the three primary
contrasts, at the Bonferroni level 1 - 0.05/3; a bootstrap over histories is
given beside them. Percentages are of the reference named with each contrast.

The rule of prereg.md is applied in this order: the three calibrations are
evaluated first, and the primary contrasts are written to the results only
with the verdict of the calibrations beside them.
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
os.makedirs(outdir, exist_ok=True)
BIN, TC = gen["bin_len"], gen["T_cont"]
NEAR, FAR, FAR2 = gen["near"], gen["far"], gen["far2"]          # e.g. 1, 3, 5
rng = np.random.default_rng(8)


def load(cname):
    files = sorted(glob.glob(os.path.join(rundir, f"{cname}_h*.npz")), key=lambda p: int(p.split("_h")[-1][:-4]))
    return [dict(np.load(p)) for p in files]


def per_history(hists, fn):
    """fn(history, arm index) -> value; returns dict s -> array over histories of the mean over forks."""
    out = {}
    for s in sorted(set(int(x) for x in hists[0]["arm_s"])):
        out[s] = np.array([np.mean([fn(H, i) for i in np.flatnonzero(H["arm_s"] == s)]) for H in hists])
    return out


def ci(x, level=0.95):
    x = np.asarray(x, dtype=float); n = len(x)
    m, se = x.mean(), x.std(ddof=1) / np.sqrt(n)
    h = stats.t.ppf(0.5 + level / 2, n - 1) * se
    return m, m - h, m + h


def boot(x, level=0.95, B=20000):
    x = np.asarray(x, dtype=float)
    bs = x[rng.integers(0, len(x), size=(B, len(x)))].mean(axis=1)
    return float(np.quantile(bs, 0.5 - level / 2)), float(np.quantile(bs, 0.5 + level / 2))


def entry(x, ref, bonf=False):
    """x: per-history differences; ref: per-history reference values. Per cent of the reference, history by history."""
    pct = 100.0 * np.asarray(x) / np.asarray(ref)
    m, lo, hi = ci(pct)
    e = dict(est=m, lo=lo, hi=hi, half=(hi - lo) / 2, boot=boot(pct), n_hist=len(pct), n_pos=int((pct > 0).sum()),
             abs_mean=float(np.mean(x)), ref_mean=float(np.mean(ref)), per_history=[float(v) for v in pct])
    if bonf:
        _, lo, hi = ci(pct, 1 - 0.05 / 3)
        e.update(lo_bonf=lo, hi_bonf=hi, half_bonf=(hi - lo) / 2, excludes_zero_bonf=bool(lo > 0 or hi < 0),
                 boot_bonf=boot(pct, 1 - 0.05 / 3))
    return e


def win(H, i, key, lo=BIN, hi=TC):
    t = H["t"]; sel = (t > lo + 1e-9) & (t <= hi + 1e-9)
    return H[key][i][sel].mean()


def zone_sum(H, i, zone, meas=0, b0=1, b1=None):
    """Ring total (sum over regions) of a zone measure, mean over time bins b0..b1-1."""
    z = H["zone"][i]                      # (bin, region, zone, measure)
    return z[b0:b1, :, zone, meas].sum(axis=1).mean()


res = dict(config=cfg_path, window=[BIN, TC])
far_h, near_h = load(gen["far_condition"]), load(gen["near_condition"])
res["n_histories"] = {gen["far_condition"]: len(far_h), gen["near_condition"]: len(near_h)}
res["identity_checks"] = {c: [int(np.sum(H["identity_checks"])) for H in hs] for c, hs in ((gen["far_condition"], far_h), (gen["near_condition"], near_h))}
res["identity_checks_all_passed"] = bool(all(np.all(H["identity_checks"]) for H in far_h + near_h))
res["pattern_pairs"] = {c: [[int((H["pattern"] != np.roll(H["pattern"], d)).sum()) for d in (1, 2, 3, 5, 6, 9, 10, 15)] for H in hs]
                        for c, hs in ((gen["far_condition"], far_h), (gen["near_condition"], near_h))}

# ---------------- calibrations (far-condition histories), primary measure ----------------
X = per_history(far_h, lambda H, i: win(H, i, "n"))
R = 0.5 * (X[FAR] + X[-FAR])


def cal(e, limit=1.0):
    e["fails"] = bool((e["lo"] > 0 or e["hi"] < 0) and abs(e["est"]) > limit)
    return e


res["calibrations"] = dict(
    cal1_near_mirror=cal(entry(X[NEAR] - X[-NEAR], R)),
    cal2_far_mirror=cal(entry(X[FAR] - X[-FAR], R)),
    cal3_far_vs_farther=cal(entry(X[FAR] - X[FAR2], R)))
res["calibrations_pass"] = bool(not any(c["fails"] for c in res["calibrations"].values()))
res["arm_means_far_histories"] = {str(s): float(X[s].mean()) for s in X}

# zone measures, far-condition histories
Zlo = per_history(far_h, lambda H, i: zone_sum(H, i, 0))
Zmid = per_history(far_h, lambda H, i: zone_sum(H, i, 1))
Zhi = per_history(far_h, lambda H, i: zone_sum(H, i, 2))
Zref = 0.25 * (Zlo[FAR] + Zlo[-FAR] + Zhi[FAR] + Zhi[-FAR])       # one edge zone type, ring total, far arms
# In arm +s the low-x edge of a region faces the region that now holds its level |s| switches ahead... for s = +NEAR
# that is its next level. In arm -NEAR the high-x edge does.
adv = 0.5 * (Zlo[NEAR] + Zhi[-NEAR]); ret = 0.5 * (Zhi[NEAR] + Zlo[-NEAR])
far_lo, far_hi = 0.5 * (Zlo[FAR] + Zlo[-FAR]), 0.5 * (Zhi[FAR] + Zhi[-FAR])
adv_minus_far = 0.5 * ((Zlo[NEAR] - far_lo) + (Zhi[-NEAR] - far_hi))
ret_minus_far = 0.5 * ((Zhi[NEAR] - far_hi) + (Zlo[-NEAR] - far_lo))
res["zone_calibration_far_mirror"] = cal(entry(0.5 * (Zlo[FAR] + Zhi[-FAR]) - 0.5 * (Zhi[FAR] + Zlo[-FAR]), Zref))
res["zone_means_far_arms"] = dict(edge_low_x=float(far_lo.mean()), edge_high_x=float(far_hi.mean()),
                                  middle=float((0.5 * (Zmid[FAR] + Zmid[-FAR])).mean()))

# ---------------- primary contrasts ----------------
Xn = per_history(near_h, lambda H, i: win(H, i, "n"))
Rn = 0.5 * (Xn[NEAR] + Xn[-NEAR])
res["primary"] = dict(
    k1_announcing_neighbour=entry(0.5 * (X[NEAR] + X[-NEAR]) - R, R, bonf=True),
    k2_advance_vs_retrospective=entry(adv_minus_far - ret_minus_far, Zref, bonf=True),
    k3_acquired_use=entry(Xn[NEAR] - Xn[-NEAR], Rn, bonf=True))
res["primary_readable"] = res["calibrations_pass"]
res["arm_means_near_histories"] = {str(s): float(Xn[s].mean()) for s in Xn}

# ---------------- secondary (unadjusted) ----------------
sec = {}
sec["zone_advance_minus_far"] = entry(adv_minus_far, Zref)
sec["zone_retro_minus_far"] = entry(ret_minus_far, Zref)
sec["zone_middle_near_minus_far"] = entry(0.5 * (Zmid[NEAR] + Zmid[-NEAR]) - 0.5 * (Zmid[FAR] + Zmid[-FAR]), 0.5 * (Zmid[FAR] + Zmid[-FAR]))
for key in ("V", "cons"):
    Y = per_history(far_h, lambda H, i: win(H, i, key)); Ry = 0.5 * (Y[FAR] + Y[-FAR])
    sec[f"k1_{key}"] = entry(0.5 * (Y[NEAR] + Y[-NEAR]) - Ry, Ry)
    sec[f"cal1_{key}"] = entry(Y[NEAR] - Y[-NEAR], Ry); sec[f"cal2_{key}"] = entry(Y[FAR] - Y[-FAR], Ry)
    sec[f"cal3_{key}"] = entry(Y[FAR] - Y[FAR2], Ry)
    Yn = per_history(near_h, lambda H, i: win(H, i, key))
    sec[f"k3_{key}"] = entry(Yn[NEAR] - Yn[-NEAR], 0.5 * (Yn[NEAR] + Yn[-NEAR]))
for m, name in ((1, "V"), (2, "cons")):
    zl = per_history(far_h, lambda H, i: zone_sum(H, i, 0, m)); zh = per_history(far_h, lambda H, i: zone_sum(H, i, 2, m))
    zr = 0.25 * (zl[FAR] + zl[-FAR] + zh[FAR] + zh[-FAR])
    sec[f"k2_{name}"] = entry(0.5 * (zl[NEAR] + zh[-NEAR]) - 0.5 * (zh[NEAR] + zl[-NEAR]), zr)
    sec[f"zone_cal_{name}"] = entry(0.5 * (zl[FAR] + zh[-FAR]) - 0.5 * (zh[FAR] + zl[-FAR]), zr)
# acquired use at the zone level (near-condition histories): advance zone minus retrospective zone, arm +NEAR and arm -NEAR
zl = per_history(near_h, lambda H, i: zone_sum(H, i, 0)); zh = per_history(near_h, lambda H, i: zone_sum(H, i, 2))
zr = 0.25 * (zl[NEAR] + zl[-NEAR] + zh[NEAR] + zh[-NEAR])
sec["k2_in_near_histories"] = entry(0.5 * (zl[NEAR] + zh[-NEAR]) - 0.5 * (zh[NEAR] + zl[-NEAR]), zr)
sec["near_hist_near_minus_far"] = entry(0.5 * (Xn[NEAR] + Xn[-NEAR]) - 0.5 * (Xn[FAR] + Xn[-FAR]), 0.5 * (Xn[FAR] + Xn[-FAR])) if FAR in Xn else None
# time course of the first contrast and of calibration 3, per time bin
nb = int(round(TC / BIN))
tc = {"k1": [], "cal3": [], "k3": [], "k2": []}
for b in range(nb):
    Yb = per_history(far_h, lambda H, i: win(H, i, "n", b * BIN, (b + 1) * BIN)); Rb = 0.5 * (Yb[FAR] + Yb[-FAR])
    tc["k1"].append(entry(0.5 * (Yb[NEAR] + Yb[-NEAR]) - Rb, R)); tc["cal3"].append(entry(Yb[FAR] - Yb[FAR2], R))
    Ynb = per_history(near_h, lambda H, i: win(H, i, "n", b * BIN, (b + 1) * BIN))
    tc["k3"].append(entry(Ynb[NEAR] - Ynb[-NEAR], Rn))
    a = per_history(far_h, lambda H, i: zone_sum(H, i, 0, 0, b, b + 1)); c = per_history(far_h, lambda H, i: zone_sum(H, i, 2, 0, b, b + 1))
    tc["k2"].append(entry(0.5 * (a[NEAR] + c[-NEAR]) - 0.5 * (c[NEAR] + a[-NEAR]), Zref))
for k in tc:
    for e in tc[k]:
        e.pop("per_history")
sec["time_course"] = tc
# lineage survival (difference in the surviving fraction, not per cent of a reference)
for a, Hh in enumerate(gen["horizons"]):
    S = per_history(far_h, lambda H, i: H["surv"][i][a])
    one = np.ones(len(far_h)) * 100.0     # entry() multiplies by 100/ref: ref = 100 leaves the fraction itself
    sec[f"surv{Hh}_k1"] = entry(0.5 * (S[NEAR] + S[-NEAR]) - 0.5 * (S[FAR] + S[-FAR]), one)
    sec[f"surv{Hh}_cal3"] = entry(S[FAR] - S[FAR2], one)
    sec[f"surv{Hh}_far_mean"] = float((0.5 * (S[FAR] + S[-FAR])).mean())
    Sn = per_history(near_h, lambda H, i: H["surv"][i][a])
    sec[f"surv{Hh}_k3"] = entry(Sn[NEAR] - Sn[-NEAR], np.ones(len(near_h)) * 100.0)
# does the first contrast follow the pattern's unconstrained pair counts? (check on the pattern law)
res["secondary"] = sec

# ---------------- displacement arms (near-condition histories; separate secondary analysis) ----------------
if "disp_d" in near_h[0]:
    TD = gen["T_disp"]
    disp = {}
    def untouched(H):
        i = np.flatnonzero(H["arm_s"] == H["s_base"])
        t = H["t"]; sel = (t > 1e-9) & (t <= TD + 1e-9)
        return {float(H["arm_tfork"][k]): H["n"][k][sel].mean() for k in i}
    for d in sorted(set(int(x) for x in near_h[0]["disp_d"])):
        diffs, refs = [], []
        for H in near_h:
            un = untouched(H)
            t = H["disp_t"]; sel = (t > 1e-9) & (t <= TD + 1e-9)
            idx = np.flatnonzero(H["disp_d"] == d)
            diffs.append(np.mean([H["disp_n"][k][sel].mean() - un[float(H["disp_tfork"][k])] for k in idx]))
            refs.append(np.mean(list(un.values())))
        disp[str(d)] = entry(np.array(diffs), np.array(refs))
    # leading arm minus lagging arm at each |d| that has both
    ds = sorted(set(abs(int(x)) for x in near_h[0]["disp_d"]))
    for d in ds:
        if str(d) in disp and str(-d) in disp:
            a, b = np.array(disp[str(d)]["per_history"]), np.array(disp[str(-d)]["per_history"])
            m, lo, hi = ci(a - b)
            disp[f"lead_minus_lag_{d}"] = dict(est=m, lo=lo, hi=hi, half=(hi - lo) / 2, n_pos=int((a - b > 0).sum()))
    res["displacement"] = dict(window=[0, TD], dx=cfg["common"]["dx"], arms=disp,
                               note="d in cells; positive d: new(x) = old(x - d), the leading arm; per cent of the untouched arm's pulse count over the same window")

with open(os.path.join(outdir, "results.json"), "w") as f:
    json.dump(res, f, indent=1)

# ---------------- tables ----------------
L = []
def row(name, e, bonf=False):
    s = f"| {name} | {e['est']:+.2f} | [{e['lo']:+.2f}, {e['hi']:+.2f}] | {e['half']:.2f} | [{e['boot'][0]:+.2f}, {e['boot'][1]:+.2f}] | {e['n_pos']} of {e['n_hist']} |"
    if bonf:
        s += f" [{e['lo_bonf']:+.2f}, {e['hi_bonf']:+.2f}] | {'excludes zero' if e['excludes_zero_bonf'] else 'includes zero'} |"
    return s
L.append(f"# I008 tables (analysis/analyse.py on {os.path.basename(cfg_path)})\n")
L.append(f"Histories: {res['n_histories']}. Window ({BIN}, {TC}] after the fork. Identity checks all passed: {res['identity_checks_all_passed']}.\n")
L.append("## Calibrations (whole-ring pulse count, per cent of the far arms' mean)\n")
L.append("| Calibration | Estimate | 95% interval (t) | Half-width | Bootstrap 95% | Positive | Fails the rule |")
L.append("| --- | --- | --- | --- | --- | --- | --- |")
for k, e in res["calibrations"].items():
    L.append(row(k, e) + f" {'FAILS' if e['fails'] else 'passes'} |")
e = res["zone_calibration_far_mirror"]
L.append(row("zone calibration (far arms, mirror of contrast 2)", e) + f" {'FAILS' if e['fails'] else 'passes'} |")
L.append(f"\nAll three calibrations pass: **{res['calibrations_pass']}**\n")
L.append("## Primary contrasts\n")
if not res["calibrations_pass"]:
    L.append("**A calibration failed. By the pre-registered rule the contrasts below are not to be read.**\n")
L.append("| Contrast | Estimate | 95% interval (t) | Half-width | Bootstrap 95% | Positive | Bonferroni interval (98.33%) | Verdict |")
L.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
for k, e in res["primary"].items():
    L.append(row(k, e, bonf=True))
L.append("\n## Secondary (unadjusted)\n")
L.append("| Quantity | Estimate | 95% interval (t) | Half-width | Bootstrap 95% | Positive |")
L.append("| --- | --- | --- | --- | --- | --- |")
for k, e in sec.items():
    if isinstance(e, dict) and "est" in e:
        L.append(row(k, e))
L.append("\n## Time course (per cent of the window's reference), by time bin\n")
L.append("| Bin | k1 | cal3 | k2 | k3 |")
L.append("| --- | --- | --- | --- | --- |")
for b in range(nb):
    f = lambda e: f"{e['est']:+.2f} [{e['lo']:+.2f}, {e['hi']:+.2f}]"
    L.append(f"| ({b * BIN}, {(b + 1) * BIN}] | {f(tc['k1'][b])} | {f(tc['cal3'][b])} | {f(tc['k2'][b])} | {f(tc['k3'][b])} |")
if "displacement" in res:
    L.append(f"\n## Displacement arms (secondary, separate): pulse count over (0, {gen['T_disp']}], per cent of the untouched arm\n")
    L.append("| Arm (d in cells; + leading) | Estimate | 95% interval (t) | Half-width | Positive |")
    L.append("| --- | --- | --- | --- | --- |")
    for k, e in res["displacement"]["arms"].items():
        L.append(f"| {k} | {e['est']:+.2f} | [{e['lo']:+.2f}, {e['hi']:+.2f}] | {e['half']:.2f} | {e['n_pos']} |")
with open(os.path.join(outdir, "tables.md"), "w") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))
