"""I008 review S4, S6 (adjusted contrast), S7: what each region's own sequence of levels accounts for.
Rules in prestated.md. A table gives the mean pulse count of a region in an interval as a function of its
own levels in that interval and the M - 1 before it (2^M sequences), fitted on one condition and applied to
another. Also: by arithmetic on the ring, when each arm hands a region a level it held before the fork."""
import os
import numpy as np
import rv

BACK = 10


def codes(H, i, M):
    """(bin, region) code of the region's own levels in intervals q-M+1..q, for q = 0..7"""
    E = rv.ext_levels(H, i, BACK)
    c = np.zeros((8, rv.NREG), dtype=int)
    for q in range(8):
        for m in range(M):
            c[q] += E[BACK + q - m] << m
    return c


def fit(hs, M):
    num, den = np.zeros(2 ** M), np.zeros(2 ** M)
    for H in hs:
        for i in range(len(H["arm_s"])):
            c = codes(H, i, M); y = H["zone"][i][:, :, :, 0].sum(axis=2)        # (bin, region) pulse count of the region
            np.add.at(num, c.ravel(), y.ravel()); np.add.at(den, c.ravel(), 1.0)
    assert (den > 0).all(), "a sequence never occurs in the fitting condition"
    return num / den, den


def predict(H, i, tab, M, b0=1, b1=8):
    return tab[codes(H, i, M)][b0:b1].sum(axis=1).mean()         # ring total, mean over bins


def observed(H, i, b0=1, b1=8):
    return H["zone"][i][b0:b1, :, :, 0].sum(axis=(1, 2)).mean()


def table_row(name, obs, pred):
    print(f"| {name} | {rv.fmt(obs)} | {rv.fmt(pred)} | {rv.fmt(obs - pred)} | {np.corrcoef(obs, pred)[0, 1]:+.2f} |")


def contrasts(hs, tab, M, arms_spec, title):
    print(f"\n### {title}\n")
    print("| Quantity (per cent) | Observed | Predicted from own sequences | Observed minus predicted | Correlation over histories |")
    print("| --- | --- | --- | --- | --- |")
    out = {}
    for name, plus, minus, refarms in arms_spec:
        O = {s: rv.per_hist(hs, s, observed) for s in set(plus + minus + refarms)}
        P = {s: rv.per_hist(hs, s, lambda H, i: predict(H, i, tab, M)) for s in set(plus + minus + refarms)}
        ro = np.mean([O[s] for s in refarms], axis=0); rp = np.mean([P[s] for s in refarms], axis=0)
        o = 100 * (np.mean([O[s] for s in plus], axis=0) - np.mean([O[s] for s in minus], axis=0)) / ro
        p = 100 * (np.mean([P[s] for s in plus], axis=0) - np.mean([P[s] for s in minus], axis=0)) / rp
        table_row(name, o, p); out[name] = (o, p)
    return out


def course(hs, tab, M, plus, minus, refarms, title):
    print(f"\n{title}, by 100-unit bin: observed | predicted (per cent of the window reference)")
    O = {s: rv.per_hist(hs, s, observed) for s in refarms}; ro = np.mean([O[s] for s in refarms], axis=0)
    for b in range(8):
        o = np.mean([rv.per_hist(hs, s, lambda H, i: observed(H, i, b, b + 1)) for s in plus], axis=0) - np.mean([rv.per_hist(hs, s, lambda H, i: observed(H, i, b, b + 1)) for s in minus], axis=0)
        p = np.mean([rv.per_hist(hs, s, lambda H, i: predict(H, i, tab, M, b, b + 1)) for s in plus], axis=0) - np.mean([rv.per_hist(hs, s, lambda H, i: predict(H, i, tab, M, b, b + 1)) for s in minus], axis=0)
        print(f"  ({100 * b:3d}, {100 * (b + 1):3d}]  {rv.fmt(100 * o / ro)} | {rv.fmt(100 * p / ro)}")


