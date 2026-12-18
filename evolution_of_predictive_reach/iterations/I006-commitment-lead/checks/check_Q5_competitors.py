"""I006 check for question 5: competitors who must commit at a lead.

Model (nonlinear, mass conserving). Stock U_{t+1} = r0 (U_t - H_t) + F_{t+1},
feed F = 1 + cv f, f first-order Gaussian with one-step correlation a. A
crowd with total effort E_t = max(Ebar + g uhat_t, 0), uhat_t its forecast of
the stock's relative deviation at t, COMMITTED AT t - L. Total uptake
H_t = U_t (1 - exp(-E_t)); the residue is U_t exp(-E_t). Test consumers of
negligible size take (their effort / E_t) H_t; their effort is
ebar (1 + gamma times their own forecast). Value by matched removal: the
consumer's forecast series displaced by more than 2e5 steps.

Formulas under test (theory note, Result 5), first order in fluctuations.

 (5.1) At g = 1 the residue is the crowd's lead-L forecast error, a moving
       average of order L - 1 of the feed's innovations with the OPEN-LOOP
       weights psi_k = sum_{j<=k} r'^j a^(k-j), r' = r0 exp(-Ebar):
          autocorrelation at lag h:  sum_{k<L-h} psi_k psi_{k+h} / sum_{k<L} psi_k^2  for h < L,
          zero for h >= L.
 (5.2) A consumer sharing the crowd's lead-L forecast:
          valued part / (ebar gamma phi(Ebar) Var(uhat_L)) = 1 - theta g.
 (5.3) A consumer committing at lead 1 (information the crowd cannot use):
          valued part / (ebar gamma phi(Ebar)) = Var(uhat_1) - theta g Cov(uhat_1, uhat_L),
       and with no carry-over Cov(uhat_1, uhat_L) = Var(uhat_L), so at
       g = 1/theta it keeps the fraction 1 - a^(2(L-1)) of its undisturbed value
       while the lead-L consumer keeps nothing.
 (5.4) Fixed supply (K14): total uptake never exceeds the feed; the part due
       to forecasts is the covariance term.

What would contradict them (small fluctuations, cv = 0.02).
 A. Residue autocorrelation at g = 1 differing from (5.1) by more than 4
    standard errors at any lag from 1 to L + 2; in particular a residue that
    is white (lags below L vanish) or structure at lags >= L.
 B. Normalised valued part of the same-lead consumer differing from
    1 - theta g by more than 0.03, or of the lead-1 consumer from (5.3) by
    more than 0.03 of its undisturbed value.
 C. A lead-1 consumer that loses its whole value at g = 1/theta for L >= 2.
 Controls: L = 1 (the lead-1 consumer then IS a member of the crowd and must
 lose everything at g = 1/theta); a white feed (a = 0: nothing to forecast at
 any lead, all values zero).
 Amended after the first run (kept as out_Q5_competitors_first_run.txt): the
 matched-removal estimate had a standard error of 0.3 to 0.5 at cv = 0.02,
 so B could not have failed and C was flagged only because survival could
 not be resolved. A zero-mean control variate now removes the term that
 carried the noise (see `valued`); tolerances are unchanged.
 Second amendment: when the crowd's effort was clipped at zero the test consumer's uptake was set
 to zero instead of (its effort) x U; this affected only cv = 0.25 at g = 1/theta (8 per cent of
 steps), where the first two runs gave 0.90 and 0.89 in place of the figures now printed.
 The runs at cv = 0.10 and 0.25 are reported, not tested (X19: the linear
 formulas are not expected to hold there).

Amended after the independent review (review.md, "Measurement" and Result 5).
 - Parts B and C at cv = 0.02 CANNOT FAIL. The "theory" figure for the lead-1
   consumer is 1 - theta g cov/var with cov and var the sample moments of the
   same run, and the measured value is that expression plus terms of second
   order in a 2 per cent fluctuation. Without carry-over the stock is
   exogenous and the crowd does not act on it. They are sampled identities.
   The white-feed control cannot fail either (every forecast is identically
   zero), nor the L = 1 control (one series compared with itself). Part A
   without carry-over is an identity of a first-order autoregression; its two
   cases with carry-over do test the closed-loop forecast, at 2 per cent.
 - The informative runs are those at cv = 0.10 and 0.25, compared with the
   closed forms 0 and 1 - a^(2(L-1)) = 0.469, which do not use the run's
   moments. There the first-order formulas miss in the direction X19 warns of.
 - Two normalisations are now printed for the lead-1 consumer: per unit of
   its forecast variance in the same run (as before), and as a fraction of
   its own value with no crowd forecasting (g = 0). With carry-over the
   crowd's activity shrinks the stock's variance and every forecast of it, so
   the two differ; "keeps more with carry-over" was true only of the first
   (reviewer's R4b: 0.702 and 0.423).
 - Everything here is for ONE late committer of negligible size. With a
   second crowd at lead 1 the late consumer's value goes and the early
   crowd's forecast becomes a loss (reviewer's R4).

Added after the report's first draft (part D below): a crowd with LIMITED
information. Feed with two timescales, no carry-over; the crowd is reactive
(its forecast at lead L is rho(L) times the value it saw at t - L). From
I003's (4.3'), as fractions of (own modulation x phi x Var(u)):
 (5.5) a consumer sharing the crowd's forecast:       rho(L)^2 (1 - theta g)
 (5.6) a full-state reader at the SAME lead:          P_F(L) - theta g rho(L)^2
 (5.7) a full-state reader at lead 1:                 P_F(1) - theta g rho(L)^2
so at open access among the reactive crowd (g = 1/theta) the full-state
reader at the same lead keeps P_F(L) - rho(L)^2, which is exactly the loss
of Result 1 (the variance of a_i^L over the components).
What would contradict (cv = 0.02): any of the three differing from its
formula by more than 0.01 + 4 standard errors; in particular a full-state
reader at the same lead left with nothing at g = 1/theta.

Run: python3 check_Q5_competitors.py > out_Q5_competitors.txt
"""
import numpy as np
from lead_common import phi_catch, theta_mass_action

