"""Fixed-supply control (K14) on the branch the linear analysis says grows. Revised after review.
A nonlinear, mass-conserving version of the model: stock U >= 0, feed F >= 0 with mean 1,
efforts and harvested fractions clipped to their physical ranges. Two harvest geometries:
  'window' : mass action over the step, residual X = U exp(-E)          (crowding theta(Ebar) ~ 1/2)
  'pulse'  : instantaneous split, residual X = U (1 - h), h in [0, 1]   (no crowding, theta = 0; hypothetical)
Both have the same linearisation x = rho (u - g uhat), rho = exp(-Ebar), and the same mean harvest.

Reported per g:
  uptake / feed. It cannot exceed 1: the simulator conserves mass, so this is an identity, not a test.
  the part of uptake due to forecasts: uptake minus that of a constant harvest at the run's time-averaged fraction.
  information about the next stock, EXACT: U_t = forecast_t + eps_t with eps Gaussian and independent of the
     past (the feed's clipping at zero does not bind at these amplitudes), so I(U_t; past) = h(U) - h(eps);
     h(U) from a 1000-bin histogram (bias about 0.005 nats). This replaces the Gaussian-equivalent figure of
     the first version, which overstates the information once the stock is bimodal. Method as in review/R3.
  one consumer's share per unit of modulation, Cov(forecast, uptake per unit effort), relative to g = 0.

What can fail: for g below the instability the share per unit of modulation is compared with the first-order
prediction (1 - theta g) V_p(g)/V_p(0) of theory (4.3) with (2.1). One process, seeds 0 and 1."""
import numpy as np
from common import Vp_closed, theta_mass_action

def h_hist(x, nb=1000):
    c, edges = np.histogram(x, bins=nb); p = c[c > 0] / c.sum()
    return float(-(p * np.log(p)).sum() + np.log(edges[1] - edges[0]))

def run(geom, g, n=120000, a=0.5, r0=0.95, Ebar=0.2, sdf=0.05, seed=0):
    rng = np.random.default_rng(seed)
    rho = np.exp(-Ebar); hbar = 1 - rho; se = sdf * np.sqrt(1 - a * a)
    eps = rng.standard_normal(n) * se
    f = 0.0; X = 1.0 / (1 - r0 * rho) * rho; Uref = 1.0 / (1 - r0 * rho)     # undisturbed mean stock
    U_ = np.empty(n); Uh_ = np.empty(n); up_ = np.empty(n); per_ = np.empty(n)
    for t in range(n):
        Uhat = r0 * X + 1.0 + a * f                      # exact conditional mean of the stock (feed unclipped)
        f = a * f + eps[t]; U = r0 * X + max(1.0 + f, 0.0)
        z = g * (Uhat - Uref) / Uref                     # modulation: linearised depletion is g * uhat
        if geom == 'window':
            E = max(Ebar + z, 0.0); X = U * np.exp(-E); per = U * (-np.expm1(-E) / E) if E > 1e-12 else U
        else:
            h = min(max(hbar + rho * z, 0.0), 1.0); X = U * (1 - h); per = U
        U_[t] = U; Uh_[t] = Uhat; up_[t] = U - X; per_[t] = per
        Uref += 0.001 * (U - Uref)                       # consumers track the mean stock slowly
    b = n // 5; U_, Uh_, up_, per_ = U_[b:], Uh_[b:], up_[b:], per_[b:]
    info = h_hist(U_) - 0.5 * np.log(2 * np.pi * np.e * se * se)
    val = np.cov(Uh_, per_)[0, 1]
    hm = np.mean(up_ / U_)                               # time-averaged harvested fraction
    matched = hm / (1 - r0 * (1 - hm))                   # uptake of a constant fraction hm, no forecast
    return up_.mean(), info, val, U_.mean(), U_.std() / U_.mean(), up_.mean() - matched

a, r0, Ebar = 0.5, 0.95, 0.2
r_eff = r0 * np.exp(-Ebar); th = float(theta_mass_action(np.array([Ebar]))[0])
print(f"r_eff = {r_eff:.3f}; linear instability at g_c = {1+1/r_eff:.3f}; window crowding limit 1/theta = {1/th:.3f}")
ok = True; tab = {}
for geom in ('window', 'pulse'):
    print(f"\ngeometry: {geom}")
    print("   g      uptake/feed  part due to forecasts  exact info about next stock (nats)  share per unit modulation (rel. g=0)  first-order prediction  cv(stock)")
    for g in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 2.2, 2.4, 3.0, 4.0, 6.0, 20.0):
        res = np.array([run(geom, g, seed=s) for s in (0, 1)]).mean(0); up, info, val, mU, cv, part = res
        if g == 0.0: v00 = val
        rel = val / v00
        pred = (1 - (th if geom == 'window' else 0.0) * g) * Vp_closed(a, r_eff, g) / Vp_closed(a, r_eff, 0.0) if g < 1 + 1 / r_eff else float('nan')
        if g <= 2.0: ok &= abs(rel - pred) < 0.03
        tab[(geom, g)] = (up, info, rel, part)
        print(f"   {g:<5}  {up:.4f}       {part:+.4f}                {info:6.3f}                              {rel:+8.3f}                              {pred:+8.3f}                {cv:.3f}")
p3, p0, p20 = tab[('pulse', 3.0)], tab[('pulse', 0.0)], tab[('pulse', 20.0)]
print(f"\npulse geometry: exact information {p0[1]:.2f} nats undisturbed, {p3[1]:.2f} at g = 3 (the largest), {p20[1]:.2f} at g = 20")
print(f"pulse geometry: uptake/feed {p0[0]:.4f} undisturbed, {p3[0]:.4f} at g = 3, of which {p3[3]:.4f} is due to forecasts")
# the law (5.1) closed on the measured functions with the EXACT information as ceiling (pulse geometry)
G = np.array([g for (ge, g) in tab if ge == 'pulse']); Q = np.array([tab[('pulse', g)][1] for g in G]); RHO = np.array([tab[('pulse', g)][2] for g in G])
print("law (5.1) closed on the measured share and the exact information (pulse geometry): stable fixed points (q*, g*)")
for R0 in (1.5, 4.0, 20.0):
    for chi in (0.5, 2.0):
        q = np.linspace(1e-4, G[-1] / chi, 400001); gg = chi * q
        hh = R0 * np.interp(gg, G, RHO) * (1 - q / np.interp(gg, G, Q)) - 1
        idx = np.where((hh[:-1] > 0) & (hh[1:] <= 0))[0]
        print(f"   R0={R0:<4} chi={chi}: {[(round(float(q[i]), 3), round(float(chi * q[i]), 2)) for i in idx]}; dq/dt at the largest g: {'+' if hh[-1] > 0 else '-'}")
print("FIRST-ORDER SHARE AGAINST SIMULATION (g <= 2):", "PASS" if ok else "FAIL")
