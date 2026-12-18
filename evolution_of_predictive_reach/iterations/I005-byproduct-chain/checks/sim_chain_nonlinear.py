"""I005 nonlinear, mass-conserving simulation of the by-product chain (brief, constraint 5).

Absolute units.  Stock U >= 0, uptake H = U (1 - exp(-E)) with effort E >= 0 (mass action),
or the exact constant-escapement rule.  By-product kappa H arrives in the next stock one step
later with additive conversion noise of sd nu x (mean flux), clipped at zero.  Nothing is
linearised.  Information is NOT a Gaussian equivalent:
  available  A_j = h(U^j_{t+1}) - h(noise)   (the next stock is a deterministic function of the
              chain's state plus Gaussian noise, so the conditional entropy is exact; h(U) from
              a 400-bin histogram of 290,000 values);
  own record I(U_{t+1}; U_t) from a 2-D histogram, with the estimator first run on a Gaussian
              pair whose information is known.
After review: (i) the baseline rows (g = 0) are the LINEAR model with a clipped feed (mass action at
fixed effort is a constant fraction), so this script is not a nonlinear case of Results 1, 2, 4,
and its baseline "value by matched removal" equals the formula by definition (the forecast is the
exact conditional mean and the catch factor is constant); (ii) I(next;last) is a histogram
estimate that reads low at high correlation, only "A exact" is exact; (iii) the refuge rule is
the control that separates forecasting from uptake slope: if relative variance did NOT grow by
1/e_eff^2 per stage under it, Result 3b would be about forecasting; if it does, it is about slope.
What could contradict the theory note:
  - relative variance growing along the forecasting chain without limit as the linear model
    says (X19 warns it should not), or not growing at all;
  - information available, or held from the own record, behaving oppositely to the linear model
    at small fluctuations;
  - value by matched removal differing from phi [Var(own) - theta g Var(crowd)] / Ubar.
"""
import sys, os
import numpy as np
np.set_printoptions(linewidth=170, precision=4, suppress=True)

a, e, r0, kap, J, NU = 0.5, 0.3, 0.9, 0.5, 6, 0.02
Ebar = -np.log(1 - e)
phi = (1 - np.exp(-Ebar)) / Ebar
theta = 1 / Ebar - 1 / np.expm1(Ebar)
c0 = r0 * (1 - e)

def run(T, s, g, rule, seed, Uref=None):
    """rule 'A': effort Ebar + g (P - Uref)/Uref clipped at 0;  rule 'B': uptake = clip(P - S, 0, U), S = (1-e) Uref.
    P is the exact conditional mean of the stock given the chain's state one step before."""
    rng = np.random.default_rng(seed)
    eps = rng.normal(0, s, T); eta = rng.normal(0, 1, (J, T))
    F1 = np.empty(T); F1[0] = 1.0
    for t in range(1, T): F1[t] = max(0.0, 1.0 + a * (F1[t-1] - 1.0) + eps[t])
    Fmean = [(kap * e / (1 - c0)) ** j for j in range(J)]
    if Uref is None: Uref = [f / (1 - c0) for f in Fmean]
    U = np.zeros((J, T)); H = np.zeros((J, T)); P = np.zeros((J, T)); E = np.zeros((J, T))
    Fdet = np.concatenate([[1.0], 1.0 + a * (F1[:-1] - 1.0)]); Fin = F1
    for j in range(J):
        x = Uref[j] * (1 - e); uj, hj, pj, ej = U[j], H[j], P[j], E[j]
        ur, gj = Uref[j], g[j]
        for t in range(T):
            p = r0 * x + Fdet[t]; u = r0 * x + Fin[t]
            if rule == 'A':
                ee = Ebar + gj * (p - ur) / ur
                if ee < 0: ee = 0.0
                h = u * (1 - np.exp(-ee))
            elif rule == 'R':
                # refuge: NO forecast and no memory; consumers take whatever is above a fixed residual of the stock they meet
                h = u - (1 - e) * ur
                h = 0.0 if h < 0 else h
                ee = -np.log(max(1 - h / u, 1e-12)) if u > 0 else 0.0
            else:
                if gj > 0:
                    h = p - (1 - e) * ur
                    h = 0.0 if h < 0 else (u if h > u else h)
                    ee = -np.log(max(1 - h / u, 1e-12)) if u > 0 else 0.0
                else:
                    ee = Ebar; h = u * e
            uj[t] = u; hj[t] = h; pj[t] = p; ej[t] = ee; x = u - h
        if j + 1 < J:
            Fdet = np.concatenate([[kap * hj[0]], kap * hj[:-1]])
            Fin = np.maximum(0.0, Fdet + NU * Fmean[j + 1] * eta[j + 1])
    return dict(U=U, H=H, P=P, E=E, F1=F1, Fmean=Fmean)

