"""R1. The constant-fraction (baseline) chain away from the theorist's one parameter set.

Aimed at Result 2 ("one symbol captures 95 to 98 per cent of the value at every position while
information held rises", "relative variance falls as about j^(-1/2)") and at Result 1d.
Each part could come out against the report:
 (a) scan of feed autocorrelation a and carry-over c0: is the one-symbol share always that high?
 (b) commitment lead 1, 2, 3, 6, 12: where does deeper memory start to carry value?
 (c) conversion through a pool; conversion noise;
 (d) a reader whose own record is read with finite precision (observation noise): does held
     information still rise along the chain?  (The report's 5.21 nats assumes exact reading.)
 (e) feeds that are not first-order autoregressive: white, hidden two-state signal plus noise,
     long memory (fractionally integrated, d = 0.3 and 0.45), and a feed with no power at zero
     frequency (a differenced white noise).  Prediction for the exponent of relative variance:
     -(1 + alpha)/2 for a feed whose spectrum goes as w^alpha at low frequency (reviewer's
     algebra: j identical stages pass a band of width ~ j^(-1/2)); -1/2 only for alpha = 0.
 (f) unequal carry-over and yield along the chain.
"""
import numpy as np
from math import lgamma
from rlib import *
np.set_printoptions(linewidth=170, precision=4, suppress=True)
var = {'eps': 1.0}

def passive(J, feed, e=0.3, r0=0.9, kap=0.5, mu=1.0, nu=0.0):
    """Stocks 1..J of the constant-fraction chain; nu = sd of conversion noise relative to the
    mean flux of each stream (unit mean external feed)."""
    es = np.full(J, e) if np.isscalar(e) else np.asarray(e); rs = np.full(J, r0) if np.isscalar(r0) else np.asarray(r0)
    ks = np.full(J, kap) if np.isscalar(kap) else np.asarray(kap)
    f, out, v, flux = feed, [], dict(var), 1.0
    for j in range(J):
        u, h = stage_passive(f, es[j], rs[j]); out.append(u)
        flux *= ks[j] * es[j] / (1 - rs[j] * (1 - es[j]))
        fresh = f'eta{j+2}' if nu > 0 else None
        _, f = convert(h, ks[j], mu, fresh)
        if fresh: v[fresh] = (nu * flux) ** 2
    return out, v

def shares(gam, lead=1, ks=(1, 2, 3, 4), kfull=60):
    full = fvar(gam, kfull, lead)
    return [fvar(gam, k, lead) / full for k in ks], full / gam[0]

print("== (a) one-step lead: share of the own record's forecast variance captured by one symbol and by two")
print("   scan: a in {0, .2, .5, .8, .95} x e in {.1, .3, .5, .7, .9} x r0 in {.3, .6, .9, .99}, positions 1..8 (feed sd irrelevant)")
rows = []
for a in (0.0, 0.2, 0.5, 0.8, 0.95):
    for e in (0.1, 0.3, 0.5, 0.7, 0.9):
        for r0 in (0.3, 0.6, 0.9, 0.99):
            us, v = passive(8, feed_ar1(a), e=e, r0=r0)
            for j, u in enumerate(us, 1):
                gam = acov(spec(u, v), 140); sh, tot = shares(gam)
                mse, pac = levinson(gam[:30])
                rows.append((sh[0], sh[1], a, e, r0, j, tot, 0.5 * np.log(mse[0] / mse[-1])))
rows = np.array(rows)
print(f"   {len(rows)} cases. one-symbol share: min {rows[:,0].min():.3f}, 5th percentile {np.percentile(rows[:,0],5):.3f}, median {np.median(rows[:,0]):.3f};"
      f" cases below 0.90: {np.mean(rows[:,0]<0.90):.3f}, below 0.95: {np.mean(rows[:,0]<0.95):.3f}")
print(f"   two-symbol share: min {rows[:,1].min():.3f}, 5th percentile {np.percentile(rows[:,1],5):.3f}")
print("   the ten lowest one-symbol shares:  share1  share2   a    e    r0   c0    j   own record forecasts this fraction of variance")
for r in rows[np.argsort(rows[:, 0])[:10]]:
    print(f"      {r[0]:.3f}   {r[1]:.3f}  {r[2]:.2f} {r[3]:.1f} {r[4]:.2f} {r[4]*(1-r[3]):.3f}  {int(r[5])}   {r[6]:.3f}")
