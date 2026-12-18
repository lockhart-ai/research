"""R3. Does "forecasting upstream erases the grading" survive when the forecasters are not the
theorist's (activity exactly g = 1, the whole chain's state known, instantaneous conversion)?

The reader sits at position J and its own position is constant-fraction, as in the theorist's
check_Q3 part (d); every position above it is occupied by forecasters of the stated kind.
Reported at the reader's position:
  n     least number of values a linear recursive reader of the own record must keep for the exact
        own-record forecast (numerical rank of the Hankel matrix of autocovariances, tolerance 1e-9);
  s1,s2,s4  share of the own record's forecast variance captured by 1, 2, 4 symbols (one-step lead);
  held  information the whole own record holds about the next stock (nats);
  cv2   variance over squared mean stock (x 1e4, feed innovation sd 10 per cent of mean feed).
What could come out against the report: n not growing with J for g other than 1, or shares below
forecasters with limited memory staying as high as below full-information forecasters.
 (a) full-information forecasters, activity g from 0 to 2 (I003 found that a sole owner stops at
     g = 1 and competing consumers go to about 2);
 (b) g = 1 with conversion through a pool (the consumers' own turnover, which escapement cannot cancel);
 (c) forecasters confined to a window of k symbols of their own stock, weights self-consistent
     (I003's equilibrium), g = 1 and g = 2;
 (d) the upstream reader below forecasters, with and without sight of the forecasters' own forecast.
"""
import sys, os
import numpy as np
from rlib import *
np.set_printoptions(linewidth=170, precision=4, suppress=True)
a, e, r0, kap = 0.5, 0.3, 0.9, 0.5
c0 = r0 * (1 - e); e_eff = e / (1 - c0); gamma = kap * e_eff
var = {'eps': 0.01}

def describe(u, J, lead=1):
    gam = acov(spec(u, var), 400)
    sv = hankel_sv(gam, 12); n = int(np.sum(sv > 1e-9 * sv[0]))
    full = fvar(gam, 200, lead)
    s = [fvar(gam, k, lead) / full for k in (1, 2, 4)]
    Ubar = gamma ** (J - 1) / (1 - c0)
    held = 0.5 * np.log(gam[0] / (gam[0] - full)) if lead == 1 else np.nan
    return n, s, held, gam[0] / Ubar ** 2 * 1e4, fvar(gam, 1, lead) / Ubar ** 2 * 1e4, gam

def chain_full(J, g, mu=1.0):
    u, h = stage_fullinfo_first(a, e, r0, g) if g > 0 else stage_passive(feed_ar1(a), e, r0)
    for j in range(2, J + 1):
        fk, f = convert(h, kap, mu)
        u, h = stage_fullinfo(fk, e, r0, g if j < J else 0.0)
    return u

print("== (a) full-information forecasters above the reader, activity g")
print("    g    | J: n  s1/s2/s4  held  cv2  (value of a one-symbol forecast, per squared mean stock x1e4)")
for g in (0.0, 0.5, 0.9, 1.0, 1.1, 1.5, 2.0):
    out = []
    for J in (2, 3, 4, 6):
        n, s, held, cv2, v1, _ = describe(chain_full(J, g), J)
        out.append(f"J={J}: n={n} {s[0]:.2f}/{s[1]:.2f}/{s[2]:.2f} {held:5.2f} {cv2:9.1f} ({v1:8.1f})")
    print(f"   {g:.1f}   | " + " | ".join(out))
print("   stage pole below full-information forecasters is c0 (1 - g): zero only at g = 1; at g = 2 it is -c0, the baseline's size with the sign reversed")

print("\n== (b) g = 1 everywhere above the reader, conversion through a pool of turnover mu (theorist varied the pool for order in the baseline only)")
for mu in (1.0, 0.4, 0.1):
    for g in (0.0, 1.0):
        out = []
        for J in (2, 3, 4, 6):
            n, s, held, cv2, v1, _ = describe(chain_full(J, g, mu), J)
            out.append(f"J={J}: n={n} {s[0]:.2f}/{s[1]:.2f}/{s[2]:.2f} {held:5.2f} {cv2:8.1f}")
        print(f"   mu={mu:.1f} g={g:.0f} | " + " | ".join(out))

print("\n== (c) forecasters confined to the last k values of their own stock (self-consistent weights)")
def chain_window(J, g, k, e_=e, r0_=r0, a_=a, verbose=False):
    f = feed_ar1(a_); info = []
    for j in range(1, J):
        u, h, b, stable, it = stage_window_selfconsistent(f, var, e_, r0_, g, k)
        cc = r0_ * (1 - e_); poles = 1 / np.roots(np.concatenate([[1.0, -cc], cc * g * b])[::-1])
        info.append((b, stable, np.abs(poles).max(), poles))
        _, f = convert(h, kap)
    u, h = stage_passive(f, e_, r0_)
    return u, info
