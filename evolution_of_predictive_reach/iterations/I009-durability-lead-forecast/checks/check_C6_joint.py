"""C6. Joint runs: do a durable no-forecast design and a faster forecasting design in
fact persist together, and is the forecast what does it?

Mutual invasibility (C3) is a statement about rare designs. Here both designs act on the
stock from comparable starting amounts for 80,000 time units. Five cases (law L2), each
in three variants that differ only in the fast member's rule: forecasting at strength 4
(F4), no forecast (N), and the matched removal of F4 (F4': same rule, independent feed).

WHAT WOULD CONTRADICT the claim "grading by lead persists only because the fast member
holds a signal": (i) in cases 1 to 4 the fast member's share of total uptake capacity in
the last quarter is below 1 per cent with F4, or it is still falling by more than a
factor of two between the third and fourth quarters (not persisting); (ii) the fast member
persists equally as N or as F4' (the signal is not what does it); (iii) in case 5, where
the gap in break-even stock (16 per cent) exceeds what the signal adds, the fast member
persists anyway.

Run: python3 check_C6_joint.py > out_C6_joint.txt     (about 1 minute)
"""
import time
import numpy as np
from common import *

RHO_ = 5.0
S1 = supply("S1", tau=100.0); S2 = supply("S2"); S3 = supply("S3", d=0.4)
CASES = [  # name, supply, beta, leak, sigma, fast size index, slow size index
    ("1: S1 tau=100, beta 1/3, leak fixed 0.01, sigma 0.3; fast T=5, slow T=80", S1, 1 / 3, ("fixed", 0.01), 0.3, 0, 4),
    ("2: S1 tau=100, beta 1/3, leak fixed 0.01, sigma 0.6; fast T=10, slow T=80", S1, 1 / 3, ("fixed", 0.01), 0.6, 1, 4),
    ("3: S2 (3,100), beta 1/3, leak eps 0.1, sigma 0.6; fast T=10, slow T=160", S2, 1 / 3, ("eps", 0.1), 0.6, 1, 5),
    ("4: S3 d=0.4, beta 1/3, leak eps 0.1, sigma 0.6; fast T=10, slow T=160", S3, 1 / 3, ("eps", 0.1), 0.6, 1, 5),
    ("5: S1 tau=100, beta 0.25, leak eps 0.1, sigma 0.6; fast T=40, slow T=80 (gap 16 per cent)", S1, 0.25, ("eps", 0.1), 0.6, 3, 4),
]
lam_s = loss_rate("L2", SIZES3)
P, W, n = len(CASES), 3, 4            # slots: fast F4, fast N, fast F4', slow N
sig = np.array([2, 0, 2, 0]); g = np.array([4.0, 0.0, 4.0, 0.0]); abl = np.array([False, False, True, False])
lam = np.empty((P, W, n)); phi = np.empty_like(lam); delta = np.empty_like(lam); sigma = np.empty((P, W)); cpl = np.zeros((P, W, n))
lam_sig = np.empty((P, n))
for p, (name, sup, beta, leak, sg, jf, js) in enumerate(CASES):
    idx = np.array([jf, jf, jf, js])
    lam[p] = lam_s[idx]; phi[p] = uptake_coeff(SIZES3, beta)[idx]
    delta[p] = leak[1] if leak[0] == "fixed" else leak[1] * lam_s[idx]
    sigma[p] = sg; lam_sig[p] = lam_s[idx]
    for v in range(3):
        cpl[p, v, v] = 1.0; cpl[p, v, 3] = 1.0
t0 = time.time()
B = Batch([c[1] for c in CASES], lam, phi, delta, g, sig, abl, lam_sig, cpl, sigma, h=0.5, seed=9601, rho=RHO_)
B.step(int(2000 / 0.5), stats=False)
quarters = []
for q in range(4):
    B.reset_stats()
    B.step(int(20_000 / 0.5))
    quarters.append(((B.phi * B.sK / B.nst) * B.cpl, B.stock_stats()[0].copy(), B.budget()))
print(f"C6 joint runs, law L2, rho = {RHO_}; 2,000 time units discarded, then four quarters of 20,000; {time.time() - t0:.0f} s; seed 9601")
print(f"largest mass-budget residual over the quarters: {max(max(q[2]) for q in quarters):.1e}")
print("fast member's share of total uptake capacity (phi K) by quarter, and the mean stock in the last quarter")
for p, c in enumerate(CASES):
    print(f"   case {c[0]}")
    for v, nm in enumerate(("fast member forecasts (F4)     ", "fast member has no forecast (N)", "fast member, matched removal   ")):
        sh = [q[0][p, v, v] / (q[0][p, v, v] + q[0][p, v, 3]) for q in quarters]
        print(f"      {nm}: " + "  ".join(f"{x:.4f}" for x in sh) + f"   mean stock {quarters[3][1][p, v]:.3f}")
