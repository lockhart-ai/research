"""I006 check for question 6: numbers for M01, in M01's units.

M01 (SPEC.md, read-only): autocatalyst decay 1/kappa = 11; drive switch
interval t_switch = 100; region length 25; travelling-drive speed c = 0.25;
substrate diffusion length 4.5 to 10 (5.8 at the mean feed); pulse number
adjusts by division over several hundred time units (I002: the shortfall
after a mismatch starts to close at about 100 and is half closed at 326).

Formula under test (theory note, Result 6). A capacity that follows the local
feed as a first-order lag with response time tau and unit gain, e' = (u - e)/tau,
has with the feed a covariance, as a fraction of the feed's variance,
    C_f = integral_0^inf (1/tau) exp(-s/tau) rho(s - Delta) ds,                (6.1)
rho the feed's autocorrelation at a point and Delta a preview (the capacity
responds to the feed that will arrive Delta later). For a feed redrawn
independently every T (drives D3 and D2 at a point), rho(s) = max(0, 1 - |s|/T)
and, without preview,
    C_f = 1 - (tau/T) (1 - exp(-T/tau)).                                        (6.2)
For D1 (keeps its level with probability 0.9 at each switch) rho at lag
(k + x) T is (1 - x) 0.8^k + x 0.8^(k+1).

What would contradict it.
 A. A simulated covariance fraction (feed redrawn every T = 100 at steps of
    0.5, capacity integrated as a lag, with and without preview) differing
    from (6.1) by more than 4 standard errors, or (6.2) differing from the
    numerical integral by more than 1e-4.
The tables that follow are consequences of (6.1) and of numbers measured in
I002 (under review); they are predictions, not checks.

Amended after the independent review (review.md, Result 6).
 - Direction. The pattern of D2 moves toward larger x. The arm in which the
   arrangement LEADS the feed is the one in which each point receives the
   fields that stood a distance d toward smaller x: new(x) = old(x - d).
   The fields are carried WITH the pattern. The first version of part F
   called this "upstream", which by the natural reading (moving the fields
   toward smaller x) is the other arm. Part F now prints the index map.
 - Both fields are displaced, so the amplitude (tau = 11) is displaced too;
   it is now included in part F. For it the leading arm gains only at small
   d and loses at d of about 18 or more, so the test should be run at d of 6
   to 10 (reviewer's R5).
 - The figures in per cent are conversions by analogy (assumptions 16, 17)
   from I002's -5.3 per cent, whose interval is -9.1 to -1.5 and which is
   under review. They are not predictions of a number.
 - M01's D1 and D3 switch on a fixed clock, so the time since the last
   switch is information the present level does not hold (reviewer's R1 part
   C). Nothing here uses it.

Run: python3 check_Q6_m01_numbers.py > out_Q6_m01_numbers.txt
"""
import numpy as np

T0 = 100.0


def rho_markov(s, T, q):
    s = np.abs(s) / T
    k = np.floor(s)
    x = s - k
    return (1 - x) * q ** k + x * q ** (k + 1) if q > 0 else np.where(k == 0, 1 - x, 0.0)


def C_f(tau, T, Delta=0.0, q=0.0):
    s = np.linspace(0, 60 * tau, 600_001)
    w = np.exp(-s / tau) / tau
    y = w * rho_markov(s - Delta, T, q)
    return float(np.sum((y[1:] + y[:-1]) * 0.5) * (s[1] - s[0]))


def best_shift(tau, T, Dmax, q=0.0):
    ds = np.linspace(0, Dmax, 41)
    vals = [C_f(tau, T, d, q) for d in ds]
    i = int(np.argmax(vals))
    return ds[i], vals[i]


