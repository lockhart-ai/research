"""Build coevolve.c, run the supply sweep, and print the summary table.

Run:  python sweep.py          (needs gcc; takes about 30 s on two cores)
"""
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W, U, GAMMA, BETA = 0.531, 1.0, 0.5, 1.0     # must match coevolve.c
SUPPLIES = [20, 80, 320, 1280, 5120, 20480]
SEEDS = [1, 2, 3]


def build():
    subprocess.run(["gcc", "-O3", "-march=native", "-o", str(HERE / "coevolve"),
                    str(HERE / "coevolve.c"), "-lm"], check=True)


def run(A, parasites, T, seed):
    out = subprocess.run([str(HERE / "coevolve"), str(A), str(parasites), str(T), str(seed)],
                         check=True, capture_output=True, text=True).stdout
    late = next(line for line in out.splitlines() if line.startswith("# late"))
    v = [float(x) for x in re.findall(r"[-\d.]+", late)]
    return dict(host_front=v[0], par_front=v[3], host_mean=v[6], upkeep=v[7])


def crude_parasite_ceiling(A):
    """Deepest parasite the supply can pay for, if the top host is one bit deeper."""
    best = 0
    for k in range(1, 119):
        hosts = max(A * W / ((k + 1) * U) - 1.0, 0.0)
        if GAMMA * BETA * hosts >= U * k:
            best = k
    return best


if __name__ == "__main__":
    build()
    jobs = [(A, 1, 3000, s) for A in SUPPLIES for s in SEEDS] + [(A, 0, 1000, 1) for A in SUPPLIES]
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(lambda j: run(*j), jobs))
    by = {}
    for job, res in zip(jobs, results):
        by.setdefault((job[0], job[1]), []).append(res)
    print(" supply  host frontier  parasite frontier  host mean  upkeep/supply  "
          "crude ceiling  hosts-alone mean")
    fronts = []
    for A in SUPPLIES:
        co, ctl = by[(A, 1)], by[(A, 0)][0]
        hf = np.mean([r["host_front"] for r in co])
        fronts.append(hf)
        print(f"{A:7d}  {hf:6.2f} ± {np.std([r['host_front'] for r in co]):.2f}"
              f"  {np.mean([r['par_front'] for r in co]):10.2f}"
              f"  {np.mean([r['host_mean'] for r in co]):14.2f}"
              f"  {np.mean([r['upkeep'] for r in co]):11.3f}"
              f"  {crude_parasite_ceiling(A):12d}  {ctl['host_mean']:14.3f}")
    slope = np.polyfit(np.log(SUPPLIES), np.log(fronts), 1)[0]
    print(f"\nscaling exponent of host frontier with supply: {slope:.3f}")
