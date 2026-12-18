"""Reviewer check F. Case (b), cost and no return.
(i)   Where does the Airy profile stop describing the exact deterministic
      balance? Exact leading eigenvector against the Airy form for small
      scale l = (mu/(2c))^(1/3), and for very large N (far tail).
(ii)  Local decay of the exact tail: ratio p_x / p_(x-1) against the Airy
      form exp(-sqrt((x - mean)/l)/l), the form (mu/2)/(mu + c (x - mean))
      and the Gaussian-like form (mu/2) exp(-c (x-1)) / lambda.
(iii) Exact ratio of fixation probabilities in a Wright-Fisher population of
      N = 30 against exp(-2 (N - 1) c) and exp(-2 N c).
No random numbers.
"""
import numpy as np
from scipy.special import airy
from scipy.stats import binom

out = []
def say(s):
    print(s, flush=True); out.append(s)

def balance(mu, c, L, iters=400000):
    w = np.exp(-c * np.arange(L)); p = np.exp(-np.arange(L) / 3.0); p /= p.sum()
    for i in range(iters):
        q = p * w
        r = (1 - mu) * q; r[1:] += mu / 2 * q[:-1]; r[:-1] += mu / 2 * q[1:]; r[0] += mu / 2 * q[0]
        lam = r.sum(); r /= lam
        if i % 200 == 0 and np.max(np.abs(r[r > 1e-290] / p[r > 1e-290] - 1)) < 1e-11:
            p = r; break
        p = r
    return p, lam

def tail(p):
    return p[::-1].cumsum()[::-1]

say("(i) frontier level (largest x with N * tail >= 1): exact balance / Airy profile / leading order mean + l (1.5 ln N)^(2/3)")
for (mu, c) in [(0.1, 0.01), (0.1, 0.05), (0.02, 0.05), (0.001, 0.01), (0.1, 0.5), (0.5, 0.002)]:
    l = (mu / 2 / c) ** (1 / 3); L = int(60 * l + 140)
    p, lam = balance(mu, c, L); xs = np.arange(L); xb = p @ xs; tl = tail(p)
    arg = (xs + 0.5) / l - 1.01879
    prof = airy(arg)[0]; prof = np.where(arg > -2.3, prof, 0); prof /= prof.sum(); ta = tail(prof)
    s = f"mu={mu} c={c} (mu/c={mu/c:g}, l={l:.2f}): mean exact {xb:.3f}, Airy {1.01879*l-0.5:.3f}, pre-registered Poisson form {mu/2/c:.3f}; "
    for N in (1e3, 1e6, 1e10, 1e15, 1e20, 1e30):
        x1 = np.max(np.nonzero(N * tl >= 1)[0]); xa = np.max(np.nonzero(N * ta >= 1)[0])
        s += f"N=1e{int(np.log10(N))}: {x1}/{xa}/{xb + l*(1.5*np.log(N))**(2/3):.1f}  "
    say(s)
say("\n(ii) local tail ratio p_x/p_(x-1) for mu=0.1, c=0.01: exact / Airy / (mu/2)/(mu + c(x-mean)) / (mu/2) exp(-c(x-1))/lambda")
mu, c = 0.1, 0.01; l = (mu / 2 / c) ** (1 / 3)
p, lam = balance(mu, c, 400); xb = p @ np.arange(400)
for x in (5, 10, 15, 20, 30, 50, 80, 120, 200):
    say(f"  x={x}: {p[x]/p[x-1]:.4f} / {np.exp(-np.sqrt((x-0.5-xb)/l)/l):.4f} / {mu/2/(mu+c*(x-xb)):.4f} / {mu/2*np.exp(-c*(x-1))/lam:.4f}   (p_x = {p[x]:.2e})")

say("\n(iii) exact fixation probabilities, Wright-Fisher, N=30, one mutant with weight exp(-c) or exp(+c) against residents of weight 1")
def pfix(N, wm):
    i = np.arange(N + 1); q = i * wm / (i * wm + (N - i))
    P = binom.pmf(np.arange(N + 1)[None, :], N, q[:, None])
    A = np.eye(N - 1) - P[1:N, 1:N]; b = P[1:N, N]
    return np.linalg.solve(A, b)[0]
N = 30
for Nc in (0.1, 0.5, 2.0):
    c = Nc / N
    up = pfix(N, np.exp(-c)); dn = pfix(N, np.exp(c))
    say(f"  N c={Nc}: P(up fixes)/P(down fixes) = {up/dn:.4f}; exp(-2(N-1)c) = {np.exp(-2*(N-1)*c):.4f}; exp(-2Nc) = {np.exp(-2*N*c):.4f}; "
        f"geometric mean with the exact ratio {up/dn/(1-up/dn):.2f}")
open("out/rev_F.txt", "w").write("\n".join(out) + "\n")
