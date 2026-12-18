"""Check of Result 3 (constraint 4): what a competent exploiter leaves.
(a) full information, any g: Cov(residual, forecast) = (1-g) Var(forecast), by simulation.
(b) exploiter holding k symbols of the public record, feed hidden, g = 1:
    its regression weights are (r+a, a^2, ..., a^k); the residual obeys
    x_t = a^(k+1) x_{t-k-1} + eps_t; reached by best-response iteration from other starts.
(c) what is left for more memory, what each stage takes, the bound by the untouched stock.
(d) a simulated series as an independent check of (b)."""
import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from scipy.signal import lfilter
from common import *

def acov_x(a, b, nlag):
    """Autocovariances of x defined by (1 - aL)(1 + b_1 L + ... + b_k L^k) x = eps (unit variance)."""
    poly = np.convolve([1.0, -a], np.concatenate(([1.0], b)))       # AR polynomial in L
    n = len(poly) - 1
    n = max(n, nlag + 1)
    phi = np.zeros(n); phi[:len(poly) - 1] = -poly[1:]
    M = np.zeros((n, n)); M[0] = phi; M[1:, :-1] = np.eye(n - 1)
    Q = np.zeros((n, n)); Q[0, 0] = 1.0
    S = solve_discrete_lyapunov(M, Q)
    return S[0, :nlag + 1]                                           # gamma_0 .. gamma_nlag

def best_response(a, r, b, k):
    """Given the loop run with weights b, the regression of u_t on x_{t-1..t-k}; returns new b
    (weights on the record net of the carry-over r on the last symbol)."""
    gam = acov_x(a, b, 2 * k + 2)
    G = np.array([[gam[abs(i - j)] for j in range(k)] for i in range(k)])
    # f_t = x_t + sum_j b_j x_{t-j}  =>  Cov(f_t, x_{t-i}) = gamma_i + sum_j b_j gamma_|i-j|
    cf = np.array([gam[i] + sum(b[j - 1] * gam[abs(i - j)] for j in range(1, k + 1)) for i in range(1, k + 1)])
    return np.linalg.solve(G, cf)                                    # weights on x for predicting f_t

ok = True
# (a) simulated from the primitive recursions; the forecast is r x_{t-1} + a f_{t-1}.
#     The regression slope of the residual on the forecast must be 1 - g (it is not put in:
#     it holds only if that forecast's error is orthogonal to the forecast).
rng = np.random.default_rng(11); n = 150000
print("(a) slope of residual on forecast, simulated, against 1 - g")
for a, r, g in ((0.0, 0.5, 0.3), (0.5, 0.9, 1.0), (0.9, 0.9, 1.7), (0.3, 0.6, 0.8)):
    eps = rng.standard_normal(n); f = 0.0; x = 0.0
    X = np.empty(n); P = np.empty(n)
    for t in range(n):
        uh = r * x + a * f
        f = a * f + eps[t]
        x = r * x + f - g * uh
        X[t] = x; P[t] = uh
    X, P = X[2000:], P[2000:]
    slope = np.dot(X, P) / np.dot(P, P)
    se = np.std(X - slope * P) / (np.std(P) * np.sqrt(len(P))) * np.sqrt((1 + abs(r * (1 - g))) / (1 - abs(r * (1 - g))))
    ok &= abs(slope - (1 - g)) < 4 * se
    print(f"   a={a} r={r} g={g}: slope {slope:+.4f}, predicted {1-g:+.4f}, s.e. about {se:.4f}")
# (b)
print("(b) exploiter with k symbols of the record, g = 1")
for a, r in ((0.5, 0.7), (0.9, 0.9), (0.8, 0.2)):
    for k in (1, 2, 3, 5):
        bstar = a ** np.arange(1, k + 1)
        gam = acov_x(a, bstar, k + 2)
        e1 = np.max(np.abs(gam[1:k + 1])) / gam[0]
        e2 = abs(gam[k + 1] / gam[0] - a ** (k + 1))
        e3 = abs(gam[0] - 1 / (1 - a ** (2 * (k + 1))))
        br = best_response(a, r, bstar, k); e4 = np.max(np.abs(br - bstar))
        b = np.zeros(k); it = 0                      # best-response iteration from a naive start
        damp = 0.5 * (1 - a * a)                     # undamped best response is unstable for a^2 > 1/2 (k = 1)
        for it in range(1, 20000):
            nb = best_response(a, r, b, k)
            if np.max(np.abs(nb - b)) < 1e-13: break
            b = (1 - damp) * b + damp * nb
        e5 = np.max(np.abs(b - bstar))
        ok &= max(e1, e2, e3, e4) < 1e-9 and e5 < 1e-8
        print(f"   a={a} r={r} k={k}: max|rho_1..k|={e1:.1e}; rho_(k+1)-a^(k+1)={e2:.1e}; "
              f"Var(x)-1/(1-a^(2k+2))={e3:.1e}; fixed point {e4:.1e}; iteration from zero -> a^j within {e5:.1e} ({it} steps)")
