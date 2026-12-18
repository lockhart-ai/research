"""Reviewer check R1 (I006, Result 1 and Result 6a): when does "tracking suffices" hold?

The theorist's claim: for a supply with one timescale the consumer that commits in
proportion to the present value loses nothing against a full-state reader at any lead.
Four conditions are probed. Each part says what outcome would have supported the claim
as worded in the report's headline.

 A. Reading noise. Supply first-order Gaussian (one-step correlation a); the consumer
    reads y = u + noise (white, variance nv). Reactive: commitment proportional to the
    present reading. Window: best linear in the last k readings. Closed forms from the
    covariances. The claim as worded would be supported if window/reactive = 1.
 B. A nonlinear supply with one underlying timescale: u = x^3, x first-order Gaussian.
    The supply is first-order Markov in its present value. Reactive (proportional to u)
    against the exact conditional mean (a function of the present value only).
    Theorist's (1.2) is applied with "components" = the two Hermite modes of x^3
    (shares 0.6 and 0.4, decays a^L and a^(3L)). Supported as worded if loss = 0.
 C. M01's switching drives as specified in SPEC.md: the level is redrawn (D3) or kept
    with probability 0.9 (D1) at FIXED times, every T = 100. Reactive (proportional to
    the present level) against a reader that also holds the time since the last switch.
    Pure lead L, and the lag kernel of the theorist's (6.1) with tau = 11 and 300.
    The theorist's 6a ("advance information beyond the present state does not exist",
    marked proved) would be supported if the two readers secured the same.
 D. Overdrive. Capacity is a first-order lag of a commitment c: e_t = b e_{t-1} + (1-b) c_{t-1}.
    Reactive: c = u. A controller that knows only the present u and its own e sets
    c_{t-1} = (a u_{t-1} - b e_{t-1})/(1 - b), so that e_t = a u_{t-1}. No forecast beyond
    the present value is used. "No forecast recovers the rest" is about information;
    this part measures how much of the lag's loss is recovered with none.

Run: python3 R1_tracking_conditions.py > out_R1_tracking_conditions.txt
"""
import numpy as np
from scipy.linalg import solve_toeplitz

rng = np.random.default_rng(7001)

print("== A. one timescale read through noise: value of memory at each lead ==")
print("   a     noise var   lead   reactive   window 4   window 40   window40/reactive   (noise-free reader: a^2L)")
for a, nv in ((0.9, 0.0), (0.9, 0.25), (0.9, 1.0), (0.98, 1.0)):
    for L in (0, 1, 5, 20):
        Cy = a ** np.arange(200.0)          # autocovariance of u (variance 1)
        def P(k):
            col = Cy[:k].copy(); col[0] += nv
            c = a ** (L + np.arange(k))     # Cov(u_{t+L}, y_{t-i})
            return float(c @ solve_toeplitz(col, c))
        p1, p4, p40 = P(1), P(4), P(40)
        print(f"  {a:4.2f}   {nv:5.2f}      {L:3d}    {p1:.4f}     {p4:.4f}     {p40:.4f}        {p40 / p1:.3f}             {a ** (2 * L):.4f}")
print("   Reading: with noise the window beats the reactive consumer at EVERY lead including zero, by a factor that")
print("   does not depend on the lead. So memory has value for a one-timescale supply, but it is memory for")
print("   estimating the present; the commitment is still proportional to one number, the estimate of the present state.")

print("\n== B. nonlinear supply, one underlying timescale: u = x^3, x first-order Gaussian ==")
n = 2_000_000
print("   a     lead   reactive (prop. to u)   exact conditional mean   loss     (1.2) with Hermite shares 0.6, 0.4: reactive, full, loss")
for a in (0.9, 0.97):
    x = np.empty(n); x[0] = rng.standard_normal(); e = rng.standard_normal(n) * np.sqrt(1 - a * a)
    for t in range(1, n):
        x[t] = a * x[t - 1] + e[t]
    u = x ** 3
    vu = 15.0
    for L in (1, 5, 20, 40):
        y, x0, u0 = u[L:], x[:-L], u[:-L]
        r2_react = np.corrcoef(y, u0)[0, 1] ** 2
        m = a ** (3 * L) * x0 ** 3 + 3 * a ** L * (1 - a ** (2 * L)) * x0     # E[x_{t+L}^3 | x_t]
        r2_full = np.corrcoef(y, m)[0, 1] ** 2
        w = np.array([0.6, 0.4]); d = np.array([a ** L, a ** (3 * L)])
        th_full, th_react = float(w @ d ** 2), float(w @ d) ** 2
        print(f"  {a:4.2f}   {L:3d}        {r2_react:.4f}                 {r2_full:.4f}             {r2_full - r2_react:.4f}"
              f"        {th_react:.4f}, {th_full:.4f}, {th_full - th_react:.4f}")
print("   Reading: a supply that is first-order Markov in its present value still has a loss for the proportional")
print("   consumer. The theorist's formula (1.2) gives it exactly once 'components' are read as the decaying modes")
print("   of the supply (here two), not as physically separate sources. 'One timescale' must mean one mode.")