print("== A. the covariance fraction against a direct simulation ==")
rng = np.random.default_rng(6)
bad = 0
h = 0.5
n = 4_000_000
levels = rng.choice([-1.0, 1.0], size=n // int(T0 / h) + 2)
u = np.repeat(levels, int(T0 / h))[:n]
for tau, Delta in ((11.0, 0.0), (11.0, 8.0), (11.0, 23.0), (300.0, 0.0), (300.0, 23.0), (300.0, 40.0), (50.0, 30.0)):
    sh = int(round(Delta / h))
    drive = np.roll(u, -sh)                      # the feed that will arrive Delta later
    e = np.empty(n)
    x = 0.0
    k = h / tau
    for t in range(n):
        x += k * (drive[t] - x)
        e[t] = x
    lo = int(20 * tau / h)
    prod = (e * u)[lo:n - sh - 1]
    blocks = prod[:len(prod) // 20000 * 20000].reshape(-1, 20000).mean(1)
    sim, se = prod.mean(), blocks.std(ddof=1) / np.sqrt(len(blocks))
    th = C_f(tau, T0, Delta)
    closed = 1 - (tau / T0) * (1 - np.exp(-T0 / tau))
    flag = abs(sim - th) > 4 * se + 0.003 or (Delta == 0 and abs(th - closed) > 1e-4)
    bad += flag
    print(f"tau={tau:6.1f} preview={Delta:5.1f}: simulated {sim:.4f} +- {se:.4f}; (6.1) {th:.4f}"
          + (f"; closed form (6.2) {closed:.4f}" if Delta == 0 else "") + ("  FAIL" if flag else "  ok"))
print("failures:", bad)

print("\n== B. M01 as built: how much of the local feed each capacity tracks ==")
print("   capacity            tau    D1 (p_stay 0.9)   D3 or D2 at a point   ratio D3/D1")
for name, tau in (("amplitude", 11.0), ("number, tau=200", 200.0), ("number, tau=300", 300.0), ("number, tau=450", 450.0)):
    d1, d3 = C_f(tau, T0, 0.0, 0.8), C_f(tau, T0, 0.0, 0.0)
    print(f"   {name:18s} {tau:6.1f}      {d1:.3f}              {d3:.3f}              {d3 / d1:.3f}")
print("   I002 (under review) measured, as the cost of breaking the relation to the drive, pulse count over (0, 200]:")
print("   D1 -20.1% [-26.2, -14.0]; D3 inside an interval -5.3% [-9.1, -1.5]; ratio 0.26 (from the intervals, about 0.06 to 0.65).")

print("\n== C. M01 as built, travelling drive D2: what a preview could add ==")
print("   preview available through the substrate: diffusion length / speed = 4.5/0.25 = 18, 5.8/0.25 = 23, 10/0.25 = 40")
for name, tau in (("amplitude", 11.0), ("number, tau=300", 300.0)):
    base = C_f(tau, T0)
    for Dmax in (18.0, 23.0, 40.0):
        d, v = best_shift(tau, T0, Dmax)
        print(f"   {name:16s} tau={tau:5.0f}: no preview {base:.3f}; best shift within {Dmax:4.0f}: {d:5.1f} -> {v:.3f}"
              f" (relative gain {v / base - 1:+.3f}); full shift {Dmax:4.0f} -> {C_f(tau, T0, Dmax):.3f}")
print("   In I002's units (tracking under D3 worth 5.3% of the pulse count, 4.9% of consumption):")
for name, tau, worth in (("amplitude, on consumption", 11.0, 4.9), ("number, on pulse count", 300.0, 5.3)):
    base = C_f(tau, T0)
    for Dmax in (18.0, 23.0, 40.0):
        d, v = best_shift(tau, T0, Dmax)
        print(f"   {name:28s} preview up to {Dmax:4.0f}: {worth * (v / base - 1):+.2f} per cent (interval of the measured worth"
              f" gives {1.5 * (v / base - 1):+.2f} to {9.1 * (v / base - 1):+.2f})")

print("\n== D. the travelling drive at other speeds, same geometry (region 25, substrate length 5.8) ==")
print("   c      T=25/c  preview=5.8/c |  amplitude (tau 11): no preview, with, relative gain |  number (tau 300): no preview, with, relative gain")
for c in (0.02, 0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0):
    T, D = 25.0 / c, 5.8 / c
    row = []
    for tau in (11.0, 300.0):
        base = C_f(tau, T)
        d, v = best_shift(tau, T, D)
        row.append(f"{base:.3f}  {v:.3f}  {v / base - 1:+.3f}")
    print(f"   {c:5.2f} {T:7.1f}  {D:7.1f}      |  " + "   |  ".join(row))

print("\n== E. what the medium would have to carry for the number of pulses ==")
for tau in (200.0, 300.0, 450.0):
    base = C_f(tau, T0)
    print(f"   tau={tau:.0f}: no preview {base:.3f}; " + "; ".join(
        f"preview {D:.0f} (= {0.25 * D:.0f} length units upstream): {C_f(tau, T0, D):.3f}" for D in (40.0, 100.0, 200.0, 300.0, 400.0)))

print("\n== F. a test that the restart facility allows: fields displaced along the travelling pattern at a fork ==")
# Lag model (tau = 300, 200, 450 for the pulse number; tau = 11 for the amplitude), feed redrawn every T = 100.
# The pattern moves toward larger x at c = 0.25. LEADING arm: new(x) = old(x - d), each point receives the fields
# that stood d toward smaller x, so the arrangement is where the feed will be d/c later; in the lag model the
# capacity is replaced by its own value d/c later. LAGGING arm: new(x) = old(x + d), capacity replaced by its
# value d/c earlier. Independent arm: capacity from an independent history (I002's independent arm). Afterwards
# the lag dynamics run on under the actual feed. Reported: the change in the mean of capacity x feed over
# (0, 200] after the fork, as a fraction of the size of the change in the independent arm; and, for the pulse
# number only, that fraction times I002's -5.3 per cent (a conversion by analogy; interval of the 5.3: 1.5 to 9.1).
rng = np.random.default_rng(66)
h = 1.0
n = 3_000_000
nT = int(T0 / h)
lev = rng.choice([-1.0, 1.0], size=n // nT + 2)
u = np.repeat(lev, nT)[:n]
lev2 = rng.choice([-1.0, 1.0], size=n // nT + 2)
u2 = np.repeat(lev2, nT)[:n]
W = int(200 / h)
for tau in (200.0, 300.0, 450.0, 11.0):
    k = h / tau
    def lag(drive):
        e = np.empty(n); x = 0.0
        for t in range(n):
            x += k * (drive[t] - x); e[t] = x
        return e
    e, e2 = lag(u), lag(u2)
    forks = np.arange(int(20 * max(tau, 300.0)), n - W - 500, 137)      # fork times at every phase of the interval
    decay = (1 - k) ** np.arange(W)                          # a displaced start decays as (1 - k)^j
    idx = forks[:, None] + np.arange(W)[None, :]
    Uw = u[idx]
    def window_change(e_start):
        diff = (e_start - e[forks])[:, None] * decay[None, :]
        return float(np.mean(diff * Uw))
    indep = window_change(e2[forks])
    print(f"tau={tau:.0f}: independent arm changes the window mean by {indep:+.4f} (the unit below)")
    for D in (23, 40, 70, 100):
        lead = window_change(e[forks + int(D / h)])
        lagg = window_change(e[forks - int(D / h)])
        conv = (f" -> {5.3 * lead / abs(indep):+.1f}% and {5.3 * lagg / abs(indep):+.1f}% of the pulse number by analogy"
                f" (lagging arm, interval {1.5 * lagg / abs(indep):+.1f} to {9.1 * lagg / abs(indep):+.1f})") if tau > 50 else ""
        print(f"     d = {0.25 * D:5.1f} length units ({D:3d} time units): leading arm new(x)=old(x-d) {lead / abs(indep):+.3f},"
              f" lagging arm new(x)=old(x+d) {lagg / abs(indep):+.3f}" + conv)
