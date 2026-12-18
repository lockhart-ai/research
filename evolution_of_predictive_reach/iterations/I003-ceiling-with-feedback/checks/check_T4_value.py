"""Check of Result 4: the valued part. Mass-action uptake over a harvest window, exact nonlinear
expressions evaluated by Gauss-Hermite quadrature, against the first-order formulas
  matched-removal value per unit of a consumer's modulation = Var(uhat) * phi(Ebar) * (1 - theta(Ebar) g)
  Cov(residual, forecast) = exp(-Ebar) (1 - g) Var(uhat)
with phi(E) = (1 - exp(-E))/E and theta(E) = 1/E - 1/(exp(E) - 1)  (theta -> 1/2 as E -> 0)."""
import numpy as np
from common import *
z, w = np.polynomial.hermite_e.hermegauss(80); w = w / w.sum()
phi = lambda E: -np.expm1(-E) / E
ok = True
print(" Ebar  theta   g     sd/mean  value/(v*phi)  1-theta*g   Cov(X,uhat)/(v*exp(-Ebar))  1-g")
for Ebar in (0.02, 0.2, 1.0, 3.0):
    th = float(theta_mass_action(np.array([Ebar]))[0])
    for g in (0.0, 0.5, 1.0, 1.0 / th, 2.5):
        for sd in (0.002, 0.02):
            uh = sd * z                                  # forecast, mean stock = 1
            E = Ebar + g * uh                            # others' total effort, modulated by the forecast
            val = np.sum(w * uh * (1 + uh) * phi(E)) / (sd ** 2 * phi(Ebar))
            cov = np.sum(w * uh * (1 + uh) * np.exp(-E)) / (sd ** 2 * np.exp(-Ebar))
            if sd == 0.002:
                ok &= abs(val - (1 - th * g)) < 2e-3 and abs(cov - (1 - g)) < 2e-3
            print(f" {Ebar:<5} {th:.4f}  {g:5.3f} {sd:<7}  {val:+.5f}       {1-th*g:+.5f}    {cov:+.5f}                    {1-g:+.5f}")
# the reachable range under mass action never includes the linear instability
Eb = np.linspace(1e-4, 30, 6000); th = theta_mass_action(Eb); worst = np.inf
for r0 in (0.5, 0.9, 0.99, 1.0):
    reff = r0 * np.exp(-Eb)
    margin = (1 + 1 / reff) - 1 / th                     # g_c - g_max
    worst = min(worst, margin.min())
print(f"g_c - 1/theta over Ebar in (0,30], r0 in (0.5..1): smallest margin {worst:.4f} (positive: free entry stops short of g_c)")
ok &= worst > 0
print(f"theta(Ebar): {', '.join(f'{e}: {float(theta_mass_action(np.array([e]))[0]):.4f}' for e in (0.01, 0.2, 1, 3, 10))}")
# dither: an ILLUSTRATION, not a check (one formula evaluated at chosen values): a private random component
# in the harvest raises T, leaves the covariance term alone and adds cost
k = 1.0; v = 1.0; gam = 0.5
for d2 in (0.0, 1.0, 10.0):
    ret = gam * v * (1 - 0.5 * 0.6) - 0.5 * k * gam ** 2 * (v + d2)
    T = 0.5 * np.log(1 + (0.6 ** 2) * d2 / 1.0)
    print(f"illustration only, dither variance {d2}: transfer term T = {T:.3f} nats, forecast-dependent return = {ret:+.3f}")
print("RESULT 4 CHECK:", "PASS" if ok else "FAIL")
