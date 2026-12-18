"""I002: the tables the report quotes, from analysis/out/results.json.

Usage: summarise.py <analysis/out dir>      (writes summary.md there)

Formatting only, plus one derived quantity: the share of the drive effect
explained by fields matching the present level of their region,
1 - (level-matched - twin)/(shuffled - twin), with a bootstrap interval over
histories. Written after the pre-registration; it changes no pre-registered
estimate.
"""
import json
import os
import sys

import numpy as np

out = sys.argv[1]
R = json.load(open(os.path.join(out, "results.json")))
L = ["# I002 summary tables", "",
     "From `analysis/summarise.py` on `results.json`. Contrasts are x minus y. Percentages are of the comparison arm's mean",
     "in the same window (for record arms: of the untouched run; for comb arms: of role S). Brackets are 95% intervals over",
     "histories (Student t). 'B' is the half-width of the Bonferroni interval for eight primary contrasts.", ""]


def pct(r, bonf=False):
    s = f"{r['rel']:+.2f} [{r['rel_lo']:+.2f}, {r['rel_hi']:+.2f}]"
    return s + f" (B {r['rel_half_bonf']:.2f})" if bonf else s


def sv(r):
    return f"{r['x_mean']:.3f} vs {r['y_mean']:.3f}: {r['mean']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}]"


W = lambda name: R[name]["windows"]
names = [n for n in ("D0", "D1", "D3", "D2") if n in R] + [n for n in R if n not in ("D0", "D1", "D3", "D2")]

# T1 drive
L += ["## T1. Relationship to the drive: independent minus twin", "",
      "Pulse count n, total autocatalyst V, consumption rate, in percent of the twin arm.", "",
      "| Drive, fork | histories x forks | twin n | n (0-200] | V (0-200] | consumption (0-200] | lineage survival to 200, independent vs twin |",
      "| --- | --- | --- | --- | --- | --- | --- |"]
for n in names:
    for ph, D in R[n]["drive"].items():
        E = D["drive_indep-drive_twin"]; w = W(n)[0]
        lab = "fork at a multiple of 100" if n.startswith(("D0", "D2")) else ("switch instant" if ph == "switch" else "inside interval")
        L.append(f"| {n}, {lab} | {R[n]['n_hist']} x {len(D['forks'])} | {E['n']['windows'][w]['y_mean']:.1f} | "
                 f"{pct(E['n']['windows'][w], True)} | {pct(E['V']['windows'][w])} | {pct(E['cons']['windows'][w])} | {sv(E['surv'][str(sorted(int(k) for k in E['surv'])[1])])} |")
L += ["", "### T1b. Time course of independent minus twin, pulse count (percent of twin)", ""]
for n in names:
    for ph, D in R[n]["drive"].items():
        E = D["drive_indep-drive_twin"]["n"]
        L.append(f"- {n}, {ph}: " + "; ".join(f"{w} {pct(E['windows'][w])}" for w in W(n)[1:]))
L += ["", "Frame by frame, D1 (pulses, independent minus twin, with 95% half-width; twin level in brackets):", ""]
if "D1" in R and "mid" in R["D1"]["drive"]:
    c = R["D1"]["drive"]["mid"]["drive_indep-drive_twin"]["n"]["course"]
    L.append("; ".join(f"t={int(t)}: {m:+.1f}±{h:.1f} ({y:.1f})" for t, m, h, y in zip(c["t"], c["mean"], c["half"], c["y"]) if int(t) % 50 == 0))
L += ["", "### T1c. Lineage survival, independent vs twin, all horizons", ""]
for n in names:
    for ph, D in R[n]["drive"].items():
        E = D["drive_indep-drive_twin"]
        L.append(f"- {n}, {ph}: " + "; ".join(f"H={H}: {sv(r)}" for H, r in E["surv"].items()))
        if "surv_hi" in E:
            L.append(f"  - pulses in regions high just after the fork: " + "; ".join(f"H={H}: {sv(r)}" for H, r in E["surv_hi"].items()))
            L.append(f"  - pulses in regions low just after the fork: " + "; ".join(f"H={H}: {sv(r)}" for H, r in E["surv_lo"].items()))

# T2 tracking decomposition
L += ["", "## T2. How much of the drive effect is coarse tracking of the present level", ""]
rng = np.random.default_rng(1)
for n in names:
    D = R[n]["drive"].get("mid")
    if not D or "drive_lm-drive_twin" not in D:
        continue
    w = W(n)[0]
    L += [f"### {n}, forks inside an interval", "",
          "Share of fork-time pulses in regions whose feed is high just after the fork: " +
          "; ".join(f"{a} {v['mean']:.3f} [{v['lo']:.3f}, {v['hi']:.3f}]" for a, v in D["share_high_at_fork"].items()), "",
          "| Contrast | n (0-200] | V (0-200] | consumption (0-200] | lineage survival to 200 |", "| --- | --- | --- | --- | --- |"]
    for pair in ("drive_indep-drive_twin", "drive_shuf-drive_twin", "drive_lm-drive_twin", "drive_indep-drive_shuf", "drive_shuf-drive_lm", "drive_twin-untouched"):
        E = D[pair]
        H = str(sorted(int(k) for k in E["surv"])[1])
        L.append(f"| {pair.replace('drive_', '').replace('-', ' minus ')} | {pct(E['n']['windows'][w])} | {pct(E['V']['windows'][w])} | {pct(E['cons']['windows'][w])} | {sv(E['surv'][H])} |")
    L += ["", "Split of the pulse count by the present level of the region (pulses, independent minus twin):", ""]
    for key in ("n_hi", "n_lo"):
        E = D["drive_indep-drive_twin"][key]["windows"]
        L.append(f"- {'high' if key == 'n_hi' else 'low'} regions: " + "; ".join(f"{ww} {E[ww]['mean']:+.2f} [{E[ww]['lo']:+.2f}, {E[ww]['hi']:+.2f}] (twin {E[ww]['y_mean']:.1f})" for ww in W(n)[1:]))
    for key in ("n_hi", "n_lo"):
        E = D["drive_lm-drive_twin"][key]["windows"]
        L.append(f"- level-matched minus twin, {'high' if key == 'n_hi' else 'low'} regions: " + "; ".join(f"{ww} {E[ww]['mean']:+.2f} [{E[ww]['lo']:+.2f}, {E[ww]['hi']:+.2f}]" for ww in W(n)[1:]))
    L += ["", "Share of the deficit explained by matching the present level, 1 - (level-matched - twin)/(shuffled - twin), bootstrap over histories:", ""]
    for key in ("n", "V", "cons"):
        for ww in (W(n)[0], W(n)[1], W(n)[2], W(n)[3]):
            a = np.array(D["drive_lm-drive_twin"][key]["windows"][ww]["per_hist"]); b = np.array(D["drive_shuf-drive_twin"][key]["windows"][ww]["per_hist"])
            est = 1 - a.mean() / b.mean()
            idx = rng.integers(0, len(a), size=(4000, len(a)))
            bs = 1 - a[idx].mean(axis=1) / b[idx].mean(axis=1)
            L.append(f"- {key}, window {ww}: {est:.2f} [{np.percentile(bs, 2.5):.2f}, {np.percentile(bs, 97.5):.2f}]")
    L.append("")

