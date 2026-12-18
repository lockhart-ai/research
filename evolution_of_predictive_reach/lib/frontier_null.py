"""The frontier (sustained maximum) and its null when capacity brings no
advantage. From iteration I004; derivation in
`theory/I004-neutral-frontier-null.md`, procedure in the I004 report.

Three things live here.

1. The statistic: `sustained_max` (the largest capacity held or exceeded by
   at least k individuals at every census in a window of w generations).
2. The shadow-trait rank test: `Shadows` carries neutral copies of capacity
   down the model's own lines of descent; `shadow_rank`, `shadow_pvalue`,
   `summed_rank_pvalue`, `summed_rank_critical` turn them into a decision.
3. A reference null: `walk_law` (exact law of capacity along one line of
   descent), `tail_bound` (a proved upper bound on the tail of the frontier
   under the no-cost null), `ceiling_check`, and `simulate_null` (a
   Wright-Fisher population with a floor at 0, an optional ceiling, an
   optional cost, and a population size that may change over time).

Conventions (a model must be mapped onto these before route C is used).

- Time is in generations. With overlapping generations or continuous time
  one generation is the time in which the number of births equals the
  population size: `generations(births, N)`.
- N in `simulate_null` and in every fixed-size formula is the coalescent
  size: census size divided by the variance of the number of offspring an
  individual leaves per generation (`coalescent_size`). That variance is 1
  for Wright-Fisher sampling and 2 when individuals are replaced one birth
  and one death at a time (Moran).
- `up` and `down` are the probabilities that a birth moves capacity one
  step up or down. A step below 0, or above `ceiling` when one is given, is
  suppressed.

Tests: `lib/tests/test_frontier_null.py`.
"""
import math
import numpy as np

# ----------------------------------------------------------------- statistic

def kth_largest(values, k):
    """k-th largest entry of a 1-D array (k = 1 is the maximum)."""
    v = np.asarray(values)
    if k < 1 or k > v.size:
        raise ValueError("k must be between 1 and the number of individuals")
    return np.partition(v, v.size - k)[v.size - k]


def sustained_max(snapshots, w, k, t=None):
    """Sustained maximum F(t; w, k).

    snapshots: sequence indexed by generation; entry g is a 1-D array of the
    capacities of everyone alive at generation g (lengths may differ).
    Returns the smallest, over generations t - w .. t, of the k-th largest
    capacity. t defaults to the last generation. The window is cut at 0.
    """
    t = len(snapshots) - 1 if t is None else t
    return min(kth_largest(snapshots[g], k) for g in range(max(0, t - w), t + 1))


def sustained_from_series(mk, t, w):
    """The same from a precomputed series of k-th largest values; mk has
    time on its last axis."""
    mk = np.asarray(mk)
    return mk[..., max(0, t - w): t + 1].min(axis=-1)


def first_passage(mk, level, w):
    """First generation t at which the sustained maximum is at least
    `level` (mk: 1-D series of k-th largest values). None if never."""
    mk = np.asarray(mk)
    run = 0
    for t, v in enumerate(mk):
        run = run + 1 if v >= level else 0
        if run >= w + 1:
            return t
    return None

# ------------------------------------------------- one line of descent (walk)

def _step(p, up, down, ceiling=None):
    """Apply one birth's variation rule to class probabilities p (..., L)."""
    q = (1.0 - up - down) * p
    q[..., 1:] += up * p[..., :-1]
    q[..., :-1] += down * p[..., 1:]
    q[..., 0] += down * p[..., 0]                 # floor: step below 0 suppressed
    top = p.shape[-1] - 1 if ceiling is None else ceiling
    q[..., top] += up * p[..., top]               # ceiling (or array edge)
    if ceiling is not None and ceiling + 1 < p.shape[-1]:
        q[..., ceiling + 1] -= up * p[..., ceiling]
    return q


def walk_law(up, down, t, L=None, start=0, ceiling=None):
    """Exact law of capacity along one line of descent after t generations
    of one birth each (the Wright-Fisher line). Returns a vector of length
    L (default: large enough that no mass reaches the edge)."""
    if L is None:
        L = (ceiling + 1) if ceiling is not None else start + t + 2
    p = np.zeros(L); p[start] = 1.0
    for _ in range(t):
        p = _step(p, up, down, ceiling)
    return p


