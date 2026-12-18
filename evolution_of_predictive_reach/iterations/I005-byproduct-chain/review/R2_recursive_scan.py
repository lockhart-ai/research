"""R2. Is "two or three numbers are nearly sufficient for a recursive reader" general, or
particular to a = 0.5, e = 0.3, r0 = 0.9?  Uses the theorist's own optimiser
(checks/chain.py, recursive_mse) on a grid of feed autocorrelation and carry-over, at
positions 4 and 6.  Reported two ways: error relative to the full own record's error (the
report's measure) and the share of the full own record's FORECAST VARIANCE (the valued
quantity).  The optimiser gives upper bounds on the least error, as the theorist says.
It could show the report's figures (1.135 at m = 2, 1.0005 at m = 3, position 4) to be typical
or not."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'checks'))
import numpy as np
from chain import Chain, levinson, recursive_mse
print("   a     e    r0    c0   j |  m=2: error ratio  [window]   value share |  m=3: error ratio  [window]   value share | residual/variance, full record")
for a in (0.0, 0.5, 0.9):
    for (e, r0) in ((0.7, 0.9), (0.3, 0.9), (0.1, 0.95)):
        for j in (4, 6):
            ch = Chain(j, a=a, e=e, r0=r0, kappa=0.5)
            c = ch.cvec('u', j); mse, pac, phis = levinson(ch.acov(c, 300))
            out = []
            for m in (2, 3):
                rm = recursive_mse(ch, c, m, phi_start=phis[m - 1], restarts=3, seed=100 * j + m)
                out.append(f"{rm/mse[-1]:12.4f} [{mse[m]/mse[-1]:10.3f}]   {(mse[0]-rm)/(mse[0]-mse[-1]):.6f}")
            print(f"  {a:.1f}  {e:.1f}  {r0:.2f}  {r0*(1-e):.3f}  {j} |  " + " |  ".join(out) + f" | {mse[-1]/mse[0]:.2e}", flush=True)
