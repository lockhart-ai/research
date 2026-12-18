"""Reviewer check R4 (I003): four exact or light checks on Results 3, 4 and 5.

(a) The reinvestment law with the model's OWN return function instead of the manuscript's logistic form.
    Theory (4.4) gives a return proportional to (1 - theta g)^2 Var_g(u) (1 - exp(-2q)): concave in q with
    no factor (1 - q/Q).  Law:  dq/dt = lambda [ R(g) (1 - exp(-2q))/2 - q ],  g = chi q,  q <= A(g),
    with R(g) as in theory (5.1) so that the small-q behaviour and the threshold R0 = 1 are the same.
    Question: is the classification of 5a (finite fixed point with theta = 1/2; runaway with theta = 0)
    a property of the grafted logistic form or does it survive?
(b) N readers that are NOT identical: three types with return numbers 20, 10 and 5, N of each.
(c) A consumer that is better informed than the crowd, at the crowd's g = 1/theta: exact nonlinear
    mass-action uptake by two-dimensional Gauss-Hermite quadrature against
    phi(Ebar) [Var(own forecast) - theta g Var(crowd forecast)].
(d) What 'memory of k symbols' is doing in Result 3b: in a community of k-symbol readers at g = 1, the
    residual variance of the stock given (i) the k symbols, (ii) k+1 symbols, (iii) three numbers that a
    recursive reader could keep (the last two symbols and its own last forecast); and, for the untouched
    stock, given its last two values.  Full information leaves residual variance 1 (= sigma^2).
    Also the sum over all stages of the entrant's gain a^(2k+2) Var(x_k), against the untouched feed's
    predictable variance a^2/(1-a^2).
Uses the closed forms in ../checks/common.py.  One process, fixed seed."""
import numpy as np
from scipy.optimize import brentq
from scipy.signal import lfilter
from common import Vp_closed, A_avail

a, r = 0.5, 0.9
def rho(g, th): return np.clip(1 - th * g, 0, None) ** 2 * (1 + Vp_closed(a, r, g)) / (1 + Vp_closed(a, r, 0.0))

# ---------- (a) ----------
print("(a) law with the model's own concave return, a=0.5 r=0.9; Q(0) = %.4f nats" % A_avail(a, r, 0.0))
print("    R0     chi    theta   q* (own return)   at ceiling?   g*      q* (theorist's graft, from out_T5_law.txt where listed)")
graft = {(1.5, 0.5): 0.08134, (1.5, 2.0): 0.02352, (4.0, 0.5): 0.32303, (4.0, 2.0): 0.11161, (20.0, 0.5): 0.63724, (20.0, 2.0): 0.30915,
         (1.5, 0.0): 0.48630, (4.0, 0.0): 1.09418, (20.0, 0.0): 1.38596}
def own_fixed_point(R0, chi, th):
    gmax = min(1 / th if th > 0 else np.inf, 1 + 1 / r) - 1e-7
    qs = np.linspace(1e-6, (gmax / chi) if chi > 0 else 60.0, 200001)
    g = chi * qs
    F = R0 * rho(g, th) * (1 - np.exp(-2 * qs)) / 2 - qs            # dq/dt / lambda
    cap = A_avail(a, r, g)
    q_prev = qs[0]
    if F[0] <= 0: return 0.0, False, True
    for i in range(1, len(qs)):
        if qs[i] >= cap[i]: return float(qs[i]), True, True          # trait reaches the available information
        if F[i] <= 0: return float(qs[i]), False, True
    return float(qs[-1]), False, False                               # still growing at the edge of the range
for th in (0.5, 0.0):
    for R0 in (0.8, 1.5, 4.0, 20.0):
        for chi in (0.0, 0.5, 2.0):
            q, atcap, stopped = own_fixed_point(R0, chi, th)
            gtxt = f"{chi*q:.4f}"
            note = "" if stopped else "   <-- no fixed point below g_c: runs to the edge of the linear model"
            gr = graft.get((R0, chi)) if th == 0.5 else None
            print(f"    {R0:<6} {chi:<5}  {th:<5}   {q:.5f}           {'yes' if atcap else 'no ':<3}           {gtxt}  {'' if gr is None else f'{gr:.5f}'}{note}")

