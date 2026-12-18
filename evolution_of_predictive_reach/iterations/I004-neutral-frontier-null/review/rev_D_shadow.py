"""Reviewer check D. The shadow-trait rank test (report, route A).
Reviewer's own individual-based simulator. S = 19 shadows; reject when F of
the real trait exceeds F of every shadow (nominal size 0.05).

D1  size under null (a), many replicates, parameters not used by the theorist
D2  size with steps of 1 and 2 and unequal rates (shadows use the same rule)
D3  size when another heritable trait is under selection (hitch-hiking)
D4  capacity gives no bearer any advantage but changes what everyone meets:
    the chance that a time step is a generation rises (D4a) or falls (D4b)
    with the population's mean capacity. Is the 'null' rejected?
D5  power, new seed, and at a second N with the same N mu, N s, t / N
Seed 4004.
"""
import sys
import numpy as np
from math import sqrt
from revlib import ibm

rng = np.random.default_rng(4004)
out = []
def say(s):
    print(s, flush=True); out.append(s)

def rej(res, t):
    F = res[t]['F']
    r = (F[:, 0] > F[:, 1:].max(1)).mean()
    ties = (F[:, 0] == F[:, 1:].max(1)).mean()
    rank_mid = ((F[:, 1:] < F[:, :1]).sum(1) + 0.5 * (F[:, 1:] == F[:, :1]).sum(1)).mean()
    return r, ties, rank_mid, F[:, 0].mean(), F[:, 1:].mean()

def line(name, res, times, R):
    s = f"{name}: "
    for t in times:
        r, ties, rk, fr, fs = rej(res, t)
        s += f"t={t}: reject {r:.4f} (s.e. {sqrt(max(r*(1-r),1e-9)/R):.4f}), tie with best shadow {ties:.3f}, mean rank of real among 19 shadows {rk:.2f} (null 9.5), F real {fr:.2f}, shadows {fs:.2f};  "
    say(s)

S = 19
which = sys.argv[1] if len(sys.argv) > 1 else "all"
if which in ("all", "size"):
    R = 3000
    say(f"-- sizes (R={R} runs each; exact null value at most 0.05)")
    line("D1 null (a) N=50 mu=0.3 w=10 k=5", ibm(50, 500, R, rng, {1: .15, -1: .15}, [250, 500], S=S), [250, 500], R)
    line("D1 null (a) N=60 mu=0.05 w=30 k=2", ibm(60, 600, R, rng, {1: .025, -1: .025}, [300, 600], S=S, w=30, k=2), [300, 600], R)
    line("D2 null, steps 1 and 2, up 60% N=50", ibm(50, 400, R, rng, {1: .09, -1: .06, 2: .09, -2: .06}, [200, 400], S=S), [200, 400], R)
    line("D3 null for capacity, second trait selected (N s2 = 5, mu2 = 0.1) N=50 mu=0.3",
         ibm(50, 500, R, rng, {1: .15, -1: .15}, [250, 500], S=S, sel2=0.1, mu2=0.1), [250, 500], R)
if which in ("all", "tempo"):
    R = 2000
    say(f"-- D4: no individual advantage; the chance that a step is a generation depends on mean capacity (R={R})")
    line("D4a generation chance min(1, 0.1 + 0.04 mean) N=50 mu=0.3",
         ibm(50, 1500, R, rng, {1: .15, -1: .15}, [500, 1500], S=S, tempo=lambda m: np.minimum(1.0, 0.1 + 0.04 * m)), [500, 1500], R)
    line("D4b generation chance 1 / (1 + 0.2 mean) N=50 mu=0.3",
         ibm(50, 1500, R, rng, {1: .15, -1: .15}, [500, 1500], S=S, tempo=lambda m: 1.0 / (1.0 + 0.2 * m)), [500, 1500], R)
    line("D4c control, generation chance 0.5 throughout",
         ibm(50, 1500, R, rng, {1: .15, -1: .15}, [500, 1500], S=S, tempo=lambda m: 0.5 + 0 * m), [500, 1500], R)
if which in ("all", "power"):
    say("-- D5 power (report: 0.81, 0.95 at 10 N, 20 N for N mu = 0.1, N s = 5; 0.16, 0.21 for N s = 1; 0.95 at 5 N for N mu = 10, N s = 1)")
    R = 300
    line("N=100 mu=0.001 N s=5", ibm(100, 2000, R, rng, {1: .0005, -1: .0005}, [1000, 2000], sel=0.05, S=S), [1000, 2000], R)
    line("N=100 mu=0.001 N s=1", ibm(100, 2000, R, rng, {1: .0005, -1: .0005}, [1000, 2000], sel=0.01, S=S), [1000, 2000], R)
    line("N=100 mu=0.1 N s=1", ibm(100, 500, R, rng, {1: .05, -1: .05}, [500], sel=0.01, S=S), [500], R)
    R = 150
    line("N=300 mu=1/3000 N s=5 (same N mu, N s, t/N)", ibm(300, 6000, R, rng, {1: 1 / 6000, -1: 1 / 6000}, [3000, 6000], sel=5 / 300, S=S), [3000, 6000], R)
    line("N=30 mu=1/300 N s=5 (same N mu, N s, t/N)", ibm(30, 600, 600, rng, {1: 1 / 600, -1: 1 / 600}, [300, 600], sel=5 / 30, S=S), [300, 600], 600)
open(f"out/rev_D_{which}.txt", "w").write("\n".join(out) + "\n")
