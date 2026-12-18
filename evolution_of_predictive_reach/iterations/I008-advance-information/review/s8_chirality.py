"""I008 review S8 (added after prestated.md; prompted by the far arms' edge counts, 15.97 on the low-x side
and 16.85 on the high-x side in the second stage): is there a left-right bias in the model or in the
measurement? The dynamics and the zones are mirror-symmetric in law, so for mirror-image protocols the edge
asymmetry A = (low-x edges minus high-x edges) / mean edge count must change sign exactly in expectation.
Mirror pairs available: histories under +3 (H3) against histories under -3 (Hm3, review R4), arm s against arm -s.
Within one condition, arms +s and -s are mirror images only if the history's own direction leaves no trace."""
import os
import numpy as np
import rv


def asym(H, i, b0=1, b1=8):
    lo = H["zone"][i][b0:b1, :, 0, 0].sum(axis=1).mean(); hi = H["zone"][i][b0:b1, :, 2, 0].sum(axis=1).mean()
    return 100 * (lo - hi) / (0.5 * (lo + hi))


C = {c: rv.load(c) for c in ("H3", "H1", "H7")}; C["Hm3"] = rv.load("Hm3", os.path.join(rv.HERE, "out"))
print("Edge asymmetry A, per cent, window (100, 800], mean over forks, 95% t interval over 12 histories\n")
for c, hs in C.items():
    arms = sorted(set(int(s) for s in hs[0]["arm_s"]), key=lambda s: (abs(s), -s))
    print(f"{c}: " + "; ".join(f"arm {s:+d}: {rv.fmt(rv.per_hist(hs, s, asym), nd=1)}" for s in arms))
print("\nMirror test across conditions (must be zero in expectation): A(H3, arm s) + A(Hm3, arm -s); two independent sets of 12 histories, Welch standard error")
for s, lab in ((3, "continuing arms"), (-3, "reversing arms")):
    a, b = rv.per_hist(C["H3"], s, asym), rv.per_hist(C["Hm3"], -s, asym)
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    print(f"  {lab}: A(H3, {s:+d}) = {a.mean():+.1f}, A(Hm3, {-s:+d}) = {b.mean():+.1f}, sum {a.mean() + b.mean():+.1f} (se {se:.1f})")
a = np.concatenate([rv.per_hist(C["H3"], 3, asym) , rv.per_hist(C["H3"], -3, asym)]); b = np.concatenate([rv.per_hist(C["Hm3"], -3, asym), rv.per_hist(C["Hm3"], 3, asym)])
tot = 0.5 * (rv.per_hist(C["H3"], 3, asym) + rv.per_hist(C["H3"], -3, asym)); totm = 0.5 * (rv.per_hist(C["Hm3"], 3, asym) + rv.per_hist(C["Hm3"], -3, asym))
print(f"  both arms pooled: mean A over arms +3 and -3, H3 {rv.fmt(tot, nd=1)}, Hm3 {rv.fmt(totm, nd=1)}; sum {tot.mean() + totm.mean():+.1f} (se {np.sqrt(tot.var(ddof=1) / 12 + totm.var(ddof=1) / 12):.1f})")
print("\nWithin a condition: mean of A over arms +s and -s (zero only if the history's direction leaves no trace in arms that leave it)")
for c, s in (("H7", 1), ("H7", 3), ("H3", 1), ("H3", 3), ("H1", 3)):
    x = 0.5 * (rv.per_hist(C[c], s, asym) + rv.per_hist(C[c], -s, asym))
    print(f"  {c}, arms +{s} and -{s}: {rv.fmt(x, nd=1)}")
print("\nWhole-ring count, mirror test: (arm +3 minus arm -3) in H3 plus the same in Hm3, per cent of the arms' mean, window (100, 800] (zero in expectation):")
f = lambda hs: 100 * (rv.per_hist(hs, 3, rv.win_n) - rv.per_hist(hs, -3, rv.win_n)) / (0.5 * (rv.per_hist(hs, 3, rv.win_n) + rv.per_hist(hs, -3, rv.win_n)))
x, y = f(C["H3"]), f(C["Hm3"])
print(f"  {x.mean():+.2f} + {y.mean():+.2f} = {x.mean() + y.mean():+.2f} (se {np.sqrt(x.var(ddof=1) / 12 + y.var(ddof=1) / 12):.2f})")
