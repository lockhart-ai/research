"""R3b (reviewer).  Follow-up to R3.  The report's candidate principle says the reader's need "is
created by the writers' window length whether or not their correction is a forecast".  The
theorist's control C3 covers lag 1 only.  Here: responders with a k-lag kernel whose coefficients
are set by hand, nothing fitted:
   uniform      b_i = beta / k for i = 1..k                 (a moving-average response)
   last only    b_k = beta, others 0                        (a pure delay of k steps)
   alternating  b_i = beta (-1)^(i+1) (k + 1 - i) / k       (signs and taper like a forecaster's weights)
   scaled       the self-consistent forecaster's weights at position 1, times 0.5, 1.0, 1.5,
                held fixed down the chain
beside the self-consistent forecasters themselves.  Linear model, exact, g = 1, nu = 0.02,
reference set and the median over six base sets; probe reader at position 8.
What would SUPPORT the principle: W95 of about k + 1 to k + 2 for the hand-set kernels too.
What would CONTRADICT it: hand-set kernels of the same length leaving W95 of 1 to 2.
"""
import sys, time
import numpy as np
import rv
t0 = time.time()
KS = list(range(1, 25))
SETS = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]


def need(S):
    full = rv.whole_record(S)[0]
    sh = np.array([rv.fit(S, rv.feat_window(k))[1] for k in KS]) / full
    return (rv.n_at(sh, KS, 0.95) or 25), sh


def kern(b):
    return rv.crowd_kernel(1.0, np.asarray(b, float), rv.feat_window(len(b)))


def w95(a, e, r0, crowd, k):
    ch = rv.chain(a, e, r0, crowd, 8)
    if len(ch) < 8 or not all(x['stable'] and x['ok'] for x in ch[:7]):
        return None, None
    n, sh = need(rv.spec(ch[7]['probe'], ch[7]['var']))
    return n, 1 - sh[k - 1]

print("   kernel (k lags)                    | reference set: W95 at 8, part beyond k | six sets: median (range) of W95, sets with a stable chain")
for k in (2, 4, 8):
    rows = [(f"self-consistent forecasters, k={k}", lambda a, e, r0: ('feats', rv.feat_window(k)))]
    for beta in (0.5, 1.0):
        rows.append((f"uniform, k={k}, beta={beta}", lambda a, e, r0, beta=beta: ('kernel', kern(np.full(k, beta / k)))))
        rows.append((f"last lag only, k={k}, beta={beta}", lambda a, e, r0, beta=beta: ('kernel', kern([0.0] * (k - 1) + [beta]))))
        rows.append((f"alternating, k={k}, beta={beta}", lambda a, e, r0, beta=beta: ('kernel', kern([beta * (-1) ** i * (k - i) / k for i in range(k)]))))
    for sc in (0.5, 1.0, 1.5):
        def mk(a, e, r0, sc=sc):
            w = rv.chain(a, e, r0, ('feats', rv.feat_window(k)), 1)[0]['w']
            return ('kernel', kern(sc * w))
        rows.append((f"position-1 weights x {sc}, k={k}", mk))
    for nm, mkc in rows:
        n0, pb0 = w95(0.5, 0.3, 0.9, mkc(0.5, 0.3, 0.9), k)
        v = [w95(a, e, r0, mkc(a, e, r0), k)[0] for (a, e, r0) in SETS]; v = [x for x in v if x is not None]
        print(f"   {nm:36s} | {str(n0):>4} {('%.2f' % pb0) if pb0 is not None else '  x '} | " + (f"{np.median(v):4.1f} ({min(v)}-{max(v)}) n={len(v)}" if v else "no stable chain"))
    sys.stdout.flush()
print(f"time {time.time()-t0:.0f} s")