def tail(p):
    """P(Y >= x) for every x."""
    return np.asarray(p)[::-1].cumsum()[::-1]


def tail_bound(N, k, up, down, t, w, x, ceiling=None, start=0):
    """Proved bound under the no-cost null with everyone starting at
    `start`: P(F(t; w, k) >= x) <= (N / k) P(Y_s >= x) for every s in the
    window; the smallest over the window is returned. N is the population
    size at that generation (census size: the bound needs no coalescent
    correction, but `up`, `down` must be per generation on a line of
    descent)."""
    if x <= 0:
        return 1.0
    best = 1.0
    L = (ceiling + 1) if ceiling is not None else start + t + 2
    p = np.zeros(L); p[start] = 1.0
    for s in range(t + 1):
        if s >= max(0, t - w):
            best = min(best, N / k * (p[x:].sum() if x < L else 0.0))
        p = _step(p, up, down, ceiling)
    return float(min(1.0, best))


def ceiling_check(N, k, up, down, t, w, ceiling, start=0):
    """Upper bound on the probability that the no-cost null frontier is at
    the ceiling at time t. If this is not small (say below 0.05) the null
    may already have reached the ceiling and no comparison of frontier
    heights at time t can reject; compare first-passage times instead, or
    read the frontier earlier."""
    return tail_bound(N, k, up, down, t, w, ceiling, ceiling=ceiling, start=start)


def p_floor_present(N, t, h=1.9):
    """Approximate probability, under the no-cost fixed-size null started
    at 0, that capacity 0 is still present at generation t (N the
    coalescent size, N mu at least about 9): erf(h sqrt(N / t) / sqrt 2)."""
    return math.erf(h * math.sqrt(N / t) / math.sqrt(2.0))

# ------------------------------------------------------- reference simulator

def simulate_null(N, up, down, T, R, cost=0.0, ceiling=None, start=0, ks=(1, 5),
                  rng=None, L=None):
    """R independent null populations for T generations (Wright-Fisher).

    N: an integer, or a sequence of length T + 1 giving the population size
    at each generation (N[0] individuals start at `start`).
    cost: parent chosen with weight exp(-cost * capacity); 0 is the no-cost
    null.
    L: number of capacity classes tracked. The default (T + 2, or
    ceiling + 1) is always enough; for long runs set it to a few times
    sqrt((up + down) * T) + sqrt(N * (up + down)) to save time. An error
    is raised if the population reaches the edge.
    Returns a dict: 'top' (len(ks), R, T+1), the k-th largest capacity at
    each generation; 'bot', the k-th smallest; 'mean' (R, T+1); 'final',
    the class counts (R, L) at T; 'N', the size history used.
    """
    rng = np.random.default_rng() if rng is None else rng
    Ns = np.full(T + 1, int(N), dtype=np.int64) if np.isscalar(N) else np.asarray(N, dtype=np.int64)
    if Ns.shape != (T + 1,):
        raise ValueError("N must be an integer or have length T + 1")
    if min(ks) < 1 or max(ks) > Ns.min():
        raise ValueError("every k must be between 1 and the smallest population size")
    if L is None:
        L = (ceiling + 1) if ceiling is not None else start + T + 2
    n = np.zeros((R, L), dtype=np.int64); n[:, start] = Ns[0]
    xs = np.arange(L, dtype=float)
    wgt = np.exp(-cost * xs) if cost != 0.0 else None
    top = np.zeros((len(ks), R, T + 1), dtype=np.int32)
    bot = np.zeros((len(ks), R, T + 1), dtype=np.int32)
    mean = np.zeros((R, T + 1))
    for t in range(T + 1):
        rc = np.cumsum(n[:, ::-1], axis=1); c = np.cumsum(n, axis=1)
        for i, k in enumerate(ks):
            top[i, :, t] = L - 1 - np.argmax(rc >= k, axis=1)
            bot[i, :, t] = np.argmax(c >= k, axis=1)
        mean[:, t] = n @ xs / Ns[t]
        if t == T:
            break
        p = n.astype(float)
        if wgt is not None:
            p *= wgt[None, :]
        p /= p.sum(1, keepdims=True)
        n = rng.multinomial(Ns[t + 1], _step(p, up, down, ceiling))
    if ceiling is None and n[:, -1].any():
        raise RuntimeError("population reached the edge of the array; increase L")
    return dict(top=top, bot=bot, mean=mean, final=n, N=Ns, ks=tuple(ks))