if __name__ == "__main__":
    # ---------------- arithmetic on the ring: when does an arm hand a region a level it held before the fork? ----------------
    print("## Returns to levels held before the fork (arithmetic; 32 regions)\n")
    print("In interval i after the fork (i = 1 is the first), arm s gives region j the level that region j - s i held just before the fork. "
          "Under a base jump b the region held, m intervals before that, the level of region j + b m. The arm returns a region to a level it "
          "held when -s i = b m (mod 32). Listed: i (m; time between the end of the earlier holding and the start of the new one), for i = 1..8, m <= 12.\n")
    for cond, b, arms in (("H3", 3, (1, -1, 3, -3, 5)), ("H1", 1, (1, -1, 3, -3, 5)), ("H7", 7, (1, -1, 3, -3, 7)), ("Hm3 (review R4)", -3, (3, -3))):
        for s in arms:
            hits = []
            for i in range(1, 9):
                for m in range(0, 13):
                    if (-s * i - b * m) % 32 == 0:
                        hits.append(f"i={i} (m={m}; {100 * (m + i - 1)} time units)")
            print(f"- {cond}, arm {s:+d}: " + ("; ".join(hits) if hits else "none within 12 intervals before the fork"))
    print()

    conds = {c: rv.load(c) for c in ("H3", "H1", "H7")}
    hm3 = rv.load("Hm3", os.path.join(rv.HERE, "out"))
    for M in (6, 4, 8):
        print(f"\n## Own-sequence table with M = {M} intervals ({2 ** M} sequences){' (the stated rule)' if M == 6 else ' (sensitivity)'}\n")
        tab7, den7 = fit(conds["H7"], M); tab3, den3 = fit(conds["H3"], M)
        if M == 6:
            print(f"Table fitted on H7: region-intervals per sequence, min {int(den7.min())}, median {int(np.median(den7))}; mean count from {tab7.min():.2f} (low for six intervals) to {tab7.max():.2f} (high for six intervals).")
            print("Mean pulse count of a region by the number of consecutive intervals it has held its present level (H7 table):")
            for lev in (1, 0):
                row = []
                for run in range(1, M + 1):
                    sel = [c for c in range(2 ** M) if all(((c >> m) & 1) == lev for m in range(run)) and (run == M or ((c >> run) & 1) != lev)]
                    row.append(f"{run}{'+' if run == M else ''}: {np.average(tab7[sel], weights=den7[sel]):.2f}")
                print(f"  present level {'high' if lev else 'low'}: " + ", ".join(row))
        r1 = contrasts(conds["H3"], tab7, M, [("first stage, calibration 1: arm +1 minus arm -1", [1], [-1], [3, -3]),
                                              ("first stage, calibration 2: arm +3 minus arm -3", [3], [-3], [3, -3]),
                                              ("first stage, calibration 3: arm +3 minus arm +5", [3], [5], [3, -3]),
                                              ("first stage, contrast 1 (not read by the builder)", [1, -1], [3, -3], [3, -3])], "H3 histories, table fitted on H7")
        r3 = contrasts(conds["H1"], tab7, M, [("contrast 3: arm +1 minus arm -1 (H1)", [1], [-1], [1, -1]),
                                              ("S7: arm +1 minus mean of arms +3, +5 (H1)", [1], [3, 5], [1, 3, 5]),
                                              ("S7 zero: arm +3 minus arm +5 (H1)", [3], [5], [1, 3, 5]),
                                              ("H1: arm -3 minus arm +3", [-3], [3], [3, -3])], "H1 histories, table fitted on H7")
        r2 = contrasts(conds["H7"], tab3, M, [("second stage, calibration 1: arm +1 minus arm -1", [1], [-1], [3, -3]),
                                              ("second stage, calibration 2: arm +3 minus arm -3", [3], [-3], [3, -3]),
                                              ("second stage, calibration 3: arm +3 minus arm +7", [3], [7], [3, -3]),
                                              ("second stage, contrast 1: near minus far arms", [1, -1], [3, -3], [3, -3])], "H7 histories, table fitted on H3")
        if hm3:
            contrasts(hm3, tab7, M, [("review R4: arm +3 minus arm -3, histories under -3", [3], [-3], [3, -3])], "Hm3 histories (review R4), table fitted on H7")
        if M == 6:
            course(conds["H3"], tab7, M, [3], [-3], [3, -3], "First-stage calibration 2")
            course(conds["H3"], tab7, M, [1], [-1], [3, -3], "First-stage calibration 1")
            course(conds["H1"], tab7, M, [1], [-1], [1, -1], "Contrast 3 (H1, arm +1 minus arm -1)")
            course(conds["H7"], tab3, M, [1, -1], [3, -3], [3, -3], "Second-stage contrast 1")
            # S6: adjusted contrast 1
            o, p = r2["second stage, contrast 1: near minus far arms"]
            print(f"\nS6. Second-stage contrast 1: raw {rv.fmt(o)}, sd over histories {o.std(ddof=1):.2f}; adjusted for own sequences {rv.fmt(o - p)}, sd {np.std(o - p, ddof=1):.2f}; "
                  f"Bonferroni interval of the adjusted value {rv.fmt(o - p, 1 - 0.05 / 3)}")
            o1, p1 = r1["first stage, contrast 1 (not read by the builder)"]
            print(f"    First-stage contrast 1 (calibration failed): raw {rv.fmt(o1)}; adjusted {rv.fmt(o1 - p1)}, sd {np.std(o1 - p1, ddof=1):.2f}")
            both = np.concatenate([o - p, o1 - p1])
            print(f"    Adjusted contrast 1, both stages pooled (24 histories; exploratory): {rv.fmt(both)}")
            # S7 in short windows
            print("\nS7. H1 histories: arm +1 minus the mean of arms +3 and +5, and its zero (arm +3 minus arm +5); per cent of the three arms' mean in the window; raw | adjusted for own sequences (table fitted on H7)")
            for lab, b0, b1 in (("(0, 100]", 0, 1), ("(0, 200]", 0, 2), ("(100, 800]", 1, 8), ("(0, 800]", 0, 8)):
                O = {s: rv.per_hist(conds["H1"], s, lambda H, i: observed(H, i, b0, b1)) for s in (1, 3, 5)}
                P = {s: rv.per_hist(conds["H1"], s, lambda H, i: predict(H, i, tab7, M, b0, b1)) for s in (1, 3, 5)}
                ro = (O[1] + O[3] + O[5]) / 3
                a = 100 * (O[1] - 0.5 * (O[3] + O[5])) / ro; ap = 100 * (P[1] - 0.5 * (P[3] + P[5])) / ro
                z = 100 * (O[3] - O[5]) / ro; zp = 100 * (P[3] - P[5]) / ro
                print(f"  {lab:11s} kept minus broken: {rv.fmt(a)} | {rv.fmt(a - ap)}     zero: {rv.fmt(z)} | {rv.fmt(z - zp)}")
            print("  The same from H7 histories in the first interval after the fork (fields with no coherent past; arms +1, -1 keep the neighbour's announcement at the fork instant, arms +3, -3 do not):")
            for lab, b0, b1 in (("(0, 100]", 0, 1), ("(0, 200]", 0, 2)):
                O = {s: rv.per_hist(conds["H7"], s, lambda H, i: observed(H, i, b0, b1)) for s in (1, -1, 3, -3)}
                P = {s: rv.per_hist(conds["H7"], s, lambda H, i: predict(H, i, tab3, M, b0, b1)) for s in (1, -1, 3, -3)}
                ro = 0.5 * (O[3] + O[-3])
                a = 100 * (0.5 * (O[1] + O[-1]) - ro) / ro; ap = 100 * (0.5 * (P[1] + P[-1]) - 0.5 * (P[3] + P[-3])) / ro
                print(f"  {lab:11s} near minus far: {rv.fmt(a)} | {rv.fmt(a - ap)}")
