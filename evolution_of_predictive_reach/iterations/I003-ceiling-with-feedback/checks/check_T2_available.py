"""Check of Result 2: closed form for the predictable variance V_p(g) and the available
information A(g); monotone fall on [0,1]; A(g) <= A(0) on [0,2]; divergence at g = 1 + 1/r."""
import numpy as np
from common import *
rng = np.random.default_rng(1)
err = 0
for _ in range(2000):
    a = rng.uniform(0, 0.98); r = rng.uniform(0.01, 0.98); g = rng.uniform(0, 1 + 1 / r - 0.02)
    err = max(err, abs(Vp_closed(a, r, g) / Vp_lyap(a, r, g) - 1))
print(f"closed form against Lyapunov solve, 2000 random (a, r, g): max relative error {err:.2e}")
ok = err < 1e-8
# g = 0 is the undisturbed stock: Var(u) = sigma_f^2 (1+ar)/((1-ar)(1-r^2))
e0 = 0
for a in np.linspace(0, .95, 20):
    for r in np.linspace(0.05, .95, 19):
        e0 = max(e0, abs((1 + Vp_closed(a, r, 0)) / ((1 + a * r) / ((1 - a * r) * (1 - r * r) * (1 - a * a))) - 1))
print(f"g = 0 against the undisturbed variance: max relative error {e0:.2e}")
ok &= e0 < 1e-10
# g = 1
e1 = max(abs(Vp_closed(a, r, 1) - ((r + a) ** 2 + a ** 4 / (1 - a * a))) for a in np.linspace(0, .95, 20) for r in np.linspace(.05, .95, 19))
print(f"g = 1 against (r+a)^2 + a^4/(1-a^2): max abs error {e1:.2e}")
ok &= e1 < 1e-9
# monotone fall on [0,1], bound on [0,2]
gs1 = np.linspace(0, 1, 201); gs2 = np.linspace(0, 2, 401)
mono = bound = 0; n = 0
for a in np.linspace(0, .97, 25):
    for r in np.linspace(0.03, .97, 25):
        n += 1
        mono += np.any(np.diff(A_avail(a, r, gs1)) > 1e-12)
        bound += np.any(A_avail(a, r, gs2) > A_avail(a, r, 0.0) + 1e-12)
print(f"{n} (a, r) pairs: A not decreasing somewhere on [0,1]: {mono}; A(g) > A(0) somewhere on [0,2]: {bound}")
ok &= mono == 0 and bound == 0
print("\n a     r     A(0)    A(0.5)  A(1)    A(1.5)  A(2)    A(g_c-0.01)   [nats]")
for a, r in ((0, .5), (0, .9), (0, .99), (.5, .9), (.9, .5), (.9, .9), (.9, .99)):
    gc = 1 + 1 / r
    print(f" {a:<5} {r:<5} " + "  ".join(f"{A_avail(a, r, g):6.3f}" for g in (0, .5, 1, 1.5, 2, gc - .01)))
print("\nrecord lifetime: A(0) grows without bound as r -> 1, A(1) does not")
for r in (0.9, 0.99, 0.999, 0.9999):
    print(f"  a=0.5 r={r}: A(0) = {A_avail(.5, r, 0):.3f}, A(1) = {A_avail(.5, r, 1):.3f}, limit of A(1) = {0.5*np.log(1+1.5**2+.5**4/.75):.3f}")
print(f"divergence: a=0.5 r=0.8, g_c = 2.25: A at g_c - 1e-2, 1e-4, 1e-6 = "
      + ", ".join(f"{A_avail(.5,.8,2.25-d):.2f}" for d in (1e-2, 1e-4, 1e-6)))
print("RESULT 2 CHECK:", "PASS" if ok else "FAIL")
