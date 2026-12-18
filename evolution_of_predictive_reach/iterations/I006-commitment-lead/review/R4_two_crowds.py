"""Reviewer check R4 (I006, Result 5): is a shorter lead "private" when those who hold it are also a crowd,
and when the early crowd has limited memory on a stock with carry-over?

Independent implementation (shares no code with check_Q5_competitors.py). Nonlinear and mass
conserving: stock U_{t+1} = r0 (U_t - H_t) + F_{t+1}, total uptake H_t = U_t (1 - exp(-E_t)),
feed F = 1 + cv f, f first-order Gaussian with one-step correlation a (clipped at 0.01).
Total effort E_t = max(Ebar + gL hL_t + g1 h1_t, 0):
   hL_t  the EARLY crowd's forecast of the stock's relative deviation at t, committed at t - L;
   h1_t  the LATE crowd's forecast of the same, committed at t - 1.
Forecasts are conditional means in the linearised closed loop, each crowd knowing the other's
rule (the lead-L forecast uses its own expectation of the late crowd's future commitments).
A test consumer of negligible size with effort proportional to 1 + (its forecast) takes
(its effort) x Y_t, Y_t = U_t (1 - exp(-E_t)) / E_t. Its valued part is measured by matched
removal: mean of z_t (Y_t - Ybar) minus the same with z displaced by more than 1e5 steps.
Everything is reported as a fraction of the SAME consumer's value in the undisturbed run
(gL = g1 = 0) on the same feed, so no formula enters the measured figure.

First-order prediction (I003's (4.3'), no carry-over), theta the crowding coefficient at Ebar:
   late test consumer:    1 - theta g1 - theta gL a^(2(L-1))
   early test consumer:   1 - theta (gL + g1)
Free entry at both leads (both values zero) has the single solution g1 = 1/theta, gL = 0.

What would support the report's wording ("structure shorter than a crowd's lead stays private
to whoever commits later") without a further condition: the late consumer's value staying near
0.47 of its undisturbed value when a late crowd is present, and the early crowd keeping
gL near 1/theta under free entry at both leads.

 A. Fixed activities, cv = 0.02 and 0.25, with and without carry-over.
 B. Entry dynamics: each crowd's activity moves in proportion to its own test consumer's
    valued part, from gL = 1/theta, g1 = 0 (the theorist's configuration).
 C. Early crowd with LIMITED memory on a stock WITH carry-over (the case the theorist's
    section 8 item 4 leaves open): the crowd is reactive, hL_{t} = k x (relative stock at
    t - L), k the self-consistent regression coefficient. Readers: one sharing the crowd's
    forecast; a full-information reader at the same lead; a full-information reader at lead 1.

Exact information (the feed is Gaussian and exogenous): a lead-1 forecast holds
-(1/2) ln(1 - a^2) nats about the feed at the time of use and a lead-L forecast
-(1/2) ln(1 - a^(2L)).

Run: python3 R4_two_crowds.py > out_R4_two_crowds.txt
"""
import numpy as np

Ebar = 0.5
theta = 1 / Ebar - 1 / np.expm1(Ebar)
SHIFTS = (100_003, 170_011)


def make_feed(n, a, seed):
    rng = np.random.default_rng(seed)
    f = np.empty(n); f[0] = rng.standard_normal()
    e = rng.standard_normal(n) * np.sqrt(1 - a * a)
    for t in range(1, n):
        f[t] = a * f[t - 1] + e[t]
    return f


def run(f, a, cv, L, gL, g1, r0, crowd="full", k_react=0.0):
    n = len(f)
    F = np.clip(1 + cv * f, 0.01, None)
    rp = r0 * np.exp(-Ebar)
    Um = 1 / (1 - rp)
    fr = cv * f / Um
    U = np.empty(n); E = np.empty(n)
    hL = np.zeros(n + L + 1)       # early crowd's forecast for time index
    hF = np.zeros(n + L + 1)       # full-information lead-L forecast (a reader's; equals hL when crowd == "full")
    h1 = np.zeros(n + 2)
    U[0] = Um
    apow = a ** np.arange(L + 1)
    for t in range(n):
        Et = Ebar + gL * hL[t] + g1 * h1[t]
        if Et < 0.0:
            Et = 0.0
        E[t] = Et
        ut = U[t] / Um - 1
        x = rp * (ut - (Et - Ebar)) + a * fr[t]
        h1[t + 1] = x
        for j in range(2, L + 1):
            x = rp * (x - gL * hL[t + j - 1] - g1 * x) + apow[j] * fr[t]
        hF[t + L] = x
        hL[t + L] = x if crowd == "full" else k_react * ut
        if t + 1 < n:
            U[t + 1] = r0 * U[t] * np.exp(-Et) + F[t + 1]
    with np.errstate(divide="ignore", invalid="ignore"):
        Y = np.where(E > 1e-12, U * (-np.expm1(-E)) / np.where(E > 1e-12, E, 1), U)
    return dict(U=U, E=E, Y=Y, F=F, hL=hL[:n], hF=hF[:n], h1=h1[:n])