print("\n== C. M01's switching drives: level changes only at fixed times, every T = 100 ==")
T = 100
nint = 40_000
for name, q in (("D3 (redrawn, p_stay 0.5)", 0.0), ("D1 (p_stay 0.9)", 0.8)):
    lev = np.empty(nint); lev[0] = 1.0
    keep = rng.random(nint) < (1 + q) / 2
    for i in range(1, nint):
        lev[i] = lev[i - 1] if keep[i] else -lev[i - 1]
    u = np.repeat(lev, T)
    ph = np.tile(np.arange(T), nint)                 # time since the last switch
    N = len(u)
    print(f"   {name}: pure lead L")
    print("      L    reactive: simulated (rho(L)^2)    clock-aware: simulated (closed form)    loss    clock/reactive")
    for L in (5, 11, 23, 50, 100, 150):
        y, u0, p0 = u[L:], u[:N - L], ph[:N - L]
        r_react = np.mean(y * u0) ** 2
        ns = (p0 + L) // T                            # number of switch times crossed, known from the clock
        m = u0 * q ** ns                              # exact conditional mean given level and clock
        r_full = np.mean(y * m) ** 2 / np.mean(m * m)
        s = L / T; k = int(np.floor(s)); xx = s - k
        rho = (1 - xx) * q ** k + xx * q ** (k + 1)
        Pf = (1 - xx) * q ** (2 * k) + xx * q ** (2 * k + 2)
        print(f"    {L:4d}      {r_react:.4f} ({rho ** 2:.4f})               {r_full:.4f} ({Pf:.4f})               {Pf - rho ** 2:.4f}   "
              + (f"{Pf / rho ** 2:.3f}" if rho > 0 else "  inf"))
    print(f"   {name}: capacity a first-order lag with response time tau (the theorist's (6.1)), valued by assumption 6")
    print("      tau    reactive rho_w^2   clock-aware P_F[w]   ratio of values   ratio of covariances at equal modulation depth")
    for tau in (11.0, 300.0):
        s = np.arange(0, int(40 * tau)) + 0.5
        w = np.exp(-s / tau) / tau
        # E[j | level, phase p] = level * sum_s w(s) q^(number of switches in (p, p+s])
        gain = np.array([np.sum(w * q ** np.floor((p + s) / T)) for p in range(T)]) if q > 0 else \
               np.array([np.sum(w[(p + s) < T]) for p in range(T)])
        rho_w, PF = gain.mean(), np.mean(gain ** 2)
        print(f"     {tau:5.0f}     {rho_w ** 2:.4f}             {PF:.4f}              {PF / rho_w ** 2:.3f}               {np.sqrt(PF) / rho_w:.3f}")
print("   Reading: the feed at a point is NOT first-order Markov in its present level, because the switch times are")
print("   on a clock. A reader that holds the time since the last switch secures more at every lead. Under D3 the")
print("   loss at pure lead L is (L/T)(1 - L/T). The theorist's own (6.2) uses the triangular autocorrelation of a")
print("   clocked feed, which is not that of any first-order Markov process in continuous time.")

print("\n== D. overdrive: recovering the lag's loss with no forecast ==")
n = 400_000
print("   a      b     tau_c  tau_r   Corr^2 reactive lag (1.3)   Corr^2 overdriven (a^2)   sd of commitment, overdriven / reactive   share of steps with c < -mean (needs removal) at 30 pc supply fluctuation")
for a, b in ((0.99, 0.9), (0.9, 0.9), (0.998, 0.913), (0.9, 0.5)):
    x = np.empty(n); x[0] = rng.standard_normal(); e_ = rng.standard_normal(n) * np.sqrt(1 - a * a)
    for t in range(1, n):
        x[t] = a * x[t - 1] + e_[t]
    e1 = np.zeros(n); e2 = np.zeros(n); c2 = np.zeros(n)
    for t in range(1, n):
        e1[t] = b * e1[t - 1] + (1 - b) * x[t - 1]
        c2[t - 1] = (a * x[t - 1] - b * e2[t - 1]) / (1 - b)
        e2[t] = b * e2[t - 1] + (1 - b) * c2[t - 1]
    r1 = np.corrcoef(e1[1000:], x[1000:])[0, 1] ** 2
    r2 = np.corrcoef(e2[1000:], x[1000:])[0, 1] ** 2
    neg = np.mean(1 + 0.3 * c2[1000:-1] < 0)
    print(f"  {a:5.3f}  {b:5.3f}  {-1 / np.log(a):6.1f} {-1 / np.log(b):5.1f}        {r1:.4f} ({a * a * (1 - b * b) / (1 - a * a * b * b):.4f})              {r2:.4f} ({a * a:.4f})"
          f"                 {c2[1000:-1].std() / x.std():.2f}                              {neg:.3f}")
print("   Reading: what the lag loses in correlation is recovered completely, to the one-step limit a^2, by a controller")
print("   that holds only the present value and its own state, at the price of larger swings in the commitment. With the")
print("   cost on the commitment's variance (assumption 6) those swings are what is paid for; 'no forecast recovers the")
print("   rest' is true, and so is 'nothing needs to be forecast to recover it'. The limit is the cost and the")
print("   non-negativity of building (the theorist's 3e), which the report's headline does not state.")
