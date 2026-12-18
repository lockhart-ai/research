"""Check of Result 5: K09's law with its return coefficient and ceiling made functions of the
consumers' own activity g (theory section 5):
    dq/dt = lambda * q * [ R(g) (1 - q/Q(g)) - 1 ],   g = chi * q (one consumer class on its own stock)
    R(g) = R0 (1 - theta g)_+^2 Var_u(g)/Var_u(0),    Q(g) = A(g),   R0 = eta*alpha0/(l*lambda).
Fixed points, classification by theta, many readers of one stock, the K10 optimum, the K14 control."""
import numpy as np
from scipy.optimize import brentq
from common import *

def R_of(g, R0, th, a, r):
    return R0 * np.clip(1 - th * g, 0, None) ** 2 * (1 + Vp_closed(a, r, g)) / (1 + Vp_closed(a, r, 0.0))

def h(q, R0, th, a, r, chi):
    g = chi * q
    return R_of(g, R0, th, a, r) * (1 - q / A_avail(a, r, g)) - 1.0

def roots(R0, th, a, r, chi, n=4000):
    gmax = min(1 / th if th > 0 else np.inf, 1 + 1 / r) - 1e-9
    qmax = min(gmax / chi if chi > 0 else np.inf, A_avail(a, r, 0.0) * 3)
    qs = np.linspace(1e-9, qmax, n); hs = np.array([h(q, R0, th, a, r, chi) for q in qs])
    out = []
    for i in np.where(np.sign(hs[:-1]) != np.sign(hs[1:]))[0]:
        out.append((brentq(h, qs[i], qs[i + 1], args=(R0, th, a, r, chi)), 'stable' if hs[i] > 0 else 'unstable'))
    return out, hs[-1]

ok = True
a, r = 0.5, 0.9; Q0 = A_avail(a, r, 0.0)
print(f"a={a} r={r}: undisturbed ceiling Q(0) = {Q0:.4f} nats; linear instability at g_c = {1+1/r:.3f}")
print("\n(1) one class on its own stock, mass-action crowding theta = 1/2")
print("   R0     chi    q*        g*=chi q*  Q(g*)    R(g*)    K09 value Q(0)(1-1/R0)")
for R0 in (0.8, 1.0, 1.5, 4.0, 20.0, 1e3, 1e6):
    for chi in (0.0, 0.5, 2.0, 10.0):
        rt, _ = roots(R0, 0.5, a, r, chi)
        k09 = max(Q0 * (1 - 1 / R0), 0)
        if R0 <= 1: ok &= len(rt) == 0
        else:
            ok &= len(rt) >= 1 and rt[0][1] == 'stable' and all(q <= k09 + 1e-9 and chi * q < 2 for q, _ in rt)
            if chi == 0: ok &= abs(rt[0][0] - k09) < 1e-6
            if len(rt) > 1: print(f"   (next line: {len(rt)} fixed points, {[(round(q,4), s_) for q, s_ in rt]}; lowest shown)")
        q = rt[0][0] if rt else 0.0
        print(f"   {R0:<6g} {chi:<5}  {q:.5f}   {chi*q:.4f}     {A_avail(a,r,chi*q):.4f}   {float(R_of(chi*q,R0,.5,a,r)):.4f}   {k09:.5f}")
rng = np.random.default_rng(3); multi = 0; n = 0; above = 0
for _ in range(400):
    aa, rr = rng.uniform(0, .95), rng.uniform(.05, .98); R0 = np.exp(rng.uniform(0.05, 8)); chi = np.exp(rng.uniform(-2, 3))
    th = rng.uniform(0.5, 1.0)
    rt, _ = roots(R0, th, aa, rr, chi, n=1500); n += 1
    multi += len(rt) != 1
    above += any(q > A_avail(aa, rr, 0) * (1 - 1 / R0) + 1e-9 for q, _ in rt)
