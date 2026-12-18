"""Build coord.c, run the sweeps, print summary tables.

Run:  python coord_sweep.py      (needs gcc; a few minutes on two cores)

Predictions being tested (u = 1, gamma*beta = 0.5, W = ws + wc):
    power ceiling         sqrt(gamma*beta * A * W) / u
    coordination ceiling  1 + r * wc / ws   (deeper coders lose to the solitary type)
    opacity ceiling       1 + 1 / leak      (leak = share a too-shallow parasite still reads)
    expected frontier     the smallest of the three
"""
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WS, GB, U = 0.1, 0.5, 1.0


def build():
    subprocess.run(["gcc", "-O3", "-march=native", "-o", str(HERE / "coord"),
                    str(HERE / "coord.c"), "-lm"], check=True)


def run(A, par, T, seed, wc, r, leak=0.0):
    out = subprocess.run([str(HERE / "coord"), str(A), str(par), str(T), str(seed),
                          str(WS), str(wc), str(r), "500", str(leak)], check=True, capture_output=True,
                         text=True).stdout
    late = next(line for line in out.splitlines() if line.startswith("# late"))
    v = [float(x) for x in re.findall(r"[-\d.]+", late)]
    return dict(front=v[0], fmin=v[1], fmax=v[2], par=v[3], solitary=v[4], mean=v[5])


def predicted(A, wc, r=1.0, leak=0.0):
    W = WS + wc
    return (np.sqrt(GB * A * W) / U, 1.0 + r * wc / WS,
            1.0 + 1.0 / leak if leak > 0 else np.inf)


def table(title, configs, seeds=(1, 2)):
    configs = [cfg if len(cfg) == 6 else cfg + (0.0,) for cfg in configs]
    jobs = [(A, par, T, s, wc, r, leak) for (A, par, T, wc, r, leak) in configs for s in seeds]
    with ThreadPoolExecutor(2) as pool:
        res = list(pool.map(lambda j: run(*j), jobs))
    print("\n" + title)
    print("  supply  wc/ws   r  leak  parasites | frontier (range)   parasite  solitary share | power cap  coord cap  opacity cap")
    rows = []
    for i, (A, par, T, wc, r, leak) in enumerate(configs):
        rs = res[i * len(seeds):(i + 1) * len(seeds)]
        f = np.mean([x["front"] for x in rs])
        pc, cc, oc = predicted(A, wc, r, leak)
        rows.append((A, wc, f, pc, cc, oc, par))
        print(f"  {A:6d}  {wc / WS:5.0f}  {r:.1f}  {leak:.2f}  {par:9d} | {f:6.2f} ({min(x['fmin'] for x in rs):.0f}-"
              f"{max(x['fmax'] for x in rs):.0f})    {np.mean([x['par'] for x in rs]):7.2f}"
              f"  {np.mean([x['solitary'] for x in rs]):10.3f}     | {pc:8.1f}  {cc:8.1f}  {oc:8.1f}")
    return rows


if __name__ == "__main__":
    build()
    T = 2000
    power = table("1. Supply sweep at fixed coordination value (wc/ws = 31)",
                  [(A, 1, T, 3.1, 1.0) for A in (20, 80, 320, 1280, 5120, 20480)])
    coordv = table("2. Coordination-value sweep at fixed supply (A = 5120)",
                   [(5120, 1, T, wc, 1.0) for wc in (0.1, 0.3, 0.7, 1.5, 3.1, 6.3, 12.7)])
    table("3. Controls",
          [(320, 0, 1000, 3.1, 1.0),      # no parasites
           (320, 1, T, 0.0, 1.0),         # parasites, coordination worth nothing
           (5120, 0, 1000, 3.1, 1.0),
           (5120, 1, T, 0.0, 1.0)])
    kin = table("4. Weaker kin assortment (r = 0.5): partners are partly strangers",
                [(320, 1, T, 3.1, 0.5), (5120, 1, T, 3.1, 0.5), (5120, 1, T, 0.7, 0.5)])
    leaky = table("5. Leaky codes at high supply and high coordination value (A = 5120, wc/ws = 127)",
                  [(5120, 1, T, 12.7, 1.0, leak) for leak in (0.01, 0.02, 0.04, 0.08, 0.16)])
    mixed = table("6. All three ceilings in play",
                  [(320, 1, T, 3.1, 1.0, 0.02), (5120, 1, T, 3.1, 1.0, 0.02),
                   (5120, 1, T, 3.1, 1.0, 0.08), (5120, 1, T, 0.7, 1.0, 0.08)])
    allrows = power + coordv + kin + leaky + mixed
    obs = np.array([r[2] for r in allrows])
    pred = np.array([min(r[3], r[4], r[5]) for r in allrows])
    print("\nobserved frontier / smallest ceiling, all", len(allrows), "parasite runs:")
    print(np.round(obs / pred, 2).tolist())