def value(z, Y, burn=5000):
    Yc = Y - Y[burn:].mean()
    d = np.mean([(z - np.roll(z, sh)) * Yc for sh in SHIFTS], axis=0)[burn:]
    bl = d[:len(d) // 4000 * 4000].reshape(-1, 4000).mean(1)
    return d.mean(), bl.std(ddof=1) / np.sqrt(len(bl))


print(f"Ebar = {Ebar}, theta = {theta:.4f}, 1/theta = {1 / theta:.4f}")
a, L = 0.9, 4
print(f"feed correlation a = {a}, early lead L = {L}; exact information about the feed at the time of use: lead 1 "
      f"{-0.5 * np.log(1 - a * a):.4f} nats, lead {L} {-0.5 * np.log(1 - a ** (2 * L)):.4f} nats")

print("\n== A. fixed activities of an early crowd (lead L) and a late crowd (lead 1) ==")
N = 500_000
for cv in (0.02, 0.25):
    for r0 in (0.0, 0.6):
        f = make_feed(N, a, 7100 + int(100 * cv) + int(10 * r0))
        base = run(f, a, cv, L, 0.0, 0.0, r0)
        v1_0, _ = value(base["h1"], base["Y"]); vL_0, _ = value(base["hL"], base["Y"])
        print(f"cv={cv} r0={r0}:   (values as fractions of the same consumer's undisturbed value; first-order prediction in brackets is for r0 = 0)")
        for gLm, g1m in ((1.0, 0.0), (1.0, 0.5), (1.0, 1.0), (0.5, 1.0), (0.0, 1.0)):
            gL, g1 = gLm / theta, g1m / theta
            with np.errstate(all="ignore"):
                o = run(f, a, cv, L, gL, g1, r0)
            if not np.all(np.isfinite(o["U"])) or not np.all(np.isfinite(o["h1"])):
                print(f"   gL = {gLm:.1f}/theta, g1 = {g1m:.1f}/theta:  the linear forecasting loop is unstable with carry-over at this joint activity (forecasts diverge); not evaluated")
                continue
            v1, s1 = value(o["h1"], o["Y"]); vL, sL = value(o["hL"], o["Y"])
            p1 = 1 - theta * g1 - theta * gL * a ** (2 * (L - 1)); pL = 1 - theta * (gL + g1)
            upt = np.mean(o["U"] * (-np.expm1(-o["E"]))) / np.mean(o["F"])
            mass = (np.sum(o["F"][1:]) - np.sum(o["U"][:-1] * (-np.expm1(-o["E"][:-1]))) - (1 - r0) * np.sum(o["U"][:-1] * np.exp(-o["E"][:-1]))
                    - (o["U"][-1] - o["U"][0])) / np.sum(o["F"])
            print(f"   gL = {gLm:.1f}/theta, g1 = {g1m:.1f}/theta:  late consumer {v1 / v1_0:+.3f} +- {s1 / v1_0:.3f} [{p1:+.3f}]   early consumer {vL / vL_0:+.3f} +- {sL / vL_0:.3f} [{pL:+.3f}]"
                  f"   uptake/feed {upt:.4f} (undisturbed {np.mean(base['U'] * (-np.expm1(-base['E']))) / np.mean(base['F']):.4f})   effort at zero {np.mean(o['E'] <= 0):.3f}   mass residual {mass:+.1e}")

print("\n== B. entry at both leads: each crowd's activity follows its own test consumer's valued part ==")
for cv, r0 in ((0.02, 0.0), (0.02, 0.6), (0.25, 0.0)):
    Nb = 150_000
    f = make_feed(Nb, a, 7200 + int(100 * cv) + int(10 * r0))
    base = run(f, a, cv, L, 0.0, 0.0, r0)
    v1_0, _ = value(base["h1"], base["Y"]); vL_0, _ = value(base["hL"], base["Y"])
    gL, g1 = 1 / theta, 0.0
    print(f"cv={cv} r0={r0}: start gL = 1/theta, g1 = 0")
    for it in range(31):
        o = run(f, a, cv, L, gL, g1, r0)
        v1 = value(o["h1"], o["Y"])[0] / v1_0; vL = value(o["hL"], o["Y"])[0] / vL_0
        if it % 5 == 0:
            print(f"   round {it:2d}: gL theta = {gL * theta:.3f}, g1 theta = {g1 * theta:.3f};  early value {vL:+.3f}, late value {v1:+.3f}")
        gL = max(gL + 0.6 * vL / theta, 0.0)
        g1 = max(g1 + 0.6 * v1 / theta, 0.0)

print("\n== C. early crowd reactive (one symbol) at lead L on a stock with carry-over r0 = 0.6 ==")
# The crowd's forecast is k x (relative stock at t - L), k the regression coefficient of the stock on itself at lag L
# IN THE CLOSED LOOP (self-consistent). Found by a damped fixed-point iteration; the last change in k is printed.
# First order: a reader sharing the crowd's symbol has value proportional to Var(hL) (1 - theta g) at a self-consistent
# k, so g = 1/theta is open access among the crowd whatever k is; its measured value there is the test of convergence.
# Each reader's value is divided by the standard deviation of its own forecast series (value at equal modulation
# depth) and then by the same quantity in the undisturbed run.
def per_depth(z, Y):
    v, s = value(z, Y)
    sd = z[5000:].std()
    return v / sd, s / sd


for cv in (0.02, 0.25):
    r0 = 0.6
    f = make_feed(N, a, 7300 + int(100 * cv))
    base = run(f, a, cv, L, 0.0, 0.0, r0, crowd="reactive", k_react=0.0)
    ub = base["U"] / base["U"].mean() - 1
    k0 = np.mean(ub[L:] * ub[:-L]) / np.mean(ub * ub)
    zs0 = np.roll(ub, L)                                     # the stock at t - L
    vs0 = per_depth(zs0, base["Y"])[0]; vf0 = per_depth(base["hF"], base["Y"])[0]; v10 = per_depth(base["h1"], base["Y"])[0]
    print(f"cv={cv}: undisturbed, value at equal modulation depth: one symbol at lead L / full state at lead L = {vs0 / vf0:.3f};"
          f" full state at lead L / full state at lead 1 = {vf0 / v10:.3f};  lag-L regression coefficient of the stock {k0:.3f}")
    for gm in (0.5, 1.0):
        g = gm / theta
        k, dk = k0, np.nan
        for _ in range(16):                                  # damped self-consistency
            o = run(f[:120_000], a, cv, L, g, 0.0, r0, crowd="reactive", k_react=k)
            uo = o["U"] / o["U"].mean() - 1
            knew = np.mean(uo[L:] * uo[:-L]) / np.mean(uo * uo)
            dk = knew - k
            k = k + 0.4 * dk
        o = run(f, a, cv, L, g, 0.0, r0, crowd="reactive", k_react=k)
        uo = o["U"] / o["U"].mean() - 1
        kfull = np.mean(uo[L:] * uo[:-L]) / np.mean(uo * uo)
        zs = np.roll(uo, L)
        vs, ss = per_depth(zs, o["Y"]); vf, sf = per_depth(o["hF"], o["Y"]); v1, s1 = per_depth(o["h1"], o["Y"])
        print(f"   crowd activity g = {gm:.1f}/theta: self-consistent k = {k:.3f} (last change {dk:+.4f}; lag-L coefficient in the full run {kfull:.3f});"
              f" stock variance / undisturbed {uo.var() / ub.var():.3f}")
        print(f"      value kept, at equal modulation depth, relative to the same reader undisturbed:  shares the crowd's symbol {vs / vs0:+.3f} +- {ss / vs0:.3f}"
              f" | full state, same lead {vf / vf0:+.3f} +- {sf / vf0:.3f} | full state, lead 1 {v1 / v10:+.3f} +- {s1 / v10:.3f} | effort at zero {np.mean(o['E'] <= 0):.3f}")
    print("   for comparison, the theorist's full-information crowd with the same carry-over at g = 1/theta: same lead keeps 0, lead 1 keeps 0.704 (of the value itself, not per depth)")
