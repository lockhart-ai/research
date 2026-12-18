"""R5. What Result 4 (greatest memory logarithmic in supply, at an interior position, median 2)
rests on.  Units and cost as in the theorist's check_Q4 (m0 = 1, c_m/B = 1e-6, feed innovation
sd 10 per cent of mean feed, a = 0.5, e = 0.3, r0 = 0.9, kappa = 0.5).
 (a) the theorist's valuation (value = B F^2 x forecast variance at unit feed): reproduced;
 (b) the valuation the theory note itself names as the alternative ("numbers follow return and
     pin each occupied stock at a break-even level, value tracks relative variance"): value =
     V0 x forecast variance over squared mean stock, the same at every supply.  Prediction: the
     greatest memory then does not depend on supply once the chain is long enough;
 (c) no chain at all: ONE stock whose feed is first-order autoregressive plus white noise (the
     second-order description of a hidden two-state signal).  If the greatest memory still rises
     by one per fixed factor of supply, the logarithm belongs to "value as F^2 against a fixed
     cost per symbol with geometrically falling increments", not to the chain;
 (d) the chain with conversion noise of 2 per cent: where does the greatest memory sit?
 (e) a cost per symbol proportional to the position's mean supply (memory paid for out of uptake
     by consumers whose size follows supply);
 (f) the flux-weighted median: it is the memory of the position at which cumulative flux passes
     one half, position ceil(ln 2 / ln(1/gamma)); listed for several gamma.
"""
import numpy as np
from rlib import *
np.set_printoptions(linewidth=170, precision=4, suppress=True)
a, e, r0, kap = 0.5, 0.3, 0.9, 0.5
c0 = r0 * (1 - e); gamma = kap * e / (1 - c0); COST, KMAX, JM = 1e-6, 40, 16

def chain(J, nu=0.0, feed=None):
    f, out, v, flux = (feed_ar1(a) if feed is None else feed), [], {'eps': 0.01}, 1.0
    for j in range(J):
        u, h = stage_passive(f, e, r0); out.append(u); flux *= gamma
        fresh = f'eta{j+2}' if nu > 0 else None
        _, f = convert(h, kap, 1.0, fresh)
        if fresh: v[fresh] = (nu * flux) ** 2
    return out, v

def vtable(us, v):
    V = np.zeros((len(us), KMAX + 1))
    for j, u in enumerate(us):
        mse, pac = levinson(acov(spec(u, v), KMAX + 4))
        V[j, 1:] = np.cumsum(mse[:KMAX] * pac[:KMAX] ** 2)   # increments mse_(k-1) pacf_k^2: no cancellation, no ill-conditioned solve
    return V

def J_of(F): return 1 + int(np.floor(np.log(F) / np.log(1 / gamma) + 1e-9))
us, v = chain(JM); V = vtable(us, v)
Ubar = np.array([gamma ** j / (1 - c0) for j in range(JM)])

print("== (a) theorist's valuation: K_j = argmax_k [F^2 v_j(k) - cost k]")
for d in (0, 1, 2, 3, 4, 5):
    F = 10.0 ** d; J = J_of(F); K = [int(np.argmax(F * F * V[j] - COST * np.arange(KMAX + 1))) for j in range(J)]
    print(f"   F=1e{d}: J={J:2d}  K_j={K}  greatest {max(K)} at position {int(np.argmax(K))+1}")

print("\n== (b) value tracks relative variance: K_j = argmax_k [V0 v_j(k)/Ubar_j^2 - cost k]; V0 chosen so that position 1 is valued as in (a) at F = 1e2, 1e3")
print("   (reviewer's algebra: the deepest symbol's relative value is (sigma/F)^2 a^2 [c0 (1-c0)]^(2j) / (1 - a^2 c0^(2j)), geometric in j and free of F)")
for Fref in (1e2, 1e3):
    V0 = Fref ** 2 * Ubar[0] ** 2
    prof = [int(np.argmax(V0 * V[j] / Ubar[j] ** 2 - COST * np.arange(KMAX + 1))) for j in range(JM)]
    out = []
    for d in (0, 1, 2, 3, 4, 5):
        J = J_of(10.0 ** d); out.append(f"1e{d}: {max(prof[:J])}")
    print(f"   V0 as position 1 at F={Fref:.0e}: profile over positions 1..{JM} = {prof}\n      greatest memory against supply  " + "  ".join(out))

print("\n== (c) one stock, no chain: feed = first-order autoregressive (a=0.5) plus white noise of equal variance; K_1 against supply, theorist's valuation")
S = 0.01 * (np.abs(1 / (1 - a * Z)) ** 2 + 1 / (1 - a * a))
u1, _ = stage_passive(feed_spectrum_only(S), e, r0)
gam = acov(spec(u1, {'eps': 1.0}), 60)
mse1, pac1 = levinson(gam); v1 = np.concatenate([[0], np.cumsum(mse1[:40] * pac1[:40] ** 2)])
print("   " + "  ".join(f"F=1e{d}: K_1={int(np.argmax((10.0**d)**2 * v1 - COST * np.arange(41)))}" for d in (0, 1, 2, 3, 4, 5, 6)))
print(f"   ratio of successive increments of forecast variance, symbols 3..8: {np.diff(v1)[2:8]/np.diff(v1)[1:7]}: one more symbol per factor {1/np.sqrt(np.diff(v1)[7]/np.diff(v1)[6]):.2f} of supply")

print("\n== (d) chain with conversion noise of 2 per cent of each stream's mean flux, theorist's valuation")
usn, vn = chain(JM, nu=0.02); Vn = vtable(usn, vn)
for d in (0, 1, 2, 3, 4, 5):
    F = 10.0 ** d; J = J_of(F); K = [int(np.argmax(F * F * Vn[j] - COST * np.arange(KMAX + 1))) for j in range(J)]
    w = gamma ** np.arange(J); w /= w.sum(); o = np.argsort(K); med = np.array(K)[o][np.searchsorted(np.cumsum(w[o]), 0.5)]
    print(f"   F=1e{d}: J={J:2d}  K_j={K}  greatest {max(K)} at position {int(np.argmax(K))+1}; flux-weighted median {med}")

print("\n== (e) cost per symbol proportional to the position's mean supply: K_j = argmax_k [F^2 v_j(k) - cost F gamma^(j-1) k]")
for d in (0, 1, 2, 3, 4, 5):
    F = 10.0 ** d; J = J_of(F); K = [int(np.argmax(F * F * V[j] - COST * F * gamma ** j * np.arange(KMAX + 1))) for j in range(J)]
    print(f"   F=1e{d}: J={J:2d}  K_j={K}  greatest {max(K)} at position {int(np.argmax(K))+1}")

print("\n== (f) the flux-weighted median is the memory at position ceil(ln 2 / ln(1/gamma)) whatever the supply")
for g_ in (0.3, 0.41, 0.5, 0.64, 0.8, 0.9):
    print(f"   gamma={g_}: half the flux lies within the first {int(np.ceil(np.log(2)/np.log(1/g_) - 1e-12))} position(s)")
