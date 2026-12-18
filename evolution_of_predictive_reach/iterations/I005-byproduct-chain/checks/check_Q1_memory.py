"""I005 question 1: memory needed to forecast the stock at position j, three classes of reader.

What each part could have shown against the theory note:
 (a) a partial autocorrelation that is non-zero beyond lag j+1, or a lag-(j+1) value different
     from (-1)^j a c0^j, would contradict Result 1a (order exactly j+1);
 (b) a recursive memory of m <= j numbers reaching the full-record error would contradict
     Result 1b (no fixed-size shortcut) and reduce the chain to I003's one step;
 (c) NOT a check of the theory (review, Measurement): the upstream reader's zero residual is
     the model's own recursion, and with noise the residual is the noise put in.  It tests the
     code.  What is informative in (c) is the own-record column beside it.
 (d) the rows with no carry-over are identities (the stage is a pure gain), so they also test
     only the code.  The pool rows count state and could have disagreed with the count 2j / j.
 (b2) added after review: the recursive reader at positions 5 and 6 and at higher carry-over,
     with the share of forecast VARIANCE beside the error ratio.  "Two or three numbers are
     nearly enough" could fail in error (it does) and in value (it does not).
 (e) an independent simulation (own loop, absolute units, mass action at fixed effort,
     non-Gaussian feed innovations) must show the same partial autocorrelations.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from chain import Chain, levinson, recursive_mse

np.set_printoptions(linewidth=150, precision=5, suppress=True)
KBIG = 400
print("== (a) order of stock j in the baseline (g=0, instantaneous conversion, nu=0)")
worst_tail, worst_last, n = 0.0, 0.0, 0
rng = np.random.default_rng(1)
for _ in range(200):
    a, e, r0, kap = rng.uniform(0.05, 0.95), rng.uniform(0.05, 0.9), rng.uniform(0.2, 0.99), rng.uniform(0.1, 0.9)
    ch = Chain(6, a=a, e=e, r0=r0, kappa=kap)
    c0 = r0 * (1 - e)
    for j in range(1, 7):
        mse, pac, _ = levinson(ch.acov(ch.cvec('u', j), j + 6))
        worst_tail = max(worst_tail, np.max(np.abs(pac[j + 1:])))
        worst_last = max(worst_last, abs(pac[j] - (-1) ** j * a * c0 ** j))
        n += 1
print(f"  {n} (parameter set, position) pairs: largest |pacf| beyond lag j+1 = {worst_tail:.2e};"
      f" largest error of lag-(j+1) value against (-1)^j a c0^j = {worst_last:.2e}")

ch = Chain(6)   # a=0.5, e=0.3, r0=0.9, kappa=0.5: c0 = 0.63
print("  default parameters a=0.5 e=0.3 r0=0.9 kappa=0.5; pacf by lag, positions 1..6")
for j in range(1, 7):
    mse, pac, _ = levinson(ch.acov(ch.cvec('u', j), 9))
    print(f"   j={j}: pacf {pac[:8]}")
print("  information held by a k-symbol window about the next stock (nats), and by the whole own record")
print("   j :  k=1     k=2     k=3     k=4     k=5     k=6     k=7   | all    | residual var / var")
for j in range(1, 7):
    mse, pac, _ = levinson(ch.acov(ch.cvec('u', j), 9))
    I = 0.5 * np.log(mse[0] / mse[1:8])
    print(f"   {j} : " + " ".join(f"{v:7.3f}" for v in I) + f" | {0.5*np.log(mse[0]/mse[-1]):6.3f} | {mse[-1]/mse[0]:.3e}")
print("  share of the predictable VARIANCE (the valued quantity) captured by k symbols")
for j in range(1, 7):
    mse, pac, _ = levinson(ch.acov(ch.cvec('u', j), 9))
    sh = (mse[0] - mse[1:8]) / (mse[0] - mse[-1])
    print(f"   {j} : " + " ".join(f"{v:9.6f}" for v in sh))

print("\n== (b) recursive memory of m numbers (optimised), error relative to the full own record")
print("   entries: MSE(m)/MSE(all own record) for the recursive reader  [window of m symbols in brackets]")
for j in range(1, 5):
    c = ch.cvec('u', j)
    mse, pac, phis = levinson(ch.acov(c, KBIG))
    row = []
    for m in range(1, j + 2):
        rm = recursive_mse(ch, c, m, phi_start=phis[m - 1], restarts=5, seed=10 * j + m)
        row.append(f"m={m}: {rm/mse[-1]:10.4f} [{mse[m]/mse[-1]:10.4f}]")
    print(f"   j={j}: " + "  ".join(row))

print("\n== (b2) recursive reader further down and at higher carry-over (added after review; reproduces the reviewer's R2 rows)")
print("   error ratio = MSE(m)/MSE(all own record); value share = forecast variance with m numbers / with all own record")
for (aa, ee, rr) in [(0.5, 0.3, 0.9), (0.5, 0.1, 0.95)]:
    chb = Chain(6, a=aa, e=ee, r0=rr)
    for j in (5, 6):
        c = chb.cvec('u', j); mse, pac, phis = levinson(chb.acov(c, KBIG))
        out = []
        for m in (2, 3):
            rm = recursive_mse(chb, c, m, phi_start=phis[m - 1], restarts=5, seed=10 * j + m)
            out.append(f"m={m}: error ratio {rm/mse[-1]:10.4f} [window {mse[m]/mse[-1]:10.3f}], value share {(mse[0]-rm)/(mse[0]-mse[-1]):.6f}")
        print(f"   a={aa} c0={rr*(1-ee):.3f} j={j}: " + ";  ".join(out))

print("\n== (c) upstream reader: present values of own stock and the stock one position up, no memory")
for nu2 in (0.0, 1e-4):
    chn = Chain(6, nu2=nu2)
    out = []
    for j in range(2, 7):
        c = chn.cvec('u', j)
        v1 = chn.var_given_present(c, [chn.cvec('u', j), chn.cvec('u', j - 1)])
        own = levinson(chn.acov(c, KBIG))[0][-1]
        out.append(f"j={j}: {v1:.3e} (avail {chn.var_avail(c):.3e}; own record, any memory {own:.3e})")
    print(f"  conversion-noise variance {nu2:g}: residual variance of next stock\n    " + "\n    ".join(out))

print("\n== (d) controls on what adds order")
def order(ch, j, tol=1e-4):
    mse, pac, _ = levinson(ch.acov(ch.cvec('u', j), 14))
    nz = np.nonzero(np.abs(pac) > tol)[0]
    return int(nz[-1] + 1) if len(nz) else 0
for label, kw in [("baseline (carry-over, instantaneous)", dict()),
                  ("no carry-over, instantaneous (no state added)", dict(r0=0.0)),
                  ("carry-over + pool mu=0.4", dict(mu=0.4)),
                  ("no carry-over + pool mu=0.4", dict(r0=0.0, mu=0.4)),
                  ("white external feed a=0, carry-over", dict(a=0.0))]:
    chx = Chain(6, **kw)
    print(f"  {label:48s} order at j=1..4 (|pacf| > 1e-4): {[order(chx, j) for j in range(1, 5)]}")
chn = Chain(6, nu2=1e-3)
print("  with conversion noise (variance 1e-3 per stage): pacf at j=4, lags 1..10 (no cut-off expected)")
mse, pac, _ = levinson(chn.acov(chn.cvec('u', 4), 12)); print("   ", pac[:10])

print("\n== (e) independent simulation: mass action at fixed effort, uniform (non-Gaussian) innovations")
rng = np.random.default_rng(20261218)
T, J = 400_000, 4
a, e, r0, kap = 0.5, 0.3, 0.9, 0.5
Ebar = -np.log(1 - e)
eps = rng.uniform(-0.3, 0.3, T)
F1 = np.empty(T); F1[0] = 1.0
for t in range(1, T): F1[t] = 1.0 + a * (F1[t-1] - 1.0) + eps[t]
U = np.zeros((J, T)); Fin = F1.copy()
for j in range(J):
    Hj = np.zeros(T); u = Fin[0] / (1 - r0 * (1 - e))
    for t in range(T):
        U[j, t] = u
        Hj[t] = u * (1 - np.exp(-Ebar))            # mass-action uptake at fixed effort
        if t + 1 < T: u = r0 * (u - Hj[t]) + Fin[t + 1]
    Fin = np.concatenate([[kap * Hj[0]], kap * Hj[:-1]])   # by-product arrives one step later
assert U.min() > 0
c0 = r0 * (1 - e)
for j in range(1, J + 1):
    y = U[j - 1, 2000:] - U[j - 1, 2000:].mean()
    g = np.array([np.mean(y[:len(y) - h] * y[h:]) for h in range(j + 4)])
    mse, pac, _ = levinson(g)
    se = 1 / np.sqrt(len(y))
    print(f"  j={j}: simulated pacf at lag j+1 = {pac[j]:+.4f} (theory {(-1)**j*a*c0**j:+.4f}); lags j+2, j+3 = "
          f"{pac[j+1]:+.4f}, {pac[j+2]:+.4f} (theory 0; nominal s.e. {se:.4f})")
