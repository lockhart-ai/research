"""Reviewer check D2. The one power figure that did not reproduce closely in
check D: shadow rank test at N = 100, mu = 0.1 (N mu = 10), N s = 1, t = 5 N.
Report 0.95 (200 runs); check D gave 0.88 (300 runs). Here 1,000 runs with a
new seed (4014), and the theorist's own function with a new seed (500 runs).
"""
import sys, numpy as np
from revlib import ibm
out = []
rng = np.random.default_rng(4014)
res = ibm(100, 500, 1000, rng, {1: .05, -1: .05}, [500], sel=0.01, S=19)
F = res[500]['F']; r = (F[:, 0] > F[:, 1:].max(1)).mean()
out.append(f"reviewer's simulator, 1000 runs: reject {r:.3f} (s.e. {np.sqrt(r*(1-r)/1000):.3f})")
sys.path.insert(0, "../checks")
import importlib.util, types
src = open("../checks/check8_shadow.py").read().split("R, S = 200, 19")[0]   # the run() function only
mod = types.ModuleType("c8"); exec(src.replace("rng = np.random.default_rng(1008)", "rng = np.random.default_rng(4015)"), mod.__dict__)
res2 = mod.run(100, 0.1, 0.01, [500], 500, 19)
F2 = res2[500]; r2 = (F2[:, 0] > F2[:, 1:].max(1)).mean()
out.append(f"theorist's run() from check8_shadow.py, seed 4015, 500 runs: reject {r2:.3f} (s.e. {np.sqrt(r2*(1-r2)/500):.3f})")
print("\n".join(out)); open("out/rev_D2.txt", "w").write("\n".join(out) + "\n")
