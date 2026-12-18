"""I008, post hoc (written after the second stage's contrasts were read; nothing here was registered).

Usage: posthoc.py <runs/out> <analysis/out_stage2>

1. The edge asymmetry of each arm by time bin: (low-x edge minus high-x edge) of the ring's pulse count, per cent of
   the mean edge count of that arm and bin. Shows how fast the asymmetry builds from histories without it (H7) and
   how fast it turns round when the jump is reversed in histories that have it (H1).
2. Whole-ring pulse count of every arm by time bin, per cent of the mean over the arms of that fork: the course of
   "continuing against reversing" in H1.
Added after the review: 3. returns to earlier levels by ring arithmetic; 4. the scatter between two arms of one
history; 5. the first stage's third calibration against the pattern's runs of three equal levels.
"""
import glob
import os
import sys

import numpy as np
from scipy import stats

rundir, outdir = sys.argv[1], sys.argv[2]


def load(c):
    return [dict(np.load(p)) for p in sorted(glob.glob(os.path.join(rundir, f"{c}_h*.npz")), key=lambda p: int(p.split("_h")[-1][:-4]))]


def ci(x):
    x = np.asarray(x, float); m = x.mean(); h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return f"{m:+.1f} [{m - h:+.1f}, {m + h:+.1f}]"


L = ["# I008 post hoc tables (analysis/posthoc.py). Not registered; unadjusted.\n"]
for c in ("H7", "H1"):
    hs = load(c)
    arms = sorted(set(int(s) for s in hs[0]["arm_s"]), key=lambda s: (abs(s), -s))
    nb = hs[0]["zone"].shape[1]
    L.append(f"## {c}: edge asymmetry, low-x edge minus high-x edge, per cent of the arm's mean edge count; 95% interval over {len(hs)} histories\n")
    L.append("| Bin | " + " | ".join(f"arm {s:+d}" for s in arms) + " |")
    L.append("| --- |" + " --- |" * len(arms))
    for b in range(nb):
        row = []
        for s in arms:
            v = []
            for H in hs:
                i = np.flatnonzero(H["arm_s"] == s)
                lo = H["zone"][i][:, b, :, 0, 0].sum(axis=1).mean(); hi = H["zone"][i][:, b, :, 2, 0].sum(axis=1).mean()
                v.append(100 * (lo - hi) / (0.5 * (lo + hi)))
            row.append(ci(v))
        L.append(f"| ({b * 100}, {(b + 1) * 100}] | " + " | ".join(row) + " |")
    L.append("")
    L.append(f"## {c}: whole-ring pulse count by arm, per cent difference from the mean over the five arms\n")
    L.append("| Bin | " + " | ".join(f"arm {s:+d}" for s in arms) + " | mean count |")
    L.append("| --- |" + " --- |" * (len(arms) + 1))
    t = hs[0]["t"]
    for b in range(nb):
        sel = (t > b * 100 + 1e-9) & (t <= (b + 1) * 100 + 1e-9)
        per = {s: np.array([H["n"][np.flatnonzero(H["arm_s"] == s)][:, sel].mean() for H in hs]) for s in arms}
        mean = np.mean([per[s] for s in arms], axis=0)
        L.append(f"| ({b * 100}, {(b + 1) * 100}] | " + " | ".join(ci(100 * (per[s] - mean) / mean) for s in arms) + f" | {mean.mean():.1f} |")
    L.append("")
