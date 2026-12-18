"""Reviewer check R3 (I003): with mass-action crowding removed (the theorist's 'pulse' geometry, theta = 0)
and the supply still fixed, does anything else cap the loop?  The linear analysis (theory 5a) says the
ceiling Q(g) = A(g) and the return coefficient R(g) diverge together at g_c = 1 + 1/r and the trait runs
to 'the edge of the linear model'.  Here the nonlinear, mass-conserving pulse model is run far beyond
g_c, and the theorist's own reinvestment law (5.1) is then closed on the MEASURED functions:

    dq/dt = lambda q [ R0 * rho(g) * (1 - q/Q(g)) - 1 ],   g = chi q,
    Q(g)   = measured information about the next stock,
    rho(g) = measured return per unit of modulation relative to g = 0.

The simulator is the theorist's `run` from checks/sim_K14_nonlinear.py (pulse geometry), copied here
unchanged except that it also returns the fraction of steps on which the harvested fraction is clipped.
Information is reported two ways: the theorist's Gaussian-equivalent 0.5 ln(Var U / Var(U - Uhat)), and the
mutual information itself.  In this model U_t = Uhat_t + eps_t with eps_t Gaussian and independent of the
past (the feed's clipping at zero never binds at these amplitudes), so I(U_t; whole past) = h(U) - h(eps)
exactly; h(U) is estimated from a 1000-bin histogram (bias of order 1000/(2n) = 0.005 nats, bin width
far below the noise sd) and h(eps) = 0.5 ln(2 pi e sigma_eps^2) is exact.
One process, fixed seeds."""
import numpy as np

def run(g, n=120000, a=0.5, r0=0.95, Ebar=0.2, sdf=0.05, seed=0):
    rng = np.random.default_rng(seed)
    rho = np.exp(-Ebar); hbar = 1 - rho
    eps = rng.standard_normal(n) * sdf * np.sqrt(1 - a * a)
    f = 0.0; X = 1.0 / (1 - r0 * rho) * rho; Uref = 1.0 / (1 - r0 * rho)
    U_ = np.empty(n); Uh_ = np.empty(n); up_ = np.empty(n); cl = 0
    for t in range(n):
        Uhat = r0 * X + 1.0 + a * f
        f = a * f + eps[t]; U = r0 * X + max(1.0 + f, 0.0)
        z = g * (Uhat - Uref) / Uref
        hraw = hbar + rho * z; h = min(max(hraw, 0.0), 1.0); cl += (h != hraw)
        X = U * (1 - h)
        U_[t] = U; Uh_[t] = Uhat; up_[t] = U - X
        Uref += 0.001 * (U - Uref)
    b = n // 5; U_, Uh_, up_ = U_[b:], Uh_[b:], up_[b:]
    info = 0.5 * np.log(np.var(U_) / np.var(U_ - Uh_))
    val = np.cov(Uh_, U_)[0, 1]                              # pulse: uptake per unit effort is U itself
    se = sdf * np.sqrt(1 - a * a)
    return up_.mean(), info, val, h_hist(U_) - 0.5 * np.log(2 * np.pi * np.e * se * se), cl / n, U_.std() / U_.mean()

def h_hist(x, nb=1000):
    c, edges = np.histogram(x, bins=nb); p = c[c > 0] / c.sum()
    return float(-(p * np.log(p)).sum() + np.log(edges[1] - edges[0]))

gs = (0.0, 0.5, 1.0, 1.5, 2.0, 2.2, 2.4, 3.0, 4.0, 6.0, 10.0, 20.0, 50.0, 200.0)
print("pulse geometry (theta = 0), r0 = 0.95, Ebar = 0.2, a = 0.5; linear instability at g_c = 2.286")
for sdf in (0.05, 0.2):
    print(f"\nfeed fluctuation {sdf}")
    print("   g       uptake/feed  info (Gaussian-equiv.)  I(U;past) exact    return per unit modulation (rel. g=0)  clipped  cv(stock)")
    tab = []
    for g in gs:
        res = np.array([run(g, sdf=sdf, seed=s) for s in (0, 1)]).mean(0)
        if g == 0.0: v0 = res[2]
        tab.append((g, res[1], res[2] / v0, res[3]))
        print(f"   {g:<6}  {res[0]:.4f}       {res[1]:6.3f}                  {res[3]:6.3f}            {res[2]/v0:+9.3f}                              {res[4]:.3f}    {res[5]:.3f}")
    G = np.array([t[0] for t in tab]); Q = np.array([t[1] for t in tab]); RHO = np.array([t[2] for t in tab])
    print(f"   largest information over all g: Gaussian-equivalent {Q.max():.3f} nats at g = {G[Q.argmax()]}; at g = 200: {Q[-1]:.3f}")
    # close the theorist's law on the measured functions (linear interpolation in g)
    print("   theorist's law (5.1) closed on these measured Q(g), rho(g):")
    for R0 in (1.5, 4.0, 20.0):
        for chi in (0.5, 2.0):
            q = np.linspace(1e-4, G[-1] / chi, 400001); g = chi * q
            h = R0 * np.interp(g, G, RHO) * (1 - q / np.interp(g, G, Q)) - 1
            idx = np.where((h[:-1] > 0) & (h[1:] <= 0))[0]            # stable fixed points (dq/dt crosses + to -)
            fp = [(round(float(q[i]), 3), round(float(chi * q[i]), 2)) for i in idx]
            k09 = Q[0] * (1 - 1 / R0)
            print(f"      R0={R0:<4} chi={chi}: stable fixed points (q*, g*) = {fp}; K09 value with undisturbed parameters {k09:.3f}; "
                  f"sign of dq/dt at the largest g simulated: {'+' if h[-1] > 0 else '-'}")
print("R3 DONE")
