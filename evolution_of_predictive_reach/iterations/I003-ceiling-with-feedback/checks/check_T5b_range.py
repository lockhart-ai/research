"""Supplement to Results 2 and 5: over the whole range of activity that mass-action crowding allows,
0 <= g <= 1/theta(Ebar) with retention r = r0 exp(-Ebar), is the consumer-produced ceiling A(g) ever
above the undisturbed A(0), and is the return coefficient (1 - theta g)^2 Var_u(g) ever above Var_u(0)?"""
import numpy as np
from common import *
worstA = -np.inf; worstR = -np.inf; n = 0; where = None; cntA = 0
for r0 in (0.3, 0.6, 0.9, 0.99, 1.0):
    for Ebar in (0.01, 0.05, 0.2, 0.5, 1.0, 2.0, 4.0):
        th = float(theta_mass_action(np.array([Ebar]))[0]); r = r0 * np.exp(-Ebar)
        for a in (0.0, 0.3, 0.6, 0.9, 0.98):
            g = np.linspace(0, 1 / th, 2001); n += 1
            dA = A_avail(a, r, g) - A_avail(a, r, 0.0)
            rel = (1 - th * g) ** 2 * (1 + Vp_closed(a, r, g)) / (1 + Vp_closed(a, r, 0.0)) - 1
            if dA.max() > 1e-12: cntA += 1
            if dA.max() > worstA: worstA = dA.max(); where = (r0, Ebar, a, g[dA.argmax()], A_avail(a, r, 0.0))
            worstR = max(worstR, rel.max())
print(f"{n} (r0, Ebar, a) sets, g on [0, 1/theta]:")
print(f"  sets where A(g) exceeds A(0) somewhere: {cntA}; largest excess {worstA:.4f} nats at (r0, Ebar, a, g, A(0)) = {tuple(round(float(x),4) for x in where)}")
print(f"  largest value of return coefficient relative to undisturbed, minus 1: {worstR:.2e} (never above the undisturbed value)")
print("  A(g) <= A(0) is proved for g <= 2; above 2 (possible only when 1/theta > 2) the excess is as reported.")
print("RANGE CHECK:", "PASS" if worstR <= 1e-12 else "FAIL")
