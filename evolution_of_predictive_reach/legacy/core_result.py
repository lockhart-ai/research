"""The core result, tested in one model.

Claim under test
    Free energy is left on the table, and reaching it takes more memory. Then:
    1. the maximum memory moves while simple types persist,
    2. steps up do not reverse,
    3. the step-up condition is the information return number exceeding 1, and
       it exceeds 1 only on unclaimed sources.

Model (core_ladder.c)
    K distinct renewable sources. Source j needs j units of memory to tap; a type
    with k units taps sources 1..k. Each unit costs e to build and c to keep, with
    turnover d, so the break-even power per unit is u = c + e*d.

Information return number of a source, for the unit of memory that unlocks it
    R_j = (power it yields) / (c + e*d)
    With no upkeep (c = 0) this is alpha / (l * lambda) from the self-financing paper:
    lifetime energy returned by one unit of memory over the cost of building it.

Exact statements used below (they follow from the pooling solution of the model)
    A. Invasion. If the deepest resident breaks even, a type D units deeper grows
       when rare if and only if the mean return number of the D sources it newly
       unlocks, untouched, exceeds 1.
    B. Pinning. At equilibrium the realized return number, averaged over each
       claimed block of sources, is exactly 1.
    C. One-way displacement. Extending the ladder never restores a type: the set
       of surviving types among depths 1..k can only lose members as deeper
       types arrive. A type is displaced only by a deeper one.

Run:  python core_result.py        (needs gcc; about a minute on two cores)
"""
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from priced_ladder import majorant_blocks

HERE = Path(__file__).resolve().parent
U, RHO, AA = 1.0, 1.0, 1.0
MU, JUMP, T_EVOLVE, T_RELAX, VOL = 1e-4, 0.2, 60000, 30000, 5000
SEEN = 10.0 / VOL          # density of ten individuals


def landscape(K, seed, top=40.0, decay=0.9, sigma=0.6):
    """Sources get smaller with depth on average, with scatter: S_j = top*decay^(j-1)*noise."""
    rng = np.random.default_rng(seed)
    return top * decay ** np.arange(K) * np.exp(sigma * rng.standard_normal(K))


def equilibrium(S):
    """Exact equilibrium when every type is available (pool adjacent sources)."""
    means = np.empty(len(S))
    start, ends, blocks = 0, [], []
    for mean, end in majorant_blocks(S):
        means[start:end] = mean
        blocks.append((start + 1, end, mean))
        if mean > U:
            ends.append(end)
        start = end
    tail = (RHO / AA) * np.maximum(means / U - 1.0, 0.0)
    x = -np.diff(tail, append=0.0)
    p = S / (1.0 + (AA / RHO) * tail)
    return x, p, ends, blocks


def assemble(S, max_jump):
    """Climb from depth 1. A new type may be at most max_jump units deeper than the
    current deepest type and must grow when rare. Returns the path and, for each
    step, the mean untouched return number of the sources it newly unlocks."""
    if S[0] <= U:
        return [], []
    path, returns = [1], [S[0] / U]
    while True:
        k = path[-1]
        _, p, _, _ = equilibrium(S[:k])
        for D in range(1, max_jump + 1):
            if k + D > len(S):
                return path, returns
            new = S[k:k + D]
            if ((p - U).sum() + (new - U).sum()) / (k + D) > 1e-12:
                path.append(k + D)
                returns.append(new.mean() / U)
                break
        else:
            return path, returns


def simulate(S, seed, tag):
    path = HERE / "runs" / f"supplies_{tag}.txt"
    path.parent.mkdir(exist_ok=True)
    np.savetxt(path, S, fmt="%.8f")
    out = subprocess.run([str(HERE / "core_ladder"), str(path), str(T_EVOLVE), str(seed), str(MU),
                          str(JUMP), str(VOL), str(T_RELAX)], check=True, capture_output=True,
                         text=True).stdout.splitlines()
    series = np.array([[float(v) for v in line.split()] for line in out if line and line[0].isdigit()])
    types = np.array([[float(v) for v in line.split()[1:]] for line in out if line.startswith("T ")])
    src = np.array([[float(v) for v in line.split()[1:]] for line in out if line.startswith("S ")])
    peak = int(next(line for line in out if line.startswith("# peak")).split()[2])
    return series, types, src, peak


