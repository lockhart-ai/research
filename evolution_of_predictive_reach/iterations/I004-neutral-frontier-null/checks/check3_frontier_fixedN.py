"""Check 3. Results R3 to R5 (theory section 4): case (a), fixed size, no
cost, reflecting bound, all starting at 0.

(i)  t >> N: mean of the frontier = E[Y_t] + h sqrt(N mu) with E[Y_t] the
     exact mean of the single-lineage walk (about sqrt(2 mu t / pi));
     s.d. about sqrt(Var(Y_t) + Var(h) N mu); 95th percentile.
(ii) the deficit of the sustained maximum, E[M_k(t) - F(t; w, k)], against
     the window w.
(iii) N mu << 1: the sustained maximum follows the single fixed type.
(iv) record high against current frontier.
(v), (vi) added after review: the pre-registered 10% criterion; how long
     capacity 0 stays present.
Seed 1003. Runtime about 1 minute.
"""
import numpy as np
from common import simulate_wf, walk_dist, sustained

rng = np.random.default_rng(1003)
out = []
def say(s):
    print(s, flush=True); out.append(s)

cfg = [  # N, mu, T, R
    (30, 0.003, 50000, 300),     # N mu = 0.09
    (100, 0.1, 10000, 300),      # N mu = 10
    (1000, 0.01, 30000, 160),    # N mu = 10
    (1000, 0.1, 20000, 120),     # N mu = 100
]
WS = (0, 3, 10, 30, 100, 300, 1000, 3000)
for (N, mu, T, R) in cfg:
    th = N * mu
    L = int(4.5 * np.sqrt(mu * T) + 8 * np.sqrt(th) + 20)
    o = simulate_wf(N, mu, T, R, L, ks=(1, 5), rng=rng, record_moments=True, moment_stride=T // 4)
    times = [T // 4, T // 2, T]
    ex = walk_dist(mu, T, L, times=times)
    xs = np.arange(L)
    say(f"\n== N={N} mu={mu} (N mu={th:g}), R={R}, L={L}")
    for t in times:
        EY = ex[t] @ xs; VY = ex[t] @ xs ** 2 - EY ** 2
        qY = xs[np.searchsorted(ex[t].cumsum(), 0.95)]
        M = o['top'][0][:, t]; mean_pop = o['mean'][:, t // (T // 4)]
        say(f" t={t} (t/N={t/N:g}, mu t={mu*t:g}): exact E[Y]={EY:.2f} (sqrt(2 mu t/pi)={np.sqrt(2*mu*t/np.pi):.2f}), sd Y={np.sqrt(VY):.2f}, q95 Y={qY}; "
            f"population mean: {mean_pop.mean():.2f} +- {mean_pop.std(ddof=1)/np.sqrt(R):.2f}")
        for ki, k in enumerate((1, 5)):
            for w in (0, 10, 100, N):
                F = sustained(o['top'][ki], t, w)
                h = (F.mean() - EY) / np.sqrt(th)
                say(f"   k={k} w={w:5d}: F mean {F.mean():6.2f} +- {F.std(ddof=1)/np.sqrt(R):.2f}  sd {F.std(ddof=1):5.2f}  q95 {np.quantile(F, .95):5.1f}  "
                    f"(mean-E[Y])/sqrt(N mu) = {h:+.3f}  CV {F.std(ddof=1)/F.mean():.2f}")
    # (ii) window deficit, pooled over late times
    tt = np.arange(T // 2, T + 1, max(1, T // 40))
    for ki, k in enumerate((1, 5)):
        s = f"   deficit E[M_k - F(w)] k={k}: "
        for w in WS:
            if w > T // 2:
                continue
            d = np.mean([(o['top'][ki][:, t] - sustained(o['top'][ki], t, w)).mean() for t in tt])
            s += f"w={w}: {d:.2f} ({d/np.sqrt(mu*w) if w else 0:.2f} sqrt(mu w), {d/np.sqrt(th):.2f} sqrt(N mu));  "
        say(s)
    # (iv) record high
    rec = o['top'][0].max(axis=1)
    say(f"   record high over [0,T]: mean {rec.mean():.2f}; ratio to mean current M: {rec.mean()/o['top'][0][:, T].mean():.2f}; "
        f"sqrt(pi mu T/2) = {np.sqrt(np.pi*mu*T/2):.2f}")
    # minimum: when does it leave the bound
    mn = o['bot'][0]
    say("   minimum: fraction of replicates with min > 0 at t = T/4, T/2, T: " +
        ", ".join(f"{(mn[:, t] > 0).mean():.2f}" for t in times) +
        f";  range M - min at T: mean {(o['top'][0][:, T]-mn[:, T]).mean():.2f} = {(o['top'][0][:, T]-mn[:, T]).mean()/np.sqrt(th):.2f} sqrt(N mu)")
    # added after review: (v) the pre-registered criterion for prediction 3, applied literally:
    # mean M against sqrt(2 mu t / pi) + a sqrt(N mu) at fixed a, deviation as a share of the leading term
    if th >= 1:
        for a_fix in (1.9, 1.75):
            s = f"   criterion (a = {a_fix}): "
            for t in times:
                lead = np.sqrt(2 * mu * t / np.pi); pred = lead + a_fix * np.sqrt(th)
                Mm = o['top'][0][:, t].mean(); se = o['top'][0][:, t].std(ddof=1) / np.sqrt(R)
                dev = (Mm - pred) / lead
                s += f"t={t/N:g} N: mean M {Mm:.2f} (s.e. {se:.2f}) against {pred:.2f}, {100*dev:+.0f}% of the leading term{' FAILS' if abs(dev) > 0.10 else ''};  "
            say(s)
    # (vi) is capacity 0 still present? against erf(1.34 sqrt(N / t)) = P(|Normal(0, mu t)| < 1.9 sqrt(N mu))
    import math
    tt2 = [t for t in (N // 2, N, 2 * N, 5 * N, 10 * N, 20 * N, 50 * N, 100 * N) if t <= T]
    say("   capacity 0 present (simulated / erf(1.34 sqrt(N/t))): " +
        "; ".join(f"t={t/N:g} N: {(o['bot'][0][:, t] == 0).mean():.2f} / {math.erf(1.34*math.sqrt(N/t)):.2f}" for t in tt2))
    say("   frontier F(w=10,k=5) >= 3 with 5 or more at capacity 0 throughout the window: " +
        "; ".join(f"t={t/N:g} N: {((sustained(o['top'][1], t, 10) >= 3) & (o['bot'][1][:, max(0, t-10):t+1].max(1) == 0)).mean():.2f}" for t in tt2))
open("out/check3.txt", "w").write("\n".join(out) + "\n")