print(f"   {n} random parameter sets with theta in [1/2, 1], R0 > 1: sets without exactly one fixed point {multi}; "
      f"fixed points above K09's value {above}")
ok &= above == 0
print("   uniqueness is therefore not general: see the R0 = 1e6, chi = 2 line above (second stable point at g just below 1/theta)")

print("\n(2) crowding switched off (theta = 0, hypothetical): R(g) and Q(g) both diverge at g_c")
for R0 in (1.5, 4.0, 20.0):
    for chi in (0.5, 2.0):
        rt, hend = roots(R0, 0.0, a, r, chi)
        print(f"   R0={R0:<5} chi={chi}: fixed points {[(round(q,4), s) for q, s in rt]}; sign of dq/dt just below g_c: {'+' if hend > 0 else '-'}")
        ok &= hend > 0
# time to reach g_c from above the unstable point (Euler, lambda = 1)
R0, chi = 4.0, 2.0; rt, _ = roots(R0, 0.0, a, r, chi); qc = (1 + 1 / r) / chi
qu = [q for q, s in rt if s == 'unstable']
q = (qu[0] if qu else 0.0) + 0.01; t = 0.0; dt = 1e-4
while q < qc - 1e-6 and t < 200:
    q += dt * q * h(q, R0, 0.0, a, r, chi); t += dt
print(f"   R0=4 chi=2, start 0.01 above the unstable point {qu}: q reaches q_c = {qc:.4f} at t = {t:.2f} (units of 1/lambda)")
ok &= t < 200

print("\n(3) public record: N identical readers of one stock, theta = 1/2, R0 = 20, chi = 0.5")
print("   N       q* per reader   g* (all readers)   R(g*)     N q*")
for N in (1, 3, 10, 100, 1000, 100000):
    rt, _ = roots(20.0, 0.5, a, r, 0.5 * N)
    q = rt[0][0]; g = 0.5 * N * q
    print(f"   {N:<7} {q:.6f}        {g:.5f}            {float(R_of(g,20.,.5,a,r)):.5f}   {N*q:.4f}")
gdag = brentq(lambda g: R_of(g, 20.0, 0.5, a, r) - 1, 0, 2)
print(f"   limit: R(g) = 1 at g = {gdag:.5f}; per-reader trait falls as 1/N")
ok &= abs(g - gdag) < 1e-3 and q < 1e-4

print("\n(4) K10's optimum with the consumer-produced ceiling (private, theta = 1/2), R_info = 4")
def net(eta, chi, Rinfo=4.0):
    rt, _ = roots(eta * Rinfo, 0.5, a, r, chi)
    if not rt: return 0.0
    q = rt[0][0]; g = chi * q
    return (1 - eta) * float(R_of(g, 1.0, 0.5, a, r)) * q        # (1-eta) alpha(g) q in units of alpha0
etas = np.linspace(0.26, 0.99, 147)
for chi in (0.0, 0.5, 2.0, 10.0):
    v = [net(e, chi) for e in etas]; i = int(np.argmax(v))
    print(f"   chi={chi:<5}: best eta = {etas[i]:.3f} (K10: {4**-0.5:.3f}); net return there {v[i]:.4f}; at eta = 0.5 {net(0.5, chi):.4f}")
    if chi == 0: ok &= abs(etas[i] - 0.5) < 0.006

print("\n(5) K14 control: the return to the lineage held at an external constant (the value at eta = 0.5)")
for chi in (0.0, 2.0):
    const = net(0.5, chi) / 0.5                                   # gross return at the reference point
    v = [(1 - e) * const for e in (0.0, 0.25, 0.5, 0.75)]
    print(f"   chi={chi}: net return at eta = 0, 0.25, 0.5, 0.75 with supply fixed: " + ", ".join(f"{x:.4f}" for x in v) + "  (greatest at eta = 0)")
print("RESULT 5 CHECK:", "PASS" if ok else "FAIL")
