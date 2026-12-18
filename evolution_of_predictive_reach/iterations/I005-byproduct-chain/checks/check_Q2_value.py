"""I005 question 2: what a forecast is worth at position j as the supply shrinks (baseline chain).

Valued quantity (I003 Result 4, assumption 10): forecast variance, Var(uhat) = Var(u) - MSE.
What could have contradicted the theory note:
 (a) the closed form for relative variance cv_j^2 (white feed) and its j^(-1/2) law: a geometric
     fall, or a different coefficient, would show up as a ratio drifting from 1;
 (b) the case with no added state (r0 = 0).  An identity (the stage is a pure gain), so it tests
     the code only (review, Measurement);
 (c) the deepest-symbol formula  dV_j(j+1) = sigma_j^2 a^2 c0^(2j) / (1 - a^2 c0^(2j));
 (d) the claim that one or two symbols carry nearly all of the value at every position while
     information keeps rising with memory: a position where symbols 3.. carried a large share
     of forecast variance would contradict it.  Varied: the feed's correlation a, carry-over,
     and the commitment lead (1, 3, 6 steps), which assumption 4 of I003 fixed at one.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from math import comb, pi, sqrt
from chain import Chain, levinson
np.set_printoptions(linewidth=160, precision=5, suppress=True)

def cv2_closed(j, c, s2rel=1.0):
    """White feed (a=0): Var(u^j)/Ubar_j^2 = s2rel (1-c^2)(1+c)^(-2j) sum_k C(j-1,k)^2 c^(2k)."""
    return s2rel * (1 - c * c) * (1 + c) ** (-2 * j) * sum(comb(j - 1, k) ** 2 * c ** (2 * k) for k in range(j))

print("== (a) relative variance of stock j, white feed: closed form against the state space, and the j^(-1/2) law")
worst = 0.0
for e, r0 in [(0.3, 0.9), (0.1, 0.95), (0.6, 0.5), (0.2, 0.3)]:
    J = 40
    ch = Chain(J, a=0.0, e=e, r0=r0, kappa=0.9)
    c0 = r0 * (1 - e); F, U = ch.means()
    num = np.array([ch.acov(ch.cvec('u', j), 0)[0] / U[j-1] ** 2 for j in range(1, J + 1)])
    clo = np.array([cv2_closed(j, c0) for j in range(1, J + 1)])
    asy = np.array([(1 - c0) / (2 * sqrt(pi * c0 * (j - 1))) if j > 1 else np.nan for j in range(1, J + 1)])
    worst = max(worst, np.max(np.abs(num / clo - 1)))
    print(f"  c0={c0:.3f}: cv^2 at j=1,2,5,10,20,40: {num[[0,1,4,9,19,39]]}; closed/asymptote at j=10,20,40: {(clo/asy)[[9,19,39]]}")
print(f"  largest relative error closed form vs state space: {worst:.2e}")
print("  log-log slope of cv^2 against j between j=20 and j=40 (theory -1/2; geometric decay would give a slope growing with j):")
for a in (0.0, 0.5, 0.9):
    ch = Chain(40, a=a, kappa=0.9); F, U = ch.means()
    v = np.array([ch.acov(ch.cvec('u', j), 0)[0] / U[j-1] ** 2 for j in range(1, 41)])
    print(f"   a={a}: slope {np.log(v[39]/v[19])/np.log(2):+.3f};  cv_j^2/cv_1^2 at j=2,4,8,16: {v[[1,3,7,15]]/v[0]}")

print("\n== (b) control: no carry-over, instantaneous conversion (no state added)")
ch = Chain(8, r0=0.0); F, U = ch.means()
v = np.array([ch.acov(ch.cvec('u', j), 0)[0] / U[j-1] ** 2 for j in range(1, 9)])
print(f"  cv_j^2/cv_1^2, j=1..8: {v/v[0]}   (must be 1: nothing is averaged)")

print("\n== (c) value of the deepest symbol: dV_j(j+1) against sigma_j^2 a^2 c0^(2j)/(1-a^2 c0^(2j))")
ch = Chain(7); a, c0, ke = 0.5, 0.63, 0.15
for j in range(1, 8):
    mse, pac, _ = levinson(ch.acov(ch.cvec('u', j), j + 2))
    th = ke ** (2 * (j - 1)) * a * a * c0 ** (2 * j) / (1 - a * a * c0 ** (2 * j))
    print(f"   j={j}: computed {mse[j]-mse[j+1]:.6e}   formula {th:.6e}")

print("\n== (d) forecast variance by memory, per unit of squared mean stock (x 1e4; feed innovation sd = 10% of mean feed)")
s2 = 0.01
for label, kw in [("a=0.5, c0=0.63", dict()), ("a=0.9, c0=0.63", dict(a=0.9)), ("a=0.5, c0=0.27 (e=0.7)", dict(e=0.7)),
                  ("a=0.0, c0=0.63", dict(a=0.0))]:
    ch = Chain(6, s2=s2, **kw); F, U = ch.means()
    print(f"  {label}")
    print("    j : cv^2      k=1       k=2       k=3       k=4     all own   upstream | gain of symbol k as share of all own: k=2, 3, 4 | mean flux")
    for j in range(1, 7):
        c = ch.cvec('u', j); mse, pac, _ = levinson(ch.acov(c, 300))
        V = (mse[0] - mse) / U[j-1] ** 2 * 1e4
        up = (mse[0] - ch.var_avail(c)) / U[j-1] ** 2 * 1e4
        sh = (mse[1:4] - mse[2:5]) / (mse[0] - mse[-1])
        print(f"    {j} : {mse[0]/U[j-1]**2*1e4:8.4f} {V[1]:9.4f} {V[2]:9.4f} {V[3]:9.4f} {V[4]:9.4f} {V[-1]:9.4f} {up:9.4f} |"
              f" {sh[0]:.2e} {sh[1]:.2e} {sh[2]:.2e} | {F[j-1]:.3e}")

print("\n== (d') the same with a longer commitment lead: share of own-record forecast variance captured by k symbols")
def mse_lead(gam, k, lead):
    G = np.array([[gam[abs(i - m)] for m in range(k)] for i in range(k)])
    r = np.array([gam[lead + i] for i in range(k)])
    return gam[0] - r @ np.linalg.lstsq(G, r, rcond=1e-13)[0]
ch = Chain(6, s2=s2)
for lead in (1, 3, 6):
    print(f"  lead {lead} steps:   j : forecast variance/total     k=1     k=2     k=3     k=4   (shares of the k=40 value) | upstream reader, present values of whole chain")
    for j in (1, 2, 4, 6):
        c = ch.cvec('u', j); gam = ch.acov(c, 60)
        full = gam[0] - mse_lead(gam, 40, lead)
        sh = [(gam[0] - mse_lead(gam, k, lead)) / full for k in (1, 2, 3, 4)]
        # upstream reader: all present stocks and the feed -> whole state; variance of lead-step forecast from full state
        Ml = np.linalg.matrix_power(ch.M, lead); vfull = c @ Ml @ ch.S @ Ml.T @ c
        print(f"                   {j} : {full/gam[0]:8.4f}                 " + " ".join(f"{x:7.4f}" for x in sh) + f"   | {vfull/gam[0]:.4f}")

print("\n== (e) added after review: scan of the one- and two-symbol shares at one-step lead (the reviewer's grid, R1 part a)")
sh1, sh2 = [], []
for aa in (0.0, 0.2, 0.5, 0.8, 0.95):
    for ee in (0.1, 0.3, 0.5, 0.7, 0.9):
        for rr in (0.3, 0.6, 0.9, 0.99):
            chs = Chain(8, a=aa, e=ee, r0=rr)
            for j in range(1, 9):
                mse, pac, _ = levinson(chs.acov(chs.cvec('u', j), 60))
                full = mse[0] - mse[-1]
                sh1.append((mse[0] - mse[1]) / full); sh2.append((mse[0] - mse[2]) / full)
sh1, sh2 = np.array(sh1), np.array(sh2)
print(f"  {len(sh1)} cases: one-symbol share min {sh1.min():.3f}, 5th percentile {np.percentile(sh1,5):.3f}, median {np.median(sh1):.3f};"
      f" below 0.95 in {np.mean(sh1<0.95)*100:.0f}% of cases, below 0.90 in {np.mean(sh1<0.90)*100:.0f}%;  two-symbol share min {sh2.min():.3f}")
print("  (the report's first version quoted 0.947 to 0.978 from one parameter set; this scan could, and does, go below it)")
