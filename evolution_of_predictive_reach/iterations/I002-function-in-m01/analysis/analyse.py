"""I002: contrasts between arms, with intervals over independent histories.

Usage: analyse.py <runs/out dir> <out dir>

Unit of replication: the history (three base runs with their own seeds).
For each history the contrast is averaged over that history's forks of the
same kind, then the mean over histories is reported with a two-sided 95%
interval from Student's t on (number of histories - 1) degrees of freedom.
A 'Bonferroni' interval at 1 - 0.05/m (m = number of primary contrasts fixed in
prereg.md) is given for the primary contrasts.

Writes results.json (everything) and tables.md (what the report quotes).
"""
import json
import os
import sys

import numpy as np
from scipy import stats

M_PRIMARY = 8          # primary contrasts fixed in prereg.md


def ci(x, level=0.95):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    n = len(x)
    if n < 2:
        return dict(mean=float(x.mean()) if n else float("nan"), lo=float("nan"), hi=float("nan"), half=float("nan"), n=n, sd=float("nan"))
    m, se = x.mean(), x.std(ddof=1) / np.sqrt(n)
    h = stats.t.ppf(0.5 + level / 2, n - 1) * se
    hb = stats.t.ppf(1 - 0.025 / M_PRIMARY, n - 1) * se
    return dict(mean=float(m), lo=float(m - h), hi=float(m + h), half=float(h), half_bonf=float(hb), n=n, sd=float(x.std(ddof=1)))


class Cond:
    def __init__(self, path):
        d = np.load(path, allow_pickle=False)
        self.d = {k: d[k] for k in d.files}
        self.meta = json.load(open(path[:-4] + ".meta.json"))
        self.gen = self.meta["general"]
        self.ts = self.meta["common"]["t_switch"]
        self.index = {(int(h), int(f), str(a)): i for i, (h, f, a) in enumerate(zip(self.d["hist"], self.d["fork"], self.d["arm"]))}
        self.hists = sorted(set(int(h) for h in self.d["hist"]))
        self.forks = self.meta["condition"]["forks"]
        self.t = self.d["t"]

    def fork_ids(self, kind, phase=None):
        out = []
        for i, f in enumerate(self.forks):
            if kind in f["arms"] and (phase is None or (abs(f["t"] % self.ts) < 1e-6) == (phase == "switch")):
                out.append(i)
        return out

    def series(self, arm, key, forks):
        """array [hist, fork, time] of one measure for one arm (nan where the arm was not run)."""
        L = self.d[key].shape[1]
        x = np.full((len(self.hists), len(forks), L), np.nan)
        for a, h in enumerate(self.hists):
            for b, f in enumerate(forks):
                i = self.index.get((h, f, arm))
                if i is not None:
                    x[a, b] = self.d[key][i]
        return x

    def tgrid(self, arm, forks):
        i = self.index[(self.hists[0], forks[0], arm)]
        return self.t[i]


def window_mean(x, t, lo, hi):
    sel = (t > lo) & (t <= hi)
    return np.nanmean(x[..., sel], axis=-1)


def contrast(c, arm_x, arm_y, key, forks, windows, scale_arm=None):
    """x - y per history (mean over forks), in windows and as a time course.
    Relative values are in percent of the mean of scale_arm (default arm_y)
    over all histories and forks in the same window."""
    t = c.tgrid(arm_x, forks)
    X, Y = c.series(arm_x, key, forks), c.series(arm_y, key, forks)
    S = Y if scale_arm is None else c.series(scale_arm, key, forks)
    res = dict(windows={}, forks=len(forks), n_fork_units=int(np.isfinite(X[:, :, 0]).sum()))
    for lo, hi in windows:
        dx = window_mean(X, t, lo, hi) - window_mean(Y, t, lo, hi)       # [hist, fork]
        per_h = np.nanmean(dx, axis=1)
        scale = float(np.nanmean(window_mean(S, t, lo, hi)))
        r = ci(per_h)
        r.update(scale=scale, rel=100 * r["mean"] / scale, rel_lo=100 * r["lo"] / scale, rel_hi=100 * r["hi"] / scale,
                 rel_half=100 * r["half"] / scale, rel_half_bonf=100 * r["half_bonf"] / scale,
                 sd_fork=float(np.nanstd(dx, ddof=1)), y_mean=float(np.nanmean(window_mean(Y, t, lo, hi))),
                 x_mean=float(np.nanmean(window_mean(X, t, lo, hi))), per_hist=per_h.tolist())
        res["windows"][f"{lo}-{hi}"] = r
    per_h_t = np.nanmean(X - Y, axis=1)                                   # [hist, time]
    n = per_h_t.shape[0]
    m, se = per_h_t.mean(axis=0), per_h_t.std(axis=0, ddof=1) / np.sqrt(n)
    res["course"] = dict(t=t.tolist(), mean=m.tolist(), half=(stats.t.ppf(0.975, n - 1) * se).tolist(),
                         y=np.nanmean(Y, axis=(0, 1)).tolist(), x=np.nanmean(X, axis=(0, 1)).tolist())
    return res


