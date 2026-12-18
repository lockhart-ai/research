"""Two exact tests of the assumptions behind the coevolution models.

1. Trace. What structure does a depth-k harvester leave on the signal it reads?
   The harvester stores the last k input symbols, and for each new symbol either
   leaves it alone or thermalises it (replaces it with a fair coin, the step
   that yields work). The output tape is a hidden Markov process; its harvest
   curve is computed exactly by summing over output words.

2. Matching. How much context does it take to read an n-bit agent's behaviour?
   (a) behaviour from an n-bit feedback register,
   (b) behaviour from a random n-bit rule,
   (c) task behaviour: the agent's best guess about the abiotic signal.

Run:  python trace_and_match.py
"""
import numpy as np

from priced_ladder import LN2, entropy, mtd_process, stationary

BITS = lambda p: 1.0 - (entropy(np.array([p, 1 - p])) / LN2)   # 1 - H2(p), bits


def curve_from_p1(p1, L, kmax):
    """Harvest curve W_k (bits) for an order-L chain given P(1 | state)."""
    pi = stationary(p1, L)
    s = np.arange(2 ** L)
    W = []
    for k in range(0, L + 1):
        ctx = s & ((1 << k) - 1)
        j1 = np.bincount(ctx, weights=pi * p1, minlength=1 << k)
        j0 = np.bincount(ctx, weights=pi * (1 - p1), minlength=1 << k)
        W.append(1.0 - (entropy(np.r_[j0, j1]) - entropy(j0 + j1)) / LN2)
    while len(W) <= kmax:
        W.append(W[L])
    return np.array(W[: kmax + 1]), pi


def cond_p(p1, pi, L, k):
    """P(next = 1 | last k symbols), returned per full state."""
    s = np.arange(2 ** L)
    ctx = s & ((1 << k) - 1)
    num = np.bincount(ctx, weights=pi * p1, minlength=1 << k)
    den = np.bincount(ctx, weights=pi, minlength=1 << k)
    return (num / den)[ctx]


def output_curve(p1, L, f, jmax):
    """Harvest curve of the output tape when symbol t is thermalised w.p. f[state]."""
    n = 2 ** L
    mask = n - 1
    s = np.arange(n)
    nxt = [(s << 1) & mask, ((s << 1) & mask) | 1]
    py = [1 - p1, p1]
    T = [np.zeros((n, n)), np.zeros((n, n))]
    for y in (0, 1):
        for yo in (0, 1):
            emit = (1 - f) * (1.0 if yo == y else 0.0) + f * 0.5
            np.add.at(T[yo], (s, nxt[y]), py[y] * emit)
    vecs = [stationary(p1, L)]
    H = [0.0]
    for _ in range(jmax + 1):
        vecs = [v @ T[yo] for v in vecs for yo in (0, 1)]
        H.append(entropy(np.array([v.sum() for v in vecs])))
    return 1.0 - np.diff(H) / LN2          # index j = context length on the output


