"""Fixed-supply control (K14) on the branch the linear analysis says grows.
A nonlinear, mass-conserving version of the model: stock U >= 0, feed F >= 0 with mean phi = 1,
efforts and harvested fractions clipped to their physical ranges. Two harvest geometries:
  'window' : mass action over the step, residual X = U exp(-E)          (crowding theta(Ebar) ~ 1/2)
  'pulse'  : instantaneous split, residual X = U (1 - h), h in [0, 1]   (no crowding, theta = 0; hypothetical)
Both have the same linearisation x = rho (u - g uhat), rho = exp(-Ebar), and the same mean harvest.
Reported per g: total uptake / phi (cannot exceed 1), the uptake of a forecast-free consumer harvesting a
constant fraction equal to the run's time-averaged fraction (matched control), the Gaussian-equivalent information about the next
stock 0.5 ln(Var(U)/Var(U - forecast)), and the forecast-dependent return per unit modulation
Cov(forecast, uptake per unit effort) in units of its g -> 0 value. One process, seeds fixed."""
import numpy as np

def run(geom, g, n=120000, a=0.5, r0=0.95, Ebar=0.2, sdf=0.05, seed=0):
    rng = np.random.default_rng(seed)
    rho = np.exp(-Ebar); hbar = 1 - rho
    eps = rng.standard_normal(n) * sdf * np.sqrt(1 - a * a)
    f = 0.0; X = 1.0 / (1 - r0 * rho) * rho; Uref = 1.0 / (1 - r0 * rho)     # undisturbed mean stock
    U_ = np.empty(n); Uh_ = np.empty(n); up_ = np.empty(n); per_ = np.empty(n)
    r0_ = r0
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
    info = 0.5 * np.log(np.var(U_) / np.var(U_ - Uh_))
    val = np.cov(Uh_, per_)[0, 1]
    hm = np.mean(up_ / U_)                               # time-averaged harvested fraction (not stock-weighted)
    matched = hm / (1 - r0 * (1 - hm))                   # uptake of a constant fraction hm with no forecast
    # mass balance gives uptake = hw/(1 - r0 (1 - hw)) exactly, with hw the stock-weighted mean fraction;
    # uptake - matched is therefore the part due to the covariance of the harvested fraction with the stock
    return up_.mean(), info, val, U_.mean(), U_.std(), matched

r_eff = 0.95 * np.exp(-0.2)
print(f"r_eff = {r_eff:.3f}; linear instability at g_c = {1+1/r_eff:.3f}; window crowding limit 1/theta = {1/(1/0.2-1/np.expm1(0.2)):.3f}")
base = {}
for geom in ('window', 'pulse'):
    print(f"\ngeometry: {geom}")
    print("   g      uptake/phi   info about next stock (nats)   return per unit modulation (rel.)   mean stock   sd stock   uptake of a constant harvest with the same time-averaged fraction")
    v0 = None
    for g in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 2.2, 2.4, 3.0, 4.0, 6.0):
        res = np.array([run(geom, g, seed=s) for s in (0, 1)]); up, info, val, mU, sU, mt = res.mean(0)
        if g == 0.25: v0 = val / (1 - (0.4833 if geom == 'window' else 0.0) * 0.25) if False else val
        if g == 0.0: v00 = val
        rel = val / v00 if v00 != 0 else float('nan')
        print(f"   {g:<5}  {up:.4f}       {info:7.3f}                        {rel:+8.3f}                           {mU:.3f}        {sU:.4f}     {mt:.4f}")
        base[(geom, g)] = (up, info, rel, mt)
ok = all(v[0] <= 1.0 + 1e-3 for v in base.values())
print("\nuptake never exceeds the feed in any run:", ok)
print("pulse geometry: information at g = 3 against g = 0:", f"{base[('pulse',3.0)][1]:.2f} vs {base[('pulse',0.0)][1]:.2f} nats;",
      "uptake/phi:", f"{base[('pulse',3.0)][0]:.4f} vs {base[('pulse',0.0)][0]:.4f}")
for geom in ('window', 'pulse'):
    print(f"{geom}: uptake minus matched constant-harvest uptake, by g: " + ", ".join(f"{g}: {v[0]-v[3]:+.4f}" for (ge, g), v in base.items() if ge == geom))
print("K14 CONTROL:", "PASS" if ok else "FAIL")
