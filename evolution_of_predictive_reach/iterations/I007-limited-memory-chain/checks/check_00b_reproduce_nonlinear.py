"""check_00b.  Reproduce the I005 reviewer's nonlinear table (out_R4_nonlinear.txt part B) from
I007's own simulator (nl.py), before anything is built on it.  Same model and parameters
(a=0.5, e=0.3, r0=0.9, kappa=0.5, nu=0.02, 6 positions, 300,000 steps); different code, different
random numbers, weights fitted on the first half and evaluated on the second.

What would contradict: shares differing from the reviewer's by more than 0.02, or values by
matched removal by more than about 10 per cent (run-to-run scatter is shown by a second seed),
or the ratio of a four-symbol to a one-symbol reader's value not being near 1 in the passive
chain and well above 1 below exploiters.  Also here: the estimator tests promised in the
pre-registration, and whether adjustment of the weights in the running chain converges without
damping.
"""
import numpy as np, time
from nl import *
np.set_printoptions(linewidth=170, precision=4, suppress=True)
t0 = time.time()
rng = np.random.default_rng(1)
g_ = rng.normal(size=300_000)
print(f"== estimator tests: entropy of a unit Gaussian by histogram {h_hist(g_):.4f} (exact {0.5*np.log(2*np.pi*np.e):.4f})")
for rho in (0.3, 0.7, 0.95, 0.99):
    y = rho * g_ + np.sqrt(1 - rho ** 2) * rng.normal(size=len(g_))
    print(f"   mutual information of a bivariate Gaussian, correlation {rho}: histogram {mi_hist(g_[:147000], y[:147000]):.4f}, exact {-0.5*np.log(1-rho**2):.4f}")

a, e, r0, kap, NU, J, T = 0.5, 0.3, 0.9, 0.5, 0.02, 6, 300_000
c0 = r0 * (1 - e); gam_ = kap * e / (1 - c0)
REV = {  # (sigma, g, k): rows j=1..6 of (s1, s2, s4, v1, v2, v4, cv2x1e4)
 (0.03, 0, 0): [(0.966, 1.000, 1.000, 3.206e-4, 3.323e-4, 3.324e-4, 5.21), None, None, None, None, (0.999, 0.999, 1.000, 2.878e-4, 2.882e-4, 2.887e-4, 4.26)],
 (0.03, 1, 1): [(0.729, 0.972, 1.000, 6.435e-5, 1.048e-4, 1.093e-4, 3.22), None, (0.536, 0.945, 0.998, 3.004e-4, 7.321e-4, 7.865e-4, 15.04), None, None, (0.433, 0.942, 0.996, 3.115e-3, 9.957e-3, 1.060e-2, 169.81)],
 (0.03, 1, 2): [(0.689, 0.857, 1.000, 5.649e-5, 7.034e-5, 9.252e-5, 3.08), None, (0.304, 0.591, 0.985, 1.270e-4, 2.472e-4, 5.592e-4, 12.72), None, None, (0.080, 0.486, 0.948, 1.338e-4, 8.298e-4, 2.321e-3, 43.41)],
 (0.10, 1, 1): [(0.730, 0.972, 1.000, 7.196e-4, 1.169e-3, 1.219e-3, 35.85), None, None, None, None, (0.439, 0.914, 0.966, 3.010e-2, 8.740e-2, 9.270e-2, 1714.92)],
 (0.10, 1, 2): [(0.690, 0.857, 1.000, 6.324e-4, 7.865e-4, 1.033e-3, 34.33), None, None, None, None, (0.058, 0.510, 0.930, 8.599e-4, 8.705e-3, 2.161e-2, 415.99)],
 (0.10, 2, 1): [(0.434, 0.937, 1.000, 6.284e-5, 1.197e-3, 1.336e-3, 40.61), None, None, None, None, (0.251, 0.823, 0.949, 3.354e-2, 2.893e-1, 3.550e-1, 10380.10)],
}
cfg = [(0.03, 0.0, 0), (0.03, 1.0, 1), (0.03, 1.0, 2), (0.10, 0.0, 0), (0.10, 1.0, 1), (0.10, 1.0, 2), (0.10, 2.0, 1)]
C = len(cfg)
sig = np.array([c[0] for c in cfg]); g = np.array([c[1] for c in cfg]); kk = [c[2] for c in cfg]
ea = np.full(C, e); ra = np.full(C, r0); aa = np.full(C, a)

