"""R6. Is the j^(-1/2) fall of relative variance (Result 2a) a property of by-product chains, or of
uptake that is exactly proportional to the stock?

Reviewer's algebra.  Linearise one passive stage about its means: stock deviation u' = r0 (1 - H')
u + f, by-product deviation kappa H' u, with H' the slope of uptake against stock at the mean.
The stage passes slow RELATIVE fluctuations of its supply on to the next supply with gain
    G0 = [H' / (1 - r0 (1 - H'))] x (mean supply / mean uptake).
For proportional uptake H = e U this is exactly 1, so only the averaging over carry-over lowers
relative variance and the fall is the power law of (2.1).  For saturating uptake G0 < 1 and the
fall should be geometric, about G0^2 per stage; for uptake that steepens with the stock G0 > 1.
The pre-registration lists a geometric decline as an outcome against expectation E2.

Simulation: mass-conserving, non-negative, the theorist's feed (a = 0.5, innovation sd 0.10,
coefficient of variation 0.115), r0 = 0.9, kappa = 0.5, no conversion noise, 10 positions.
Four kinetics with the same fraction taken at the mean stock (0.3), none of which forecasts
anything or holds any memory; each responds to the stock it meets:
  proportional  H = 0.3 U;
  saturating    H = Vm U/(Kh + U), Kh = mean stock;
  steepening    H = Vm U^2/(Kh^2 + U^2), Kh = twice the mean stock (uptake <= stock since Vm <= 2 Kh);
  refuge        H = max(U - S, 0), S = 0.7 x mean stock: everything above a fixed residual is taken.
Could contradict the algebra: ratios of relative variance that do not settle near G0^2.

Second purpose (aimed at Result 3).  Below position 1 and without conversion noise the theorist's
"forecast" equals the stock exactly, so a forecasting stage with activity g is the same stage as
consumers who respond to the stock they meet with uptake slope e + (1 - e) g.  The refuge rule
has slope 1 (g = 1) with no forecast: if it reproduces the theorist's growth of relative variance
by 1/e_eff^2 = 1.521 per stage and a lag-1 structure that does not change with position, then
that part of Result 3 is a property of how steeply uptake responds to the stock, not of forecasting.
"""
import numpy as np
np.set_printoptions(linewidth=170, precision=3, suppress=True)
T, J, r0, kap, a, s = 200_000, 10, 0.9, 0.5, 0.5, 0.10
rng = np.random.default_rng(7)
eps = rng.normal(0, s, T); F1 = np.empty(T); F1[0] = 1.0
for t in range(1, T): F1[t] = max(0.0, 1.0 + a * (F1[t-1] - 1.0) + eps[t])

def run(kind):
    Fin, cv2, G0s, rho = F1, [], [], []
    for j in range(J):
        Fbar = Fin.mean()
        Ub = Fbar / (1 - r0 * 0.7)                 # mean stock if the fraction taken at the mean is 0.3
        if kind == 'proportional': H = lambda u: 0.3 * u; dH = lambda u: 0.3
        elif kind == 'saturating': Kh = Ub; Vm = 0.6 * Kh; H = lambda u: Vm * u / (Kh + u); dH = lambda u: Vm * Kh / (Kh + u) ** 2
        elif kind == 'steepening': Kh = 2 * Ub; Vm = 1.5 * Ub; H = lambda u: Vm * u * u / (Kh * Kh + u * u); dH = lambda u: 2 * Vm * Kh * Kh * u / (Kh * Kh + u * u) ** 2
        else: S = 0.7 * Ub; H = lambda u: u - S if u > S else 0.0; dH = lambda u: 1.0
        U = np.empty(T); Hh = np.empty(T); x = Ub * 0.7
        for t in range(T):
            u = r0 * x + Fin[t]; h = H(u); U[t] = u; Hh[t] = h; x = u - h
        assert U.min() >= 0 and (U - Hh).min() >= -1e-15
        y = U[5000:]; cv2.append(y.var() / y.mean() ** 2); rho.append(np.corrcoef(y[:-1], y[1:])[0, 1])
        hp = dH(y.mean()); G0s.append(hp / (1 - r0 * (1 - hp)) * Fbar / Hh[5000:].mean())
        Fin = np.concatenate([[kap * Hh[0]], kap * Hh[:-1]])
    return np.array(cv2), np.array(G0s), np.array(rho)

for kind in ('proportional', 'saturating', 'steepening', 'refuge'):
    cv2, G0, rho = run(kind)
    print(f"== {kind} uptake")
    print(f"   relative variance of the stock x1e4, positions 1..{J}: {cv2*1e4}")
    print(f"   ratio between successive positions:                 {cv2[1:]/cv2[:-1]}")
    print(f"   slow-fluctuation gain squared G0^2 from the linearisation, per stage: {G0[:-1]**2}")
    print(f"   lag-1 correlation of the stock, positions 1..{J}: {rho}")
    print(f"   log-log slope of relative variance, positions 5 to 10: {np.log(cv2[9]/cv2[4])/np.log(2):+.2f}   (power law -1/2 would give -0.50 at large j; geometric decay gives a slope that steepens with j)")
