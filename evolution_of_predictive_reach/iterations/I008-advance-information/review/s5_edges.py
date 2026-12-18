"""I008 review S5: what the edge contrast measures. Rules in prestated.md.
Edge zones of the far arms, where the facing neighbour's present level is unrelated to the region's next level:
(a) effect of the neighbour's present level; (b) effect of the neighbour's past in relation to the region's own
(lead depth against lag depth); (c) the region's next level as a known zero. Beside them the near arms."""
import sys
import numpy as np
import rv

BACK = 10
DMAX = 8


def edge_records(H, i):
    """For arm i: arrays over (bin 0..7, region, side) with side 0 the low-x edge (neighbour j - 1) and side 1
    the high-x edge (neighbour j + 1): pulse count, own present and previous level, neighbour's present and
    previous level, lead depth, lag depth, own next level."""
    E = rv.ext_levels(H, i, BACK); s = int(H["arm_s"][i])
    nxt_last = E[-1][(rv.J - s) % rv.NREG]                       # levels in the interval after the last stored one
    E2 = np.vstack([E, nxt_last])
    z = H["zone"][i][:, :, :, 0]
    out = {k: np.zeros((8, rv.NREG, 2), dtype=int) for k in ("own", "own_prev", "nb", "nb_prev", "lead", "lag", "own_next")}
    cnt = np.zeros((8, rv.NREG, 2))
    for side, (zone, shift) in enumerate(((0, 1), (2, -1))):
        for q in range(8):
            k = BACK + q
            own = lambda m: E2[k - m]                            # own level m intervals back
            nb = lambda m: np.roll(E2[k - m], shift)             # facing neighbour's level m intervals back
            lead = np.zeros(rv.NREG, dtype=int); alive = np.ones(rv.NREG, dtype=bool)
            lag = np.zeros(rv.NREG, dtype=int); alive2 = np.ones(rv.NREG, dtype=bool)
            for m in range(1, DMAX + 1):
                alive &= nb(m) == own(m - 1); lead += alive
                alive2 &= own(m) == nb(m - 1); lag += alive2
            out["own"][q, :, side] = own(0); out["own_prev"][q, :, side] = own(1); out["nb"][q, :, side] = nb(0); out["nb_prev"][q, :, side] = nb(1)
            out["lead"][q, :, side] = lead; out["lag"][q, :, side] = lag; out["own_next"][q, :, side] = E2[k + 1]
            cnt[q, :, side] = z[q, :, zone]
    out["cnt"] = cnt
    return out


def pooled(H, arms):
    recs = [edge_records(H, i) for i in range(len(H["arm_s"])) if int(H["arm_s"][i]) in arms]
    return {k: np.concatenate([r[k].ravel() for r in recs]) for k in recs[0]}


def strat_diff(R, sel_a, sel_b, strata):
    """equal-weight mean over strata of mean(cnt | a) - mean(cnt | b); strata with an empty cell are dropped"""
    d = []
    for st in np.unique(strata):
        a = sel_a & (strata == st); b = sel_b & (strata == st)
        if a.sum() >= 5 and b.sum() >= 5:
            d.append(R["cnt"][a].mean() - R["cnt"][b].mean())
    return np.mean(d) if d else np.nan


MINN = 20


def gdiff(R, a, b):
    """difference of mean counts between two groups of edge zones of one history; nan if either has fewer than MINN"""
    return R["cnt"][a].mean() - R["cnt"][b].mean() if a.sum() >= MINN and b.sum() >= MINN else np.nan