for g in (1.0, 2.0):
    for k in (1, 2, 3):
        print(f"   g={g:.0f}, forecasters hold k={k} symbol(s)")
        for J in (2, 3, 4, 6, 8):
            u, info = chain_window(J, g, k)
            if not all(i[1] for i in info):
                print(f"     J={J}: closed loop unstable at some position above (largest pole modulus {max(i[2] for i in info):.3f}); linear model has no stationary state"); continue
            n, s, held, cv2, v1, gam = describe(u, J)
            mse, pac = levinson(gam[:12])
            b, st, pm, poles = info[-1]
            cplx = poles[np.abs(poles.imag) > 1e-9]
            per = f"complex poles, modulus {np.abs(cplx[0]):.3f}, period {2*np.pi/abs(np.angle(cplx[0])):.1f} steps" if len(cplx) else f"real poles {np.sort(poles.real)}"
            print(f"     J={J}: n={n:2d}  shares 1/2/4 symbols {s[0]:.3f}/{s[1]:.3f}/{s[2]:.3f}  held {held:5.2f}  cv2 {cv2:9.1f}  one-symbol value {v1:8.1f}"
                  f"  lag-1 corr {gam[1]/gam[0]:+.3f} | stage above: weights {b}, {per}")
print("   reference, same reader: baseline (g=0) and full-information g=1 are rows g=0.0 and g=1.0 of part (a)")
print("   the same at a six-step lead (shares 1/2/4 symbols; fraction of variance the own record forecasts), J=6:")
for label, u in [("baseline g=0", chain_full(6, 0.0)), ("full information g=1", chain_full(6, 1.0)),
                 ("window k=1, g=1", chain_window(6, 1.0, 1)[0]), ("window k=2, g=1", chain_window(6, 1.0, 2)[0]), ("window k=1, g=2", chain_window(6, 2.0, 1)[0])]:
    gam = acov(spec(u, var), 400); full = fvar(gam, 200, 6)
    print(f"     {label:24s}: {fvar(gam,1,6)/full:.3f}/{fvar(gam,2,6)/full:.3f}/{fvar(gam,4,6)/full:.3f}   [{full/gam[0]:.3f}]")
print("   other parameter sets, window k=1, g=1, reader at J=6: shares 1/2/4 symbols at one-step lead, and n")
for (aa, ee, rr) in [(0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]:
    u, info = chain_window(6, 1.0, 1, e_=ee, r0_=rr, a_=aa)
    gam = acov(spec(u, var), 400); full = fvar(gam, 200, 1); sv = hankel_sv(gam, 14)
    ub, _ = chain_window(6, 0.0, 1, e_=ee, r0_=rr, a_=aa); gb = acov(spec(ub, var), 400); fb = fvar(gb, 200, 1)
    print(f"     a={aa} e={ee} r0={rr} (c0={rr*(1-ee):.3f}): below window forecasters {fvar(gam,1,1)/full:.3f}/{fvar(gam,2,1)/full:.3f}/{fvar(gam,4,1)/full:.3f}, n={int(np.sum(sv>1e-9*sv[0]))}"
          f" | baseline {fvar(gb,1,1)/fb:.3f}/{fvar(gb,2,1)/fb:.3f}/{fvar(gb,4,1)/fb:.3f} | stable above: {all(i[1] for i in info)}")

print("\n== (d) the upstream reader at position 2 below full-information forecasters at position 1 (g=1): residual variance of the next stock, relative to (kappa e)^2 sigma^2")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'checks'))
from chain import Chain
for ee in (0.1, 0.3, 0.7):
    ch = Chain(2, a=a, e=ee, r0=r0, kappa=kap, g=[1.0, 0.0]); c = ch.cvec('u', 2); inn = (kap * ee) ** 2
    with_p = ch.var_given_present(c, [ch.cvec('u', 2), ch.cvec('u', 1), ch.cvec('f1'), ch.cvec('p', 1)])
    stocks = ch.var_given_present(c, [ch.cvec('u', 2), ch.cvec('u', 1), ch.cvec('f1')])
    two = ch.var_given_present(c, [ch.cvec('u', 2), ch.cvec('u', 1)])
    print(f"   e={ee}: own stock, stock 1, feed AND the forecasters' forecast (theorist's reader): {with_p/inn:.2e};  own stock, stock 1 and feed: {stocks/inn:.3f};  own stock and stock 1 only: {two/inn:.3f}")

print("\n== (e) cross-check of this file's linear calculation against the nonlinear simulation R4 part B: every position occupied by")
print("   k-symbol forecasters (g=1), conversion noise 2 per cent of mean flux, feed innovation sd 0.03; stock at each position:")
print("   share of own-record forecast variance in 1 / 2 / 4 symbols (12-symbol window as the whole), relative variance x1e4, crowd's weights")
for k in (1, 2):
    f = feed_ar1(a); v = {'eps': 0.03 ** 2}; out = []
    for j in range(1, 7):
        u, h, b, stable, it = stage_window_selfconsistent(f, v, e, r0, 1.0, k)
        gam = acov(spec(u, v), 40); full = fvar(gam, 12, 1); Ub = gamma ** (j - 1) / (1 - c0)
        out.append(f"     j={j}: {fvar(gam,1,1)/full:.3f} / {fvar(gam,2,1)/full:.3f} / {fvar(gam,4,1)/full:.3f}   cv2 {gam[0]/Ub**2*1e4:8.2f}   weights {b}")
        _, f = convert(h, kap, 1.0, f'eta{j+1}'); v[f'eta{j+1}'] = (0.02 * gamma ** j) ** 2
    print(f"   k={k}:\n" + "\n".join(out))
