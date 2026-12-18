"""I006 check for question 1: reacting against committing.

Formulas under test (theory note, Result 1), all as fractions of Var(u):

 (1.2) pure lead L, supply a sum of independent first-order components with
       variance shares w_i and one-step correlations a_i:
         full state    P_state(L) = sum w_i a_i^(2L)
         reactive      rho(L)^2   = (sum w_i a_i^L)^2
         loss          P_state - rho^2 = variance of a_i^L over the shares.
 (1.3) a consumer whose capacity is a first-order lag of the present supply,
       e_t = b e_{t-1} + (1 - b) u_{t-1}, facing a first-order supply:
         Corr(e_t, u_t)^2 = a^2 (1 - b^2) / (1 - a^2 b^2)
       (continuous-time limit tau_c / (tau_c + tau_r)).
 (1.4) the same lag kernel with the cost on the commitment: the valued
       fraction is (sum_s w(s) a^s)^2 = ((1 - b) a / (1 - a b))^2, and a
       full-state reader gets exactly the same (zero loss, first-order supply).

What would contradict them.
 A. A first-order supply (one component) with P_state - rho^2 different from
    zero, or a simulated regression in which adding the second-to-last value
    raises the explained fraction at any lead by more than sampling error.
 B. A two-component supply whose simulated explained fractions (present
    value alone; both components) differ from (1.2) by more than 4 standard
    errors, or with a loss that is not positive at L >= 1.
 C. A simulated squared correlation of the lagged capacity with the supply
    differing from (1.3) by more than 4 standard errors.
 D. Nonlinear part: with mass-action uptake and a supply fluctuation of 25
    per cent, the valued part by matched removal for the reactive consumer,
    divided by that of the full-state consumer (equal modulation depth),
    differing from rho(L)/sqrt(P_state(L)) by more than 4 standard errors.

Amended after the independent review (review.md, "Measurement").
 Parts A to C are sampled identities of linear Gaussian prediction: they test
 the code and the algebra, not a claim that could be false of a physical
 system. Part D is NOT a check: the test consumer is negligible and there is
 no carry-over, so for jointly Gaussian signal and supply the covariance of
 any function of the signal with the supply is the covariance of the signal
 with the supply times the mean slope of the function (Stein's lemma), and
 the ratio of the two valued parts equals rho/sqrt(P_F) exactly whatever the
 clipping or the uptake curve. It is kept as an illustration and its FAIL
 flag is no longer counted. The brief's constraint 5 (a nonlinear case with
 a check that can fail) is therefore NOT met for Result 1 by this script.
 The reviewer's R1 part B (a supply that is a nonlinear function of a
 first-order process) is a nonlinear case that could have failed.

Run: python3 check_Q1_react_vs_commit.py > out_Q1_react_vs_commit.txt
"""
import numpy as np
from lead_common import acov_components, rho2, P_state, P_window, sim_components, phi_catch

rng = np.random.default_rng(20261218)
N = 400_000


def r2(y, X):
    X = np.column_stack(X) if isinstance(X, (list, tuple)) else X
    X = X - X.mean(0)
    y = y - y.mean()
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    return 1 - ((y - X @ b) ** 2).mean() / (y ** 2).mean()


def se_r2(R2, n, tau):
    # rough standard error for a squared correlation from n/tau effective samples
    return 2 * np.sqrt(max(R2, 1e-4)) * (1 - R2) / np.sqrt(n / tau)


print("== A. one timescale: loss must be zero at every lead ==")
bad = 0
for a in (0.5, 0.9, 0.98):
    x = sim_components([1.0], [a], N, rng)[:, 0]
    for L in (1, 3, 10):
        y = x[L + 1:]
        one = r2(y, [x[1:-L]])
        two = r2(y, [x[1:-L], x[:-L - 1]])
        th = a ** (2 * L)
        se = se_r2(th, N, 1 / (1 - a))
        flag = abs(one - th) > 4 * se or (two - one) > 4 * se
        bad += flag
        print(f"a={a:4.2f} L={L:2d}  theory {th:.4f}  one symbol {one:.4f}  two symbols {two:.4f}"
              f"  se {se:.4f}  {'FAIL' if flag else 'ok'}")
print("failures:", bad)

print("\n== B. two timescales, pure lead ==")
bad = 0
for (v, a) in (([0.5, 0.5], [0.3, 0.97]), ([0.8, 0.2], [0.5, 0.99]), ([0.3, 0.7], [0.6, 0.9])):
    comp = sim_components(v, a, N, rng)
    u = comp.sum(1)
    w = np.array(v) / sum(v)
    C = acov_components(v, a, 400)
    for L in (0, 1, 2, 5, 10, 30):
        y = u[L:] if L else u
        s_one = r2(u[L:], [u[:len(u) - L]]) if L else 1.0
        s_full = r2(u[L:], comp[:len(u) - L]) if L else 1.0
        t_one, t_full = rho2(C, L), P_state(v, a, L)
        var_form = float((w * np.array(a) ** (2 * L)).sum() - (w * np.array(a) ** L).sum() ** 2)
        se = se_r2(max(t_full, 1e-3), N, 1 / (1 - max(a)))
        flag = (abs(s_one - t_one) > 4 * se or abs(s_full - t_full) > 4 * se
                or abs((t_full - t_one) - var_form) > 1e-12 or (L >= 1 and t_full - t_one <= 0))
        bad += flag
        print(f"shares {w} a={a} L={L:2d}  reactive {t_one:.4f} (sim {s_one:.4f})  full state {t_full:.4f}"
              f" (sim {s_full:.4f})  loss {t_full - t_one:.4f}  own record, 40 symbols {P_window(C, L, 40):.4f}"
              f"  {'FAIL' if flag else 'ok'}")