def surv_contrast(c, arm_x, arm_y, forks, key="surv"):
    X, Y = c.series(arm_x, key, forks), c.series(arm_y, key, forks)
    out = {}
    for a, H in enumerate(c.gen["horizons"]):
        r = ci(np.nanmean(X[:, :, a] - Y[:, :, a], axis=1))
        r.update(x_mean=float(np.nanmean(X[:, :, a])), y_mean=float(np.nanmean(Y[:, :, a])))
        out[str(H)] = r
    return out


def level0(c, arm, forks):
    """share of fork-time pulses that sit in regions whose feed is high just after the fork"""
    hi, lo = c.series(arm, "n_hi", forks)[:, :, 0], c.series(arm, "n_lo", forks)[:, :, 0]
    return ci(np.nanmean(hi / (hi + lo), axis=1))


def comb_roles(c, forks, measure, zone):
    """Sum over eligible windows of a window measure, by the role the window
    has in each comb arm. Returns dict role -> array [hist, fork, bin].
    Roles: U (the window upstream of it follows the independent sequence),
    Dn (the window downstream of it does), S (the window two away does),
    X (the window itself does), P (untouched run)."""
    W = c.gen["comb_W"]; N = c.meta["common"]["N"]; nw = N // W
    elig = np.arange(1, nw - 1)                      # windows 0 and nw-1 touch the ring seam of the travelling pattern
    cls = elig % 4
    nb = c.d["win"].shape[1]
    roles = {r: np.full((len(c.hists), len(forks), nb), np.nan) for r in "UDSXP"}
    shift = dict(U=-1, D=1, S=2, X=0)
    for a, h in enumerate(c.hists):
        for b, f in enumerate(forks):
            if (h, f, "comb_c0") not in c.index:
                continue
            arms = [c.d["win"][c.index[(h, f, f"comb_c{j}")]] for j in range(4)]      # [bin, window, zone, measure]
            P = c.d["win"][c.index[(h, f, "untouched")]]
            roles["P"][a, b] = P[:, elig, zone, measure].sum(axis=1)
            for r, s in shift.items():
                tot = np.zeros(nb)
                for w, cw in zip(elig, cls):
                    tot += arms[(cw + s) % 4][:, w, zone, measure]
                roles[r][a, b] = tot
    return roles


def comb_contrast(c, forks, measure, zone_x, zone_y, rx, ry):
    X = comb_roles(c, forks, measure, zone_x)[rx]
    Y = comb_roles(c, forks, measure, zone_y)[ry]
    S = comb_roles(c, forks, measure, zone_y)["S"]
    bins = c.gen["comb_bins"]
    out = {}
    dur = np.array([max(hi - lo, 1e-9) for lo, hi in bins], dtype=float)
    def add(name, sel):
        w = dur[sel] / dur[sel].sum()                 # time-weighted mean over the bins
        tm = lambda a: np.nanmean((a[:, :, sel] * w).sum(axis=2), axis=1)
        d = tm(X) - tm(Y)
        scale = float(np.nanmean(tm(S)))
        r = ci(d)
        r.update(scale=scale, rel=100 * r["mean"] / scale, rel_lo=100 * r["lo"] / scale, rel_hi=100 * r["hi"] / scale,
                 rel_half=100 * r["half"] / scale, rel_half_bonf=100 * r["half_bonf"] / scale,
                 x_mean=float(np.nanmean(tm(X))), y_mean=float(np.nanmean(tm(Y))))
        out[name] = r
    for b, (lo, hi) in enumerate(bins):
        add(f"{lo}-{hi}", [b])
    add("all", list(range(1, len(bins))))
    add("first2", [1, 2])
    return out


