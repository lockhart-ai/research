"""Check 8. The shadow-trait test (theory section 7.3, report 'Test
procedure', route A). Each individual carries, besides its capacity, S
shadow traits that start equal to the capacity, are inherited through the
same births and vary by the same step rule, but affect nothing. Under null
(a) the capacity and the shadows are exchangeable given the genealogy, so
P(F_real > every shadow F) <= 1 / (S + 1) exactly. Here: the size of the
test under null (a) and (b), and its power under a driven frontier.
F = sustained maximum, window 10, occupancy 5. S = 19. Seed 1008.
Runtime about 3 minutes.
"""
import numpy as np

rng = np.random.default_rng(1008)
out = []
def say(s):
    print(s, flush=True); out.append(s)

def run(N, mu, sel, times, R, S=19, w=10, k=5):
    T = max(times)
    z = np.zeros((R, S + 1, N), dtype=np.int32)       # trait 0 is the real capacity
    need = set()
    for t in times:
        need.update(range(max(0, t - w), t + 1))
    topk = {}; res = {}
    ar = np.arange(R)[:, None]
    for t in range(T + 1):
        if t in need:
            topk[t] = np.partition(z, N - k, axis=2)[:, :, N - k].copy()
        if t in times:
            res[t] = np.min([topk[u] for u in range(max(0, t - w), t + 1)], axis=0)   # (R, S+1)
        if t == T:
            break
        if sel == 0.0:
            par = rng.integers(0, N, size=(R, N))
        else:
            x = z[:, 0, :]
            cw = np.cumsum(np.exp(sel * (x - x.max(1, keepdims=True))), axis=1); cw /= cw[:, -1:]
            flat = np.searchsorted((cw + ar).ravel(), (rng.random((R, N)) + ar).ravel())
            par = np.minimum(flat.reshape(R, N) - ar * N, N - 1)
        z = np.take_along_axis(z, par[:, None, :], 2)
        r = rng.random(z.shape)
        z = z + (r < mu / 2) - ((r >= mu / 2) & (r < mu) & (z >= 1))
    return res

R, S = 200, 19
for (N, mu) in [(100, 0.001), (100, 0.1)]:
    times = [5 * N, 10 * N, 20 * N]
    say(f"\n== N={N} mu={mu} (N mu={N*mu:g}), R={R}, S={S}; reject when F_real > all {S} shadow F (nominal 0.05)")
    for name, sel in [("null (a)", 0.0), ("null (b), N c=1", -1.0 / N), ("driven, N s=1", 1.0 / N), ("driven, N s=5", 5.0 / N)]:
        res = run(N, mu, sel, times, R, S)
        s_ = f"{name:18s}: "
        for t in times:
            F = res[t]
            rej = (F[:, 0] > F[:, 1:].max(1)).mean()
            s_ += f"t={t}: reject {rej:.3f}, F_real {F[:, 0].mean():.1f}, shadow F mean {F[:, 1:].mean():.1f}, shadow max mean {F[:, 1:].max(1).mean():.1f};  "
        say(s_)
open("out/check8.txt", "w").write("\n".join(out) + "\n")
