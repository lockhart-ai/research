"""I008: a reduced account of the jump-rotation design, written before the
production runs. Substrate diffusion across stationary boundaries plus a
local first-order response of pulse density. No colonisation: nothing moves.

  supply felt at x in interval k:   S(x, k) = sum_y K(x - y) F(y, k),  K(z) = exp(-|z| / ell) / (2 ell)
  pulse density:                    d rho / dt = (rho*(S) - rho) / tau,  tau = tau_gain if rho < rho* else tau_loss
  rho*(S) linear between rho_lo at F_lo and rho_hi at F_hi

Protocol as in the experiment: history under s = +3, fork at a switch
instant, arms +1, -1, +3, -3, +5 for 8 intervals, mean over intervals 2 to 8.
Prints the first contrast (near arms minus far arms, whole ring) and the
second (edge zone facing the next level minus edge zone facing the previous
level, 10 length units each), in per cent, with calibration 3 as a check.

Usage: python3 theory/I008_lag_model.py
"""
import numpy as np

NREG, LR, T = 32, 25, 100.0          # regions, length units per region (1 cell = 1 length unit here), switch interval
F_LO, F_HI = 0.01, 0.05
RHO_LO, RHO_HI = 0.6, 3.3            # pulses per region held low, held high (I001)
EDGE = 10
rng = np.random.default_rng(1)
SEPS = (1, 2, 3, 5, 6, 9, 10, 15)


def patterns(n):
    out = []
    while len(out) < n:
        a = np.zeros((200000, NREG), dtype=np.int8); a[:, :NREG // 2] = 1
        a = rng.permuted(a, axis=1)
        ok = np.ones(len(a), dtype=bool)
        for d in SEPS:
            ok &= (a != np.roll(a, d, axis=1)).sum(axis=1) == NREG // 2
        out.extend(a[ok])
    return np.array(out[:n])


def run(n_pat, ell, tau_gain, tau_loss):
    N = NREG * LR
    z = np.minimum(np.arange(N), N - np.arange(N))
    Kf = np.fft.rfft(np.exp(-z / ell) / (2 * ell) / (np.exp(-z / ell) / (2 * ell)).sum()) if ell > 0 else None
    def target(g):
        F = np.repeat(np.where(g == 1, F_HI, F_LO), LR)
        S = np.fft.irfft(np.fft.rfft(F) * Kf, N) if ell > 0 else F
        return (RHO_LO + (RHO_HI - RHO_LO) * (S - F_LO) / (F_HI - F_LO)) / LR
    def step(rho, g):
        rs = target(g)
        tau = np.where(rho < rs, tau_gain, tau_loss)
        mean = rs + (rho - rs) * tau / T * (1 - np.exp(-T / tau))
        return rs + (rho - rs) * np.exp(-T / tau), mean
    res = {k: [] for k in ("k1", "k2", "cal3", "adv", "ret")}
    for g0 in patterns(n_pat):
        g, rho = g0.copy(), np.full(N, 0.5 * (RHO_LO + RHO_HI) / LR)
        for _ in range(64):
            g = np.roll(g, 3); rho, _ = step(rho, g)
        tot, lo, hi = {}, {}, {}
        for s in (1, -1, 3, -3, 5):
            ga, ra, acc = g.copy(), rho.copy(), np.zeros(N)
            for k in range(8):
                ga = np.roll(ga, s); ra, m = step(ra, ga)
                if k >= 1:
                    acc += m / 7
            a = acc.reshape(NREG, LR)
            tot[s], lo[s], hi[s] = acc.sum(), a[:, :EDGE].sum(), a[:, LR - EDGE:].sum()
        R = 0.5 * (tot[3] + tot[-3]); Z = 0.25 * (lo[3] + lo[-3] + hi[3] + hi[-3])
        res["k1"].append(100 * (0.5 * (tot[1] + tot[-1]) - R) / R)
        adv, ret = 0.5 * (lo[1] + hi[-1]), 0.5 * (hi[1] + lo[-1])
        res["k2"].append(100 * (adv - ret) / Z); res["adv"].append(100 * (adv - Z) / Z); res["ret"].append(100 * (ret - Z) / Z)
        res["cal3"].append(100 * (tot[3] - tot[5]) / R)
    return {k: (float(np.mean(v)), float(np.std(v))) for k, v in res.items()}


if __name__ == "__main__":
    print("ell tau_gain tau_loss | k1 mean (sd over patterns) | k2 | advance zone - far | retro zone - far | cal3")
    for ell, tg, tl in ((5.8, 326, 46), (4.5, 326, 46), (10.0, 326, 46), (5.8, 100, 100), (5.8, 326, 326), (5.8, 46, 326), (0.0, 326, 46)):
        r = run(300, ell, tg, tl)
        print(f"{ell:4.1f} {tg:4d} {tl:4d} | " + " | ".join(f"{r[k][0]:+.2f} ({r[k][1]:.2f})" for k in ("k1", "k2", "adv", "ret", "cal3")))