def analyse(cname, far_arms, near=(1, -1)):
    hs = rv.load(cname)
    print(f"\n## {cname}: far arms {far_arms} ({len(hs)} histories)\n")
    P = [pooled(H, far_arms) for H in hs]
    ref = np.array([R["cnt"].mean() for R in P])
    print(f"Far arms: mean pulse count per edge zone and interval {ref.mean():.3f}; edge-zone intervals per history {len(P[0]['cnt'])}.\n")

    print("**(a) Present level of the facing neighbour** (far arms). Mean edge-zone count, raw, by (region now, neighbour now):")
    for own in (1, 0):
        for nb in (1, 0):
            x = np.array([R["cnt"][(R["own"] == own) & (R["nb"] == nb)].mean() for R in P])
            print(f"  region {'high' if own else 'low '} | neighbour {'high' if nb else 'low '}: {rv.fmt(x, nd=3)}")
    for own in (0, 1):
        d = np.array([strat_diff(R, (R["own"] == own) & (R["nb"] == 1), (R["own"] == own) & (R["nb"] == 0), 2 * R["own_prev"] + R["nb_prev"]) for R in P])
        print(f"  neighbour now high minus now low, region now {'high' if own else 'low'}, within strata of (region's previous level, neighbour's previous level): "
              f"{rv.fmt(d, nd=3)} pulses per zone = {rv.fmt(100 * d / ref, nd=1)} per cent of the mean edge count")
    # the cleanest case for pre-positioning: a region that has been low for two intervals, neighbour newly high against neighbour still low
    d = np.array([gdiff(R, (R["own"] == 0) & (R["own_prev"] == 0) & (R["nb_prev"] == 0) & (R["nb"] == 1), (R["own"] == 0) & (R["own_prev"] == 0) & (R["nb_prev"] == 0) & (R["nb"] == 0)) for R in P])
    k = np.isfinite(d)
    print(f"  region low for two intervals, neighbour low before: neighbour newly high minus neighbour still low: {rv.fmt(d[k], nd=3)} = {rv.fmt(100 * d[k] / ref[k], nd=1)} per cent ({k.sum()} histories with at least {MINN} edge zones in each group)")

    print("\n**(a') What a neighbour that was high is worth after the switch** (far arms; added after the stated read-outs). Edge-zone count by the facing neighbour's previous level, "
          "high minus low, within strata of the neighbour's present level:")
    for name, op, oc in (("region newly high", 0, 1), ("region staying high", 1, 1), ("region newly low", 1, 0), ("region staying low", 0, 0)):
        d = np.array([strat_diff(R, (R["own_prev"] == op) & (R["own"] == oc) & (R["nb_prev"] == 1), (R["own_prev"] == op) & (R["own"] == oc) & (R["nb_prev"] == 0), R["nb"]) for R in P])
        print(f"  {name}: {rv.fmt(d, nd=3)} pulses per zone = {rv.fmt(100 * d / ref, nd=1)} per cent of the mean edge count")
    print("\n**(b) The neighbour's past** (far arms): edge zones whose facing neighbour has held the region's levels one interval ahead of it for at least D intervals (lead depth >= D) "
          "minus edge zones where the region has held the neighbour's levels one interval ahead (lag depth >= D); per cent of the far arms' mean edge count. "
          "Beside it the near arms of the same histories: advance edge minus retrospective edge in the D-th interval after the fork.\n")
    N = [pooled(H, near) for H in hs]
    print("| D | far arms: lead minus lag | share of far edge zones with lead depth >= D | neighbour's present level equals the region's next level, in those | near arms, D-th interval: advance minus retrospective |")
    print("| --- | --- | --- | --- | --- |")
    for D in range(1, 6):
        d = np.array([gdiff(R, R["lead"] >= D, R["lag"] >= D) for R in P]); k = np.isfinite(d)
        share = np.mean([(R["lead"] >= D).mean() for R in P])
        agree = np.sum([(R["nb"] == R["own_next"])[R["lead"] >= D].sum() for R in P]) / max(1, np.sum([(R["lead"] >= D).sum() for R in P]))
        nd = []
        for H in hs:
            a = np.mean([H["zone"][i][D - 1, :, 0 if H["arm_s"][i] > 0 else 2, 0].mean() - H["zone"][i][D - 1, :, 2 if H["arm_s"][i] > 0 else 0, 0].mean() for i in range(len(H["arm_s"])) if int(H["arm_s"][i]) in near])
            nd.append(a)
        print(f"| {D} | {rv.fmt(100 * d[k] / ref[k], nd=1)} ({k.sum()} histories) | {share:.3f} | {agree:.3f} | {rv.fmt(100 * np.array(nd) / ref, nd=1)} |")
    # exact depth classes, lead only and lag only, against edges with neither
    print("\nFar arms, by exact class (per cent of the mean edge count, difference from edge zones with lead depth 0 and lag depth 0):")
    for name, key in (("lead depth", "lead"), ("lag depth", "lag")):
        other = "lag" if key == "lead" else "lead"
        row = []
        for D in (1, 2, 3, 4):
            d = np.array([gdiff(R, (R[key] >= D) & (R[other] == 0), (R["lead"] == 0) & (R["lag"] == 0)) for R in P]); k = np.isfinite(d)
            row.append(f">= {D}: {rv.fmt(100 * d[k] / ref[k], nd=1)} ({k.sum()})")
        print(f"  {name} (other depth 0): " + "; ".join(row))

    print("\n**(c) The region's next level, as a known zero** (far arms): edge-zone count when the facing neighbour's present level equals the region's next level minus when it does not, "
          "within strata of (lead-depth class, lag-depth class, region now, neighbour now):")
    d = np.array([strat_diff(R, R["nb"] == R["own_next"], R["nb"] != R["own_next"], 36 * np.minimum(R["lead"], 2) + 12 * np.minimum(R["lag"], 2) + 2 * R["own"] + R["nb"] + 4 * 0) for R in P])
    print(f"  {rv.fmt(d, nd=3)} pulses per zone = {rv.fmt(100 * d / ref, nd=1)} per cent of the mean edge count")
    agree_all = np.mean([(R["nb"] == R["own_next"]).mean() for R in P])
    print(f"  (the two levels agree in {agree_all:.3f} of far-arm edge zones; in the near arms' advance edges they agree in all, by construction)")

    # how much of the near arms' asymmetry does the boundary's own history reproduce? Far-arm table by (lead depth, lag depth, region now, neighbour now), depths capped at 4
    print("\n**Accounting, added to the stated read-outs** (near arms against a far-arm table of edge counts by lead depth and lag depth, each capped at 4, and the region's and the neighbour's present level; 100 cells; for each history the table is pooled over the far arms of the other eleven histories):")
    def code(R):
        return 20 * np.minimum(R["lead"], 4) + 4 * np.minimum(R["lag"], 4) + 2 * R["own"] + R["nb"]
    nums, dens = [], []
    for R in P:
        num, den = np.zeros(100), np.zeros(100)
        np.add.at(num, code(R), R["cnt"]); np.add.at(den, code(R), 1.0); nums.append(num); dens.append(den)
    nums, dens = np.array(nums), np.array(dens)
    rows = {b: ([], []) for b in range(8)}
    tot_o, tot_e = [], []
    for h, (H, R) in enumerate(zip(hs, P)):
        den = dens.sum(axis=0) - dens[h]
        tab = (nums.sum(axis=0) - nums[h]) / np.where(den > 0, den, np.nan)
        o_b, e_b = np.zeros(8), np.zeros(8); na = 0
        for i in range(len(H["arm_s"])):
            s = int(H["arm_s"][i])
            if s not in near:
                continue
            r = edge_records(H, i); c = code(r); adv, ret = (0, 1) if s > 0 else (1, 0)
            assert all(r["lead"][q, :, adv].min() >= min(q + 1, DMAX) and r["lag"][q, :, ret].min() >= min(q + 1, DMAX) for q in range(8)), "depth bookkeeping"
            assert (r["nb"][:, :, adv] == r["own_next"][:, :, adv]).all()
            o_b += r["cnt"][:, :, adv].mean(axis=1) - r["cnt"][:, :, ret].mean(axis=1)
            e_b += np.nanmean(tab[c[:, :, adv]], axis=1) - np.nanmean(tab[c[:, :, ret]], axis=1); na += 1
        for b in range(8):
            rows[b][0].append(o_b[b] / na); rows[b][1].append(e_b[b] / na)
        tot_o.append(o_b[1:].mean() / na); tot_e.append(e_b[1:].mean() / na)
    print("| Interval after the fork | near arms, advance minus retrospective edge, observed | expected from the far-arm table | observed minus expected |")
    print("| --- | --- | --- | --- |")
    for b in range(8):
        o, e = np.array(rows[b][0]), np.array(rows[b][1])
        print(f"| {b + 1} | {rv.fmt(100 * o / ref, nd=1)} | {rv.fmt(100 * e / ref, nd=1)} | {rv.fmt(100 * (o - e) / ref, nd=1)} |")
    o, e = np.array(tot_o), np.array(tot_e)
    print(f"| 2 to 8 (the registered window) | {rv.fmt(100 * o / ref, nd=1)} | {rv.fmt(100 * e / ref, nd=1)} | {rv.fmt(100 * (o - e) / ref, nd=1)} |")


