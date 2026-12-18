"""Does the relay model's ceiling move with supply? Uses the uploaded module's own functions."""
import importlib.util, sys
import numpy as np
from scipy.optimize import root
spec = importlib.util.spec_from_file_location("relay", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def residents(A, depth):
    """Equilibrium of residents 1..depth (all positive), solved as a root from an integrated start."""
    x, R = m.integrate(np.full(depth, 0.2), 1.0, A, 2000)
    fit = root(lambda v: m.steady_rates(np.exp(v), A)[:-1], np.log(np.maximum(x, 1e-12)), tol=1e-11)
    x = np.exp(fit.x)
    return x, 1 / (1 + x.sum())

for A in (320, 5000, 1e5, 1e7, 1e9):
    for depth in (3, 4, 5):
        try:
            x, R = residents(A, depth)
            g = m.rates(x, R, A)
            w = m.relay(x)
            ok = np.max(np.abs(g[:-1])) < 1e-6 and x.min() > 1e-6
            print(f"A={A:9.0e} residents 1..{depth}: feasible={ok} next growth {g[-1]:+.4f} "
                  f"W={np.round(w,4).tolist()} shares={np.round(x/x.sum(),3).tolist()}")
        except Exception as ex:
            print(f"A={A:9.0e} residents 1..{depth}: failed ({type(ex).__name__}: {str(ex)[:60]})")
