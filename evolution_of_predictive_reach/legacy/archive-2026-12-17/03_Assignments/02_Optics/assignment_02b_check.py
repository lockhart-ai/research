"""assignment 02b. run with python3, standard library only. no random draws.

energy units are fixed across the arm-ratio tests. each eigenvalue in a
spectrum represents two independent real quadratures of equal variance.
"""

from math import acos, degrees, hypot, isclose, log2, sqrt

transmission = 0.9
sensor_noise = 0.01
base_ratio = 1 / 3
after_first_tap = 4 * (1 + base_ratio**2)
source = after_first_tap / transmission


def equal(x, y, tol=1e-10):
    assert isclose(x, y, abs_tol=tol, rel_tol=0), (x, y)


def moments(history, a=base_ratio):
    """relative to one strong-arm quadrature. returns var(weak), cov, removed energy."""
    if history == "sham":
        u, z = a, -a / sqrt(2)      # weak = u * x + z * independent gaussian
    elif history == "forecast":
        u, z = a / 2, -a / 2
    elif history == "attenuated":     # the energy removed here goes to a dump
        u, z = a / sqrt(2), 0.0
    elif history == "idle":
        u, z = a, 0.0
    else:
        raise ValueError(history)
    q = u*u + z*z
    return q, u, 4 * (a*a - q)


def spectrum(history, fraction=0.0, a=base_ratio, cosine=1.0):
    """fraction is accessible *power* at the second output, for zero phase."""
    assert 0 <= fraction <= 1 and (fraction == 0 or cosine == 1)
    q, k, first = moments(history, a)
    scale = after_first_tap / (4 * (1 + a*a))
    values = []
    for sign in [1, -1]:
        v = (1+q)/2 + sign*k*cosine
        w = (1+q)/2 - sign*k*cosine
        b = fraction*w
        bdiff = hypot(v-b, sqrt(fraction)*(1-q))
        values += [scale*(v+b+bdiff)/2, scale*(v+b-bdiff)/2]
    equal(first*scale + 4*(1+q)*scale, after_first_tap)
    equal(2*sum(values), 2*scale*(1+q)*(1+fraction))
    return sorted((x for x in values if x > 1e-14), reverse=True)


def optimum(values, bits):
    """solve the entropy bound by bisection, then synthesize a feasible policy."""
    lo, hi = 0.0, max(values)
    for _ in range(80):
        level = (hi+lo)/2
        rate = sum(log2(v/level) for v in values if v > level)
        if rate > bits:
            lo = level
        else:
            hi = level
    work, rate = 0.0, 0.0
    for v in values:
        if v <= level + 1e-13:
            continue
        # sensor followed by optional added noise, then a linear displacement
        total_noise = v*level/(v-level)
        assert total_noise >= sensor_noise
        gain = v/(v+total_noise)
        cov_ya = v*gain
        var_a = gain*gain*(v+total_noise)
        rate += log2(var_a/(gain*gain*total_noise))
        work += 2 * transmission * (2*cov_ya-var_a)
    equal(rate, bits)
    equal(work, 2 * transmission * sum(max(0, v-level) for v in values))
    return work


def returns(history, **parameters):
    values = spectrum(history, **parameters)
    low, high = (optimum(values, bits) for bits in [2, 4])
    return low, high, high-low


def grid_check(history):
    """separate check. enumerate how many bits go to each of two modes."""
    x, y = spectrum(history)
    for bits in (2, 4):
        def work(u):
            return 2 * transmission * (x*(1 - 2**(-u)) + y*(1 - 2**(u-bits)))
        best = max(work(i/10000) for i in range(bits*10000 + 1))
        exact = optimum([x, y], bits)
        assert -1e-12 <= exact - best < 2e-9
        equal(exact, transmission * (2*(x+y) - 4*sqrt(x*y)*2**(-bits/2)))


def crossover(control):
    """bracket a sign change. no assumption about uniqueness is required."""
    def delta(f):
        return returns("forecast", fraction=f)[2] - returns(control, fraction=f)[2]
    lo, hi = 0, 1
    assert delta(lo) > 0 > delta(hi)
    for _ in range(42):
        mid = (lo+hi)/2
        if delta(mid) > 0:
            lo = mid
        else:
            hi = mid
    assert delta(lo) > 0 >= delta(hi)
    return lo, hi


def report(name, **parameters):
    print(name)
    print("history           low           high          extra")
    for history in ("sham", "forecast", "idle"):
        print(f"{history:10}", *(f"{x:13.9f}" for x in returns(history, **parameters)))


def main():
    print(f"source = {source:.9f}, after first tap = {after_first_tap:.9f}")
    for h in ("sham", "forecast", "idle"):
        grid_check(h)
        print(h, "early work", round(moments(h)[2], 9), "variances", spectrum(h))
    report("one output, in phase")
    print("attenuation alone", returns("attenuated"))
    for test, goal in zip(returns("attenuated", cosine=1/sqrt(2)), returns("forecast")):
        equal(test, goal)
    print("adding a fixed phase of pi/4 gives the same one-port returns")
    for f in (0.10, 0.125, 0.25, 1.0):
        report(f"second output, accessible power fraction {f}", fraction=f)
    for control in ("sham", "idle"):
        print("crossing vs", control, crossover(control))
    for h, top in (("sham", (7 + sqrt(41))/12), ("forecast", (19 + sqrt(325))/36)):
        equal(returns(h, fraction=1)[2], transmission*top)
    critical_cosine = sqrt(20/27)
    equal(returns("forecast", cosine=critical_cosine)[2],
          returns("sham", cosine=critical_cosine)[2])
    print("phase crossing in degrees", degrees(acos(critical_cosine)))
    report("one output, phase offset pi/2", cosine=0)
    report("one output, balanced arms, same external supply", a=1.0)
    print("all checks passed")


if __name__ == "__main__":
    main()
