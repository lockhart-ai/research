"""assignment 02a. deterministic python 3 check, standard library only.

the comparison uses exact fractions. floats are used to display results,
to demonstrate one entropy inequality, and for the optional optical check.
"""

from fractions import Fraction as q
from math import log2, sqrt


source = (-3, -1, 1, 3)
d = q(3, 5)
lam = q(3, 50)
edges = [q(i, 1000) for i in (0, 100, 550, 590, 599, 600)]


def mean(values):
    data = list(values)
    return sum(data, q(0)) / len(data)


def sign(x):
    return 1 if x > 0 else -1


def clip(x, low=-d, high=d):
    return min(max(x, low), high)


def work(x, u):
    return x**2 - (x - u)**2


def history(kind, cap=d):
    for s in source:
        for coin in (-1, 1):
            a = {"informed": sign(s), "blind": coin, "idle": 0}[kind] * cap
            yield s, a


def envelope(x, left, right):
    # r is smallest at the nearest member of this entire interval.
    r = work(x, clip(x)) - work(x, clip(x, left, right))
    assert r >= 0
    z = q(19, 5) if abs(x) == q(2, 5) else 2
    # exp(-v) <= (1 + v/64)^(-64) for v >= 0
    return z * (1 + r / (64 * lam)) ** (-64)


# ln(1.9) = 2 atanh(9/29). keep only positive terms for a lower bound.
log_lower = 2 * sum(q(9, 29)**k / k for k in range(1, 12, 2))
gap = {}
for kind in ("blind", "informed", "idle"):
    pairs = list(history(kind))
    xs = [s - a for s, a in pairs]
    first = mean(work(s, a) for s, a in pairs)
    lower = mean(work(x, d * sign(x)) for x in xs)
    high = mean(work(x, clip(x)) for x in xs)
    assert len(set(clip(x) for x in xs)) <= 4
    assert first + high + mean((x - clip(x))**2 for x in xs) == 5
    if kind != "idle":
        # p is symmetric, so checking nonnegative u suffices.
        bounds = [mean(envelope(x, l, r) for x in xs)
                  for l, r in zip(edges, edges[1:])]
        print(kind, "interval bounds", [round(float(b), 8) for b in bounds])
        assert max(bounds) < q(997, 1000)
    p = mean(int(abs(x) == q(2, 5)) for x in xs)
    gap[kind] = lam * p * log_lower, high - lower
    assert gap[kind][0] <= gap[kind][1]
    print(kind, "first %.6f, low [%.9f, %.9f], high %.6f" %
          (first, lower, high - gap[kind][0], high))
    print("  gap [%.9f, %.9f]" % gap[kind])

increase = gap["informed"][0] - gap["blind"][1]
print("increase at least %.9f" % increase)
assert increase > q(9255, 10**6)

# reversal for both stations at d = 2
for kind in ("blind", "informed"):
    actions = [clip(s - a, -2, 2) for s, a in history(kind, 2)]
    assert len(set(actions)) == (4 if kind == "blind" else 2)
    assert {actions.count(y) for y in set(actions)} == {8 // len(set(actions))}
p = .18
assert -p * log2(p) - (1-p) * log2(1-p) + p * log2(3) < 1
print("reversal, blind gap > %.3f while informed gap is zero" % (p/4))

# finite couplers. combine uniform bounds on both taps, the energy transfer
# at the coupler, and fluctuation energy in the outgoing reference.
f, B, A = q(1, 10000), 300, 10000
z_error = (3 + d) * f + 3 * d**2 / B**2
margin = q(2, 5) - z_error
assert margin > q(39, 100) and 4 * A**2 * f * margin**2 > 70**2
error = (2*d*z_error + d**2*(16 + 8*d)/B**2
         + (4*d + d**2)**2/B**2)
eps = q(7, 10000)
assert error + q(1, 10**10) < eps
assert increase - 4*eps > q(645, 10**5)
print("finite perturbation before rare errors %.9f" % error)
print("finite increase at least %.9f" % (increase - 4*eps))

# independent check of accessible coherent work in the retained optical
# mode. here we condition on correct meter classifications.
def optical_pair(x, u):
    z = sqrt(1 - f) * x
    c = sqrt(1 - (u/B)**2)
    v, battery = c*z - u, c*B + u*z/B
    assert abs(z*z + B*B - v*v - battery*battery) < 1e-9
    return v, battery


for kind in ("blind", "informed", "idle"):
    for rule in ("sign", "full"):
        outputs, targets = [], []
        for s, a in history(kind):
            x = s - a
            u = d * sign(x) if rule == "sign" else clip(x)
            v, _ = optical_pair(s, a)
            _, battery = optical_pair(v, u)
            outputs.append(battery)
            targets.append(work(x, u))
        coherent = mean(outputs)**2 - B**2
        assert abs(coherent - mean(targets)) < eps
        print(kind, rule, "finite coherent work %.8f" % coherent)
