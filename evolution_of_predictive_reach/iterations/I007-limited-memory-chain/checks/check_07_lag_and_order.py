"""check_07 (theory 1b and 1c).
1b: at the exploiters' OWN position, a window of k symbols writes the lag k + 1.  With a white
    feed (a = 0, position 1) the stock should be an autoregression of order exactly k + 1 whose
    partial autocorrelation at lag k + 1 is -c0 g b_k and is zero beyond; with an AR(1) feed the
    order should be k + 2.
1c: below J - 1 positions of k-symbol exploiters a constant-fraction reader's stock needs
    (k + 1)(J - 1) + 2 recursively kept numbers (a > 0, nu = 0): counted as the numerical rank of
    the Hankel matrix of autocovariances (which undercounts when poles nearly coincide).
What would contradict: a partial autocorrelation at lag k + 1 different from -c0 g b_k, a
non-zero one beyond the stated order, or a Hankel rank above the count.
"""
import os
os.environ.setdefault('I007_LOGN', '15')
import numpy as np
from lm import *

def pacf(gam, K):
    out = []; phi = np.zeros(0); mse = gam[0]
    for k in range(1, K + 1):
        num = gam[k] - (phi @ gam[k - 1:0:-1][:k - 1] if k > 1 else 0.0)
        kk = num / mse; phi = np.concatenate([phi - kk * phi[::-1], [kk]]); mse *= (1 - kk * kk); out.append(kk)
    return np.array(out)

print("== 1b: partial autocorrelations of the exploiters' own stock at position 1 (g = 1, e = 0.3, r0 = 0.9)")
worst = 0.0
for a in (0.0, 0.5):
    for k in (1, 2, 3, 4, 6):
        f = feed_ar1(a); var = {'eps': 1.0}; e, r0, g = 0.3, 0.9, 1.0; c0 = r0 * (1 - e)
        b = self_consistent(f, var, e, r0, g, k)[0]['b']
        u, _ = stage_window(f, e, r0, g, b); p = pacf(acov(u, var, k + 8), k + 6)
        order = k + 1 if a == 0 else k + 2
        beyond = np.max(np.abs(p[order:]))
        line = f"   a={a} k={k}: pacf at lag k+1 = {p[k]:+.6f}"
        if a == 0:
            line += f"; -c0 g b_k = {-c0*g*b[-1]:+.6f}"; worst = max(worst, abs(p[k] + c0 * g * b[-1]))
        else:
            line += f"; at lag k+2 = {p[k+1]:+.6f}"
        print(line + f"; largest beyond lag {order}: {beyond:.1e}")
        worst = max(worst, beyond)
print(f"   largest discrepancy: {worst:.1e}")

print("\n== 1c: numerical Hankel rank of the reader's stock against the count (k + 1)(J - 1) + 2  (a = 0.5, e = 0.3, r0 = 0.9, g = 1)")
for k in (1, 2, 3):
    for J in (2, 3):
        f = feed_ar1(0.5); var = {'eps': 1.0}
        for j in range(1, J):
            b = self_consistent(f, var, 0.3, 0.9, 1.0, k)[0]['b']; u, h = stage_window(f, 0.3, 0.9, 1.0, b); f, _ = convert(h, 0.5)
        u, _ = stage_window(f, 0.3, 0.9, 0.0, [])
        n, sv = hankel_rank(acov(u, var, 60), n=16, tol=1e-8)
        print(f"   k={k} J={J}: rank {n}, count {(k+1)*(J-1)+2}")
