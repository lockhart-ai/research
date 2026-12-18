"""I008 review R3b: the report's calibrations, contrasts and displacement table recomputed from the committed
outputs with the reviewer's own code, and the headline intervals with the reviewer's own statistics:
Student t (as registered), percentile bootstrap and bootstrap-t over histories (100 000 resamples),
an exact sign-flip test (4096 assignments), and the ratio-of-means form of each percentage."""
import itertools, sys
import numpy as np
from scipy import stats
import rv

rng = np.random.default_rng(20261218)
B = 100000
SIGNS = np.array(list(itertools.product([1, -1], repeat=12)))


def describe(name, diff, ref, bonf=False):
    """diff, ref: per-history arrays. Per cent of ref, history by history."""
    x = 100 * diff / ref
    n = len(x)
    m, lo, hi = rv.tci(x)
    idx = rng.integers(0, n, size=(B, n))
    xb = x[idx]; mb = xb.mean(axis=1); sb = xb.std(axis=1, ddof=1) / np.sqrt(n)
    pl, ph = np.quantile(mb, [0.025, 0.975])
    tt = (mb - m) / np.where(sb > 0, sb, np.nan); se = x.std(ddof=1) / np.sqrt(n)
    q = np.nanquantile(tt, [0.025, 0.975]); btl, bth = m - q[1] * se, m - q[0] * se
    p_flip = np.mean(np.abs((SIGNS[:, :n] * x).mean(axis=1)) >= abs(m) - 1e-12) if n == 12 else np.nan
    rom = 100 * diff.mean() / ref.mean()
    s = f"{name:58s} {m:+7.2f} t95 [{lo:+6.2f}, {hi:+6.2f}] boot [{pl:+6.2f}, {ph:+6.2f}] boot-t [{btl:+6.2f}, {bth:+6.2f}] sign-flip p {p_flip:.4f} ratio of means {rom:+6.2f} positive {int((x > 0).sum())}/{n}"
    if bonf:
        _, l2, h2 = rv.tci(x, 1 - 0.05 / 3); pl2, ph2 = np.quantile(mb, [0.05 / 6, 1 - 0.05 / 6])
        s += f" | Bonferroni t [{l2:+6.2f}, {h2:+6.2f}] boot [{pl2:+6.2f}, {ph2:+6.2f}]"
    print(s)
    return x


def zone_tot(H, i, z, b0=1):
    return H["zone"][i][b0:, :, z, 0].sum(axis=1).mean()


def stage(far_c, near_c, far, far2):
    hf, hn = rv.load(far_c), rv.load(near_c)
    X = {s: rv.per_hist(hf, s, rv.win_n) for s in (1, -1, far, -far, far2)}
    R = 0.5 * (X[far] + X[-far])
    print(f"\n=== far condition {far_c} (12 histories), near condition {near_c}; window (100, 800] ===")
    print(f"far arms: ring count {R.mean():.2f}; low-x edges {np.mean([0.5 * (rv.per_hist(hf, far, lambda H, i: zone_tot(H, i, 0)) + rv.per_hist(hf, -far, lambda H, i: zone_tot(H, i, 0)))]):.2f}, "
          f"high-x edges {np.mean([0.5 * (rv.per_hist(hf, far, lambda H, i: zone_tot(H, i, 2)) + rv.per_hist(hf, -far, lambda H, i: zone_tot(H, i, 2)))]):.2f}, "
          f"middles {np.mean([0.5 * (rv.per_hist(hf, far, lambda H, i: zone_tot(H, i, 1)) + rv.per_hist(hf, -far, lambda H, i: zone_tot(H, i, 1)))]):.2f}")
    describe("calibration 1: arm +1 minus arm -1", X[1] - X[-1], R)
    describe(f"calibration 2: arm +{far} minus arm -{far}", X[far] - X[-far], R)
    describe(f"calibration 3: arm +{far} minus arm +{far2}", X[far] - X[far2], R)
    Z = {(s, z): rv.per_hist(hf, s, lambda H, i: zone_tot(H, i, z)) for s in (1, -1, far, -far) for z in (0, 1, 2)}
    Zref = 0.25 * (Z[far, 0] + Z[-far, 0] + Z[far, 2] + Z[-far, 2])
    describe("zone zero: mirror of contrast 2 in the far arms", 0.5 * (Z[far, 0] + Z[-far, 2]) - 0.5 * (Z[far, 2] + Z[-far, 0]), Zref)
    k1 = describe("contrast 1: near arms minus far arms, ring count", 0.5 * (X[1] + X[-1]) - R, R, bonf=True)
    adv = 0.5 * (Z[1, 0] + Z[-1, 2]); ret = 0.5 * (Z[1, 2] + Z[-1, 0])
    far_lo, far_hi = 0.5 * (Z[far, 0] + Z[-far, 0]), 0.5 * (Z[far, 2] + Z[-far, 2])
    adv_f = 0.5 * ((Z[1, 0] - far_lo) + (Z[-1, 2] - far_hi)); ret_f = 0.5 * ((Z[1, 2] - far_hi) + (Z[-1, 0] - far_lo))
    describe("contrast 2: advance edge minus retrospective edge", adv - ret, Zref, bonf=True)
    describe("  advance edge minus far arms", adv_f, Zref)
    describe("  retrospective edge minus far arms", ret_f, Zref)
    mid_f = 0.5 * (Z[1, 1] + Z[-1, 1]) - 0.5 * (Z[far, 1] + Z[-far, 1])
    describe("  middle zone, near minus far", mid_f, 0.5 * (Z[far, 1] + Z[-far, 1]))
    print(f"  pulses per ring: advance {adv_f.mean():+.2f}, retrospective {ret_f.mean():+.2f}, middle {mid_f.mean():+.2f}, net {(0.5 * (X[1] + X[-1]) - R).mean():+.2f} of {R.mean():.1f}")
    Xn = {s: rv.per_hist(hn, s, rv.win_n) for s in (1, -1, 3, -3, 5)}
    describe("contrast 3: arm +1 minus arm -1, near-condition histories", Xn[1] - Xn[-1], 0.5 * (Xn[1] + Xn[-1]), bonf=True)
    print("time course by 100-unit bin (per cent of the window's reference; t95):")
    for b in range(8):
        f = lambda H, i: rv.win_n(H, i, 100 * b, 100 * (b + 1))
        Yb = {s: rv.per_hist(hf, s, f) for s in (1, -1, far, -far, far2)}
        c2 = 0.5 * (rv.per_hist(hf, 1, lambda H, i: H["zone"][i][b, :, 0, 0].sum()) + rv.per_hist(hf, -1, lambda H, i: H["zone"][i][b, :, 2, 0].sum())) \
            - 0.5 * (rv.per_hist(hf, 1, lambda H, i: H["zone"][i][b, :, 2, 0].sum()) + rv.per_hist(hf, -1, lambda H, i: H["zone"][i][b, :, 0, 0].sum()))
        Ynb = {s: rv.per_hist(hn, s, f) for s in (1, -1)}
        print(f"  ({100 * b:3d}, {100 * (b + 1):3d}]  contrast 1 {rv.fmt(100 * (0.5 * (Yb[1] + Yb[-1]) - 0.5 * (Yb[far] + Yb[-far])) / R)}   calibration 2 {rv.fmt(100 * (Yb[far] - Yb[-far]) / R)}"
              f"   calibration 1 {rv.fmt(100 * (Yb[1] - Yb[-1]) / R)}   contrast 2 {rv.fmt(100 * c2 / Zref)}   contrast 3 {rv.fmt(100 * (Ynb[1] - Ynb[-1]) / (0.5 * (Xn[1] + Xn[-1])))}")
    return hf, hn, k1