print("   by carry-over c0 = r0(1-e): lowest one-symbol share over a and positions 1..8")
for c_lo, c_hi in [(0, .1), (.1, .3), (.3, .5), (.5, .7), (.7, .9), (.9, 1)]:
    m = (rows[:, 4] * (1 - rows[:, 3]) >= c_lo) & (rows[:, 4] * (1 - rows[:, 3]) < c_hi)
    if m.any(): print(f"      c0 in [{c_lo}, {c_hi}): min {rows[m,0].min():.3f}, median {np.median(rows[m,0]):.3f}  ({m.sum()} cases)")

print("\n== (b) commitment lead: one-symbol / two-symbol / four-symbol share of own-record forecast variance, and (in brackets) the fraction of the stock's variance the own record forecasts")
for (a, e, r0) in [(0.5, 0.3, 0.9), (0.9, 0.3, 0.9), (0.0, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95)]:
    us, v = passive(8, feed_ar1(a), e=e, r0=r0)
    print(f"   a={a} c0={r0*(1-e):.3f}")
    for lead in (1, 2, 3, 6, 12):
        out = []
        for j in (1, 2, 4, 6, 8):
            gam = acov(spec(us[j - 1], v), 160); sh, tot = shares(gam, lead)
            out.append(f"j={j}: {sh[0]:.2f}/{sh[1]:.2f}/{sh[3]:.2f} [{tot:.3f}]")
        print(f"     lead {lead:2d}:  " + "   ".join(out))

print("\n== (c) pool and conversion noise (a=0.5, e=0.3, r0=0.9; one-step lead): one/two-symbol share; held information, all own record (nats)")
for label, kw in [("instantaneous, no noise (the report's case)", {}), ("pool mu=0.4", dict(mu=0.4)), ("pool mu=0.1", dict(mu=0.1)),
                  ("pool mu=0.4, no carry-over", dict(mu=0.4, r0=0.0)), ("noise 0.5% of mean flux", dict(nu=0.005)),
                  ("noise 2%", dict(nu=0.02)), ("noise 10%", dict(nu=0.10)), ("pool mu=0.4 and noise 2%", dict(mu=0.4, nu=0.02))]:
    us, v = passive(8, feed_ar1(0.5), **kw); v['eps'] = 0.01; out = []
    for j in (1, 2, 4, 6, 8):
        gam = acov(spec(us[j - 1], v), 400); sh, tot = shares(gam, 1, kfull=200); mse, pac = levinson(gam[:300])
        out.append(f"j={j}: {sh[0]:.3f}/{sh[1]:.3f}, {0.5*np.log(mse[0]/mse[-1]):.2f}")
    print(f"   {label:44s} " + "   ".join(out))

print("\n== (d) own record read with finite precision: reader sees stock + independent error of sd = q x (sd of the stock)")
print("   held information about the NEXT stock from the whole noisy own record (nats), baseline chain a=0.5 e=0.3 r0=0.9, no conversion noise")
us, v = passive(8, feed_ar1(0.5))
for q in (0.0, 0.001, 0.01, 0.05):
    out = []
    for j in (1, 2, 4, 6, 8):
        gam = acov(spec(us[j - 1], v), 200); k = 120
        G = np.array([[gam[abs(i - m)] for m in range(k)] for i in range(k)]) + (q ** 2) * gam[0] * np.eye(k)
        r = gam[1:k + 1]; fv = r @ np.linalg.lstsq(G, r, rcond=1e-14)[0]
        G1 = gam[0] * (1 + q * q); fv1 = gam[1] ** 2 / G1
        out.append(f"j={j}: {0.5*np.log(gam[0]/(gam[0]-fv)):.2f} (one symbol {0.5*np.log(gam[0]/(gam[0]-fv1)):.2f}; share of variance {fv1/fv:.3f})")
    print(f"   reading error {q:5.3f}:  " + "  ".join(out))

print("\n== (e) feeds that are not first-order autoregressive: exponent of relative variance against position, held information, one-symbol share")
def stage_kernel(j, c0, K=6000):
    psi = np.zeros(K); psi[0] = 1.0
    for _ in range(j):
        psi = np.convolve(psi, c0 ** np.arange(K))[:K]
    return psi * (1 - c0) ** j            # normalised so that the mean is passed at gain 1 (relative units)
def acov_filtered(gam_f, psi, H):
    """Autocovariance of sum_k psi_k f_{t-k} from the feed's exact autocovariance function (lag domain, no aliasing)."""
    K = len(psi); rp = np.correlate(psi, psi, 'full')            # lags -(K-1)..(K-1)
    lags = np.arange(-(K - 1), K)
    return np.array([rp @ gam_f(np.abs(h - lags)) for h in range(H + 1)])