def settle(s, g, rule, seed):
    """Reference means are the consumers' own long-run mean stock: iterate to self-consistency."""
    Uref = None
    for _ in range(4):
        out = run(40_000, s, g, rule, seed + 1, Uref); Uref = list(out['U'][:, 2000:].mean(axis=1))
    return run(300_000, s, g, rule, seed, Uref), Uref

def h_hist(x, bins=400):
    c, edges = np.histogram(x, bins=bins); w = edges[1] - edges[0]; p = c[c > 0] / c.sum()
    return -(p * np.log(p)).sum() + np.log(w) + (np.count_nonzero(c) - 1) / (2 * len(x))
def mi_hist(x, y, bins=50):
    c, _, _ = np.histogram2d(x, y, bins=bins); n = c.sum(); p = c / n
    px, py = p.sum(1, keepdims=True), p.sum(0, keepdims=True); m = p > 0
    raw = (p[m] * np.log(p[m] / (px @ py)[m])).sum()
    return raw - (np.count_nonzero(c) - np.count_nonzero(px) - np.count_nonzero(py) + 1) / (2 * n)

print("== estimator tests on known answers")
rng = np.random.default_rng(0); z = rng.normal(size=290_000)
print(f"  entropy of a unit Gaussian: {h_hist(z):.4f} (exact {0.5*np.log(2*np.pi*np.e):.4f})")
for rho in (0.5, 0.9, 0.98):
    y = rho * z + np.sqrt(1 - rho * rho) * rng.normal(size=len(z))
    print(f"  information of a Gaussian pair, correlation {rho}: {mi_hist(z, y):.4f} (exact {-0.5*np.log(1-rho*rho):.4f})")

B = 10_000
def report(label, out, Uref, g):
    U, H, P, E, Fm = out['U'][:, B:], out['H'][:, B:], out['P'][:, B:], out['E'][:, B:], out['Fmean']
    print(f"  {label}")
    print("    j  mean supply  uptake/supply  cv^2 x1e4  lag-1 corr  effort=0   A exact  A gauss-eq  I(next;last) hist.   gauss-eq | value by matched removal / first-order formula")
    for j in range(J):
        u = U[j]; fin = (out['F1'][B:] if j == 0 else kap * H[j-1].mean() * np.ones(1)); msup = fin.mean()
        cv2 = u.var() / u.mean() ** 2; rho = np.corrcoef(u[:-1], u[1:])[0, 1]
        if j == 0: A_ex = np.nan; A_g = np.nan
        else:
            sd = NU * Fm[j]; A_ex = h_hist(u) - 0.5 * np.log(2 * np.pi * np.e * sd * sd); A_g = 0.5 * np.log(u.var() / (sd * sd))
        I1 = mi_hist(u[:-1], u[1:]); I1g = -0.5 * np.log(1 - rho * rho)
        # value: a lone reader whose effort modulation is m (uhat - mean)/Uref, with uhat = the crowd's forecast P
        uh = P[j] - P[j].mean(); phiE = np.where(E[j] > 1e-9, (1 - np.exp(-E[j])) / np.maximum(E[j], 1e-9), 1.0)
        gain = np.mean(uh / Uref[j] * u * phiE)
        sh = np.roll(uh, len(uh) // 2); gain0 = np.mean(sh / Uref[j] * u * phiE)
        pred = phi * (1 - theta * g[j]) * uh.var() / Uref[j]
        print(f"    {j+1}  {msup:10.5f}  {H[j].mean()/msup:10.4f}  {cv2*1e4:10.2f}  {rho:9.4f}  {np.mean(E[j] <= 0):8.4f}  {A_ex:7.3f}  {A_g:8.3f}  {I1:12.3f}  {I1g:13.3f} |"
              f" {(gain-gain0)/u.mean():.3e} / {pred/u.mean():.3e}  ratio {(gain-gain0)/pred:6.3f}")
    tot = sum(H[j].mean() for j in range(J))
    print(f"    summed uptake over the chain / external feed: {tot/out['F1'][B:].mean():.4f};  uptake at position 1 / feed: {H[0].mean()/out['F1'][B:].mean():.4f}")

for s in (0.03, 0.10):
    print(f"\n== feed innovation sd {s} (feed cv {s/np.sqrt(1-a*a):.3f}); conversion noise {NU} of mean flux; a={a} e={e} r0={r0} kappa={kap}")
    for label, g, rule in [("constant-fraction chain (g=0): the KL08 baseline", [0.0] * J, 'A'),
                           ("forecasting chain, mass-action effort rule, g=1 at every position", [1.0] * J, 'A'),
                           ("forecasting chain, exact constant escapement at every position", [1.0] * J, 'B'),
                           ("forecasting chain, mass-action effort rule, g=2 (open-access level of I003)", [2.0] * J, 'A'),
                           ("CONTROL added after review: refuge rule, no forecast and no memory (same uptake slope as g=1); value column not meaningful", [1.0] * J, 'R')]:
        out, Uref = settle(s, g, rule, 20261218)
        report(label, out, Uref, g)