hf1, hn, _ = stage("H3", "H1", 3, 5)
hf2, _, k1 = stage("H7", "H1", 3, 7)

print("\n=== displacement arms (H1 histories), pulse count over (0, 200], per cent of the untouched arm (arm +1 of the same fork) ===")
res = {}
for d in (30, 50, 125, -30, -50):
    diffs, refs = [], []
    for H in hn:
        t = H["t"]; sel = (t > 1e-9) & (t <= 200 + 1e-9); td = H["disp_t"]; seld = (td > 1e-9) & (td <= 200 + 1e-9)
        un = {float(H["arm_tfork"][k]): H["n"][k][sel].mean() for k in rv.arm_idx(H, 1)}
        idx = np.flatnonzero(H["disp_d"] == d)
        diffs.append(np.mean([H["disp_n"][k][seld].mean() - un[float(H["disp_tfork"][k])] for k in idx])); refs.append(np.mean(list(un.values())))
    res[d] = describe(f"d = {d * 0.2:+.0f} length units ({'leading' if d > 0 else 'lagging'})", np.array(diffs), np.array(refs))
for d in (30, 50):
    print(f"  leading minus lagging, d = {d * 0.2:.0f}: {rv.fmt(res[d] - res[-d])}")
print(f"  gain at d = 6 and 10 as a fraction of the gain at d = 25: {res[30].mean() / res[125].mean():.2f}, {res[50].mean() / res[125].mean():.2f} (d / 25 = 0.24, 0.40)")

print("\n=== power of the whole-ring contrast (second stage, 12 per-history values) ===")
sd = k1.std(ddof=1); n = 12
print(f"per-history values: {[round(float(v), 2) for v in k1]}")
print(f"standard deviation over histories {sd:.2f}%; standard error {sd / np.sqrt(n):.2f}%")
for lab, alpha in (("95%", 0.05), ("Bonferroni 98.33%", 0.05 / 3)):
    tc = stats.t.ppf(1 - alpha / 2, n - 1)
    # smallest true effect detected with 80% power (noncentral t, two-sided)
    f = lambda eff: 1 - stats.nct.cdf(tc, n - 1, eff / (sd / np.sqrt(n))) + stats.nct.cdf(-tc, n - 1, eff / (sd / np.sqrt(n)))
    effs = np.linspace(0, 12, 2401); e80 = effs[np.argmax([f(e) >= 0.8 for e in effs])]
    print(f"{lab}: half-width {tc * sd / np.sqrt(n):.2f}%; power against a true effect of 1% {f(1):.2f}, 2% {f(2):.2f}, 3.7% {f(3.7):.2f}, 5% {f(5):.2f}; effect detected with 80% power {e80:.2f}%")
    for target in (1.0,):
        nn = next(k for k in range(3, 5000) if stats.t.ppf(1 - alpha / 2, k - 1) * sd / np.sqrt(k) <= target)
        n80 = next(k for k in range(3, 5000) if 1 - stats.nct.cdf(stats.t.ppf(1 - alpha / 2, k - 1), k - 1, target / (sd / np.sqrt(k))) >= 0.8)
        print(f"   histories needed (same design, same scatter) for a half-width of {target}%: {nn}; for 80% power against a true effect of {target}%: {n80}")