print("failures:", bad)

print("\n== C. capacity as a first-order lag of the present supply ==")
bad = 0
for a, b in ((0.99, 0.9), (0.9, 0.9), (0.9, 0.5), (0.5, 0.9), (0.998, 0.913)):
    x = sim_components([1.0], [a], N, rng)[:, 0]
    e = np.empty(N)
    e[0] = 0
    for t in range(1, N):
        e[t] = b * e[t - 1] + (1 - b) * x[t - 1]
    sim = np.corrcoef(e[1000:], x[1000:])[0, 1] ** 2
    th = a * a * (1 - b * b) / (1 - a * a * b * b)
    tc, tr = -1 / np.log(a), -1 / np.log(b)
    cov_frac = ((1 - b) * a / (1 - a * b)) ** 2
    sim_cov = (np.mean(e[1000:] * x[1000:]) / np.var(x)) ** 2
    se = se_r2(th, N, 1 / (1 - a))
    flag = abs(sim - th) > 4 * se or abs(sim_cov - cov_frac) > 4 * se
    bad += flag
    print(f"a={a} b={b}  tau_c={tc:6.1f} tau_r={tr:5.1f}  Corr^2 theory {th:.4f} sim {sim:.4f}"
          f"  continuous limit {tc / (tc + tr):.4f} | commitment-cost fraction (1.4) {cov_frac:.4f} sim {sim_cov:.4f}"
          f"  {'FAIL' if flag else 'ok'}")
print("failures:", bad)

print("\n== D. ILLUSTRATION, NOT A CHECK (an identity by Stein's lemma; see the header): mass-action uptake, matched removal, supply fluctuation 25 per cent ==")
# A lone forecaster among constant-effort consumers on a stock with no carry-over.
# Its effort is ebar (1 + m z_t), clipped at zero; z_t is a unit-variance signal committed at t - L.
# Matched removal: the same signal displaced in time by more than 3e5 steps (four displacements averaged).
# Uptake of the test consumer: (its effort / total effort) U (1 - exp(-total effort)): mass is conserved
# because all consumers together take U (1 - exp(-E)).
bad = 0
Ebar, ebar, m, cv = 0.5, 0.01, 1.0, 0.25
v, a = [0.5, 0.5], [0.3, 0.97]
M = 3_000_000
SHIFTS = (300_000, 800_000, 1_400_000, 2_100_000)   # removal arm: the same signal displaced far beyond
                                                     # every correlation time, so independent of the stock
for L in (1, 2, 5, 10):
    comp = sim_components(v, a, M, rng)
    u = comp.sum(1)
    U = np.clip(1 + cv * u, 0.01, None)[L:]
    react = comp.sum(1)[:M - L]
    full = (comp[:M - L] * np.array(a) ** L).sum(1)

    def take(zz):
        eff = np.clip(ebar * (1 + m * zz), 0, None)
        Et = Ebar + eff
        return eff / Et * U * (-np.expm1(-Et))

    out = {}
    for name, z in (("reactive", react / react.std()), ("full state", full / full.std())):
        d = take(z) - np.mean([take(np.roll(z, sh)) for sh in SHIFTS], axis=0)
        blocks = d[:len(d) // 5000 * 5000].reshape(-1, 5000).mean(1)
        out[name] = (d.mean(), blocks.std(ddof=1) / np.sqrt(len(blocks)))
    ratio = out["reactive"][0] / out["full state"][0]
    se = ratio * np.hypot(out["reactive"][1] / out["reactive"][0], out["full state"][1] / out["full state"][0])
    C = acov_components(v, a, 100)
    th = np.sqrt(rho2(C, L) / P_state(v, a, L))
    lin = ebar * m * cv * np.sqrt(P_state(v, a, L)) * float(phi_catch(Ebar))
    flag = abs(ratio - th) > 4 * se
    bad += flag
    print(f"L={L:2d}  valued part: reactive {out['reactive'][0]:.3e}  full state {out['full state'][0]:.3e}"
          f" (first-order formula {lin:.3e})  ratio {ratio:.3f} +- {se:.3f}  identity {th:.3f}")
print("(not counted: the ratio is an identity; the factor 0.83 to 0.84 against the first-order formula is the mean slope of the clipped modulation)")
