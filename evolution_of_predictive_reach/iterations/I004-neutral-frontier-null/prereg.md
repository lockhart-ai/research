---
id: I004
date: 2026-12-18
question: Q4.1
scope: heredity-assumed
standard: explanation
models: []
seeds: []
status: preregistered
verdict: pending
---

# Pre-registration: the neutral null for a moving frontier

Committed before any calculation or simulation of this iteration. This is a
derivation with numerical checks, so the template's headings are kept and
read as follows: "System" is the family of null models, "Observation" the
statistics, "Prediction" the scalings expected before any number is
computed, "Ablation" the comparison each null stands for.

What was done before this file: the brief, `knowledge/Q4.1.md`, the ledger
entries the brief lists and the two literature notes (McShea 1994, Roberts
2013) were read; eight web searches and fetches were made (listed in the
report). No formula was evaluated and no script was run. The expectations
below come from reasoning about known results and are therefore real tests
of that reasoning.

## System

A population of individuals, each with a heritable non-negative integer
**capacity** x. Nothing in the model computes prediction; capacity is a
label that may carry a cost. Reproduction, heredity and variation are
assumed (scope: heredity assumed). Three cases.

- **Case (a), fixed size, no cost.** Discrete generations, N individuals.
  Each offspring picks a parent uniformly at random and inherits its
  capacity. With probability mu (the variation rate per birth) the capacity
  then changes by one step, up or down with equal probability; a step down
  from 0 is suppressed (reflecting lower bound at the simplest viable
  form). All start at 0.
- **Case (b), fixed size, cost and no return.** As (a), but a parent of
  capacity x is chosen with weight exp(-c x), where c is the cost per unit
  of capacity per generation. Capacity brings cost and nothing else. This
  is the comparison for an ablation of forecasting.
- **Case (c), growing population.** Each individual leaves a random number
  of offspring with mean m > 1 (binary splitting and Poisson offspring),
  same variation; and the same followed by a ceiling K on numbers, after
  which the dynamics are those of (a).

For the power calculation only, a **driven** alternative: weight
exp((s - c) x), with s the return per unit of capacity.

Parameters varied: mu, N, time t (generations), c, m, K, the persistence
window w and occupancy threshold k (below).

## Observation

- Subsystem and environment: not applicable (individuals are given).
- Future to be predicted: none; the object is the null distribution of a
  capacity statistic.
- **Statistics, fixed here.**
  - Instantaneous maximum M(t): the greatest capacity present at t.
  - k-th largest capacity M_k(t).
  - **Sustained maximum** F(t; w, k): the largest x such that at least k
    individuals have capacity >= x at every generation in [t - w, t].
    Equivalently the minimum of M_k over the window. This is the frontier
    of leaf 4.1 with persistence window w and occupancy k fixed in
    advance. A variant with a share q < 1 of the window (the archive's
    "H90" convention) is the (1 - q) quantile of M_k over the window.
  - Record high R(t): the maximum of M over [0, t], for contrast only.
  - Minimum, median, range (F minus the sustained minimum), skewness.
  - Along lines of descent: the counts of up and down steps on the common
    ancestral line (steps that became fixed), away from the lower bound.
- Time over which a gain must persist: w, in generations; main values
  w in {0, 10, 100, N}, k in {1, 5}.
- Estimator test cases: each formula is checked against an exact
  computation or a direct simulation in
  `iterations/I004-neutral-frontier-null/checks/`.

## Prediction

Stated before computing anything. "Proved" means I expect an exact
argument; "approx." an approximation whose error the checks will size.

1. (Expected proved.) In cases (a) and (c) the expected number of
   individuals with capacity >= x at time t equals the expected population
   size times the probability that one reflected lazy random walk, run for
   t steps, is >= x. Hence P(F(t; w, k) >= x) <= (N / k) P(Y_{t-w} >= x):
   an upper bound on the tail that needs no approximation.
2. (Approx., from the literature on neutral stepwise mutation in a finite
   population.) Without the lower bound the population is a coherent cloud
   whose internal variance settles near mu (N - 1) and whose centre
   performs a random walk with variance mu t. Its half-width (maximum
   minus mean) is a random multiple of sqrt(N mu) of order one, with no
   growing logarithmic factor in N.