# ---------- (b) ----------
print("\n(b) heterogeneous readers of one stock: types with R0 = 20, 10, 5; chi = 0.5; N of each; theta = 1/2")
print("    N      total activity g*   rho(g*)    trait per reader by type (R0 = 20, 10, 5)      R0*rho by type")
R0s = np.array([20.0, 10.0, 5.0]); chi = 0.5; th = 0.5
def q_types(g):
    rh = rho(g, th); Q = A_avail(a, r, g)
    return np.clip(Q * (1 - 1 / np.maximum(R0s * rh, 1e-300)), 0, None)
for N in (1, 3, 10, 100, 1000, 100000):
    gstar = brentq(lambda g: N * chi * q_types(g).sum() - g, 1e-9, 2 - 1e-9)
    q = q_types(gstar)
    print(f"    {N:<6} {gstar:.5f}             {float(rho(gstar, th)):.5f}    {q[0]:.6f}  {q[1]:.6f}  {q[2]:.6f}                 "
          + "  ".join(f"{x:.3f}" for x in R0s * rho(gstar, th)))
# stability of the exclusion by direct integration (N = 100 of each type, Euler, lambda = 1)
N = 100; q = np.array([0.01, 0.01, 0.01]); dt = 2e-3
for _ in range(int(400 / dt)):
    g = N * chi * q.sum()
    q = np.maximum(q + dt * q * (R0s * rho(g, th) * (1 - q / A_avail(a, r, g)) - 1), 0.0)
print(f"    integration from q = 0.01 each, N = 100, t = 400/lambda: traits {q[0]:.6f}, {q[1]:.2e}, {q[2]:.2e}; g = {N*chi*q.sum():.5f}")
gd = [brentq(lambda g: R0 * rho(g, th) - 1, 0, 2) for R0 in R0s]
print(f"    activity at which each type alone would sit at its threshold (R0 rho = 1): {', '.join(f'{x:.4f}' for x in gd)}")

# ---------- (c) ----------
print("\n(c) a better-informed consumer in a crowd at g = 1/theta (exact mass-action uptake, 2-D quadrature)")
z, w = np.polynomial.hermite_e.hermegauss(60); w = w / w.sum()
phi = lambda E: -np.expm1(-E) / E
print("    Ebar   g=1/theta  sd crowd  sd extra   value/(phi*Var own)   first-order: 1 - theta g Var(crowd)/Var(own)")
for Ebar in (0.02, 0.2, 1.0):
    th_ = 1 / Ebar - 1 / np.expm1(Ebar); g = 1 / th_
    for sdc, sde in ((0.004, 0.0), (0.004, 0.004), (0.004, 0.012), (0.02, 0.02)):
        Z1, Z2 = np.meshgrid(z, z, indexing='ij'); W = np.outer(w, w)
        crowd = sdc * Z1; own = crowd + sde * Z2                  # own forecast refines the crowd's
        E = Ebar + g * crowd                                      # total effort follows the crowd's forecast
        val = np.sum(W * own * (1 + own) * phi(E)) / (phi(Ebar) * (sdc ** 2 + sde ** 2))
        print(f"    {Ebar:<5}  {g:.3f}      {sdc:<8}  {sde:<8}   {val:+.5f}              {1 - th_ * g * sdc**2/(sdc**2+sde**2):+.5f}")

# ---------- (d) ----------
print("\n(d) what k symbols leave, and what three recursively kept numbers recover (g = 1, simulated, n = 400000)")
rng = np.random.default_rng(11); n = 400000
def resid_var(y, cols):
    X = np.column_stack(cols); b = np.linalg.lstsq(X, y, rcond=None)[0]; return float(np.var(y - X @ b))
for a_, r_ in ((0.9, 0.9), (0.5, 0.9)):
    eps = rng.standard_normal(n); f = lfilter([1.0], [1.0, -a_], eps)
    for k in (1, 2, 3):
        x = lfilter([1.0], np.concatenate(([1.0], a_ ** np.arange(1, k + 1))), f)     # k-community record
        u = np.empty(n); u[0] = f[0]; u[1:] = r_ * x[:-1] + f[1:]
        uhat = u - x                                                                  # the community's forecast
        L = k + 5; y = u[L:]
        lag = lambda v, j: v[L - j:n - j]
        v_k = resid_var(y, [lag(x, j) for j in range(1, k + 1)])
        v_k1 = resid_var(y, [lag(x, j) for j in range(1, k + 2)])
        v_rec = resid_var(y, [lag(x, 1), lag(x, 2), lag(uhat, 1)])
        print(f"    a={a_} r={r_} k={k}: residual variance given k symbols {v_k:.4f} (theory {1/(1-a_**(2*k+2)):.4f}); "
              f"given k+1 symbols {v_k1:.4f}; given (x_t-1, x_t-2, own last forecast) {v_rec:.4f}; full information 1")
    u0 = lfilter([1.0], [1.0, -r_], f); y = u0[5:]
    print(f"    a={a_} r={r_} untouched stock (g = 0): residual variance given its last value {resid_var(y, [u0[4:-1]]):.4f}; "
          f"given its last two values {resid_var(y, [u0[4:-1], u0[3:-2]]):.4f}; full information 1")