def g_white(h): return (h == 0).astype(float)
def g_ar1(a): return lambda h: a ** h / (1 - a * a)
def g_fi(d):
    def f(h):
        h = np.asarray(h, float)
        return np.exp(lgamma(1 - 2 * d) - lgamma(d) - lgamma(1 - d)) * np.exp(np.vectorize(lgamma)(h + d) - np.vectorize(lgamma)(h + 1 - d))
    return f
def g_two_state(qflip, amp, sn):       # hidden +-amp telegraph signal with flip probability qflip, plus white noise of sd sn
    return lambda h: amp ** 2 * (1 - 2 * qflip) ** h + sn ** 2 * (h == 0)
def g_diff(h): return 2.0 * (h == 0) - 1.0 * (h == 1)          # f = w_t - w_{t-1}: spectrum ~ w^2 at low frequency
c0 = 0.63
feeds = [("white (alpha = 0)", g_white, -0.5), ("first-order autoregressive a=0.5 (alpha = 0)", g_ar1(0.5), -0.5),
         ("hidden two-state signal, flip prob 0.05, + white noise of equal variance (alpha = 0)", g_two_state(0.05, 1.0, 1.0), -0.5),
         ("long memory d=0.30 (alpha = -0.6)", g_fi(0.30), -0.2), ("long memory d=0.45 (alpha = -0.9)", g_fi(0.45), -0.05),
         ("differenced white noise (alpha = 2)", g_diff, -1.5)]
kern = {j: stage_kernel(j, c0) for j in (1, 2, 4, 6, 10, 20, 40, 80)}
for label, gf, expo in feeds:
    v0 = {j: acov_filtered(gf, kern[j], 40) for j in kern}
    sl1 = np.log(v0[40][0] / v0[20][0]) / np.log(2); sl2 = np.log(v0[80][0] / v0[40][0]) / np.log(2)
    out = []
    for j in (1, 2, 4, 6, 10):
        gam = v0[j]; mse, pac = levinson(gam); full = mse[0] - mse[-1]
        out.append(f"j={j}: {(mse[0]-mse[1])/full:.3f}/{(mse[0]-mse[2])/full:.3f}, {0.5*np.log(mse[0]/mse[-1]):.2f} nats")
    print(f"   {label}\n      log-log slope of relative variance, j=20..40: {sl1:+.3f}, j=40..80: {sl2:+.3f} (reviewer's prediction {expo:+.2f});"
          f" variance at j=1,6,40 relative to the feed's: {v0[1][0]/gf(np.array([0]))[0]:.3f}, {v0[6][0]/gf(np.array([0]))[0]:.3f}, {v0[40][0]/gf(np.array([0]))[0]:.4f}\n"
          f"      one/two-symbol share and held information (40-symbol window): " + "  ".join(out))

print("\n== (f) unequal parameters along the chain (a=0.5): order found (|pacf| > 1e-6) and relative-variance ratio between positions 8 and 1")
rng = np.random.default_rng(11)
for trial in range(5):
    e = rng.uniform(0.1, 0.8, 8); r0 = rng.uniform(0.3, 0.99, 8); kap = rng.uniform(0.2, 0.9, 8)
    us, v = passive(8, feed_ar1(0.5), e=e, r0=r0, kap=kap)
    orders, cv = [], []
    flux = 1.0
    for j, u in enumerate(us, 1):
        gam = acov(spec(u, v), 30); mse, pac = levinson(gam)
        nz = np.nonzero(np.abs(pac) > 1e-6)[0]; orders.append(int(nz[-1] + 1))
        cv.append(gam[0] / (flux / (1 - r0[j-1] * (1 - e[j-1]))) ** 2); flux *= kap[j-1] * e[j-1] / (1 - r0[j-1] * (1 - e[j-1]))
        if j == 8: s8 = (mse[0] - mse[1]) / (mse[0] - mse[-1])
    print(f"   trial {trial}: c0 = {r0*(1-e)}; order at j=1..8 {orders}; relative variance at 8 over 1: {cv[7]/cv[0]:.3f}; one-symbol share at 8: {s8:.3f}")
print("   declining carry-over down the chain, c0_j = 0.8 x 0.6^(j-1): averaging time converges, so relative variance should level off")
e = np.full(10, 0.2); r0 = 0.8 * 0.6 ** np.arange(10) / 0.8; us, v = passive(10, feed_ar1(0.0), e=e, r0=r0); flux, cv = 1.0, []
for j, u in enumerate(us, 1):
    c = r0[j-1] * (1 - e[j-1]); cv.append(acov(spec(u, v), 0)[0] / (flux / (1 - c)) ** 2); flux *= 0.5 * e[j-1] / (1 - c)
print(f"   relative variance at j=1..10 over its value at 1: {np.array(cv)/cv[0]}")
