"""Check 5. Case (b), cost and no return (theory section 5): parents chosen
with weight exp(-c x).
(i)   The frontier is stationary in t.
(ii)  N mu >> 1: class frequencies follow the deterministic
      mutation-selection balance (leading eigenvector, computed exactly);
      the frontier sits near the level where N times the tail equals 1.
(iii) N mu << 1: the fixed type has a geometric law with ratio
      exp(-2 (N - 1) c).
(iv)  Relaxation time.
Seed 1005. Runtime about 2 minutes.
"""
import numpy as np
from scipy.stats import poisson
from common import simulate_wf, mutate_probs, tail, sustained

rng = np.random.default_rng(1005)
out = []
def say(s):
    print(s, flush=True); out.append(s)

def det_balance(mu, c, L):
    """Stationary class frequencies of p' ~ mutate(p * exp(-c x)), N -> infinity."""
    w = np.exp(-c * np.arange(L)); p = np.ones((1, L)) / L
    for _ in range(200000):
        q = mutate_probs(p * w, mu); q /= q.sum()
        if np.abs(q - p).max() < 1e-15:
            break
        p = q
    return p[0]

say("(i),(ii) N mu >> 1")
say("N mu c | u/c | det mean | sim pop mean | level N*tail>=1 | M mean sd at T/4,T/2,T | F(w=100,k=1) mean | F(w=100,k=5) mean | level N*tail>=5 | Poisson(u/c) level N*tail>=1")
for (N, mu, c, T, R) in [(1000, 0.1, 0.01, 4000, 200), (1000, 0.1, 0.05, 2000, 200), (10000, 0.1, 0.01, 4000, 100),
                         (10000, 0.1, 0.002, 12000, 60), (100000, 0.1, 0.01, 3000, 100), (1000, 0.5, 0.05, 2000, 200)]:
    L = 80
    p = det_balance(mu, c, L); tl = tail(p); xs = np.arange(L)
    o = simulate_wf(N, mu, T, R, L, sel=-c, ks=(1, 5), rng=rng, record_moments=True, moment_stride=T // 4)
    x1 = np.max(np.nonzero(N * tl >= 1)[0]); x5 = np.max(np.nonzero(N * tl >= 5)[0])
    lam = mu / 2 / c
    xp = int(poisson.isf(1.0 / N, lam))
    Ms = "  ".join(f"{o['top'][0][:, t].mean():.2f} {o['top'][0][:, t].std():.2f}" for t in (T // 4, T // 2, T))
    say(f"{N} {mu} {c} | {lam:g} | {p @ xs:.2f} | {o['mean'][:, -1].mean():.2f} | {x1} | {Ms} | "
        f"{sustained(o['top'][0], T, 100).mean():.2f} | {sustained(o['top'][1], T, 100).mean():.2f} | {x5} | {xp}")
    if (N, c) == (10000, 0.01):
        fr = o['final'].mean(0) / N
        say("   class frequencies, sim / deterministic, x = 0..11: " + " ".join(f"{fr[x]/p[x]:.2f}" for x in range(12)))
        say("   deterministic p_x: " + " ".join(f"{p[x]:.2e}" for x in range(0, 16)))
        xb = p @ xs
        say("   tail ratio p_x/p_(x-1): exact / Bessel-order form u/(mu + c (x - mean)) / Poisson form u/(c x): " +
            " ".join(f"{p[x]/p[x-1]:.3f}/{lam*c/(mu + c*(x-xb)):.3f}/{lam/x:.3f}" for x in (4, 6, 8, 10, 12, 14, 20, 30)))
        # (iv) relaxation: time for the mean M to come within 10% of its final value
        Mt = o['top'][0].mean(0); tr = np.argmax(Mt >= 0.9 * Mt[-1000:].mean())
        say(f"   relaxation: mean M reaches 90% of its stationary value at t = {tr} (1/c = {1/c:g})")

say("\n(v) deterministic balance against the Airy form: scale l = (mu/(2c))^(1/3); mean = 1.0188 l - 1/2; "
    "frontier level N*tail>=1 against mean + l (1.5 ln N)^(2/3)")
from scipy.special import airy
for (mu, c) in [(0.1, 0.05), (0.1, 0.01), (0.1, 0.002), (0.1, 0.0004), (0.5, 0.01), (0.01, 0.0002), (0.01, 0.00001)]:
    l = (mu / 2 / c) ** (1 / 3); L = int(40 * l + 60)
    p = det_balance(mu, c, L); xs = np.arange(L); xb = p @ xs; tl = tail(p)
    # Airy profile on the lattice, reflecting at -1/2
    prof = airy((xs + 0.5) / l - 1.01879)[0]; prof = np.where((xs + 0.5) / l - 1.01879 > -2.3, prof, 0); prof /= prof.sum()
    s_ = f"mu={mu} c={c}: l={l:.2f}; mean exact {xb:.3f}, Airy {1.01879*l-0.5:.3f}; sd exact {np.sqrt(p@xs**2-xb**2):.3f}, Airy profile {np.sqrt(prof@xs**2-(prof@xs)**2):.3f}; "
    for N in (10**3, 10**5, 10**7):
        x1 = np.max(np.nonzero(N * tl >= 1)[0]); xa = np.max(np.nonzero(N * tail(prof) >= 1)[0])
        s_ += f"N={N:g}: exact {x1}, Airy profile {xa}, leading order {xb + l*(1.5*np.log(N))**(2/3):.1f};  "
    say(s_)

say("\n(iii) N mu << 1: law of the most common type, time-averaged over the second half")
for (N, mu, c, T, R) in [(30, 0.003, 0.1 / 30, 100000, 100), (30, 0.003, 0.5 / 30, 60000, 100)]:
    L = 40
    # time average by sampling the modal class every 50 generations: rerun in blocks
    n = np.zeros((R, L), dtype=np.int64); n[:, 0] = N
    w = np.exp(-c * np.arange(L)); hist = np.zeros(L); Msum = 0.0; ns = 0
    for t in range(T):
        p = n * w; p /= p.sum(1, keepdims=True)
        n = rng.multinomial(N, mutate_probs(p, mu))
        if t >= T // 2 and t % 50 == 0:
            hist += np.bincount(n.argmax(1), minlength=L)
            Msum += (L - 1 - np.argmax(n[:, ::-1] > 0, axis=1)).mean(); ns += 1
    hist /= hist.sum()
    r = np.exp(-2 * (N - 1) * c); geo = (1 - r) * r ** np.arange(L)
    say(f"N={N} mu={mu} N c={N*c:g}: predicted ratio r={r:.3f}, mean r/(1-r)={r/(1-r):.2f}; simulated mean of modal class {hist @ np.arange(L):.2f}; "
        f"mean instantaneous M {Msum/ns:.2f}")
    say("   P(modal = x) sim/geometric, x=0..7: " + " ".join(f"{hist[x]:.3f}/{geo[x]:.3f}" for x in range(8)))
open("out/check5.txt", "w").write("\n".join(out) + "\n")
