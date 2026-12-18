"""I005 question 3 (linear model): does forecasting by consumers upstream change what there is
to know, and what it is worth, downstream?  Compared against the constant-fraction chain (g = 0).

Upstream consumers are full-information forecasters with activity g (I003 class F).
What could have contradicted the theory note:
 NOTE after review: part (a) is the model's update rule with p = u, so it tests the code and is
 not evidence; and below position 1 (nu = 0) the "forecast" IS the stock, so nothing in (a),
 (b) depends on forecasting as such (see the refuge rule in sim_chain_nonlinear.py).
 (a) Result 3a says stock j+1 obeys  u^{j+1}_{t+1} = c0(1-g) u^{j+1}_t + kappa[e+(1-e)g] u^j_t
     exactly for j >= 2 (nu = 0).  A non-zero residual variance would contradict it.  At g = 1
     this is a pure delay.
 (b) Result 3b: the order of stock j stops growing with j at g = 1 and relative variance grows
     by 1/e_eff^2 per stage, against a fall in the baseline.  Either could fail.
 (c) Result 3c: downstream of forecasters the own-record reader, whatever its memory, is left
     with more than the innovation when the stream is not invertible; the upstream reader is not.
     If own-record error equalled the innovation for all e the "reach beats memory" claim fails.
 (d) value downstream, by reader, g = 0 against g = 1 upstream, per squared mean stock.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from chain import Chain, levinson
np.set_printoptions(linewidth=160, precision=5, suppress=True)

a, e, r0, kap = 0.5, 0.3, 0.9, 0.5
c0 = r0 * (1 - e); e_eff = e / (1 - c0)
print(f"parameters a={a} e={e} r0={r0} kappa={kap}: c0={c0:.3f}, e_eff={e_eff:.4f}, mean flux passed per stage {kap*e_eff:.4f}")

print("\n== (a) stage recursion downstream of full-information forecasters")
worst = 0.0
rng = np.random.default_rng(5)
for _ in range(100):
    aa, ee, rr, kk, gg = rng.uniform(0, .95), rng.uniform(.05, .9), rng.uniform(.1, .99), rng.uniform(.1, .9), rng.uniform(0, 1.8)
    try: ch = Chain(5, a=aa, e=ee, r0=rr, kappa=kk, g=gg)
    except AssertionError: continue
    cc = rr * (1 - ee)
    for j in range(2, 5):
        # residual of u^{j+1}_{t+1} - cc(1-gg) u^{j+1}_t - kk[ee+(1-ee)gg] u^j_t
        d = ch.cvec('u', j + 1) @ ch.M - cc * (1 - gg) * ch.cvec('u', j + 1) - kk * (ee + (1 - ee) * gg) * ch.cvec('u', j)
        res = d @ ch.S @ d + ch.cvec('u', j + 1) @ ch.W @ ch.cvec('u', j + 1)
        worst = max(worst, res / ch.acov(ch.cvec('u', j + 1), 0)[0])
print(f"  largest residual variance / variance over 100 random parameter sets, j = 2..4: {worst:.2e}")

print("\n== (b) order and relative variance along the chain: g = 0 against g = 1 at every position")
def order(ch, j, tol=1e-4):
    mse, pac, _ = levinson(ch.acov(ch.cvec('u', j), 14))
    nz = np.nonzero(np.abs(pac) > tol)[0]
    return int(nz[-1] + 1) if len(nz) else 0
for g in (0.0, 0.5, 1.0):
    ch = Chain(7, a=a, e=e, r0=r0, kappa=kap, g=g, s2=0.01); F, U = ch.means()
    cv2 = np.array([ch.acov(ch.cvec('u', j), 0)[0] / U[j-1] ** 2 for j in range(1, 8)])
    pred = (e + (1 - e) * g) * (1 - c0) / (e * (1 - c0 * (1 - g)))
    od = [order(ch, j) for j in range(1, 6)]
    print(f"  g={g}: |pacf|>1e-4 up to lag {[('14+' if o >= 14 else o) for o in od]} at j=1..5 ('14+' is the cap of the routine: no cut-off found); stage pole c0(1-g) = {c0*(1-g):.3f}"
          f"\n        cv_j^2 x1e4, j=1..7: {cv2*1e4}"
          f"\n        ratio cv_(j+1)^2/cv_j^2: {cv2[1:]/cv2[:-1]}   (zero-frequency gain ratio squared: {pred**2:.4f})")
print(f"  1/e_eff^2 = {1/e_eff**2:.4f}")

print("\n== (c) position 2 below forecasters at position 1 (g=1): error of readers of stock 2, relative to the innovation (kappa e)^2 sigma^2")
print("    e     own record, all memory   own record k=1   k=2    k=3   | upstream reader (stocks 1,2, feed AND the forecasters' forecast p^1)")
for ee in (0.1, 0.2, 0.3, 0.5, 0.7, 0.9):
    ch = Chain(2, a=a, e=ee, r0=r0, kappa=kap, g=[1.0, 0.0])
    c = ch.cvec('u', 2); mse, pac, _ = levinson(ch.acov(c, 600))
    inn = (kap * ee) ** 2
    up = ch.var_given_present(c, [ch.cvec('u', 2), ch.cvec('u', 1), ch.cvec('f1'), ch.cvec('p', 1)])
    up2 = ch.var_given_present(c, [ch.cvec('u', 2), ch.cvec('u', 1), ch.cvec('f1')])
    up3 = ch.var_given_present(c, [ch.cvec('u', 2), ch.cvec('u', 1)])
    print(f"   {ee:.1f}   {mse[-1]/inn:12.4f}            {mse[1]/inn:9.3f} {mse[2]/inn:8.3f} {mse[3]/inn:7.3f}  | {up/inn:.2e}"
          f"   without the forecasters' forecast: stocks and feed {up2/inn:.3f}, the two stocks only {up3/inn:.3f}")
print("   (same table for the baseline g=0 at position 1: own record with all memory must give 1.0000)")
for ee in (0.1, 0.5):
    ch = Chain(2, a=a, e=ee, r0=r0, kappa=kap)
    mse, pac, _ = levinson(ch.acov(ch.cvec('u', 2), 600)); print(f"   {ee:.1f}   {mse[-1]/(kap*ee)**2:12.4f}")

print("\n== (d) forecast variance at position j per squared mean stock (x1e4), by reader; upstream g=0 against g=1")
print("    (the reader's own position is constant-fraction in both; feed innovation sd 10% of mean feed)")
for J in (2, 3, 4, 6):
    rows = []
    for g in (0.0, 1.0):
        gv = [g] * (J - 1) + [0.0]
        ch = Chain(J, a=a, e=e, r0=r0, kappa=kap, g=gv, s2=0.01); F, U = ch.means()
        c = ch.cvec('u', J); mse, pac, _ = levinson(ch.acov(c, 400))
        V = (mse[0] - mse) / U[J-1] ** 2 * 1e4
        rows.append(f"g={g}: total {mse[0]/U[J-1]**2*1e4:9.3f} | k=1 {V[1]:9.3f}  k=2 {V[2]:9.3f}  k=3 {V[3]:9.3f}  all own {V[-1]:9.3f}"
                    f" | info, all own record {0.5*np.log(mse[0]/mse[-1]):6.3f} nats, k=1 {0.5*np.log(mse[0]/mse[1]):6.3f}")
    print(f"  position {J}:\n    " + "\n    ".join(rows))

print("\n== (e) with conversion noise (relative sd 2% of each stage's mean flux), g=0 against g=1 upstream: information available about next stock (nats)")
for g in (0.0, 1.0):
    J = 6
    ch0 = Chain(J, a=a, e=e, r0=r0, kappa=kap); F, U = ch0.means()
    ch = Chain(J, a=a, e=e, r0=r0, kappa=kap, g=[g] * (J - 1) + [0.0], s2=0.01, nu2=(0.02 * F) ** 2)
    out = []
    for j in range(1, J + 1):
        c = ch.cvec('u', j); mse, pac, _ = levinson(ch.acov(c, 400))
        out.append(f"j={j}: avail {0.5*np.log(mse[0]/ch.var_avail(c)):.3f}, own k=1 {0.5*np.log(mse[0]/mse[1]):.3f}, k=2 {0.5*np.log(mse[0]/mse[2]):.3f}, all {0.5*np.log(mse[0]/mse[-1]):.3f}, cv^2x1e4 {mse[0]/U[j-1]**2*1e4:.2f}")
    print(f"  upstream g={g}\n    " + "\n    ".join(out))
