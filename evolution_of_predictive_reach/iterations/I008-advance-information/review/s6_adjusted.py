"""I008 review S6: the whole-ring contrast adjusted for the arms' own sequences of levels, with the table fitted
in different ways (robustness of an exploratory estimate), its per-history values, and what it does to power.
The rule (prestated.md) names the table fitted on H3 with six intervals; the other fits are sensitivity checks
added afterwards."""
import itertools
import numpy as np
from scipy import stats
import rv
from s4_sequences import codes, fit, predict, observed

conds = {c: rv.load(c) for c in ("H3", "H1", "H7")}
h7 = conds["H7"]
SIGNS = np.array(list(itertools.product([1, -1], repeat=12)))


def k1(hs, tabs, M, b0=1, b1=8):
    """tabs: one table per history of hs. Returns raw, predicted, per cent of the far arms' observed mean."""
    O = {s: np.array([np.mean([observed(H, i, b0, b1) for i in rv.arm_idx(H, s)]) for H in hs]) for s in (1, -1, 3, -3)}
    P = {s: np.array([np.mean([predict(H, i, tabs[h], M, b0, b1) for i in rv.arm_idx(H, s)]) for h, H in enumerate(hs)]) for s in (1, -1, 3, -3)}
    ref = 0.5 * (O[3] + O[-3])
    return 100 * (0.5 * (O[1] + O[-1]) - ref) / ref, 100 * (0.5 * (P[1] + P[-1]) - 0.5 * (P[3] + P[-3])) / ref


def loo_tables(hs, M):
    parts = []
    for H in hs:
        num, den = np.zeros(2 ** M), np.zeros(2 ** M)
        for i in range(len(H["arm_s"])):
            c = codes(H, i, M); y = H["zone"][i][:, :, :, 0].sum(axis=2)
            np.add.at(num, c.ravel(), y.ravel()); np.add.at(den, c.ravel(), 1.0)
        parts.append((num, den))
    N, D = sum(p[0] for p in parts), sum(p[1] for p in parts)
    return [(N - n) / np.where(D - d > 0, D - d, np.nan) for n, d in parts]


print("Second-stage contrast 1 (H7 histories, window (100, 800]), per cent of the far arms' mean; 95% t interval over 12 histories\n")
print("| Table of own-sequence means | Predicted from sequences alone | Adjusted contrast (observed minus predicted) | sd over histories | Bonferroni interval | sign-flip p |")
print("| --- | --- | --- | --- | --- | --- |")
raw = None
for label, maker in (("fitted on H3, 6 intervals (the stated rule)", lambda: ([fit(conds["H3"], 6)[0]] * 12, 6)),
                     ("fitted on H3, 8 intervals", lambda: ([fit(conds["H3"], 8)[0]] * 12, 8)),
                     ("fitted on H3, 4 intervals", lambda: ([fit(conds["H3"], 4)[0]] * 12, 4)),
                     ("fitted on H1, 6 intervals", lambda: ([fit(conds["H1"], 6)[0]] * 12, 6)),
                     ("fitted on H3 and H1, 6 intervals", lambda: ([fit(conds["H3"] + conds["H1"], 6)[0]] * 12, 6)),
                     ("fitted on the other eleven H7 histories, 6 intervals", lambda: (loo_tables(h7, 6), 6)),
                     ("fitted on the far arms only of H3 (+3, -3, +5), 6 intervals", lambda: ([fit([{**H, **{k: H[k][np.abs(H["arm_s"]) >= 3] for k in ("arm_s", "zone", "levels", "levels_before")}} for H in conds["H3"]], 6)[0]] * 12, 6))):
    tabs, M = maker()
    o, p = k1(h7, tabs, M); raw = o; a = o - p
    pf = np.mean(np.abs((SIGNS * a).mean(axis=1)) >= abs(a.mean()) - 1e-12)
    print(f"| {label} | {rv.fmt(p)} | {rv.fmt(a)} | {a.std(ddof=1):.2f} | {rv.fmt(a, 1 - 0.05 / 3)} | {pf:.4f} |")
    if "stated rule" in label:
        keep = (o, p, a)
o, p, a = keep
print(f"\nRaw contrast: {rv.fmt(o)}, sd {o.std(ddof=1):.2f}.")
print("Per history (raw | predicted | adjusted): " + "; ".join(f"h{h}: {o[h]:+.1f} | {p[h]:+.1f} | {a[h]:+.1f}" for h in range(12)))
print(f"Without the history with the largest raw value (h{int(np.argmax(o))}): raw {rv.fmt(np.delete(o, np.argmax(o)))}; adjusted {rv.fmt(np.delete(a, np.argmax(o)))}. Median raw {np.median(o):+.2f}, adjusted {np.median(a):+.2f}.")
print("\nHistories needed for a 95% half-width of 1% / for 80% power against a true 1%:")
for name, sd in (("raw contrast, as registered", o.std(ddof=1)), ("adjusted contrast", a.std(ddof=1))):
    n1 = next(k for k in range(3, 5000) if stats.t.ppf(0.975, k - 1) * sd / np.sqrt(k) <= 1.0)
    n2 = next(k for k in range(3, 5000) if 1 - stats.nct.cdf(stats.t.ppf(0.975, k - 1), k - 1, 1.0 / (sd / np.sqrt(k))) >= 0.8)
    print(f"  {name}: sd {sd:.2f}%; {n1} / {n2}")
print("\nBy window (adjusted with the stated table):")
tabs = [fit(conds["H3"], 6)[0]] * 12
for lab, b0, b1 in (("(0, 100]", 0, 1), ("(100, 200]", 1, 2), ("(0, 200]", 0, 2), ("(200, 400]", 2, 4), ("(400, 800]", 4, 8), ("(100, 800]", 1, 8)):
    o2, p2 = k1(h7, tabs, 6, b0, b1)
    print(f"  {lab:11s} raw {rv.fmt(o2)}   adjusted {rv.fmt(o2 - p2)}   sd {np.std(o2 - p2, ddof=1):.2f}")
# the calibrations of the second stage, adjusted the same way: do the zeros stay zero?
print("\nSecond-stage calibrations adjusted the same way (the zeros of the adjusted contrast):")
for name, plus, minus in (("arm +1 minus arm -1", 1, -1), ("arm +3 minus arm -3", 3, -3), ("arm +3 minus arm +7", 3, 7)):
    O = {s: np.array([np.mean([observed(H, i) for i in rv.arm_idx(H, s)]) for H in h7]) for s in (plus, minus, 3, -3)}
    P = {s: np.array([np.mean([predict(H, i, tabs[0], 6) for i in rv.arm_idx(H, s)]) for H in h7]) for s in (plus, minus)}
    ref = 0.5 * (O[3] + O[-3]); oo = 100 * (O[plus] - O[minus]) / ref; pp = 100 * (P[plus] - P[minus]) / ref
    print(f"  {name}: raw {rv.fmt(oo)}; adjusted {rv.fmt(oo - pp)}")
