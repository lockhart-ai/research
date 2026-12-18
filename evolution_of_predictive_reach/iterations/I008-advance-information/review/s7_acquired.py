"""I008 review S7 (continued; added after prestated.md): do fields that grew up under the announcement (H1)
gain more from its continuation than fields that never had it (H7) gain from its first appearance?
Both adjusted for own sequences (table fitted on another condition, six intervals). Per cent of the reference arms' mean."""
import numpy as np
import rv
from s4_sequences import fit, predict, observed
C = {c: rv.load(c) for c in ("H3", "H1", "H7")}
t7, t3 = fit(C["H7"], 6)[0], fit(C["H3"], 6)[0]
print("window | H1: arm +1 minus mean of arms +3, +5 | H7: arms +1, -1 minus arms +3, -3 | H1 minus H7 (Welch se)")
for lab, b0, b1 in (("(0, 100]", 0, 1), ("(0, 200]", 0, 2), ("(100, 800]", 1, 8)):
    O = {s: rv.per_hist(C["H1"], s, lambda H, i: observed(H, i, b0, b1)) for s in (1, 3, 5)}
    P = {s: rv.per_hist(C["H1"], s, lambda H, i: predict(H, i, t7, 6, b0, b1)) for s in (1, 3, 5)}
    ref = (O[1] + O[3] + O[5]) / 3
    a = 100 * ((O[1] - 0.5 * (O[3] + O[5])) - (P[1] - 0.5 * (P[3] + P[5]))) / ref
    O = {s: rv.per_hist(C["H7"], s, lambda H, i: observed(H, i, b0, b1)) for s in (1, -1, 3, -3)}
    P = {s: rv.per_hist(C["H7"], s, lambda H, i: predict(H, i, t3, 6, b0, b1)) for s in (1, -1, 3, -3)}
    ref = 0.5 * (O[3] + O[-3])
    b = 100 * ((0.5 * (O[1] + O[-1]) - ref) - (0.5 * (P[1] + P[-1]) - 0.5 * (P[3] + P[-3]))) / ref
    print(f"{lab:11s} | {rv.fmt(a)} | {rv.fmt(b)} | {a.mean() - b.mean():+.2f} ({np.sqrt(a.var(ddof=1) / 12 + b.var(ddof=1) / 12):.2f})")
# scale: what fields fully matched to the coming levels are worth (displacement by one region), same histories, (0, 200]
hn = C["H1"]
g = []
for H in hn:
    t = H["t"]; sel = (t > 1e-9) & (t <= 200 + 1e-9); td = H["disp_t"]; seld = (td > 1e-9) & (td <= 200 + 1e-9)
    un = {float(H["arm_tfork"][k]): H["n"][k][sel].mean() for k in rv.arm_idx(H, 1)}
    idx = np.flatnonzero(H["disp_d"] == 125)
    g.append(100 * np.mean([H["disp_n"][k][seld].mean() - un[float(H["disp_tfork"][k])] for k in idx]) / np.mean(list(un.values())))
print(f"\nScale: fields displaced by one whole region (matched to the levels that come into force), (0, 200], H1: {rv.fmt(np.array(g))} per cent of the untouched arm")