# for k = 1 the best-response map is b -> b + (a-b)/(1-ab), slope at b = a equal to -a^2/(1-a^2)
for a in (0.5, 0.9):
    h = 1e-6; f = lambda b: best_response(a, 0.5, np.array([b]), 1)[0]
    print(f"   k=1 a={a}: slope of best-response map at the fixed point {(f(a+h)-f(a-h))/(2*h):+.4f}; -a^2/(1-a^2) = {-a*a/(1-a*a):+.4f}")
# (c)
print("(c) what is left and what is taken (units of sigma^2; information in nats)")
print("    k   Var(x_k)  info left for more memory  variance left  Var(forecast) of a k-community  gain to one (k+1)-reader")
for a, r in ((0.9, 0.9), (0.5, 0.9)):
    V0 = Vp_closed(a, r, 0.0); Vfull = Vp_closed(a, r, 1.0)
    print(f"  a={a} r={r}: untouched stock offers V_p(0) = {V0:.3f}; full information at g = 1 takes V_p(1) = {Vfull:.3f}")
    prev = None
    for k in (1, 2, 3, 4, 6, 10, 40):
        vx = 1 / (1 - a ** (2 * (k + 1)))
        left_info = -0.5 * np.log(1 - a ** (2 * (k + 1)))
        left_var = vx - 1
        vhat = vx * ((r + a) ** 2 + sum(a ** (2 * j) for j in range(2, k + 1)))
        gain_next = a ** (2 * (k + 1)) * vx
        ok &= vhat <= V0 + 1e-12 and vhat >= Vfull - 1e-12
        print(f"    {k:<3} {vx:8.4f}  {left_info:10.5f}                {left_var:9.5f}      {vhat:9.4f}                     {gain_next:9.5f}")
    # r = 0 (a tape that passes once): the stage totals telescope to the feed's predictable variance
    tot = [(1 / (1 - a ** (2 * (k + 1)))) * sum(a ** (2 * j) for j in range(1, k + 1)) for k in (1, 3, 10, 60)]
    print(f"    r = 0 (no carry-over): Var(forecast) for k = 1, 3, 10, 60: " + ", ".join(f"{t:.4f}" for t in tot)
          + f"; feed's predictable variance a^2/(1-a^2) = {a*a/(1-a*a):.4f}")
    ok &= all(t <= a * a / (1 - a * a) + 1e-12 for t in tot)
# (d)
rng = np.random.default_rng(7); n = 400000; a = 0.8; k = 2
eps = rng.standard_normal(n); f = lfilter([1.0], [1.0, -a], eps)
x = lfilter([1.0], np.concatenate(([1.0], a ** np.arange(1, k + 1))), f)   # x_t = f_t - sum a^j x_{t-j}
x = x[1000:]; se = 1 / np.sqrt(len(x))
rho = [np.corrcoef(x[l:], x[:-l])[0, 1] for l in (1, 2, 3, 4, 6)]
print(f"(d) simulated series, a=0.8, k=2, n={len(x)}: rho_1={rho[0]:+.4f} rho_2={rho[1]:+.4f} "
      f"rho_3={rho[2]:+.4f} (a^3={a**3:.4f}) rho_4={rho[3]:+.4f} rho_6={rho[4]:+.4f} (a^6={a**6:.4f}); s.e. about {se:.4f}")
ok &= abs(rho[0]) < 4 * se and abs(rho[1]) < 4 * se and abs(rho[2] - a ** 3) < 4 * se
print("RESULT 3 CHECK:", "PASS" if ok else "FAIL")
