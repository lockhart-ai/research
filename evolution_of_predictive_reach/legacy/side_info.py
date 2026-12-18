"""Derive the value of coordination from the signal, then test the ceiling.

In coord.c the coordination benefit wc was set by hand. Here it is computed.

Environment
    A partner experiences signal Z (a bit that persists w.p. `stay`).
    The agent's own signal Y depends on its own last symbol and the partner's:
        P(Y_t = 1) = 0.1 + a * Y_{t-1} + b * Z_{t-1},     a + b = 0.8.
    b is the share of the predictable structure that arrives via the partner.
    When Z persists, the agent's own history reveals it and the partner adds
    little. When Z is fresh each step (stay near 0.5), only the partner knows it.

Harvest bounds (bits per symbol, i.e. units of kT ln 2)
    alone, with k symbols of own history    W_solo(k) = 1 - H[Y_t | Y_{t-k..t-1}]
    with the partner's last symbol as well  W_pair    = 1 - H[Y_t | Y_{t-1}, Z_{t-1}]
    value of the partner's information      wc = W_pair - W_solo
      = I[Y_t ; Z_{t-1} | own history]  (the side-information gain; an upper bound on
        the extra work, as in Kelly's result and the Sagawa-Ueda bound)

Prediction for the coordination model
    coordination ceiling = 1 + r * wc / ws,  with ws = W_solo(1).

Run:  python side_info.py        (needs the compiled ./coord; builds it if missing)
"""
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from priced_ladder import LN2, entropy

HERE = Path(__file__).resolve().parent
NOISE = 0.2
GB, U = 0.5, 1.0


def h2(p):
    return entropy(np.array([p, 1.0 - p])) / LN2


def environment(b, stay=0.9):
    """Joint chain on hidden state (z, y); returns T[y'] with emission y', and pi."""
    a = 1.0 - NOISE - b
    states = [(z, y) for z in (0, 1) for y in (0, 1)]
    T = [np.zeros((4, 4)), np.zeros((4, 4))]
    p_next = {}
    for i, (z, y) in enumerate(states):
        py1 = NOISE / 2 + a * y + b * z
        p_next[(z, y)] = py1
        for j, (z2, y2) in enumerate(states):
            pz = stay if z2 == z else 1 - stay
            T[y2][i, j] = pz * (py1 if y2 == 1 else 1 - py1)
    M = T[0] + T[1]
    w, v = np.linalg.eig(M.T)
    pi = np.real(v[:, np.argmin(np.abs(w - 1))])
    pi /= pi.sum()
    return T, pi, states, p_next


def solo_curve(T, pi, kmax):
    """W_solo(k), k = 0..kmax: own history only (Y alone is a hidden Markov process)."""
    vecs, H = [pi], [0.0]
    for _ in range(kmax + 1):
        vecs = [v @ T[y] for v in vecs for y in (0, 1)]
        H.append(entropy(np.array([v.sum() for v in vecs])))
    return 1.0 - np.diff(H) / LN2


def pair_value(pi, states, p_next):
    return 1.0 - sum(pi[i] * h2(p_next[s]) for i, s in enumerate(states))


def run_coord(A, ws, wc, r, seed, T=2000):
    out = subprocess.run([str(HERE / "coord"), str(A), "1", str(T), str(seed),
                          f"{ws:.6f}", f"{wc:.6f}", str(r)], check=True,
                         capture_output=True, text=True).stdout
    late = next(line for line in out.splitlines() if line.startswith("# late"))
    v = [float(x) for x in re.findall(r"[-\d.]+", late)]
    return v[0], v[4]


if __name__ == "__main__":
    if not (HERE / "coord").exists():
        subprocess.run(["gcc", "-O3", "-march=native", "-o", str(HERE / "coord"),
                        str(HERE / "coord.c"), "-lm"], check=True)
    print("share via partner b | W_solo(1)  W_solo(4)  W_solo(12) | W_pair | value of partner's symbol"
          " at depth 1 | ceiling 1 + wc/ws")
    envs = []
    for b in (0.1, 0.2, 0.4, 0.6, 0.7, 0.75, 0.78):
        T, pi, states, p_next = environment(b)
        Ws = solo_curve(T, pi, 12)
        Wp = pair_value(pi, states, p_next)
        ws, wc = Ws[1], Wp - Ws[1]
        envs.append((b, ws, wc, Ws, Wp))
        print(f"  {b:4.2f}              | {Ws[1]:.4f}     {Ws[4]:.4f}     {Ws[12]:.4f}     | {Wp:.4f} |"
              f" {wc:.4f}                             | {1 + wc / ws:7.1f}")

    print("\nMemory against communication (b = 0.6): share of the pair's harvest one agent gets alone")
    b, ws, wc, Ws, Wp = envs[3]
    print("  own depth k:   " + " ".join(f"{k:5d}" for k in (1, 2, 3, 4, 6, 8, 12)))
    print("  W_solo/W_pair: " + " ".join(f"{Ws[k] / Wp:5.2f}" for k in (1, 2, 3, 4, 6, 8, 12)))

    print("\nHow persistent the partner's signal is (b = 0.75): the less an agent can infer alone,")
    print("the more the partner's symbol is worth")
    print("  stay | W_solo(1)  W_solo(12) | W_pair | wc      | ceiling 1 + wc/ws")
    fresh = []
    for stay in (0.9, 0.8, 0.7, 0.6, 0.55, 0.52, 0.51):
        T, pi, states, p_next = environment(0.75, stay)
        Ws = solo_curve(T, pi, 12)
        Wp = pair_value(pi, states, p_next)
        fresh.append((stay, Ws[1], Wp - Ws[1]))
        print(f"  {stay:4.2f} | {Ws[1]:.5f}    {Ws[12]:.5f}    | {Wp:.4f} | {Wp - Ws[1]:.4f}  | {1 + (Wp - Ws[1]) / Ws[1]:8.1f}")

    print("\nCoordination model with the derived yields (kin partners, opaque codes)")
    print("  env          supply   ws       wc      | frontier  solitary | power cap  coordination cap | frontier/smallest")
    jobs = []
    for b, ws, wc, _, _ in (envs[1], envs[3], envs[5]):
        jobs.append((f"b={b:.2f}", 327680, ws, wc))
    for stay, ws, wc in fresh[2:]:
        jobs.append((f"stay={stay:.2f}", 327680, ws, wc))
    with ThreadPoolExecutor(2) as pool:
        res = list(pool.map(lambda j: [run_coord(j[1], j[2], j[3], 1.0, s) for s in (1, 2)], jobs))
    ratios = []
    for (b, A, ws, wc), rs in zip(jobs, res):
        f = np.mean([x[0] for x in rs]); sol = np.mean([x[1] for x in rs])
        pc = np.sqrt(GB * A * (ws + wc)) / U
        cc = 1 + wc / ws
        ratios.append(f / min(pc, cc))
        print(f"  {b:10s}  {A:7d}  {ws:.5f}  {wc:.4f}  | {f:7.2f}   {sol:6.3f}   | {pc:8.1f}   {cc:8.1f}"
              f"         | {ratios[-1]:.2f}")
    print("  frontier / smallest ceiling:", np.round(ratios, 2).tolist())
