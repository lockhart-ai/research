"""I008 review R4: histories under a base jump of -3 (rule in prestated.md). Is the arm that reverses the
history's jump the favoured one, whichever sign it has?"""
import os
import numpy as np
import rv

hm = rv.load("Hm3", os.path.join(rv.HERE, "out")); h3 = rv.load("H3")
print(f"Hm3: {len(hm)} histories, seeds {[int(H['seed']) for H in hm]}; identity checks passed {sum(int(H['identity_checks'].sum()) for H in hm)} of {sum(H['identity_checks'].size for H in hm)}")
j = np.arange(32)
ok = all(np.array_equal(H["levels"][i, q], H["levels_before"][i][(j - int(H["arm_s"][i]) * (q + 1)) % 32]) for H in hm for i in range(len(H["arm_s"])) for q in range(8))
print(f"levels of every arm are the specified rotation: {ok}; base jump {sorted(set(int(H['s_base']) for H in hm))}; patterns satisfy the law for 1,3,5: "
      f"{all(H['pattern'].sum() == 16 and all((H['pattern'] != np.roll(H['pattern'], d)).sum() == 16 for d in (1, 2, 3, 5, 6, 9, 10, 15)) for H in hm)}")


def cal2(hs):
    a, b = rv.per_hist(hs, 3, rv.win_n), rv.per_hist(hs, -3, rv.win_n)
    return 100 * (a - b) / (0.5 * (a + b))


x3, xm = cal2(h3), cal2(hm)
print("\nArm +3 minus arm -3, whole-ring pulse count over (100, 800], per cent of the two arms' mean, 95% t interval over 12 histories:")
print(f"  histories under +3 (first stage, calibration 2; arm -3 reverses): {rv.fmt(x3)}; positive in {(x3 > 0).sum()} of {len(x3)}")
print(f"  histories under -3 (this run; arm +3 reverses):                   {rv.fmt(xm)}; positive in {(xm > 0).sum()} of {len(xm)}")
print(f"  difference between the two conditions (Welch): {xm.mean() - x3.mean():+.2f}, standard error {np.sqrt(xm.var(ddof=1) / len(xm) + x3.var(ddof=1) / len(x3)):.2f}")
both = np.concatenate([x3, -xm])
print(f"  continuing minus reversing, both conditions pooled (24 histories): {rv.fmt(both)}")
print(f"  arm +3 minus arm -3 averaged over the two directions of history (what is left of a difference between +3 and -3 as such): {rv.fmt(0.5 * (x3 + xm))} (histories paired by index; unpaired mean {0.5 * (x3.mean() + xm.mean()):+.2f})")
print("\nTime course, continuing arm minus reversing arm, per cent of the window's reference:")
print("  bin          histories under +3      histories under -3")
for b in range(8):
    f = lambda H, i: rv.win_n(H, i, 100 * b, 100 * (b + 1))
    r3 = 0.5 * (rv.per_hist(h3, 3, rv.win_n) + rv.per_hist(h3, -3, rv.win_n)); rm = 0.5 * (rv.per_hist(hm, 3, rv.win_n) + rv.per_hist(hm, -3, rv.win_n))
    c3 = 100 * (rv.per_hist(h3, 3, f) - rv.per_hist(h3, -3, f)) / r3; cm = 100 * (rv.per_hist(hm, -3, f) - rv.per_hist(hm, 3, f)) / rm
    print(f"  ({100 * b:3d}, {100 * (b + 1):3d}]   {rv.fmt(c3)}   {rv.fmt(cm)}")
print("\nEdge asymmetry at the fork and after (low-x edge minus high-x edge, per cent of the mean edge count), histories under -3:")
for s in (3, -3):
    row = []
    for b in (0, 3, 7):
        lo = rv.per_hist(hm, s, lambda H, i: H["zone"][i][b, :, 0, 0].sum()); hi = rv.per_hist(hm, s, lambda H, i: H["zone"][i][b, :, 2, 0].sum())
        row.append(f"bin {b + 1}: {rv.fmt(100 * (lo - hi) / (0.5 * (lo + hi)), nd=1)}")
    print(f"  arm {s:+d}: " + "; ".join(row))