def main():
    subprocess.run(["gcc", "-O3", "-march=native", "-o", str(HERE / "core_ladder"),
                    str(HERE / "core_ladder.c"), "-lm"], check=True)
    K = 60

    # ------------------------------------------------------------ one landscape in detail
    S = landscape(K, seed=3)
    x, p, ends, blocks = equilibrium(S)
    deep = max(ends)
    print("ONE LANDSCAPE IN DETAIL (60 sources, landscape seed 3)")
    print(f"  sources above break-even on their own: {(S > U).sum()} of {K}")
    print(f"  exact equilibrium: {len(ends)} surviving types at depths {ends}")
    path1, _ = assemble(S, 1)
    path3, ret3 = assemble(S, 3)
    print(f"  deepest type reachable by single steps: {path1[-1]};  with jumps of up to 3: {path3[-1]}")

    series, types, src, peak = simulate(S, 1, "detail")
    t, front, mean, med, x1, ntypes, harvest, tot = series.T
    print(f"  simulation (mutation {MU:g} per birth, each extra unit of jump {JUMP:g} times rarer):")
    for frac in (0.0, 0.005, 0.02, 0.1, 0.3, 1.0):
        i = min(int(frac * (len(t) - 1)), len(t) - 1)
        print(f"    t={t[i]:8.0f}  frontier {int(front[i]):3d}  mean depth {mean[i]:5.2f}  median {int(med[i]):2d}  "
              f"type-1 density {x1[i]:6.1f}  power harvested {100 * harvest[i] / S.sum():3.0f}% of supply")
    dens = types[:, 1]
    sim_types = (np.flatnonzero(dens > SEEN) + 1).tolist()
    reached = max(sim_types)
    xs, ps, ends_s, blocks_s = equilibrium(S[:reached])
    missing = [kk for kk in ends_s if kk not in sim_types]
    print(f"  PROPERTY 1  after relaxation the surviving types are {sim_types}")
    print(f"              exact equilibrium for a ladder cut at depth {reached}: {ends_s}")
    print(f"              every simulated survivor is an exact survivor: {set(sim_types) <= set(ends_s)}; exact survivors "
          f"absent from the simulation: {missing} (exact densities {np.round(xs[[m - 1 for m in missing]], 3).tolist()})")
    k = np.arange(1, K + 1)
    print(f"              final mean depth {(k * dens).sum() / dens.sum():.2f}; share of individuals at depth 1: "
          f"{100 * dens[0] / dens.sum():.0f}%; at depth <= 3: {100 * dens[:3].sum() / dens.sum():.0f}%")
    est = types[:, 2]
    ever = (np.flatnonzero(est >= 0) + 1).tolist()
    gone = [kk for kk in ever if kk not in sim_types]
    print(f"  PROPERTY 2  types that ever established: {len(ever)}; eliminated by the end: {len(gone)} "
          f"({100 * len(gone) / len(ever):.0f}%)")
    cum = np.cumsum(ps - U)
    print("              growth rate of the one-step-shallower type next to each survivor (exact):")
    print("              " + ", ".join(f"{kk - 1}: {cum[kk - 2] / (kk - 1):+.3f}" for kk in ends_s if kk > 1))
    real = src[:reached, 2] / U
    print("  PROPERTY 3  realized return number averaged over each claimed block (simulation, after relaxation):")
    b0 = 0
    cells = []
    for kk in sim_types:
        cells.append(f"[{b0 + 1}-{kk}] {real[b0:kk].mean():.3f}")
        b0 = kk
    print("              " + ", ".join(cells))
    print("              untouched return number of the sources unlocked at each step up (exact path, jumps <= 3):")
    print("              " + ", ".join(f"{kk}: {r:.2f}" for kk, r in list(zip(path3, ret3))[:1] + list(zip(path3, ret3))[-8:]))
    beyond = S[path3[-1]:path3[-1] + 3] / U
    print(f"              the three sources beyond the last step: {np.round(beyond, 2).tolist()}  "
          f"(means of the next 1, 2, 3: {beyond[:1].mean():.2f}, {beyond[:2].mean():.2f}, {beyond.mean():.2f})")

    # ------------------------------------------------------------ many landscapes, exact theory
    print("\nMANY LANDSCAPES, EXACT (500 random landscapes of 60 sources)")
    stats, monotone_ok, min_step_return, pin_err = [], True, np.inf, 0.0
    for seed in range(500):
        S = landscape(K, seed)
        x, p, ends, blocks = equilibrium(S)
        if not ends:
            continue
        deep = max(ends)
        mean_depth = (k * x).sum() / x.sum()
        median = int(np.searchsorted(np.cumsum(x) / x.sum(), 0.5) + 1)
        p1, _ = assemble(S, 1)
        p3, r3 = assemble(S, 3)
        min_step_return = min(min_step_return, min(r3))
        for a, b, m in blocks:                       # statement B
            if m > U:
                pin_err = max(pin_err, abs(p[a - 1:b].mean() / U - 1.0))
        prev = set()
        for kk in range(1, deep + 1):                # statement C
            _, _, e_k, _ = equilibrium(S[:kk])
            cur = set(e_k)
            if not (cur - {kk}) <= prev:
                monotone_ok = False
            prev = cur
        stats.append(dict(deep=deep, mean=mean_depth, median=median, survivors=len(ends),
                          type1=1 in ends, share1=x[0] / x.sum(), share3=x[:3].sum() / x.sum(),
                          r1=p1[-1], r3=p3[-1], h0=(S[0] - U) / S.sum() if S[0] > U else 0.0,
                          h1=(S - p).sum() / S.sum()))
    g = lambda key: np.array([s[key] for s in stats], float)
    print(f"  PROPERTY 1  deepest surviving type: mean {g('deep').mean():.1f} (range {g('deep').min():.0f}-{g('deep').max():.0f}); "
          f"density-weighted mean depth {g('mean').mean():.1f}; median depth {np.median(g('median')):.0f}")
    print(f"              the simplest type survives in {100 * g('type1').mean():.0f}% of landscapes; "
          f"share of individuals at depth <= 3: {100 * g('share3').mean():.0f}%")
    print(f"              power harvested: {100 * g('h0').mean():.0f}% of supply with the simplest type alone, "
          f"{100 * g('h1').mean():.0f}% at the full equilibrium")
    print(f"  PROPERTY 2  surviving types: {g('survivors').mean():.1f} of {g('deep').mean():.1f} depths climbed, so "
          f"{100 * (1 - g('survivors').mean() / g('deep').mean()):.0f}% of types were displaced by a deeper one")
    print(f"              one-way displacement held in every landscape and at every depth: {monotone_ok}")
    print(f"  PROPERTY 3  smallest untouched return number at any step up, all landscapes: {min_step_return:.3f}")
    print(f"              largest deviation of a claimed block's mean realized return from 1: {pin_err:.1e}")
    print(f"  REACH       single steps: depth {g('r1').mean():.1f}; jumps up to 3: {g('r3').mean():.1f}; "
          f"all types available: {g('deep').mean():.1f}")
    print(f"              single steps reach the deepest type in {100 * (g('r1') == g('deep')).mean():.0f}% of landscapes; "
          f"jumps up to 3 in {100 * (g('r3') == g('deep')).mean():.0f}%")

    # ------------------------------------------------------------ how irregular the sources are
    print("\nSCATTER IN SOURCE SIZE (exact, 300 landscapes each): properties 1 and 2 trade off")
    print("  scatter | deepest | median depth | simplest type survives | types displaced by a deeper one | single steps reach the top")
    for sigma in (0.0, 0.15, 0.3, 0.6, 1.0, 1.5):
        rows = []
        for seed in range(300):
            S = landscape(K, seed, sigma=sigma)
            x, p, ends, _ = equilibrium(S)
            if not ends:
                continue
            p1, _ = assemble(S, 1)
            rows.append((max(ends), int(np.searchsorted(np.cumsum(x) / x.sum(), 0.5) + 1), 1 in ends,
                         1 - len(ends) / max(ends), bool(p1) and p1[-1] == max(ends)))
        r = np.array(rows, float)
        print(f"  {sigma:7.2f} | {r[:, 0].mean():7.1f} | {np.median(r[:, 1]):12.0f} | {100 * r[:, 2].mean():21.0f}% |"
              f" {100 * r[:, 3].mean():30.0f}% | {100 * r[:, 4].mean():25.0f}%")

    # ------------------------------------------------------------ dynamics across landscapes
    print("\nDYNAMICS (12 landscapes, stochastic simulation, then mutation switched off)")
    seeds = list(range(100, 112))

    def one(seed):
        S = landscape(K, seed)
        series, types, src, peak = simulate(S, seed, f"L{seed}")
        t, front, mean, med, x1, ntypes, harvest, tot = series.T
        dens, est = types[:, 1], types[:, 2]
        surv = (np.flatnonzero(dens > SEEN) + 1).tolist()
        ever = (np.flatnonzero(est >= 0) + 1).tolist()
        reached = max(surv)
        xc, _, e_cut, _ = equilibrium(S[:reached])
        missing = [kk for kk in e_cut if kk not in surv]
        _, _, e_all, _ = equilibrium(S)
        real = src[:, 2] / U
        b0, dev = 0, 0.0
        for kk in surv:
            dev = max(dev, abs(real[b0:kk].mean() - 1.0))
            b0 = kk
        return dict(peak=reached, deep=max(e_all), subset=set(surv) <= set(e_cut), n_missing=len(missing),
                    miss_dens=max([xc[m - 1] for m in missing], default=0.0), n_exact=len(e_cut), ever=len(ever),
                    gone=len([kk for kk in ever if kk not in surv]), n_surv=len(surv),
                    mean=(k * dens).sum() / dens.sum(), share3=dens[:3].sum() / dens.sum(), dev=dev,
                    h0=harvest[0] / S.sum(), h1=harvest[-1] / S.sum(),
                    t_half=float(t[np.argmax(front >= 0.5 * reached)]), t_90=float(t[np.argmax(front >= 0.9 * reached)]))

    with ThreadPoolExecutor(2) as pool:
        res = list(pool.map(one, seeds))
    h = lambda key: np.array([r[key] for r in res], float)
    print(f"  deepest surviving type: mean {h('peak').mean():.1f} (all types available: {h('deep').mean():.1f}); "
          f"final mean depth {h('mean').mean():.1f}; share at depth <= 3: {100 * h('share3').mean():.0f}%")
    print(f"  every simulated survivor is an exact survivor in {int(h('subset').sum())} of {len(res)} runs; "
          f"survivors per run {h('n_surv').mean():.1f} against {h('n_exact').mean():.1f} exact")
    print(f"  exact survivors absent from the simulation: {h('n_missing').sum():.0f} in total; "
          f"largest exact density among them {h('miss_dens').max():.3f}")
    print(f"  depths that ever held fifty individuals: {h('ever').sum():.0f}; not surviving at the end: {h('gone').sum():.0f} "
          f"({100 * h('gone').sum() / h('ever').sum():.0f}%)")
    print(f"  largest deviation of a claimed block's mean realized return from 1: {h('dev').max():.3f}")
    print(f"  power harvested: {100 * h('h0').mean():.0f}% of supply at the start, {100 * h('h1').mean():.0f}% at the end")
    print(f"  time for the frontier to reach half its final depth: median {np.median(h('t_half')):.0f}; "
          f"90%: median {np.median(h('t_90')):.0f} (of {T_EVOLVE})")


if __name__ == "__main__":
    main()
