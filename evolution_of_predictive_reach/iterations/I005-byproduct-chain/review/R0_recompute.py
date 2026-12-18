"""R0. Independent recomputation of the theorist's quoted numbers by a different method
(frequency domain, not the state space of checks/chain.py).  Each line prints the reviewer's
value and the value quoted in the report or theory note; a mismatch would be an error in one
of the two implementations."""
import numpy as np
from math import comb, pi, sqrt
from rlib import *
np.set_printoptions(linewidth=160, precision=4, suppress=True)
a, e, r0, kap = 0.5, 0.3, 0.9, 0.5
c0 = r0 * (1 - e); e_eff = e / (1 - c0); gamma = kap * e_eff
var = {'eps': 1.0}

def passive_chain(J, a=a, e=e, r0=r0, kap=kap, feed=None):
    f = feed_ar1(a) if feed is None else feed
    out = []
    for j in range(J):
        u, h = stage_passive(f, e, r0); out.append(u); _, f = convert(h, kap)
    return out

print("== Result 1a: order j+1 and last partial autocorrelation (-1)^j a c0^j (quoted: exact)")
us = passive_chain(6)
for j, u in enumerate(us, 1):
    mse, pac = levinson(acov(spec(u, var), 12))
    print(f"  j={j}: pacf at lag j+1 {pac[j]:+.6f} (formula {(-1)**j*a*c0**j:+.6f}); largest |pacf| beyond {np.max(np.abs(pac[j+1:])):.1e};"
          f" held, all own record {0.5*np.log(mse[0]/mse[-1]):.3f} nats; one symbol {0.5*np.log(mse[0]/mse[1]):.3f};"
          f" share of forecast variance in one symbol {(mse[0]-mse[1])/(mse[0]-mse[-1]):.4f}, two {(mse[0]-mse[2])/(mse[0]-mse[-1]):.4f}")
print("  quoted: held 0.72 at position 1 rising to 5.21 at position 6; one-symbol share 94.7 to 97.8 per cent")

print("\n== Result 2a: relative variance, white feed, closed form (2.1) and slope")
for (ee, rr) in [(0.3, 0.9), (0.6, 0.5)]:
    c = rr * (1 - ee); us = passive_chain(40, a=0.0, e=ee, r0=rr, kap=0.9)
    worst = 0
    for j, u in enumerate(us, 1):
        cv2 = acov(spec(u, var), 0)[0] * (1 - c) ** (2 * j) / (0.9 * ee) ** (2 * (j - 1))
        clo = (1 - c * c) * (1 + c) ** (-2 * j) * sum(comb(j - 1, k) ** 2 * c ** (2 * k) for k in range(j))
        worst = max(worst, abs(cv2 / clo - 1))
        if j in (20, 40): keep = (cv2 if j == 20 else keep, cv2)[0] if j == 20 else keep; last = cv2
    print(f"  c0={c:.3f}: largest relative difference from (2.1) over j=1..40: {worst:.1e}; log-log slope j=20..40: {np.log(last/keep)/np.log(2):+.3f} (quoted -0.51)")

print("\n== Result 2c: deepest symbol (2.2)")
us = passive_chain(6)
for j, u in enumerate(us, 1):
    mse, pac = levinson(acov(spec(u, var), j + 2))
    th = (kap * e) ** (2 * (j - 1)) * a * a * c0 ** (2 * j) / (1 - a * a * c0 ** (2 * j))
    print(f"  j={j}: {mse[j]-mse[j+1]:.6e}  formula {th:.6e}")

print("\n== Result 2d: six-step lead, share of own-record forecast variance in one symbol (quoted 86, 65, 49, 51 per cent at j=1,2,4,6)")
for j in (1, 2, 4, 6):
    gam = acov(spec(us[j - 1], var), 80)
    full = fvar(gam, 40, 6)
    print(f"  j={j}: one symbol {fvar(gam,1,6)/full:.4f}; four symbols {fvar(gam,4,6)/full:.4f}; own record forecasts {full/gam[0]:.4f} of the variance")

print("\n== Result 3: forecasting chain (g=1 above the reader, reader's own position constant-fraction)")
def forecasting_chain(J, g):
    u, h = stage_fullinfo_first(a, e, r0, g); out = [u]
    for j in range(2, J + 1):
        fk, f = convert(h, kap)
        u, h = stage_fullinfo(fk, e, r0, g if j < J else 0.0); out.append(u)
    return out
for J in (2, 4, 6):
    row = []
    for g in (0.0, 1.0):
        u = forecasting_chain(J, g)[-1]
        gam = acov(spec(u, {'eps': 0.01}), 400); mse, pac = levinson(gam)
        Ubar = gamma ** (J - 1) / (1 - c0)
        row.append(f"g={g}: total {gam[0]/Ubar**2*1e4:8.3f}, one symbol {(mse[0]-mse[1])/Ubar**2*1e4:8.3f}, all own {(mse[0]-mse[-1])/Ubar**2*1e4:8.3f}, held {0.5*np.log(mse[0]/mse[-1]):.3f} nats")
    print(f"  position {J}: " + " | ".join(row))
print("  quoted at position 6: one symbol 332e-4 below forecasters against 21.6e-4; held 0.657 against 5.21 nats")
us1 = []
u, h = stage_fullinfo_first(a, e, r0, 1.0); us1.append(u)
for j in range(2, 8):
    fk, f = convert(h, kap); u, h = stage_fullinfo(fk, e, r0, 1.0); us1.append(u)
cv2 = [acov(spec(u, {'eps': 0.01}), 0)[0] / (gamma ** j / (1 - c0)) ** 2 for j, u in enumerate(us1)]
print(f"  g=1 at every position: ratio of relative variance, successive positions: {np.array(cv2[1:])/np.array(cv2[:-1])}  (quoted 1/e_eff^2 = {1/e_eff**2:.4f} from position 2)")

print("\n== Result 4: memory profile at cost 1e-6 (units of the theorist's script), one-step lead")
us = passive_chain(14)
v = np.zeros((14, 13))
for j, u in enumerate(us):
    gam = acov(spec(u, {'eps': 0.01}), 20)
    mse, pac = levinson(gam)
    v[j, 1:] = (mse[0] - mse[1:13])
for d in (2, 4):
    F = 10.0 ** d; J = 1 + int(np.floor(np.log(F) / np.log(1 / gamma) + 1e-9))
    K = [int(np.argmax(F * F * np.maximum.accumulate(v[j]) - 1e-6 * np.arange(13))) for j in range(J)]
    print(f"  F = 1e{d}: chain length {J}, K_j = {K}")
print("  quoted: [2, 3, 4, 5, 5, 4] at 1e2 and [2, 3, 4, 5, 6, 7, 7, 6, 5, 4, 3] at 1e4")