def run(seed, damp=0.5, iters=10, verbose=True, start=None):
    rng = np.random.default_rng(seed)
    Fin = make_feed(aa, sig, T, rng.normal(size=T))
    rows = [[] for _ in range(C)]; wts = []
    for j in range(J):
        Uref = Fin.mean(0) / (1 - c0); b = np.zeros((2, C)) if start is None else start[j].copy()
        hist_b = []
        for it in range(iters):
            U, E, H = run_stage(Fin, ea, ra, 'win', g, b, Uref, T=60_000)
            bn = np.zeros((2, C))
            for c in range(C):
                if kk[c]:
                    bn[:kk[c], c] = win_weights(U[2000:, c], kk[c])
            hist_b.append(np.max(np.abs(bn - b), axis=0))      # per chain: distance of the new regression from the weights in use
            b = (1 - damp) * b + damp * bn; Uref = (1 - damp) * Uref + damp * U[2000:].mean(0)
        U, E, H = run_stage(Fin, ea, ra, 'win', g, b, Uref)
        wts.append(b.copy())
        for c in range(C):
            st = reader_stats(U[:, c], E[:, c], Uref[c], ks=(1, 2, 4, 12))
            y = U[5000:, c]
            rows[c].append((Fin[:, c].mean(), y.var() / y.mean() ** 2 * 1e4, np.mean(E[5000:, c] <= 0), st, b[:, c].copy(), hist_b[-1][c]))
        Fin, _ = next_feed(H, kap, NU * gam_ ** (j + 1), rng.normal(size=T))
    return rows, wts

rows, wts = run(20261218)
rows2, _ = run(20261219)
print("\n== part B reproduced (seed 20261218; second seed 20261219 in square brackets for the value ratio)")
worst_s, worst_v = 0.0, 0.0
for c, (s, gg, k) in enumerate(cfg):
    print(f"\n   sigma {s}, g {gg:.0f}, exploiters' k {k}" + ("  (passive chain)" if gg == 0 else ""))
    print("    j  mean supply  cv2x1e4  effort=0 | share 1/2/4 | value by matched removal 1/2/4 symbols (ratio 4:1) [second seed] | weights | reviewer: shares, values, cv2")
    for j in range(J):
        ms, cv2, z0, st, b, _ = rows[c][j]; st2 = rows2[c][j][3]
        line = (f"    {j+1}  {ms:9.5f}  {cv2:8.2f}  {z0:7.4f} | {st['share'][1]:.3f}/{st['share'][2]:.3f}/{st['share'][4]:.3f} | "
                f"{st['G'][1]:.3e}/{st['G'][2]:.3e}/{st['G'][4]:.3e} ({st['G'][4]/st['G'][1]:6.2f}) [{st2['G'][4]/st2['G'][1]:6.2f}] | {b[:k]}")
        rv = REV.get((s, int(gg), k), [None] * 6)[j]
        if rv:
            ds = max(abs(st['share'][kq] - rv[i]) for i, kq in enumerate((1, 2, 4)))
            dv = max(abs(st['G'][kq] / rv[3 + i] - 1) for i, kq in enumerate((1, 2, 4)))
            worst_s = max(worst_s, ds); worst_v = max(worst_v, dv)
            line += f" | {rv[0]:.3f}/{rv[1]:.3f}/{rv[2]:.3f}  {rv[3]:.3e}/{rv[4]:.3e}/{rv[5]:.3e} ({rv[5]/rv[3]:.2f})  {rv[6]:.2f} | share diff {ds:.3f}, value rel diff {dv:.3f}"
        print(line)
print(f"\n   largest share difference against the reviewer's typed-in rows: {worst_s:.3f}; largest relative difference in value: {worst_v:.3f}")

print("\n== adjustment of the weights in the running chain: damping 0.5 (as the reviewer) against none, 10 rounds from zero")
rows_p, wts_p = run(20261218, damp=1.0, verbose=False)
for c, (s, gg, k) in enumerate(cfg):
    if k:
        print(f"   sigma {s}, g {gg:.0f}, k {k}: last-round change in weights by position, damped: " + " ".join(f"{rows[c][j][5]:.1e}" for j in range(J))
              + " | undamped: " + " ".join(f"{rows_p[c][j][5]:.1e}" for j in range(J)))
print(f"   time {time.time()-t0:.0f} s")