3. (Approx.) Case (a), t much greater than N: the sustained maximum is
   distributed as |Normal(0, mu t)| plus a cloud term of order
   sqrt(N mu): mean about sqrt(2 mu t / pi) + a sqrt(N mu), standard
   deviation about 0.60 sqrt(mu t), tail Gaussian in x / sqrt(mu t). The
   leading term does not depend on N. The coefficient of variation is
   about 0.76, so a single run is a weak test.
4. (Approx.) Case (a), t much less than N: the maximum sits near the level
   at which the bound in 1 equals one, growing about as
   sqrt(2 mu t ln(N / t)) where steps are frequent.
5. (Approx.) When N mu is much less than 1 and w exceeds the lifetime of a
   doomed mutant (a few generations to order ln N), the sustained maximum
   follows the single fixed type: a reflected walk taking steps at rate mu
   per generation, independent of N. The instantaneous maximum is higher
   by the transient mutants; this is what the persistence criterion
   removes.
6. (Expectation, to be measured.) The deficit E[M - F(w)] grows with w
   roughly as sqrt(mu w) for 1/mu << w << N. If it does not, the measured
   law is reported instead.
7. (Approx.) Case (b): the frontier is stationary: its distribution stops
   changing with t. For N mu << 1 the fixed type has a geometric
   stationary law with ratio exp(-2 (N - 1) c), so the frontier is of
   order 1 / (2 N c) when N c << 1 and near 0 when N c >> 1. For
   N mu >> 1 the tail of the population is Poisson-like with mean about
   (mu / 2) / c and the frontier sits where N times the tail equals one,
   growing only about as ln N / ln ln N.
8. (From the literature.) Case (c): while numbers grow exponentially the
   maximum advances linearly, at the speed given by the standard
   branching-random-walk formula, with a logarithmic correction; in terms
   of births the advance is logarithmic. After the ceiling K it reverts to
   case (a). The head start from the growth phase is small beside the
   later cloud width when K mu is large.
9. Statistics. Expected not to separate driven from null: the growth law;
   acceleration; the mean; frontier position from one run unless the
   advance is several times sqrt(mu t). Expected to separate: the fraction
   of upward steps among fixed steps away from the bound (null 1/2 in (a),
   below 1/2 in (b)); the range against the cloud width (null stationary
   in t for a single competing population); frontier position across
   replicate runs against the simulated null. McShea's minimum test is
   expected to fail as stated in a fixed-size population: under the null
   the minimum rises once the cloud has wandered off the bound.
10. Power. For return s per unit capacity with N s in {1, 5}, the
    position test at 5% one-sided and 80% power is expected to need
    t of about 6.2 mu / v^2 generations in one run, v the driven speed
    (about N mu s when N mu << 1), and the up-fraction test about 10 fixed
    steps at N s = 1.

## Ablation

The null models are themselves the ablation of leaf 6.4: (a) removes both
the return and the cost of capacity; (b) removes only the return. No model
of the programme is run here.

## What would count against

- Prediction 1 failing in simulation beyond Monte Carlo error would mean
  the argument is wrong; it would then be withdrawn, not patched.
- If the cloud half-width grows with N faster than sqrt(N mu) by more than
  a slowly varying factor, prediction 2 and the N-independence in 3 fail.
- If the mean of F at t >> N differs from sqrt(2 mu t / pi) + a sqrt(N mu)
  by more than 10% of the leading term across mu and N at fixed a, the
  approximation is reported as failed for that range.
- If in case (b) the frontier keeps rising with t at fixed parameters,
  prediction 7 is wrong.
- If the null distributions overlap the driven ones so that no statistic
  reaches 80% power at N s = 5 within 100 N generations, the report says
  the test is not usable at that effect size.
- If a published source already gives the sustained maximum under a
  persistence window for these cases, the report says so and claims only
  the procedure.

## Check on built-in answers

Nothing here refers to prediction. Values set by hand: the step size (one
unit), symmetric steps, the Wright-Fisher update, exponential cost, and
the grids N in {100, 1000, 10000 where affordable}, mu in {0.001, 0.01,
0.1, 0.5}, c in {0.0001 to 0.1}. They are chosen to span N mu and N c
from much less than to much greater than one, the two combinations
expected to organise the results. The window and occupancy are fixed
above before any run.