# ---- added after the review ------------------------------------------------------------------------------------
# 3. Returns to levels held before the fork, by ring arithmetic. In interval i after the fork (i = 1 the first) arm s
#    gives region j the level that region j - s i held in the last interval before the fork. Under a base jump b the
#    region itself held, m intervals before that one, the level then at j + b m. So the arm returns a region to a level
#    it held when -s i = b m (mod 32). The gap is the time from the end of the earlier holding to the start of the new.
NREG = 32
L.append("## Returns to levels held before the fork (ring arithmetic; added after the review)\n")
L.append("Interval after the fork in which the arm gives every region a level it held before, with the time since that holding ended; earlier holdings up to 12 intervals back. Between arms the law of the feed at a point is the same only after the fork; across it, it is not.\n")
L.append("| Histories under | Arm | Returns (interval after the fork: time units since the level was held) |")
L.append("| --- | --- | --- |")
for c, base, arms in (("H3", 3, (1, -1, 3, -3, 5)), ("H1", 1, (1, -1, 3, -3, 5)), ("H7", 7, (1, -1, 3, -3, 7))):
    for s in arms:
        hits = []
        for i in range(1, 9):
            for m in range(1, 13):
                if (-s * i - base * m) % NREG == 0:
                    hits.append(f"{i}: {(m - 1) * 100 + (i - 1) * 100 + 100}")
        L.append(f"| {base:+d} ({c}) | {s:+d} | {'; '.join(hits) if hits else 'none'} |")
L.append("")

# 4. Scatter between two arms of one history: standard deviation over histories of the difference in whole-ring pulse
#    count over (100, 800], per cent of the mean of the two arms.
L.append("## Scatter between two arms of one history (added after the review)\n")
L.append("Standard deviation over the 12 histories of the difference in whole-ring pulse count over (100, 800], per cent of the two arms' mean; forks averaged first.\n")
L.append("| Histories | Arms | Mean difference | Standard deviation |")
L.append("| --- | --- | --- | --- |")


def armwin(H, s):
    t = H["t"]; sel = (t > 100 + 1e-9) & (t <= 800 + 1e-9)
    return np.mean([H["n"][i][sel].mean() for i in np.flatnonzero(H["arm_s"] == s)])


for c, pairs in (("H3", ((1, -1), (3, -3), (3, 5), (1, 3))), ("H7", ((1, -1), (3, -3), (3, 7), (1, 3))), ("H1", ((1, -1), (3, -3), (3, 5)))):
    hs = load(c)
    for a_, b_ in pairs:
        d = np.array([100 * (armwin(H, a_) - armwin(H, b_)) / (0.5 * (armwin(H, a_) + armwin(H, b_))) for H in hs])
        L.append(f"| {c} | {a_:+d} minus {b_:+d} | {d.mean():+.2f} | {d.std(ddof=1):.2f} |")
L.append("")

# 5. The first stage's third calibration against the pattern's runs of three equal levels. Within an arm the number of
#    regions whose level is the same in three consecutive intervals is fixed by the pair counts (8 of 32, high and low
#    together) for every jump in the balanced set; how the 8 divide between high and low is not fixed.
hs = load("H3")
c3 = np.array([100 * (armwin(H, 3) - armwin(H, 5)) / (0.5 * (armwin(H, 3) + armwin(H, -3))) for H in hs])


def triples(g, s, val):
    return int(((g == val) & (np.roll(g, s) == val) & (np.roll(g, 2 * s) == val)).sum())


hi3 = np.array([triples(H["pattern"], 3, 1) for H in hs]); lo3 = np.array([triples(H["pattern"], 3, 0) for H in hs])
hi5 = np.array([triples(H["pattern"], 5, 1) for H in hs]); lo5 = np.array([triples(H["pattern"], 5, 0) for H in hs])
x = (hi3 - hi5).astype(float)
sl = stats.linregress(x, c3)
L.append("## First-stage calibration 3 and the pattern's runs of three equal levels (added after the review)\n")
L.append(f"Runs of three high levels under a jump of 3: {hi3.tolist()}; of three low: {lo3.tolist()} (sum {sorted(set((hi3 + lo3).tolist()))}).")
L.append(f"Under a jump of 5: high {hi5.tolist()}; low {lo5.tolist()} (sum {sorted(set((hi5 + lo5).tolist()))}).")
L.append(f"Regression of calibration 3 (arm +3 minus arm +5, per cent) on the difference in the number of high runs of three between the two jumps: "
         f"slope {sl.slope:+.2f}% per run (se {sl.stderr:.2f}), r = {sl.rvalue:+.2f}, share of variance {sl.rvalue ** 2:.2f}.")
L.append("")
with open(os.path.join(outdir, "posthoc.md"), "w") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))
