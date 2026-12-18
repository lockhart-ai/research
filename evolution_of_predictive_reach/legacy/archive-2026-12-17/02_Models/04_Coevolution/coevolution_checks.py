"""Exact checks and optional simulation for Jared Lockhart's coevolve.c.

    python coevolution_checks.py
    python coevolution_checks.py --simulate coevolve.c --jobs 4 --csv runs.csv

Python 3.10+, standard library. The second command also needs gcc. The C
source stays untouched. Runs use temporary builds, the supplied constants,
and three seeds per parasite treatment. Host-only runs use seed 1. Results can vary with compiler and platform.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from math import isclose, log, log2
from pathlib import Path
import re
from statistics import fmean
import subprocess as sp
from tempfile import TemporaryDirectory

SUPPLY = (20, 80, 320, 1280, 5120, 20480)
W = 0.531
N = 120
EPS = 0.08
C_SHA = "7813c2aacaf5bdc19288315c17b1de9fb6cee2d4efe0c92b646df8e39ee4d9d7"
REGIMES = ("original", "near", "floor", "no_immigration", "alone", "costed", "costed_alone")


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def profile(S, floor=False):
    """S = A*w, positive hosts, default parameters. Index 0 stays unused.

    The optional floor branch describes the high-supply saturated regime
    at epsilon=.08 only. The original branch is valid below the depth cap.
    """
    x, y = [0.] * (N + 1), [0.] * (N + 1)
    if floor:
        h, p = 13, 12
        X = 2 / EPS
        q = S / (1 + X)
        if q <= (h - EPS)/(1 - EPS):
            raise ValueError("outside the high-supply branch")
        for i in range(2, p + 1):
            x[i], y[i] = 2 / (1 - EPS), 1 / (1 - EPS)
        x[h] = X - sum(x)
        y[1] = (q - h) / EPS - sum(y)
    else:
        if not 1 < S < N*(2*N - 1):
            raise ValueError("positive hosts and a nonbinding cap required")
        h = max(i for i in range(1, N) if i*(2*i - 1) < S)
        p = max(i for i in range(N) if i*(2*i + 1) < S)
        X = min(S/h - 1, 2*h)
        q = S/(1 + X)
        for i in range(1, h):
            x[i], y[i] = 2., 1.
        x[h] = X - 2*(h-1)
        y[h] = q-h if p == h else 0.
    check(min(x+y) >= 0 and x[h] > 0 and (not p or y[p] > 0), "support")
    return x, y


def verify(S, floor=False):
    """Independently evaluate every resident and rare-type growth rate."""
    x, y = profile(S, floor)
    X, Y = sum(x), sum(y)
    q, ep = S / (1 + X), EPS if floor else 0.
    depths = range(1, N + 1)
    pressure = [ep*Y + (1-ep)*sum(y[i:]) for i in range(N+1)]
    accessible = [ep*X + (1-ep)*sum(x[:k+1]) for k in range(N+1)]
    for i in depths:
        for density, surplus in ((x[i], q-i-pressure[i]), (y[i], accessible[i]/2-i)):
            check(surplus < 1e-9, ("invasible", S, i, surplus))
            if density > 0:
                check(abs(surplus) < 1e-9, ("resident growth", S, i, surplus))
    U_h = sum(i*x[i] for i in depths)
    U_p = sum(i*y[i] for i in depths)
    loss = sum(x[i]*pressure[i] for i in depths)
    check(isclose(U_h + loss, q*X, rel_tol=2e-11), "host budget")
    check(isclose(U_p, loss/2, abs_tol=1e-10), "parasite budget")
    return dict(h=max(i for i in depths if x[i]>0),
                p=max([0]+[i for i in depths if y[i]>0]), mean=U_h/X,
                X=X, harvest=q*X, upkeep=(U_h+U_p)/S)


def bit_entropy(p):
    return -p*log2(p) - (1-p)*log2(1-p)


def check_stream():
    """Enumerate histories for Y_t=Y_(t-n) XOR Bernoulli(.1).

    The stationary n-word law is uniform. For each length-k suffix average
    next-bit probabilities over all compatible full histories.
    """
    w = 1 - bit_entropy(.1)
    for n in range(1, 11):
        count = 1 << n
        prob = [.9 if word & (1 << (n-1)) else .1 for word in range(count)]
        incoming = [0.]*count
        for word, p in enumerate(prob):
            z = (word << 1) % count
            incoming[z] += 1-p
            incoming[z+1] += p
        check(all(abs(i-1)<1e-12 for i in incoming), "uniform word law")
        for k in range(n+1):
            d = 1 << k
            H = fmean(bit_entropy(fmean(prob[s::d])) for s in range(d))
            check(abs(1-H - (w if k==n else 0)) < 1e-12, "prediction rule")
    print(f"noisy lag stream, depths 1..10 checked, full gain = {w:.9f} bits")


def theory():
    for i in range(1, N-1):
        for edge in (i*(2*i-1), i*(2*i+1)):
            for delta in (-.01, 0., .01):
                if edge+delta > 1:
                    verify(edge+delta)
    check_stream()
    print("   A   host  par  mean depth   harvest   host-only   upkeep/S")
    for a in SUPPLY:
        s = a*W
        r = verify(s)
        print(f"{a:5d} {r['h']:5d} {r['p']:4d}  {r['mean']:9.4f} "
              f"{r['harvest']:10.3f} {s-1:10.3f}   {r['upkeep']:.5f}")
    for a in SUPPLY[-3:]:
        r = verify(a*W, floor=True)
        check(abs(r["mean"]-167/23)<1e-10, "floor mean")
    print("8% floor, top three supplies: h=13, p=12, X=25, mean=167/23")


def patch(src, mode):
    """Change both sides of a contact with the same multiplier."""
    def replace(s, old, new):
        if s.count(old) != 1:
            raise ValueError("unexpected source: "+old)
        return s.replace(old, new)
    if mode == "no_immigration":
        return replace(src, "immig = 1.0;", "immig = 0.0;")
    if mode == "costed":
        # Draw births for each route separately (Poisson splitting). Keep
        # the same mutation probabilities, including clamped edge moves.
        # Charge E[j|n] per offspring so the expected construction bill
        # equals the parental input in the continuous-time rate model.
        src = replace(src, "bh[n] = A * R * w / (e * n);",
                      "double avg = n + mu * ((n == 1) - (n == N));\n"
                      "            bh[n] = A * R * w / (e * avg);")
        src = replace(src, "bp[n] = gamma_ * beta * xleq[n] / (e * n);",
                      "bp[n] = gamma_ * beta * xleq[n] / (e * avg);")
        for pop, b, death in (("H","bh","dh[n]"),("P","bp","(d + c / e)")):
            old = (f"double b = poisson({pop}[n] * {b}[n] * dt), k = poisson({pop}[n] * {death} * dt);\n"
                   f"                if (k > {pop}[n]) k = {pop}[n];\n"
                   "                double upm = poisson(b * mu), dn = poisson(b * mu);\n"
                   "                if (upm + dn > b) { upm = 0; dn = 0; }\n"
                   f"                d{pop}[n] += b - upm - dn - k;")
            new = (f"double m = {pop}[n] * {b}[n] * dt, k = poisson({pop}[n] * {death} * dt);\n"
                   f"                if (k > {pop}[n]) k = {pop}[n];\n"
                   "                double upm = poisson(m * mu), dn = poisson(m * mu);\n"
                   f"                d{pop}[n] += poisson(m * (1 - 2*mu)) - k;")
            src = replace(src, old, new)
        return src
    if mode == "near":
        # H[n+1] and P[n-1] are zero in the sentinel slots at either edge.
        host = "(ygeq[n]+0.08*P[n-1]/V)"
        par = "(xleq[n]+0.08*H[n+1]/V)"
    elif mode == "floor":
        src = replace(src, "const double mu =", "const double leak = 0.08;\n    const double mu =")
        host = "((1-leak)*ygeq[n]+leak*ygeq[1])"
        par = "((1-leak)*xleq[n]+leak*xleq[N])"
    elif mode == "original":
        return src
    else:
        raise ValueError(mode)
    src = replace(src, "beta * ygeq[n]", "beta * "+host)
    return replace(src, "beta * xleq[n]", "beta * "+par)


def simulate(path, workers):
    src = path.read_text(encoding="utf-8")
    if sha256(src.encode()).hexdigest() != C_SHA:
        raise ValueError("use the original coevolve.c accompanying the supply sweep")
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        for mode in ("original","near","floor","no_immigration","costed"):
            cfile = base / (mode+".c")
            cfile.write_text(patch(src, mode), encoding="utf-8")
            sp.run(["gcc", "-O3", "-march=native", "-o", base/mode, cfile, "-lm"], check=True)
        def run(job):
            mode, a, seed = job
            alone = mode.endswith("alone")
            T = 1000 if alone else 3000
            binary = base/{"alone":"original","costed_alone":"costed"}.get(mode,mode)
            output = sp.check_output([binary, str(a), str(int(not alone)), str(T), str(seed)],
                                     text=True).splitlines()
            late = next(s for s in output if s.startswith("# late"))
            vals = [float(z) for z in re.findall(r"-?[0-9]+(?:[.][0-9]+)?", late)]
            if len(vals) != 8:
                raise ValueError(late)
            trace = [[float(z) for z in s.split()] for s in output if not s.startswith("#")]
            x = [z[4] for z in trace if z[0] >= T/2]
            # Estimate the harvest from the printed late density snapshots.
            return dict(mode=mode, A=a, seed=seed, T=T, host_front=vals[0],
                        par_front=vals[3], mean_host=vals[6], upkeep_S=vals[7],
                        harvest_S=fmean(v/(1+v) for v in x),
                        late_samples=len(x))
        jobs = [(mode, a, seed) for mode in REGIMES for a in SUPPLY
                for seed in (1, 2, 3) if not mode.endswith("alone") or seed==1]
        with ThreadPoolExecutor(max_workers=workers) as pool:
            return list(pool.map(run, jobs))


def summarize(runs):
    print("mode                A    front    par  mean host  upkeep/S  harvest/S")
    fronts = []
    for mode in REGIMES:
        for a in SUPPLY:
            subset = [r for r in runs if r['A']==a and r['mode']==mode]
            stats = [fmean(r[k] for r in subset)
                     for k in ("host_front","par_front","mean_host","upkeep_S","harvest_S")]
            print(f"{mode:15s} {a:5d}  {stats[0]:7.3f} {stats[1]:6.3f}  "
                  f"{stats[2]:8.3f}  {stats[3]:8.5f}  {stats[4]:8.5f}")
            if mode == "original":
                fronts.append(stats[0])
    xs = [log(a) for a in SUPPLY]
    slope = sum((x-fmean(xs))*log(y) for x,y in zip(xs, fronts))/sum((x-fmean(xs))**2 for x in xs)
    print(f"original host-front slope against supply, log-log = {slope:.6f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--simulate", type=Path, metavar="COEVOLVE_C")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--csv", type=Path, help="new file for per-seed results")
    args = ap.parse_args()
    if args.csv and (not args.simulate or args.csv.exists()):
        ap.error("--csv requires --simulate and a new filename")
    if args.jobs < 1:
        ap.error("use at least one worker")
    theory()
    if args.simulate:
        results = simulate(args.simulate, args.jobs)
        summarize(results)
        if args.csv:
            with args.csv.open("x", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=results[0])
                writer.writeheader()
                writer.writerows(results)
