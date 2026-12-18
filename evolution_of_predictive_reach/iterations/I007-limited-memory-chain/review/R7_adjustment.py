"""R7 (reviewer).  Self-consistency (brief, constraint 2).  The report says plain adjustment of
the forecasters' weights diverges in 13 per cent of stages at g = 1 and 51 per cent at
g = 1/theta, and that results are given where the adjustment settled.  "Plain adjustment" there
is BATCH REPLACEMENT (the weights are replaced by the new regression each round), which converges
iff every eigenvalue of the adjustment map's Jacobian has modulus below 1.  A consumer that adjusts
slowly and continually (dw/dt = R(w) - w) converges iff every eigenvalue has REAL PART below 1,
a weaker condition.  For window forecasters, linear model, exact:
  for each stage: does a self-consistent state exist; largest modulus; largest real part;
  and for the reference mean: s = c0 g sum(b)/(1 - c0); batch adjustment of the mean diverges
  for s < -1/2, slow continual adjustment only for s <= -1 (where the linear state is lost).
Twelve of the 36 base sets (four at each r0, every a and e), k = 1, 2, 3, 4, 6, 8, positions 1..8, nu = 0.02.
What would show the report's results are biased by conditioning on convergence: a large class of
stages in which the state exists but NO adjustment, however slow, reaches it (real part >= 1).
What would show the failures are a property of the procedure: real part < 1 wherever a state exists.
"""
import sys, time
import numpy as np
import rv
t0 = time.time()
ALL = [(a, e, r0) for a in (0.0, 0.5, 0.9) for e in (0.1, 0.3, 0.5, 0.7) for r0 in (0.5, 0.9, 0.99)]
SETS = [ALL[3 * i + i % 3] for i in range(12)]       # twelve sets, four at each r0, covering every a and e
print("   activity | k | stages with a state (of those reached) | batch replacement diverges (modulus >= 1) | slow adjustment diverges (real part >= 1) | reference mean: s < -1/2 | s <= -1 | chains with no state by position 8 (of 12)")
for glab in ('1', '1/theta'):
    for k in (1, 2, 3, 4, 6, 8):
        n = nb = ns = m1 = m2 = lost = 0
        for (a, e, r0) in SETS:
            g = 1.0 if glab == '1' else 1 / rv.theta_of(e)
            c0 = r0 * (1 - e)
            ch = rv.chain(a, e, r0, ('feats', rv.feat_window(k)), 8, g=g)
            full = True
            for x in ch:
                if not (x['ok'] and x['stable']):
                    full = False; break
                n += 1
                nb += np.max(np.abs(x['eig'])) >= 1; ns += np.max(x['eig'].real) >= 1
                s = c0 * g * x['w'].sum() / (1 - c0); m1 += s < -0.5; m2 += s <= -1
            lost += (not full) or len(ch) < 8
        print(f"   g = {glab:7s} | {k} | {n:3d} | {nb:3d} ({nb/max(n,1):.2f}) | {ns:3d} ({ns/max(n,1):.2f}) | {m1:3d} | {m2:3d} | {lost}", flush=True)
print(f"time {time.time()-t0:.0f} s")
