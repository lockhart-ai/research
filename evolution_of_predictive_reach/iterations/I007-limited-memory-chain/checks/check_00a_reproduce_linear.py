"""check_00a.  Reproduce the I005 reviewer's linear table (out_R3_forecasters.txt part (c) and
part (e)) from I007's own code (lm.py), before anything is built on it.

What would contradict: any share, held-information figure, relative variance or crowd weight
differing from the reviewer's committed output beyond the third decimal (shares) or 0.5 per cent
(relative variance).  The reviewer's numbers are typed in below from out_R3_forecasters.txt.
Also reported, because constraint 2 asks: for every stage, whether plain adjustment of the
weights converges (spectral radius of the adjustment map) and whether a second fixed point exists.
"""
import numpy as np
from lm import *
np.set_printoptions(linewidth=170, precision=4, suppress=True)
a, e, r0, kap = 0.5, 0.3, 0.9, 0.5
c0 = r0 * (1 - e); gamma = kap * e / (1 - c0)
var = {'eps': 0.01}

REV = {  # (g, k, J): (s1, s2, s4, held, cv2)
 (1, 1, 2): (0.816, 0.938, 0.995, 1.51, 94.6), (1, 1, 4): (0.669, 0.884, 0.983, 3.16, 320.3),
 (1, 1, 6): (0.564, 0.886, 0.985, 4.96, 1254.9), (1, 1, 8): (0.495, 0.908, 0.989, 6.10, 5435.5),
 (1, 2, 2): (0.814, 0.903, 0.996, 0.99, 84.9), (1, 2, 4): (0.395, 0.540, 0.906, 1.56, 158.2),
 (1, 2, 6): (0.077, 0.509, 0.874, 2.36, 228.1), (1, 2, 8): (0.002, 0.888, 0.933, 3.45, 338.2),
 (1, 3, 2): (0.876, 0.928, 0.992, 0.86, 89.7), (1, 3, 6): (0.666, 0.690, 0.907, 2.15, 663.6),
 (2, 1, 2): (0.675, 0.864, 0.997, 1.23, 134.9), (2, 1, 6): (0.225, 0.952, 0.991, 5.13, 56360.3),
 (2, 2, 3): (0.007, 0.673, 0.939, 1.31, 326.0), (2, 3, 4): (0.043, 0.076, 0.890, 2.31, 2791.4),
}

def chain_above(J, g, k):
    f = feed_ar1(a); info = []
    for j in range(1, J):
        sols = self_consistent(f, var, e, r0, g, k)
        if not sols:
            return None, info
        sol = sols[0]; info.append((sol, len(sols)))
        u, h = stage_window(f, e, r0, g, sol['b'])
        f, _ = convert(h, kap)
    u, h = stage_window(f, e, r0, 0.0, [])
    return u, info

worst = 0.0
print("== part (c): exploiters with k symbols above a reader whose own position is constant-fraction")
print("   g k J | shares 1/2/4 (mine) | held  cv2x1e4 | reviewer's s1/s2/s4 held cv2 | max abs diff in shares | stage above: weights, pole modulus, radius of plain adjustment, plain converges, fixed points found")
for g in (1.0, 2.0):
    for k in (1, 2, 3):
        for J in (2, 3, 4, 6, 8):
            u, info = chain_above(J, g, k)
            if u is None:
                print(f"   {g:.0f} {k} {J} | no stable self-consistent state at stage {len(info)+1} (the reviewer reports the linear loop unstable here)" if (g, k) == (2.0, 2) else f"   {g:.0f} {k} {J} | NO FIXED POINT at stage {len(info)+1}")
                continue
            gam = acov(u, var, 400)
            sh, full = window_shares(gam, (1, 2, 4))
            held = 0.5 * np.log(gam[0] / (gam[0] - full))
            cv2 = gam[0] / (gamma ** (J - 1) / (1 - c0)) ** 2 * 1e4
            sol, nfp = info[-1]
            line = f"   {g:.0f} {k} {J} | {sh[0]:.3f}/{sh[1]:.3f}/{sh[2]:.3f} | {held:5.2f} {cv2:10.1f} |"
            if (int(g), k, J) in REV:
                rv = REV[(int(g), k, J)]
                d = max(abs(sh[i] - rv[i]) for i in range(3)); worst = max(worst, d)
                dcv = abs(cv2 / rv[4] - 1)
                line += f" {rv[0]:.3f}/{rv[1]:.3f}/{rv[2]:.3f} {rv[3]:.2f} {rv[4]:.1f} | {d:.4f} (cv2 rel diff {dcv:.4f}, held diff {abs(held-rv[3]):.3f})"
            else:
                line += " (not typed in) |"
            line += f" | b={sol['b']}, pole {sol['pole']:.3f}, radius {sol['rho']:.2f}, plain {'yes' if sol['plain'] else 'NO'}, {nfp} f.p."
            print(line)
print(f"   largest difference in any share against the reviewer's typed-in figures: {worst:.4f}")

print("\n== part (e): every position occupied by k-symbol exploiters (g=1), conversion noise 2 per cent, sigma 0.03")
REVE = {1: [(0.728, 0.971, 1.000, 3.22), (0.612, 0.957, 0.999, 6.88), (0.535, 0.945, 0.998, 15.11), (0.483, 0.937, 0.997, 33.76), (0.449, 0.935, 0.998, 76.04), (0.426, 0.937, 0.998, 171.71)],
        2: [(0.685, 0.854, 1.000, 3.08), (0.463, 0.704, 0.997, 6.69), (0.301, 0.592, 0.985, 12.83), (0.195, 0.526, 0.969, 21.65), (0.126, 0.494, 0.956, 32.51), (0.080, 0.488, 0.947, 44.42)]}
worst = 0.0
for k in (1, 2):
    f = feed_ar1(a); v = {'eps': 0.03 ** 2}
    for j in range(1, 7):
        sol = self_consistent(f, v, e, r0, 1.0, k)[0]
        u, h = stage_window(f, e, r0, 1.0, sol['b'])
        gam = acov(u, v, 40); sh, full = window_shares(gam, (1, 2, 4), whole=12)
        cv2 = gam[0] / (gamma ** (j - 1) / (1 - c0)) ** 2 * 1e4
        rv = REVE[k][j - 1]; d = max(abs(sh[i] - rv[i]) for i in range(3)); worst = max(worst, d)
        print(f"   k={k} j={j}: {sh[0]:.3f}/{sh[1]:.3f}/{sh[2]:.3f} cv2 {cv2:8.2f} | reviewer {rv[0]:.3f}/{rv[1]:.3f}/{rv[2]:.3f} {rv[3]:.2f} | diff {d:.4f} | b={sol['b']} radius {sol['rho']:.2f} plain {'yes' if sol['plain'] else 'NO'}")
        fk, nz = convert(h, kap, f'eta{j+1}'); v[f'eta{j+1}'] = (0.02 * gamma ** j) ** 2
        f = add(fk, nz)
print(f"   largest difference in any share: {worst:.4f}")