print("    sum over stages k = 1, 2, ... of the entrant's gain a^(2k+2) Var(x_k) (units of sigma^2):")
for a_ in (0.5, 0.8, 0.9, 0.95):
    ks = np.arange(1, 2000); s = float(np.sum(a_ ** (2 * ks + 2) / (1 - a_ ** (2 * ks + 2))))
    print(f"      a={a_}: sum = {s:.4f}; untouched feed's predictable variance a^2/(1-a^2) = {a_*a_/(1-a_*a_):.4f}; "
          f"V_p(0) at r = 0.9: {Vp_closed(a_, 0.9, 0.0):.3f}")

# ---------- (e) ----------
print("\n(e) the theorist's law (5.1) scanned over MASS-ACTION parameter sets: theta = theta(Ebar) < 1/2 and r = r0 exp(-Ebar)")
print("    (the theorist's random scan drew theta from [1/2, 1] independently of r, which leaves this range untested)")
rng = np.random.default_rng(12); nset = 400; multi = 0; above = 0; beyond2 = 0; ex = None
for _ in range(nset):
    aa = rng.uniform(0, .95); r0 = rng.uniform(.3, 1.0); Eb = np.exp(rng.uniform(np.log(.01), np.log(3.0)))
    R0 = np.exp(rng.uniform(0.05, 8)); ch = np.exp(rng.uniform(-2, 3))
    th_ = 1 / Eb - 1 / np.expm1(Eb); rr = r0 * np.exp(-Eb)
    gmax = min(1 / th_, 1 + 1 / rr) - 1e-9
    q = np.linspace(1e-9, gmax / ch, 6000); g = ch * q
    R = R0 * np.clip(1 - th_ * g, 0, None) ** 2 * (1 + Vp_closed(aa, rr, g)) / (1 + Vp_closed(aa, rr, 0.0))
    h = R * (1 - q / A_avail(aa, rr, g)) - 1
    sc = np.where(np.sign(h[:-1]) != np.sign(h[1:]))[0]
    stable = [i for i in sc if h[i] > 0]
    k09 = A_avail(aa, rr, 0.0) * (1 - 1 / R0)
    if len(sc) != 1:
        multi += 1
        if ex is None: ex = (round(aa, 3), round(r0, 3), round(Eb, 3), round(R0, 1), round(ch, 3), [round(float(q[i]), 4) for i in sc])
    above += any(q[i] > k09 + 1e-6 for i in stable)
    beyond2 += any(ch * q[i] > 2 for i in stable)
print(f"    {nset} sets: without exactly one fixed point {multi}; with a stable fixed point above K09's undisturbed value {above}; "
      f"with a stable fixed point at g* > 2 {beyond2}")
if ex: print(f"    first set with several fixed points (a, r0, Ebar, R0, chi, q of each): {ex}")

# ---------- (f) ----------
print("\n(f) part of TOTAL uptake that is due to forecasts, within one step, exact mass action by quadrature:")
print("    E[U (1 - exp(-E))] - (1 - exp(-Ebar)) with U = 1 + uhat, E = Ebar + g uhat, against exp(-Ebar) Var(uhat) (g - g^2/2)")
print("    (largest at g = 1, zero at g = 2: the sole-owner optimum and the point where competitors have dissipated it)")
for Ebar in (0.05, 0.2, 1.0):
    sd = 0.004; uh = sd * z
    row = []
    for g in (0.5, 1.0, 1.5, 2.0, 2.5):
        tot = np.sum(w * (1 + uh) * (-np.expm1(-(Ebar + g * uh)))) - (-np.expm1(-Ebar))
        row.append(f"g={g}: {tot/(np.exp(-Ebar)*sd*sd):+.4f} [{g - g*g/2:+.4f}]")
    print(f"    Ebar={Ebar}: " + "; ".join(row))
print("R4 DONE")