# ------------------------------------------------------------ shadow traits

class Shadows:
    """S neutral copies of capacity carried down the model's own lines of
    descent.

    Create it from the starting capacities. At every birth event call
    `inherit(parents)` with, for each individual alive afterwards, the
    index (among those alive before) of the individual it descends from
    (itself, if it merely survived), then `vary(rng, born)` with a mask of
    the individuals that were newly born, so that the model's variation
    rule is applied exactly where the model applies it. The model never
    reads the shadows.

    The default rule is one step up with probability `up`, down with
    `down`, suppressed below 0 and above `ceiling`. For any other rule
    pass `rule(values, rng) -> values`; it must be the rule the model
    applies to capacity itself.
    """

    def __init__(self, capacity, S=19, up=0.0, down=0.0, ceiling=None, rule=None):
        cap = np.asarray(capacity)
        self.values = np.repeat(cap[None, :], S, axis=0).copy()
        self.up, self.down, self.ceiling, self.rule = up, down, ceiling, rule

    def inherit(self, parents):
        self.values = self.values[:, np.asarray(parents)]

    def vary(self, rng, born=None):
        v = self.values
        if self.rule is not None:
            new = self.rule(v.copy(), rng)
        else:
            r = rng.random(v.shape)
            stepup = r < self.up
            stepdn = (r >= self.up) & (r < self.up + self.down) & (v >= 1)
            if self.ceiling is not None:
                stepup &= v < self.ceiling
            new = v + stepup - stepdn
        self.values = new if born is None else np.where(np.asarray(born)[None, :], new, v)


def shadow_rank(real, shadows):
    """Rank of the real statistic among itself and its S shadows, from 1
    (lowest) to S + 1 (above every shadow). Ties are broken against
    rejection: a shadow equal to the real value counts as above it."""
    return 1 + int(np.sum(np.asarray(shadows) < real))


def shadow_pvalue(real, shadows):
    """One-sided Monte Carlo p-value: (1 + number of shadows >= real) /
    (S + 1). With S = 19, the real value above all shadows gives 0.05."""
    s = np.asarray(shadows)
    return (1 + int(np.sum(s >= real))) / (s.size + 1)


def summed_rank_null(R, S):
    """Exact null law of the sum of R independent ranks, each uniform on
    1 .. S + 1. Returns (support, pmf)."""
    one = np.full(S + 1, 1.0 / (S + 1)); pmf = np.array([1.0])
    for _ in range(R):
        pmf = np.convolve(pmf, one)
    return np.arange(R, R * (S + 1) + 1), pmf


def summed_rank_pvalue(ranks, S):
    """P(sum of ranks >= observed) under the null, for R independent runs.
    Conservative when ties were broken against rejection."""
    ranks = np.asarray(ranks)
    support, pmf = summed_rank_null(ranks.size, S)
    return float(pmf[support >= ranks.sum()].sum())


def summed_rank_critical(R, S, alpha=0.05):
    """Smallest total c with P(sum of ranks >= c) <= alpha."""
    support, pmf = summed_rank_null(R, S)
    upper = pmf[::-1].cumsum()[::-1]
    return int(support[np.argmax(upper <= alpha)])

# ----------------------------------------------------------------- conventions

def generations(births, N):
    """Elapsed generations from a count of births and the (mean) population
    size over that span."""
    return births / N


def coalescent_size(N, offspring_variance=1.0):
    """Census size divided by the variance of offspring number per
    generation (1: Wright-Fisher; 2: Moran)."""
    return N / offspring_variance


def choose_window(p_survive=0.1, offspring_variance=1.0, t=None):
    """Window w in generations such that a single new variant with no
    advantage is still present after w generations with probability about
    p_survive (survival to generation tau is about 2 / (variance * tau)).
    Default 20 generations. If t is given the window is capped at t / 10."""
    w = int(math.ceil(2.0 / (offspring_variance * p_survive)))
    return w if t is None else max(1, min(w, t // 10))
