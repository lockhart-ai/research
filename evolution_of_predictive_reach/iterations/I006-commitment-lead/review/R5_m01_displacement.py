"""Reviewer check R5 (I006, Result 6e): which way must the fields be displaced to LEAD the travelling feed?

The report's test: "displace both fields by d along the ring, upstream in one arm and
downstream in the other"; "upstream displacement ... gains". The firm prediction is a sign,
so the direction has to be unambiguous. M01's travelling drive (SPEC.md): F(x, t) =
g(floor((x - c t)/region)), c > 0: the pattern moves toward larger x, and "the level that
will arrive is already present upstream", that is at SMALLER x.

Lag-field model, the theorist's assumption 16 put on a ring: at every cell a capacity
e(x, t) follows the local feed as a first-order lag with response time tau. Region 25
length units, speed 0.25, so the pattern moves one length unit every 4 time units; the
time step is 4 and the cell 1, so a displacement is an exact roll of the array.
At a fork the capacity field is replaced by
   arm P: new e(x) = old e(x - d)   (content carried TOWARD larger x, the way the pattern travels)
   arm M: new e(x) = old e(x + d)   (content carried toward smaller x, against the pattern)
and the mean of e x feed over the next 200 time units is compared with the untouched run.

Run: python3 R5_m01_displacement.py > out_R5_m01_displacement.txt
"""
import numpy as np

rng = np.random.default_rng(7005)
region, dt = 25, 4.0
nreg = 4000
X = region * nreg
g = rng.choice([-1.0, 1.0], size=nreg)
feed0 = np.repeat(g, region)                 # feed at t = 0; at step n it is np.roll(feed0, n) (moves toward larger x)

for tau in (300.0, 11.0):
    k = 1 - np.exp(-dt / tau)
    e = np.zeros(X)
    nburn = int(12 * tau / dt) + 50
    for n in range(nburn):
        e += k * (np.roll(feed0, n) - e)
    W = int(200 / dt)

    def window_mean(e_start):
        x = e_start.copy(); acc = 0.0
        for j in range(W):
            Fj = np.roll(feed0, nburn + j)
            x += k * (Fj - x)
            acc += np.mean(x * Fj)
        return acc / W

    ref = window_mean(e)
    indep = window_mean(np.roll(e, X // 2 + 7)) - ref
    print(f"tau = {tau:.0f}: untouched window mean of capacity x feed {ref:.4f}; independent arm changes it by {indep:+.4f}")
    for d in (6, 10, 18, 25):
        P = window_mean(np.roll(e, d)) - ref       # new e(x) = old e(x - d)
        M = window_mean(np.roll(e, -d)) - ref      # new e(x) = old e(x + d)
        print(f"   d = {d:2d} length units ({d / 0.25:.0f} time units):  content moved WITH the pattern (to larger x): {P / abs(indep):+.3f}"
              f"   content moved AGAINST the pattern (to smaller x, 'upstream'): {M / abs(indep):+.3f}   (units of the independent arm's loss)")
print("Reading: the arm that gains is the one whose fields are carried in the direction the pattern travels, so that each")
print("point receives the arrangement that stood UPSTREAM of it. If 'displace the fields upstream' is read as moving the")
print("fields toward smaller x, the report's signs are reversed. The test must be stated as an index map.")
