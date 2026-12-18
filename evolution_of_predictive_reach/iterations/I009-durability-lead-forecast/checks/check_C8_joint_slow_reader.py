"""C8. Joint runs of the reverse arrangement: a SLOWER design that reads the stock beside a
FASTER design with no signal, where the slower one is inferior at the mean by a little.

C7 found that a longer-lead design inferior by under 4 per cent of break-even stock can
invade a faster no-signal resident if it reads the stock. C3's conclusion that in every
coexisting pair the durable member is the one that needs no signal came from a grid with
no such small gaps. Here both designs act on the stock for 160,000 time units. The slower
member's rule: m = max(0, 1 + g z), z = (ln U - slow running mean of ln U) / 0.3, the
present stock; g = 4. Variants: the signal as it is; the signal as it was 5,000 time
units earlier (matched removal); no signal. Law L2, leak 0.1 x loss, sigma 0.6, rho 5.

WHAT WOULD CONTRADICT "the reverse arrangement can persist inside the band of C7 and
only there": in the cases with a gap of 2.5 per cent, the slower reader falls below 1
per cent of uptake capacity (it does not persist), or it persists equally with the
lagged signal or with none; in the cases with a gap of 5.8 per cent, it persists.
Also reported: whether the faster no-signal member persists beside it (coexistence) or
is displaced.

Run: python3 check_C8_joint_slow_reader.py > out_C8_joint_slow_reader.txt   (about 1 minute)
"""
import time
import numpy as np
from common import *

RHO_, H, EPS, SIG, G = 5.0, 0.5, 0.1, 0.6, 4.0
S1 = supply("S1", tau=100.0); S2 = supply("S2")
CASES = [("S1 tau=100, beta 0.345 (gap 2.5%), fast T=10, slow T=20", S1, 0.345, 1, 2), ("S2, beta 0.345 (gap 2.5%), fast T=10, slow T=20", S2, 0.345, 1, 2),
         ("S1 tau=100, beta 0.345 (gap 2.5%), fast T=40, slow T=80", S1, 0.345, 3, 4), ("S2, beta 0.345 (gap 2.5%), fast T=40, slow T=80", S2, 0.345, 3, 4),
         ("S1 tau=100, beta 0.36 (gap 5.8%), fast T=10, slow T=20", S1, 0.36, 1, 2), ("S2, beta 0.36 (gap 5.8%), fast T=40, slow T=80", S2, 0.36, 3, 4)]
VAR = ["slow member reads the stock    ", "slow member, signal lagged 5000", "slow member has no signal      "]
lam_s = loss_rate("L2", SIZES3)
rng = np.random.default_rng(9801)
nC, nV = len(CASES), len(VAR)
lam = np.empty((nC, nV, 2)); phi = np.empty_like(lam); taus = []; sws = []
for c, (name, sup, beta, jf, js) in enumerate(CASES):
    lam[c] = lam_s[[jf, js]]; phi[c] = uptake_coeff(SIZES3, beta)[[jf, js]]
J = max(len(c[1][0]) for c in CASES)
tau = np.ones((nC, J)); sw = np.zeros((nC, J))
for c, case in enumerate(CASES):
    t_, w_ = case[1]; tau[c, :len(t_)] = t_; sw[c, :len(t_)] = np.sqrt(w_)
dl = EPS * lam
a_ = np.exp(-H / tau); b_ = np.sqrt(1 - a_ * a_)
x = rng.standard_normal((nC, J))
Us = lam[..., 0] / (ETA * phi[..., 0])                         # fast member's break-even (building at once)
K = np.empty((nC, nV, 2)); K[..., 0] = 0.5 * (FBAR / Us - MU) / phi[..., 0]; K[..., 1] = 0.5 * (FBAR / Us - MU) / phi[..., 1]
S = phi * K * Us[..., None] / RHO_
U = Us.copy()
el2 = np.exp(-lam * H / 2); ed2 = np.exp(-dl * H / 2)
LAG = int(5000 / H); ring = np.zeros((LAG, nC, nV)); lnref = np.log(U).copy()
gvec = np.array([G, G, 0.0])
nq = int(20_000 / H); burn = int(6000 / H)
feed = dec = upt = 0.0; U0 = None
out = []
t0 = time.time()
NQ = 8
for t in range(burn + NQ * nq):
    x = a_ * x + b_ * rng.standard_normal((nC, J))
    F = FBAR * np.exp(SIG * (x * sw).sum(-1) - 0.5 * SIG ** 2)[:, None]
    lnref += (H / 1000.0) * (np.log(U) - lnref)
    z = (np.log(U) - lnref) / 0.3
    zl = ring[t % LAG].copy(); ring[t % LAG] = z
    zz = np.where(np.arange(nV) == 1, zl, z)
    m = np.ones((nC, nV, 2)); m[..., 1] = np.maximum(0.0, 1.0 + gvec * zz)
    bf = 1.0 - np.exp(-0.5 * RHO_ * H * m)
    K *= el2; S *= ed2
    b = S * bf; S -= b; K += ETA * b
    r = MU + (phi * K).sum(-1); Ueq = F / r; ex = np.exp(-r * H)
    intU = Ueq * H + (U - Ueq) * (1 - ex) / r
    U = Ueq + (U - Ueq) * ex
    up = phi * K * intU[..., None]; S += up
    b = S * bf; S -= b; K += ETA * b
    K *= el2; S *= ed2
    if t >= burn:
        if U0 is None:
            U0 = U.copy(); acc = np.zeros((nC, nV, 2)); accU = np.zeros((nC, nV))
        feed += (F * H * np.ones((nC, nV))).sum(); dec += (MU * intU).sum(); upt += up.sum()
        acc += phi * K; accU += intU / H
        if (t - burn + 1) % nq == 0:
            out.append((acc / nq, accU / nq)); acc = np.zeros((nC, nV, 2)); accU = np.zeros((nC, nV))
resid = (feed - dec - upt - (U - U0).sum()) / feed
print(f"C8 joint runs, slower stock-reader beside a faster no-signal design; law L2, rho {RHO_}, leak eps {EPS}, sigma {SIG}, g = {G}; 6,000 time units discarded "
      f"(the lagged signal needs 5,000), then eight periods of 20,000; {time.time() - t0:.0f} s; seed 9801; stock ledger residual {resid:+.1e}")
print("slower member's share of total uptake capacity (phi K) by period; mean stock in the last period over the faster member's break-even stock")
for c, case in enumerate(CASES):
    print(f"   {case[0]}")
    for v in range(nV):
        sh = [o[0][c, v, 1] / o[0][c, v].sum() for o in out]
        print(f"      {VAR[v]}: " + "  ".join(f"{s_:.4f}" for s_ in sh) + f"   stock ratio {out[-1][1][c, v] / Us[c, v]:.3f}")
