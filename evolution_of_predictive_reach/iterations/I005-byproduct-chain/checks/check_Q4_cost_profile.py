"""I005 question 4: greatest memory sustained along the chain at a cost per unit of memory.

Assumptions 10 to 12 of the theory note (heredity assumed): a lone own-record reader at position
j with k symbols secures B F^2 v_j(k) - c_m k, where v_j(k) is its forecast variance for unit
external mean feed, F the external mean feed, B = phi^2/(2 k_c) from I003 (4.4).  Position j is
occupied if F gamma^(j-1) >= m0.  Units: m0 = 1, c_m/B = 1e-6.  Sustained memory K_j = argmax_k.
What could contradict the theory note:
  - Result 4 says K_max rises by one unit per fixed FACTOR of supply (logarithmic) and bounds
    the factor; a power law, or no rise, or K_max sitting at the last position, would contradict it;
  - the closed form for the last position holding its full order, j_full, could disagree with
    the computed profile;
  - the flux-weighted median staying at position 1's memory is forced only if position 1 holds
    most of the flux (gamma < 1/2); the mean could have moved and is reported.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from chain import Chain, levinson
np.set_printoptions(linewidth=170, precision=4, suppress=True)

def mse_lead(gam, k, lead):
    if k == 0: return gam[0]
    G = np.array([[gam[abs(i - m)] for m in range(k)] for i in range(k)])
    r = np.array([gam[lead + i] for i in range(k)])
    return gam[0] - r @ np.linalg.lstsq(G, r, rcond=1e-14)[0]

def profile(ch, Jmax, lead=1, KMAX=12):
    """v[j-1, k] = forecast variance of a k-symbol own-record reader at position j (unit feed)."""
    v = np.zeros((Jmax, KMAX + 1))
    for j in range(1, Jmax + 1):
        gam = ch.acov(ch.cvec('u', j), KMAX + lead + 2)
        for k in range(1, KMAX + 1):
            v[j-1, k] = max(gam[0] - mse_lead(gam, k, lead), v[j-1, k-1])   # monotone guard against round-off
    return v

def table(label, v, gamma, cost=1e-6, decades=(0, 1, 2, 3, 4, 5)):
    print(f"  {label}")
    print("    log10 F | chain length J | K_j at occupied positions            | K_max at j* | flux-weighted mean, median | unweighted mean")
    res = []
    for d in decades:
        F = 10.0 ** d
        J = 1 + int(np.floor(np.log(F) / np.log(1 / gamma) + 1e-9))
        if J > v.shape[0]: print(f"    {d:7.1f} | chain longer than the {v.shape[0]} positions computed; skipped"); continue
        K = np.array([np.argmax(F * F * v[j] - cost * np.arange(v.shape[1])) for j in range(J)])
        w = gamma ** np.arange(J); w /= w.sum()
        order = np.argsort(K); med = K[order][np.searchsorted(np.cumsum(w[order]), 0.5)]
        res.append((d, J, K.max()))
        print(f"    {d:7.1f} | {J:14d} | {str(K.tolist()):36s} | {K.max():3d} at {int(np.argmax(K))+1:2d}  | {w @ K:6.3f}  {med:3d}               | {K.mean():.3f}")
    return res


def jfull(F, a, c0, ke, s2, cost):
    """Last position whose deepest symbol pays: F^2 s2 (ke)^(2(j-1)) a^2 c0^(2j)/(1-a^2 c0^(2j)) >= cost."""
    j = 0
    while F * F * s2 * ke ** (2 * j) * a * a * c0 ** (2 * (j + 1)) / (1 - a * a * c0 ** (2 * (j + 1))) >= cost: j += 1
    return j

# Supplies above 1e5 are not tabulated: there F^2 times double-precision round-off in v exceeds the cost.
for (a, e, r0, kap, decs) in [(0.5, 0.3, 0.9, 0.5, (0, 1, 2, 3, 4, 5)), (0.8, 0.5, 0.9, 0.7, (0, 0.5, 1, 1.5, 2, 2.5))]:
    c0 = r0 * (1 - e); gamma = kap * e / (1 - c0); JM = 14
    print(f"\n#### a={a} e={e} r0={r0} kappa={kap}: c0={c0:.3f}, kappa e={kap*e:.3f}, gamma={gamma:.4f}; feed innovation sd 10% of mean; cost c_m/B = 1e-6 m0^2")
    print(f"     one position of chain length per factor {1/gamma:.2f} of supply; one unit of greatest memory per factor {1/(kap*e*c0):.2f} (closed form);"
          f" ratio of logarithms {np.log(1/gamma)/np.log(1/(kap*e*c0)):.3f}")
    ch = Chain(JM, a=a, e=e, r0=r0, kappa=kap, s2=0.01)
    print("== baseline chain (constant-fraction consumers), commitment one step ahead")
    res = table("K_j = memory (symbols of own record) that maximises value minus cost", profile(ch, JM), gamma, decades=decs)
    print("    closed form: last position holding its full order j+1, and K_max = j_full + 1, against computed K_max")
    for d, J, K in res:
        jf = jfull(10.0 ** d, a, c0, kap * e, 0.01, 1e-6)
        print(f"      log10 F = {d}: j_full = {jf}, predicted K_max {min(jf, J) + 1}, computed {K}")
    print("== same chain, commitment six steps ahead (I003's assumption 4 varied)")
    table("K_j", profile(ch, JM, lead=6), gamma, decades=decs)