def main():
    rundir, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    res = {}
    for fn in sorted(os.listdir(rundir)):
        if not fn.endswith(".npz"):
            continue
        name = fn[:-4]
        c = Cond(os.path.join(rundir, fn))
        Tc, ts = c.gen["T_cont"], c.ts
        wins = [(0, 2 * ts)] + [(a, b) for a, b in ((0, ts / 2), (ts / 2, ts), (ts, 2 * ts), (2 * ts, 4 * ts), (4 * ts, Tc)) if b <= Tc]
        wins = [(float(a), float(b)) for a, b in wins]
        R = dict(n_hist=len(c.hists), windows=[f"{a}-{b}" for a, b in wins], drive={}, record={}, comb={}, base=c.meta["base"])
        drive = c.meta["common"].get("drive", c.meta["condition"]["drive"])
        for phase in ("switch", "mid"):
            forks = c.fork_ids("drive", phase)
            if not forks or (c.hists[0], forks[0], "drive_twin") not in c.index:
                continue
            D = {}
            pairs = [("drive_indep", "drive_twin"), ("drive_twin", "untouched")]
            if (c.hists[0], forks[0], "drive_lm") in c.index:
                pairs += [("drive_lm", "drive_twin"), ("drive_shuf", "drive_twin"), ("drive_indep", "drive_shuf"),
                          ("drive_shuf", "drive_lm")]
            for x, y in pairs:
                E = {}
                keys = ["n", "V", "cons"] + (["n_hi", "n_lo"] if "n_hi" in c.d and drive == 1 else [])
                for key in keys:
                    E[key] = contrast(c, x, y, key, forks, wins, scale_arm="drive_twin" if key in ("n", "V", "cons") else None)
                E["surv"] = surv_contrast(c, x, y, forks)
                if "surv_hi" in c.d and drive == 1:
                    E["surv_hi"] = surv_contrast(c, x, y, forks, "surv_hi")
                    E["surv_lo"] = surv_contrast(c, x, y, forks, "surv_lo")
                D[f"{x}-{y}"] = E
            if "n_hi" in c.d and drive == 1:
                D["share_high_at_fork"] = {arm: level0(c, arm, forks) for arm in ("untouched", "drive_twin", "drive_indep", "drive_lm", "drive_shuf")
                                           if (c.hists[0], forks[0], arm) in c.index}
            D["forks"] = [c.forks[i]["t"] for i in forks]
            R["drive"][phase] = D
        forks = c.fork_ids("record")
        if forks:
            for r in c.gen["radii"]:
                E = {}
                for x, y in ((f"rec_indep_r{r}", f"rec_twin_r{r}"), (f"rec_twin_r{r}", "untouched"), (f"rec_indep_r{r}", "untouched")):
                    e = {key: contrast(c, x, y, key, forks, wins, scale_arm="untouched") for key in ("n", "V", "cons")}
                    e["surv"] = surv_contrast(c, x, y, forks)
                    E[f"{x.rsplit('_r', 1)[0]}-{y.rsplit('_r', 1)[0]}"] = e
                i = [c.index[(h, f, f"rec_twin_r{r}")] for h in c.hists for f in forks]
                E["cells_replaced_share"] = float(np.mean(c.d["n_sub"][i]) / c.meta["common"]["N"])
                R["record"][str(r)] = E
            R["record"]["forks"] = [c.forks[i]["t"] for i in forks]
        forks = c.fork_ids("comb")
        if forks:
            for mi, mname in enumerate(("n", "V", "cons")):
                R["comb"][mname] = {
                    "U-D whole": comb_contrast(c, forks, mi, 0, 0, "U", "D"),
                    "U-S whole": comb_contrast(c, forks, mi, 0, 0, "U", "S"),
                    "D-S whole": comb_contrast(c, forks, mi, 0, 0, "D", "S"),
                    "S-P whole": comb_contrast(c, forks, mi, 0, 0, "S", "P"),
                    "X-S whole": comb_contrast(c, forks, mi, 0, 0, "X", "S"),
                    "U-S upstream zone": comb_contrast(c, forks, mi, 1, 1, "U", "S"),
                    "D-S downstream zone": comb_contrast(c, forks, mi, 2, 2, "D", "S"),
                    "U upstream zone - D downstream zone": comb_contrast(c, forks, mi, 1, 2, "U", "D"),
                }
            R["comb"]["forks"] = [c.forks[i]["t"] for i in forks]
            R["comb"]["bins"] = c.gen["comb_bins"]
        res[name] = R
    json.dump(res, open(os.path.join(outdir, "results.json"), "w"), indent=1)

    # ---- tables -----------------------------------------------------------
    L = ["# I002 tables", "", "Written by `analysis/analyse.py`. Contrasts are x - y; means over histories with 95% intervals",
         "(Student t over histories). 'rel' is the contrast in percent of the comparison arm's mean in the same window.", ""]
    def row(label, r, pct=True):
        if pct:
            return f"| {label} | {r['x_mean']:.2f} | {r['y_mean']:.2f} | {r['mean']:+.2f} [{r['lo']:+.2f}, {r['hi']:+.2f}] | {r['rel']:+.1f} [{r['rel_lo']:+.1f}, {r['rel_hi']:+.1f}] | {r['rel_half']:.1f} | {r['rel_half_bonf']:.1f} |"
        return f"| {label} | {r['x_mean']:.3f} | {r['y_mean']:.3f} | {r['mean']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}] |"
    head = ["| window | x | y | x - y [95%] | rel % [95%] | half-width % | Bonferroni half-width % |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for name, R in res.items():
        L += [f"## {name} ({R['n_hist']} histories)", ""]
        for phase, D in R["drive"].items():
            L += [f"### Drive relationship, forks {'at a switch instant' if phase == 'switch' else 'inside an interval'} (t = {D['forks']})", ""]
            if "share_high_at_fork" in D:
                L += ["Share of fork-time pulses in regions whose feed is high just after the fork: " +
                      "; ".join(f"{a} {v['mean']:.3f} [{v['lo']:.3f}, {v['hi']:.3f}]" for a, v in D["share_high_at_fork"].items()), ""]
            for pair, E in D.items():
                if pair in ("forks", "share_high_at_fork"):
                    continue
                for key in E:
                    if key.startswith("surv"):
                        L += [f"**{pair}, lineage survival ({key})**", "", "| horizon | x | y | x - y [95%] |", "| --- | --- | --- | --- |"]
                        L += [row(H, r, pct=False) for H, r in E[key].items()] + [""]
                    else:
                        L += [f"**{pair}, {key}**", ""] + head + [row(w, r) for w, r in E[key]["windows"].items()] + [""]
        if R["record"]:
            L += [f"### Record substitution (forks at t = {R['record']['forks']})", ""]
            for r, E in R["record"].items():
                if r == "forks":
                    continue
                L += [f"#### neighbourhood kept: r = {r} (share of cells replaced {E['cells_replaced_share']:.3f})", ""]
                for pair, e in E.items():
                    if pair == "cells_replaced_share":
                        continue
                    for key in ("n", "V", "cons"):
                        L += [f"**{pair}, {key}**", ""] + head + [row(w, x) for w, x in e[key]["windows"].items()] + [""]
                    L += [f"**{pair}, lineage survival**", "", "| horizon | x | y | x - y [95%] |", "| --- | --- | --- | --- |"]
                    L += [row(H, x, pct=False) for H, x in e["surv"].items()] + [""]
        if R["comb"]:
            L += [f"### Advance information: comb arms (forks at t = {R['comb']['forks']})", "",
                  "Sums over the eligible windows. Roles: U = the window upstream follows an independent sequence; D = the window downstream does; S = the window two away does; X = the window itself does; P = untouched run. 'rel' is in percent of the S mean.", ""]
            for mname in ("n", "V", "cons"):
                for pair, E in R["comb"][mname].items():
                    L += [f"**{pair}, {mname}**", ""] + head + [row(w, x) for w, x in E.items()] + [""]
    open(os.path.join(outdir, "tables.md"), "w").write("\n".join(L) + "\n")
    print("wrote", os.path.join(outdir, "results.json"), "and tables.md")


if __name__ == "__main__":
    main()