print("# I008 review S5: the edge contrast taken apart (reviewer's sub-analysis; rules in prestated.md)")
analyse("H7", (3, -3, 7))
analyse("H3", (3, -3, 5))


# ---- added after the stated read-outs: the zone zero of the second stage and the pattern's unbalanced separation 4 ----
print("\n## The zone zero and separation 4 (added; not in prestated.md)\n")
print("Under a jump of 3 the pattern law leaves separation 4 unbalanced. In arm +3 the level the low-x neighbour will hand on is compared with the region's at separation 2 (balanced), "
      "but the region's level one interval ago and the low-x neighbour's present level stand at separation 4, and so do the high-x neighbour's level one interval ago and the region's next. "
      "If more than 16 of the 32 pairs at separation 4 are unequal, arm +3 is weakly the opposite of a near arm on one side of each boundary and arm -3 on the other, and the zone zero is pushed off zero.")
from scipy import stats
for cname in ("H7", "H3"):
    hs = rv.load(cname)
    zz = []
    for H in hs:
        v = {}
        for s_ in (3, -3):
            idx = rv.arm_idx(H, s_)
            v[s_] = np.mean([H["zone"][i][1:, :, 0, 0].sum(axis=1).mean() - H["zone"][i][1:, :, 2, 0].sum(axis=1).mean() for i in idx])
            ref_ = np.mean([0.5 * (H["zone"][i][1:, :, 0, 0].sum(axis=1).mean() + H["zone"][i][1:, :, 2, 0].sum(axis=1).mean()) for i in idx])
        zz.append(100 * 0.5 * (v[3] - v[-3]) / ref_)
    zz = np.array(zz); d4 = np.array([(H["pattern"] != np.roll(H["pattern"], 4)).sum() for H in hs])
    sl = stats.linregress(d4 - 16, zz)
    print(f"{cname}: zone zero per history {[round(float(v), 1) for v in zz]}; unequal pairs at separation 4: {d4.tolist()}; mean zone zero {rv.fmt(zz, nd=1)}; "
          f"regression on (pairs - 16): intercept {sl.intercept:+.1f} (se {sl.intercept_stderr:.1f}), slope {sl.slope:+.2f} per pair (se {sl.stderr:.2f}), r = {sl.rvalue:+.2f}")