rng = np.random.default_rng(55)
Ebar, ebar, gamma = 0.5, 1e-3, 2.0
theta = float(theta_mass_action(Ebar))
phiE = float(phi_catch(Ebar))
SHIFTS = (200_003, 450_007, 700_001)


def feed(n, a, rng):
    f = np.empty(n)
    f[0] = rng.standard_normal()
    e = rng.standard_normal(n) * np.sqrt(1 - a * a)
    for t in range(1, n):
        f[t] = a * f[t - 1] + e[t]
    return f


def run(n, a, cv, L, g, r0, rng):
    """Returns stock U, total effort E, crowd forecast uhat (relative), lead-1 forecast u1 (relative), feed F."""
    f = feed(n, a, rng)
    F = np.clip(1 + cv * f, 0.01, None)
    rp = r0 * np.exp(-Ebar)
    Umean = 1 / (1 - rp)
    U = np.empty(n)
    E = np.empty(n)
    uhat = np.zeros(n + L + 1)      # uhat[t]: crowd's forecast of relative deviation of U_t, made at t - L
    u1 = np.zeros(n + 1)            # lead-1 full-information forecast of the same
    U[0] = Umean
    fr = cv * f / Umean             # feed deviation relative to the mean stock
    for t in range(n):
        E[t] = max(Ebar + g * uhat[t], 0.0)
        ut = U[t] / Umean - 1
        # forecasts made now (linear closed-loop model, I003 eq. 4.2 with the crowd's own commitments known)
        h = rp * (ut - g * uhat[t]) + a * fr[t]
        u1[t + 1] = h
        for j in range(2, L + 1):
            h = rp * (h - g * uhat[t + j - 1]) + a ** j * fr[t]
        uhat[t + L] = h
        if t + 1 < n:
            U[t + 1] = r0 * U[t] * np.exp(-E[t]) + F[t + 1]
    return U, E, uhat[:n], u1[:n], F


def acf(x, h):
    x = x - x.mean()
    return float(np.mean(x[h:] * x[:len(x) - h]) / np.mean(x * x))


