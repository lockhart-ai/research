"""I002, post hoc (written after the D1 results were seen; not pre-registered).

Compares the pre-registered form of the drive effect,
    dN/N = -A (exp(-t/tau_g) - exp(-t/tau_d)),
with the measured time course under D1, fits its parameters, fits a variant
in which regrowth starts only after a lag, and fits a decay length to the
record effect against the radius kept.

Usage: fit_course.py <analysis/out dir>     (reads results.json, writes fit.md)
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import curve_fit

out = sys.argv[1]
R = json.load(open(os.path.join(out, "results.json")))
L = ["# I002 post hoc fits", "", "Not pre-registered. From `analysis/fit_course.py`.", ""]

E = R["D1"]["drive"]["mid"]["drive_indep-drive_twin"]
c = E["n"]["course"]
t = np.array(c["t"]); y = np.array(c["mean"]) / np.array(c["y"])          # relative to the twin arm, frame by frame
sel = t > 0


def plain(t, A, tg, td):
    return -A * (np.exp(-t / tg) - np.exp(-t / td))


def lagged(t, A, tg, td, lag):
    return -A * (np.where(t > lag, np.exp(-(t - lag) / tg), 1.0) - np.exp(-t / td))


pred = plain(t, 0.36, 200.0, 50.0)
L += ["## Drive effect under D1, pulse count, independent minus twin, relative to twin", "",
      "| t | measured | pre-registered form (A = 0.36, tau_g = 200, tau_d = 50) |", "| --- | --- | --- |"]
L += [f"| {int(a)} | {100 * b:+.1f}% | {100 * p:+.1f}% |" for a, b, p in zip(t, y, pred) if int(a) % 50 == 0]
p1, _ = curve_fit(plain, t[sel], y[sel], p0=[0.36, 200, 50], maxfev=20000)
p2, _ = curve_fit(lagged, t[sel], y[sel], p0=[0.33, 250, 30, 80], maxfev=20000)
rms = lambda f, p: float(np.sqrt(np.mean((f(t[sel], *p) - y[sel]) ** 2)))
L += ["", f"Fit of the pre-registered form: A = {p1[0]:.2f}, tau_g = {p1[1]:.0f}, tau_d = {p1[2]:.0f}; r.m.s. residual {100 * rms(plain, p1):.1f} points.",
      f"Fit with a lag before regrowth: A = {p2[0]:.2f}, tau_g = {p2[1]:.0f}, tau_d = {p2[2]:.0f}, lag = {p2[3]:.0f}; r.m.s. residual {100 * rms(lagged, p2):.1f} points.",
      f"Residual of the pre-registered parameters: {100 * rms(plain, [0.36, 200.0, 50.0]):.1f} points.", ""]
hi = E["n_hi"]["course"]; lo = E["n_lo"]["course"]
def half_time(tt, yy):
    """first time at which yy has fallen to half of its value at the first frame (linear interpolation)"""
    tt, yy = np.array(tt), np.array(yy) / yy[0]
    k = np.flatnonzero(yy <= 0.5)
    if len(k) == 0:
        return float("nan")
    k = k[0]
    return float(tt[k - 1] + (yy[k - 1] - 0.5) / (yy[k - 1] - yy[k]) * (tt[k] - tt[k - 1]))


L += [f"Excess of pulses in currently-low regions falls to half by t = {half_time(lo['t'], lo['mean']):.0f}; "
      f"deficit in currently-high regions falls to half by t = {half_time(hi['t'], hi['mean']):.0f}. "
      f"Mismatch at the fork: {-hi['mean'][0]:.1f} pulses missing from high regions, {lo['mean'][0]:.1f} in excess in low regions, "
      f"of {c['y'][0]:.1f} in the twin arm.", ""]
L += ["Pulses in regions whose feed is high (low) just after the fork, independent minus twin, by frame:", "",
      "; ".join(f"t={int(a)}: {h:+.1f} ({l:+.1f})" for a, h, l in zip(hi["t"], hi["mean"], lo["mean"]) if int(a) % 50 == 0 or int(a) in (10, 20, 30, 40, 60, 70, 80)), ""]

for name in ("D1", "D3"):
    if name not in R or not R[name]["record"]:
        continue
    rec = R[name]["record"]
    w = R[name]["windows"][0]
    rs = np.array([float(r) for r in rec if r != "forks" and float(r) >= 0])
    L += [f"## Record effect against the radius kept, {name}", ""]
    for key in ("n", "V", "cons"):
        ef = np.array([rec[str(int(r))]["rec_indep-rec_twin"][key]["windows"][w]["rel"] for r in rs])
        try:
            p, _ = curve_fit(lambda r, a, lam: a * np.exp(-r / lam), rs, ef, p0=[ef[0], 4.0], maxfev=20000)
            L.append(f"- {key}: effect(r) = {p[0]:+.2f}% exp(-r / {p[1]:.1f}); values " + ", ".join(f"r={int(r)}: {e:+.2f}%" for r, e in zip(rs, ef)))
        except Exception as ex:      # a fit that does not converge is reported, not hidden
            L.append(f"- {key}: no fit ({ex}); values " + ", ".join(f"r={int(r)}: {e:+.2f}%" for r, e in zip(rs, ef)))
    L.append("")
open(os.path.join(out, "fit.md"), "w").write("\n".join(L) + "\n")
print("wrote", os.path.join(out, "fit.md"))