def trace_test():
    L, jmax = 6, 11
    p1 = mtd_process({1: 0.15, 3: 0.25, 6: 0.40}, L)
    W, pi = curve_from_p1(p1, L, jmax)
    print("TRACE TEST  (input: mostly-deep signal, structure at lags 1, 3, 6)")
    print(f"  input   W at depth 1,3,6,11: {W[1]:.4f} {W[3]:.4f} {W[6]:.4f} {W[11]:.4f}")
    rows = {}
    # "blind": thermalise half the symbols without using any context.
    # "full, depth k": thermalise every symbol using a depth-k model (output is white noise).
    # "selective, depth k": thermalise only in the more predictable half of contexts
    #  (ties kept together; at depth 1 every context is equally predictable, so it is omitted).
    engines = {"blind, half the symbols": np.full(2 ** L, 0.5)}
    for k in (1, 3, 6):
        engines[f"full, depth {k}"] = np.ones(2 ** L)
    for k in (3, 6):
        conf = np.round(np.abs(cond_p(p1, pi, L, k) - 0.5), 9)
        thr = np.sort(conf)[len(conf) // 2]
        engines[f"selective, depth {k}"] = (conf >= thr).astype(float)
    for name, f in engines.items():
        k = int(name[-1]) if name[-1].isdigit() else 0
        pk = cond_p(p1, pi, L, k)
        harvest = float(np.sum(pi * f * np.array([BITS(q) for q in pk])))
        Wo = output_curve(p1, L, f, jmax)
        left = Wo[jmax]
        new_deep = Wo[jmax] - Wo[6]
        rows[name] = dict(harvest=harvest, left=left, W=Wo)
        print(f"  {name:26s} harvest {harvest:.4f}  left on tape {left:.4f}  "
              f"harvest+left {harvest + left:.4f} (input had {W[6]:.4f})")
        print(f"      output W at depth 1,3,6,11: {Wo[1]:.4f} {Wo[3]:.4f} {Wo[6]:.4f} {Wo[11]:.4f}"
              f"   beyond depth 6: {new_deep:.5f}")
    return W, rows


def matching_test():
    print("\nMATCHING TEST")
    noise = 0.2
    print("  (a) n-bit feedback register (oldest bit XOR newest bit), W by observer depth")
    for n in (2, 4, 6, 8):
        s = np.arange(2 ** n)
        f = ((s >> (n - 1)) & 1) ^ (s & 1) if n > 1 else (s & 1)
        W, _ = curve_from_p1(noise / 2 + (1 - noise) * f, n, n)
        print(f"      n={n}: below n max {W[:n].max():.6f}   at n {W[n]:.4f}")
    rng = np.random.default_rng(5)
    n = 6
    s = np.arange(2 ** n)
    leak_any, leak_nonsing = [], []
    for _ in range(300):
        f = rng.integers(0, 2, 2 ** n)                         # any rule
        W, _ = curve_from_p1(noise / 2 + (1 - noise) * f, n, n)
        if W[n] > 1e-9:
            leak_any.append(W[n - 1] / W[n])
        g = rng.integers(0, 2, 2 ** (n - 1))[s & (2 ** (n - 1) - 1)]
        f2 = ((s >> (n - 1)) & 1) ^ g                          # oldest bit XOR anything
        W2, _ = curve_from_p1(noise / 2 + (1 - noise) * f2, n, n)
        leak_nonsing.append(W2[:n].max())
    print(f"  (b) random 6-bit rules: share readable one bit short: mean {np.mean(leak_any):.3f}, "
          f"range {np.min(leak_any):.3f} to {np.max(leak_any):.3f}")
    print(f"      rules of the form oldest-bit XOR g(rest): largest leak below 6 over 300 draws "
          f"{np.max(leak_nonsing):.2e}")

    print("  (c) task behaviour: host's best guess about the mostly-deep signal")
    L = 6
    p1 = mtd_process({1: 0.15, 3: 0.25, 6: 0.40}, L)
    pi = stationary(p1, L)
    s = np.arange(2 ** L)
    for n in (3, 6):
        act = (cond_p(p1, pi, L, n) >= 0.5).astype(int)        # host's guess, a function of ctx_n
        Ha = entropy(np.bincount(act, weights=pi, minlength=2))
        shares = []
        for k in range(0, L + 1):
            ctx = s & ((1 << k) - 1)
            j1 = np.bincount(ctx, weights=pi * act, minlength=1 << k)
            j0 = np.bincount(ctx, weights=pi * (1 - act), minlength=1 << k)
            Hcond = entropy(np.r_[j0, j1]) - entropy(j0 + j1)
            shares.append(1.0 - Hcond / Ha)
        print(f"      host depth {n}: share of its action readable at observer depth 0..6: "
              + " ".join(f"{v:.2f}" for v in shares))


if __name__ == "__main__":
    trace_test()
    matching_test()