# T3 record
L += ["## T3. Record substitution", "",
      "Substrate farther than r from the run's own pulses replaced; r = -1 means the whole ring. Percent of the untouched run.", ""]
for n in names:
    if not R[n]["record"]:
        continue
    w = W(n)[0]
    L += [f"### {n} ({R[n]['n_hist']} histories x {len(R[n]['record']['forks'])} forks; untouched n = {R[n]['record'][str([k for k in R[n]['record'] if k != 'forks'][0])]['rec_twin-untouched']['n']['windows'][w]['y_mean']:.1f})", "",
          "| r | cells replaced | independent minus twin: n (0-200] | V (0-200] | consumption (0-200] | lineage survival to 200 | twin minus untouched: n (0-200] | V (0-200] | lineage survival to 200 |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r, E in R[n]["record"].items():
        if r == "forks":
            continue
        a, b = E["rec_indep-rec_twin"], E["rec_twin-untouched"]
        H = str(sorted(int(k) for k in a["surv"])[1])
        L.append(f"| {r} | {E['cells_replaced_share']:.3f} | {pct(a['n']['windows'][w], True)} | {pct(a['V']['windows'][w])} | {pct(a['cons']['windows'][w])} | {a['surv'][H]['mean']:+.4f} [{a['surv'][H]['lo']:+.4f}, {a['surv'][H]['hi']:+.4f}] | "
                 f"{pct(b['n']['windows'][w])} | {pct(b['V']['windows'][w])} | {b['surv'][H]['mean']:+.4f} [{b['surv'][H]['lo']:+.4f}, {b['surv'][H]['hi']:+.4f}] |")
    L += ["", "Time course, independent minus twin (percent of untouched):", ""]
    for r, E in R[n]["record"].items():
        if r == "forks":
            continue
        a = E["rec_indep-rec_twin"]
        L.append(f"- r = {r}, n: " + "; ".join(f"{ww} {pct(a['n']['windows'][ww])}" for ww in W(n)[1:]))
        L.append(f"- r = {r}, V: " + "; ".join(f"{ww} {pct(a['V']['windows'][ww])}" for ww in W(n)[1:]))
        L.append(f"- r = {r}, consumption: " + "; ".join(f"{ww} {pct(a['cons']['windows'][ww])}" for ww in W(n)[1:]))
    L += ["", "Time course, twin minus untouched (percent of untouched):", ""]
    for r, E in R[n]["record"].items():
        if r == "forks":
            continue
        b = E["rec_twin-untouched"]
        L.append(f"- r = {r}, n: " + "; ".join(f"{ww} {pct(b['n']['windows'][ww])}" for ww in W(n)[1:]) + f"; V (0-50]: {pct(b['V']['windows'][W(n)[1]])}")
    L.append("")

# T4 comb
L += ["## T4. Advance information under the travelling drive (comb arms)", ""]
for n in names:
    C = R[n]["comb"]
    if not C:
        continue
    L += [f"{n}: {R[n]['n_hist']} histories x {len(C['forks'])} forks, 30 eligible windows per fork. Roles: U = upstream neighbour scrambled, D = downstream neighbour scrambled,",
          "S = window two away scrambled, X = the window itself scrambled, P = untouched run. Percent of the S mean.", "",
          "| Contrast | measure | (0-400] | (0-100] | (0-50] | (50-100] | (100-200] | (200-300] | (300-400] |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for pair in C["n"]:
        for m in ("n", "V", "cons"):
            E = C[m][pair]
            bins = [k for k in E if k not in ("all", "first2")][1:]
            L.append(f"| {pair} | {m} | {pct(E['all'], pair == 'U-D whole' and m == 'n')} | {pct(E['first2'])} | " + " | ".join(pct(E[b]) for b in bins) + " |")
    L += ["", f"S level (sum over eligible windows): n {C['n']['U-S whole']['all']['y_mean']:.2f}, V {C['V']['U-S whole']['all']['y_mean']:.2f}, consumption {C['cons']['U-S whole']['all']['y_mean']:.3f}", ""]
open(os.path.join(out, "summary.md"), "w").write("\n".join(L) + "\n")
print("wrote", os.path.join(out, "summary.md"))
