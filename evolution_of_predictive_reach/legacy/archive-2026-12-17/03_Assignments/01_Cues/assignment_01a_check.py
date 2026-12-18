# assignment 01a, check 1 · python 3 · standard library · deterministic
from math import exp, erf, log2, sqrt, tanh, pi
def g(x):
    p = (1 - x) / 2
    return 1 if not p else 1 + p*log2(p) + (1-p)*log2(1-p)
def k(d):
    return (exp(-d) - 2*exp(-2*d)/3)**2 + (exp(-2*d)-exp(-20))/8
def crossing(q):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        d = (lo+hi)/2
        if k(d)*q > target: lo = d
        else: hi = d
    return (lo+hi)/2
def mean(f):
    # even posterior functions, conditional on true direction +1
    return sum(exp(-0.5*(i/1000)**2)*f(abs(tanh(4+2*i/1000)))
               for i in range(-10000,10001))/(1000*sqrt(2*pi))
r = erf(sqrt(2))
target = 0.75*k(0)
q = mean(lambda x: x*x)
print("target, minimum bits", target, g(sqrt(0.75)))
for role, info, m2 in [("direction", g(r), r*r), ("full", mean(g), q)]:
    print(role, "bits, output, delayed output, crossing",
          info, k(0)*m2, k(0.4)*m2, crossing(m2))
print("share of optimum", r*r/q)