def valued(U, E, z):
    """Matched removal for a test consumer with effort ebar (1 + gamma z).

    The displaced series has the same mean as the original, so the term (difference of the two
    series) x (mean uptake per unit effort) has expectation zero; it is subtracted as a control
    variate. Without it the estimate is the same in expectation and its standard error at
    cv = 0.02 was 0.3 to 0.5 of the undisturbed value (first run)."""
    H = U * phi_catch(E)          # uptake per unit of own effort; phi(0) = 1 when the crowd's effort is at zero
    Hbar = H[5000:].mean()
    eff = lambda zz: np.clip(ebar * (1 + gamma * zz), 0, None)
    d = np.mean([(eff(z) - eff(np.roll(z, sh))) * (H - Hbar) for sh in SHIFTS], axis=0)
    d = d[5000:]
    blocks = d[:len(d) // 4000 * 4000].reshape(-1, 4000).mean(1)
    return d.mean(), blocks.std(ddof=1) / np.sqrt(len(blocks))


def psi_open(a, rp, L):
    return np.array([sum(rp ** j * a ** (k - j) for j in range(k + 1)) for k in range(L)])


N = 900_000
print(f"Ebar = {Ebar}, theta = {theta:.4f}, 1/theta = {1 / theta:.3f}, phi(Ebar) = {phiE:.4f}")

print("\n== A. the residue at g = 1 (cv = 0.02) ==")
bad = 0
for a, L, r0 in ((0.9, 1, 0.0), (0.9, 4, 0.0), (0.9, 8, 0.0), (0.9, 4, 0.6), (0.6, 3, 0.6)):
    U, E, uhat, u1, F = run(N, a, 0.02, L, 1.0, r0, rng)
    x = (U * np.exp(-E))[5000:]
    psi = psi_open(a, r0 * np.exp(-Ebar), L)
    row = []
    flag_any = False
    for h in range(1, L + 3):
        th = float(np.sum(psi[:L - h] * psi[h:]) / np.sum(psi ** 2)) if h < L else 0.0
        sim = acf(x, h)
        se = 3.0 / np.sqrt(len(x))            # generous: effective sample reduced by the moving average
        flag = abs(sim - th) > 4 * se
        flag_any |= flag
        row.append(f"{h}: {sim:+.3f} ({th:+.3f})")
    bad += flag_any
    print(f"a={a} L={L} r0={r0}: lag: simulated (theory)  " + "  ".join(row) + ("  FAIL" if flag_any else "  ok"))
print("failures:", bad)

print("\n== B, C. valued parts against the crowd's activity (cv = 0.02: sampled identities; cv = 0.10, 0.25: the informative runs) ==")
bad = 0
for cv in (0.02, 0.10, 0.25):
    for a, L, r0 in ((0.9, 4, 0.0), (0.9, 1, 0.0), (0.9, 4, 0.6), (0.0, 4, 0.0)):
        if cv > 0.02 and (L == 1 or a == 0.0 or r0 > 0):
            continue
        print(f"cv={cv} a={a} L={L} r0={r0}")
        base = {}
        for g in (0.0, 1.0, 1 / theta):
            U, E, uhat, u1, F = run(N, a, cv, L, g, r0, rng)
            Um = U.mean()
            vL, sL = valued(U, E, uhat)
            v1, s1 = valued(U, E, u1)
            varL, var1 = np.var(uhat[5000:]), np.var(u1[5000:])
            cov = np.mean((uhat[5000:] - uhat[5000:].mean()) * (u1[5000:] - u1[5000:].mean()))
            scale = ebar * gamma * phiE * Um
            if a == 0.0:
                flag = cv == 0.02 and (abs(vL) > 4 * sL + 1e-12 or abs(v1) > 4 * s1 + 1e-12)
                bad += flag
                print(f"   g={g:.2f}: white feed: valued parts {vL:.2e} +- {sL:.1e}, {v1:.2e} +- {s1:.1e} (must be zero)"
                      + ("  FAIL" if flag else "  ok"))
                continue
            if g == 0.0:
                base = {"v1": v1, "vL": vL, "var1": var1, "varL": varL}
            nL, n1 = vL / (scale * varL), v1 / (scale * var1)
            thL, th1 = 1 - theta * g, 1 - theta * g * cov / var1
            eL, e1 = sL / (scale * varL), s1 / (scale * var1)
            flag = cv == 0.02 and (abs(nL - thL) > 0.03 + 4 * eL or abs(n1 - th1) > 0.03 + 4 * e1)
            if cv == 0.02 and L >= 2 and abs(g - 1 / theta) < 1e-9:
                flag = flag or n1 < 4 * e1                       # C: lead-1 value must survive
            if cv == 0.02 and L == 1 and abs(g - 1 / theta) < 1e-9:
                flag = flag or abs(n1) > 0.03 + 4 * e1           # control: lead-1 is the crowd
            bad += flag
            total = np.mean(U * (-np.expm1(-E))) / np.mean(F)
            mean_only = np.mean(U) * np.mean(-np.expm1(-E)) / np.mean(F)
            clipped = np.mean(E <= 0)
            print(f"   g={g:.2f}: same lead {nL:+.3f} +- {eL:.3f} (theory {thL:+.3f}) | lead 1 {n1:+.3f} +- {e1:.3f} (theory {th1:+.3f};"
                  f" no carry-over form {1 - theta * g * a ** (2 * (L - 1)):+.3f}) | Var(uhat_L)/Var(uhat_1) {varL / var1:.3f}"
                  f" | of its value at g = 0: same lead {vL / base['vL']:+.3f}, lead 1 {v1 / base['v1']:+.3f}"
                  f" (forecast variance against g = 0: {varL / base['varL']:.3f}, {var1 / base['var1']:.3f})"
                  f" | uptake/feed {total:.4f}, of which covariance with forecasts {total - mean_only:+.5f}; effort at zero {clipped:.3f}"
                  + ("  FAIL" if flag else ""))
print("failures:", bad)

print("\n== Exact information (Gaussian feed, exogenous) held by the two forecasts, nats ==")
for a, L in ((0.9, 4), (0.9, 8), (0.6, 3)):
    P1, PL = a * a, a ** (2 * L)
    left = (a * a - PL) / (1 - PL)
    print(f"a={a} L={L}: about the feed at the time of use: lead 1 {-0.5 * np.log(1 - P1):.4f}, lead L {-0.5 * np.log(1 - PL):.4f};"
          f" one-step predictable fraction of the g = 1 residue (no carry-over) {left:.4f} = {-0.5 * np.log(1 - left):.4f} nats")


print("\n== D. a crowd with limited information: reactive at lead L, two-timescale feed, no carry-over ==")
from lead_common import sim_components, acov_components, rho2, P_state
bad = 0
v, av = [0.5, 0.5], [0.3, 0.97]
C = acov_components(v, av, 50)
n = 1_500_000
for cv in (0.02, 0.25):
    for L in (2, 5):
        comp = sim_components(v, av, n, rng)
        u = comp.sum(1)
        U = np.clip(1 + cv * u, 0.01, None)[L:]
        rho = C[L] / C[0]
        z_crowd = cv * rho * u[:n - L]
        z_full = cv * (comp[:n - L] * np.array(av) ** L).sum(1)
        z_one = cv * (comp[L - 1:n - 1] * np.array(av)).sum(1)      # state at t - 1 for use at t
        for g in (0.0, 1.0, 1 / theta):
            E = np.clip(Ebar + g * z_crowd, 0, None)
            scale = ebar * gamma * phiE * cv * cv * C[0]
            res = [valued(U, E, z) for z in (z_crowd, z_full, z_one)]
            th = [rho ** 2 * (1 - theta * g), P_state(v, av, L) - theta * g * rho ** 2, P_state(v, av, 1) - theta * g * rho ** 2]
            flag = cv == 0.02 and any(abs(r[0] / scale - t) > 0.01 + 4 * r[1] / scale for r, t in zip(res, th))
            if cv == 0.02 and abs(g - 1 / theta) < 1e-9:
                flag = flag or res[1][0] / scale < 4 * res[1][1] / scale
            bad += flag
            print(f"cv={cv} L={L} g={g:.2f}: shares the crowd's {res[0][0] / scale:+.4f} +- {res[0][1] / scale:.4f} ({th[0]:+.4f})"
                  f" | full state, same lead {res[1][0] / scale:+.4f} +- {res[1][1] / scale:.4f} ({th[1]:+.4f})"
                  f" | full state, lead 1 {res[2][0] / scale:+.4f} +- {res[2][1] / scale:.4f} ({th[2]:+.4f})"
                  f" | Result 1 loss {P_state(v, av, L) - rho ** 2:.4f}; effort at zero {np.mean(E <= 0):.3f}"
                  + ("  FAIL" if flag else ""))
print("failures (cv = 0.02 only is tested):", bad)
