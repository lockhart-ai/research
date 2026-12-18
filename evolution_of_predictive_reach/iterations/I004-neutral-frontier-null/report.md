---
id: I004
date: 2026-12-18
question: Q4.1
scope: heredity-assumed
standard: explanation
models: []
seeds: [check1: 1001, check2: 1002, check2b: 5 and 21, check3: 1003, check4: 1004, check5: 1005, check5b: 1009, check6: 1006, check7: 1007, check8: 1008, check9: 1010, check10: 1011, lib tests: 101 to 107]
status: reviewed
verdict: pending
---

# Report: the neutral null for a moving frontier

Revised after the independent review (`review.md`), whose verdicts are
accepted. Every row of its objections table and the nine items under "Use
to the programme" are resolved below; the last section lists where.

The derivation is in `theory/I004-neutral-frontier-null.md` (assumptions
A1 to A8, results R1 to R10, sources). The statistic, the shadow test and
the reference simulator are in `lib/frontier_null.py`, with tests in
`lib/tests/test_frontier_null.py`. Every number below is printed by a
script in `checks/` into `checks/out/`, or by a reviewer's script in
`review/` where it says "reviewer". Each script names its seed and runs
in under four minutes on one core. Labels: **proved**, **derived** (under
a stated approximation), **simulated**, **published**.

Symbols. N: number of individuals. Capacity x = 0, 1, 2, ... . mu: the
chance that a birth changes capacity by one step up or down. t: time in
generations. c: cost per unit of capacity. s: return per unit of capacity
(zero in every null). w: persistence window in generations. k: occupancy
threshold. The **sustained maximum** F(t; w, k) is the largest capacity
held or exceeded by at least k individuals at every generation from
t - w to t. Y_t is the capacity along one line of descent with no
selection: a random walk with a floor at 0, whose exact law
`frontier_null.walk_law` computes.

Two conventions apply throughout. A **generation**, where generations
overlap or time is continuous, is the time in which the number of births
equals the population size. **N in every fixed-size formula is the
coalescent size**: the census size divided by the variance of the number
of offspring an individual leaves per generation (1 for the sampling
scheme used here, 2 when individuals are replaced one at a time).

## Result

### Against the ten predictions of `prereg.md`

| # | Prediction | Outcome | Status | Check |
| --- | --- | --- | --- | --- |
| 1 | Expected number at or above x equals population size times P(Y_t >= x); hence P(F >= x) <= (N / k) P(Y_{t-w} >= x) | Held. Largest deviation 2.3 standard errors over 88 levels; the bound not exceeded by more than three standard errors in 1,805 cells. Needs population size not to depend on capacity. Holds with overlapping generations, steps of any size and unequal rates (reviewer) | Proved | 1, 6; reviewer B, C |
| 2 | Without the floor: a cloud of variance mu (N - 1), centre diffusing at mu per generation, half-width of order sqrt(N mu) with no growing factor | Held. Mean half-width h = 1.76, 1.95, 1.97 times sqrt(N mu) at N = 100, 1,000, 10,000; s.d. 0.7 | Variance and centre proved; half-width simulated; picture published | 2, 2b |
| 3 | Fixed size, t much greater than N: mean of F is sqrt(2 mu t / pi) + a sqrt(N mu); leading term independent of N; coefficient of variation near 0.76 | **Held as an asymptotic statement; failed by the pre-registered criterion in some rows** (below) | Derived; constants simulated | 3; reviewer A |
| 4 | t much less than N: maximum near the level where the bound equals one | Held: within one step in the earliest rows, up to 15% below for t up to N / 10, 22% below at N / 3 | Bound proved; location simulated | 4 |
| 5 | Rare variation (N mu much less than 1): F follows the single fixed type, independent of N | Held: 4.43, 6.46, 9.97 against exact 4.40, 6.42, 9.28 (the third 1.5 standard errors high) | Derived | 3 |
| 6 | The window lowers F by about sqrt(mu w) | Held: coefficient 0.8 to 1.0 for N mu of 9 or more; 1.0 to 1.5 for N mu of 1 to 3 at k = 1 (reviewer); 0.64 to 0.78 at N mu = 0.09 | Derived in the Brownian limit (0.80); otherwise empirical | 3; reviewer A |
| 7 | Cost and no return: frontier stationary; geometric law when variation is rare; Poisson-like tail with mean (mu/2)/c when frequent | Stationarity held (shown for G much greater than 1; two time points for G much less than 1). Geometric law held. The Poisson form is **wrong for mu above about 2c**, where the law is an Airy profile, and **right for mu below c** (reviewer) | Derived; checked against an exact eigenvector and simulation | 5, 5b; reviewer F |
| 8 | Growing numbers: linear advance with a logarithmic correction; small head start | Formula held, with a constant of order one that depends on the case: within 0.1 step for two-offspring splitting, -0.3 to -0.7 and +0.3 to +0.4 with Poisson offspring. No head start in the one history run | Published; checked | 6; reviewer H |
| 9 | Growth law, mean and single-run position separate poorly; up-fraction, range and replicated position separate well; the minimum test fails | Growth law and minimum: as predicted. Range: no power (wrong). The mean: a rise is no evidence, but against a matched null the mean has the power of F (I had this wrong; reviewer) | Simulated | 7, 9; reviewer E |
| 10 | Position test needs t of about 6.2 mu / v^2; up-fraction about ten steps | Right order at N s = 1 (power 0.41 at 50 N where 62 N was predicted for 0.80); wrong at N s = 5 with rare variation (10 N against 2.5 N), where mu t is below 1 and the formula does not apply | Simulated | 7 |

**The pre-registered criterion for prediction 3.** The pre-registration
said the approximation would be reported as failed where the mean differs
from sqrt(2 mu t / pi) + a sqrt(N mu), at fixed a, by more than 10% of
the leading term. Applied with a = 1.9 to the nine rows of check 3 with
N mu >= 10: it fails in two.

| N | mu | t | simulated mean (s.e.) | formula | deviation as share of leading term |
| --- | --- | --- | --- | --- | --- |
| 1,000 | 0.1 | 10 N | 41.1 (1.6) | 44.2 | -12% |
| 1,000 | 0.01 | 30 N | 18.3 (0.8) | 19.8 | -11% |
| 300 | 0.03 | 5 N | 10.0 (0.3) | 11.1 | -20% (reviewer) |
| 300 | 0.03 | 10 N | 12.1 (0.3) | 13.3 | -16% (reviewer) |

The other seven rows of check 3 are 3 to 9% low. With a = 1.75 none of
the nine fails. So the formula with one constant fails its own criterion
for t up to about 10 N at small N, and holds with a constant that depends
on N, t / N and k / N. My first report said "held" without applying the
criterion.

### The null in each case

**(a) Fixed size, no cost, floor at 0.**

| Regime | Mean of F(t; w, k) | Spread | Tail | Scaling |
| --- | --- | --- | --- | --- |
| t < N / 10 | the level x with (N / k) P(Y_{t-w} >= x) = 1, or up to 15% below it | 0.5 to 3.5 steps | bounded by (N / k) P(Y_{t-w} >= x) (proved) | sqrt(mu t ln N) |
| t > 5 N, N mu >= 9 | E[Y_t] + h sqrt(N mu) - b sqrt(mu w); E[Y_t] = sqrt(2 mu t / pi) - 1/2 | at most sqrt(0.36 mu t + 0.5 N mu) | 95% point at most 1.96 sqrt(mu t) + h sqrt(N mu) - b sqrt(mu w) | sqrt(mu t), plus a term in sqrt(N mu) |
| N mu much less than 1, w >= 10 | E[Y_t] | 0.60 sqrt(mu t) | that of Y_t, exactly computable | sqrt(mu t); no dependence on N |

Constants and their ranges (simulated; mine at N of 30 to 10^6, the
reviewer's at N of 300 to 3,000): h = 1.6 to 1.9 for k = 1 once t is at
least 4 N and N mu at least 3 (1.75 is the middle; about 1.5 at t of N
to 2 N); 1.4 to 1.9 for k = 5; 0.8 to 1.2 for k = N / 10. b = 0.8 to
1.0 for N mu of 9 or more, 1.0 to 1.5 for N mu of 1 to 3. With h = 1.9
the mean formula is too high in 18 of 20 of the reviewer's rows, by up
to 6 steps; the spread and 95% formulas are too high by 5 to 20%. All of
these errors raise the critical value, which is the safe direction for a
test.

The N-dependent term matters for a long time: at t = 5 N it is larger
than the walk term, and the frontier is close to independent of N only
for t of about 100 N or more. For t below N it grows with ln N.

How long the simplest persist (derived from the formula above; simulated).
Capacity 0 is still present at time t with probability about
erf(1.34 sqrt(N / t)): 0.94 at t = N, 0.60 at 5 N, 0.33 at 20 N, 0.21 at
50 N. Check 3 gives 0.98, 0.57 to 0.69, 0.33 to 0.41 and 0.23; the
reviewer finds agreement within 0.08 for N mu of 9 or more and up to 0.2
more persistence for N mu of 1 to 3. The record high overstates the
frontier, by a factor near pi / 2 when mu t is much greater than 1 and
by 2 to 3 when variation is rare (reviewer).

**With a ceiling C on capacity** (proved for expectations; otherwise
simulated). Each line of descent tends to the uniform law on 0..C, so
the mean capacity tends to C / 2 for any N, in about 2 (C + 1)^2 /
(pi^2 mu) generations. The null frontier reaches the ceiling: for C =
12, N = 100, mu = 0.1 it is at the ceiling in 18% of runs at 5 N and 25
to 30% from 10 N on; for N = 10,000 in every run from 300 generations
on; for N = 100, mu = 0.001 in none before 100 N (check 10).
`frontier_null.ceiling_check` gives a proved upper bound on that
probability.

**(b) Fixed size, cost and no return.** The frontier does not move. Two
numbers decide the law: G = N^3 mu c^2 and l = (mu / (2c))^(1/3).

- G much greater than 1 and l of about 1 or more (mu of about 2c or
  more): class frequencies follow Ai((x + 1/2) / l - 1.0188); mean
  capacity 1.019 l - 1/2; the instantaneous maximum is within 1.5 steps
  of the largest x with N P(>= x) >= 1 (s.d. 0.6 to 1.8 steps). The
  level grows as (ln N)^(2/3) for N up to about 10^7, the range checked;
  beyond that the exact tail is heavier than the Airy form (low by 1
  step at N = 10^6 to 10^15, by 2 at 10^30; reviewer).
- G much greater than 1 and mu less than c: almost everyone is at 0 and
  the law is Poisson with mean (mu / 2) / c (reviewer; exact mean 0.048
  against 0.050 at mu = 0.001, c = 0.01).
- G much less than 1: the mean capacity is exponential (geometric when
  N mu is small, ratio exp(-2 (N - 1) c), equal to exact fixation
  probabilities to four figures) with mean 1 / (2 N c); the frontier
  adds the cloud half-width. At N c = 0.1 and N mu = 0.09 the simulated
  mean was 4.06 against 4.69, unexplained (finite N mu or noise).

G is the cube of the scaled population size used in the literature on
fitness waves, not a new number.

**(c) Growing numbers.** While numbers multiply by m each generation the
maximum is v t - (3 / (2 theta*)) ln t plus a constant of order one,
with v = min over theta of (ln m + ln(1 - mu + mu cosh theta)) / theta.
It is linear in time and logarithmic in births. After numbers stop at a
ceiling the frontier was that of case (a) with no memory of the growth
phase, in the one history run.

### What the nulls do and do not exclude

**Withdrawn.** My first report said that "the frontier moves while the
simplest persist" lies outside all three nulls, and drew an inference
for P16. That was wrong. The no-cost null (a) produces exactly that
pattern for a long time: the share of null runs in which F (w = 10,
k = 5) is at least 3 while at least five individuals sit at capacity 0
throughout the window is **0.90 at t = N, 0.53 at 5 N, 0.36 at 10 N and
0.17 at 50 N** (reviewer, N = 200, N mu = 10), and 0.75 to 0.97, 0.45 to
0.57 and 0.13 in check 3. The governing probability is that capacity 0
is still present, about **erf(1.34 sqrt(N / t))**, which is P(|Normal(0,
mu t)| < 1.9 sqrt(N mu)): the cloud has not yet wandered off the floor.
Variation biased downward gives a stationary version of the pattern with
no advantage at all (reviewer). Nothing can be said about P16 until its
N, mu, step rule and run length are known and a test is run on it.

### Which statistics separate a driven frontier from the null

**A rise alone is not evidence, for any statistic.** Under the null the
mean rises (exactly as E[Y_t]), the frontier rises, the minimum rises
and the record high rises fastest. K07 says this of the mean; it is
equally true of the frontier. What separates is a comparison with a
matched null, and there the mean is as good as the frontier when every
individual is driven.

One run, N = 100, 5% one-sided. "Uniform drive": every parent chosen
with weight exp(s x).

| Comparison | Under the null | Uniform drive, N s = 1 | Uniform drive, N s = 5 | Verdict |
| --- | --- | --- | --- | --- |
| F ranked against 19 shadows on the same lines of descent | size at most 0.05 (proved); observed 0.00 to 0.055, and 0.037 to 0.050 in the reviewer's 3,000 runs per case | 0.16, 0.21 at 10 N, 20 N (N mu = 0.1); 0.92 to 0.95 at 5 N (N mu = 10) | 0.81, 0.95 at 10 N, 20 N (N mu = 0.1); 1.00 (N mu = 10) | separates |
| F against the simulated null (a) | 0.05 by construction | 0.11, 0.36, 0.41 at 10, 20, 50 N (N mu = 0.1); 1.00 (N mu = 10) | 0.81 at 10 N, 1.00 from 20 N | separates |
| F against the cost-matched null (b), N c = 1, net advantage 1 / N | 0.05 | 0.33, 0.68, 0.95 at 10, 20, 50 N (N mu = 0.1) | not run | separates, and better than (a) when there is a cost |
| Mean ranked against its shadows, or against a simulated null | as for F | 0.20, 0.26, 0.59 at N mu = 0.1 (reviewer), F 0.11, 0.18, 0.55 | 0.20, 0.57, 0.82, 0.98 at N, 5, 10, 20 N (check 9), F 0.07, 0.44, 0.76, 0.97 | separates as well as F under uniform drive |
| Fraction of upward steps on a line of descent drawn at random | each counted step a fair coin (proved); binomial reference conservative, size 0.001 to 0.045 (reviewer), 0.00 to 0.05 here; up-fraction 0.05 to 0.32 under (b) | 0.31 at 50 N (N mu = 0.1); 1.00 (N mu = 10) | 0.84 at 20 N (N mu = 0.1) | separates once the line has five or more steps |
| The same on the line of the frontier holder | up-fraction 0.51 to 0.75; rejects in 8 to 11% of null runs at N mu = 10 | | | biased, do not use |
| Growth exponent of F | median 0.4, 95% point 1.1 to 1.25 | 0.01 to 0.30 | 0.00 to 0.33 | does not separate |
| Sustained minimum above 0 (McShea's minimum test) | true in 58 to 89% of null runs at 50 N; 99 to 100% with upward-biased variation | | | false positives |
| Range, skewness of one population | range 3.2 to 3.6 sqrt(N mu); skewness s.d. 0.69 | range up to 0.22 (reviewer), skewness 0.00 to 0.05 | the same | does not separate |
| Raw value or raw rise of the mean, the frontier or the record high | all rise | | | not evidence |

**Why the frontier, and power when only a minority climbs** (check 9).
The frontier is the object of leaf 4.1, and it responds when only a
minority climbs. Alternative: a tenth of births are into a contested
niche where the parent is chosen with weight exp(s x); all other births
choose the parent with weight exp(-c x), N c = 5. With s = 0.5 per unit
and N mu = 10, about half the population stays at capacity 0 while F
reaches 13, 68, 125 and 273 at t = N, 5 N, 10 N, 20 N.

| Statistic | against shadows | against simulated null (a) | against cost-matched null (b) |
| --- | --- | --- | --- |
| F | 0.89, 0.80, 0.71, 0.78 | 0.94, 0.80, 0.71, 0.78 | 0.99, 0.92, 0.90, 0.91 |
| mean | 0.24, 0.19, 0.42, 0.72 | 0.29, 0.06, 0.32, 0.79 | 1.00, 1.00, 1.00, 1.00 |

So when a minority climbs, the frontier detects it against shadows or
null (a) well before the mean does; against the cost-matched null both
work. Limits of this result: with a weaker preference in the niche
(s = 0.2) F reaches only 11 by 20 N and is detected in at most 7% of
runs against shadows and 45% against null (b); with s = 0.05, which
sufficed under uniform drive, nothing climbs and nothing is detected;
with rare variation (N mu = 0.1, s = 0.5) power at 20 N is 0.34 against
shadows and 0.87 against null (b). It is one construction with one share
and one cost.

**Under a ceiling** (check 10; ceiling 12, N = 100, uniform drive). With
N mu = 10 the height of F above all shadows has power 0.92 at t = N for
N s = 5, then 0.69 at 2 N, 0.04 at 5 N and 0.00 from 10 N on, because the
shadows reach the ceiling too. Ranking the time at which F first reaches
the ceiling (earlier than every shadow) keeps the power: 0.99 for N s =
5, 0.49 for N s = 1, 0.04 under the null. With N mu = 0.1 nothing is
near the ceiling within 20 N and the height test works as before.

McShea's three tests for a sustained maximum: the minimum test belongs
to populations that diversify without replacement and misfires in a
population of limited size; the ancestor and descendant test becomes the
up-fraction on a line of descent chosen without regard to capacity; the
subclade test, which is on subclades drawn from the tail, I mapped to
the skewness of a population clear of the floor (my interpretation),
which one population cannot estimate.

## Ablation

The nulls are the ablations. Null (a) removes the return and the cost;
null (b) removes only the return, which is leaf 6.4's comparison. They
differ greatly: at N = 1,000, mu = 0.1, c = 0.01 the frontier under (b)
stays near 7 while under (a) it reaches 37 by t = 5 N and keeps rising.

## Deviations

- The session's server restarted about 12 minutes in. Nothing was lost;
  the pre-registration was already committed and pushed.
- Added after the pre-registration and before the review: check 5b, check
  8 (the shadow test), the frontier-holder line in check 7, and a second
  seed in check 2b (the first put the settled variance 2 to 4 standard
  errors below a value labelled proved; the larger second run and a
  cross-check agree with the proof; both are reported).
- **Poisson offspring was pre-registered for case (c) and not run in the
  first pass.** It is now in check 6 (part iv).
- Added after the review: check 9 (minority alternative; mean against
  frontier), check 10 (ceiling), parts (v) and (vi) of check 3 (the
  pre-registered criterion; persistence of capacity 0), and
  `lib/frontier_null.py` with its tests. In check 9 only s = 0.05 was
  planned; it produced no climbing minority, so s = 0.2 and 0.5 were
  added, and all three are reported.
- The pre-registered criterion for prediction 3 was not applied in the
  first report. It is applied above.
- Prediction 7's Poisson form was wrong for the cases run and is
  replaced there (R8); it is right for mu below c.
- Power was simulated at N = 100 only, with w = 10 and k = 5. The
  reviewer found the same power at N = 30 and 300 with N mu, N s and
  t / N held.
- The share-of-window variant of the frontier was defined and not
  computed. Acceleration (K08) was not simulated.
- Scripts were run from the shell in the worktree. Web tools were used
  before the first report, not between the coordinator's suspension and
  the review, and once after the review (one paper, listed in the theory
  note).

## Candidate principle

No principle is claimed. The finding stated without the model: in a
population of limited size whose members vary without bias above a
floor, the greatest sustained capacity rises with no advantage at all.
Early it grows as the square root of variation times time times the
logarithm of population size; late, as the square root of variation
times time, with an added term in the square root of population size
that is negligible only after about a hundred coalescence times. For one
to several coalescence times the simplest forms are usually still
present while it rises. With a cost and no return it stands still, at a level set by
the cube root of variation over cost when selection dominates and
variation is at least about twice the cost, and by the inverse of
population size times cost when drift dominates. A rising frontier,
with or without persisting simple forms, is therefore evidence that
capacity matters only against a comparison that shares its lines of
descent or its costs.

## Attempted derivation

`theory/I004-neutral-frontier-null.md`. It breaks at: the law of the
cloud's half-width and of the window loss at finite N (measured; they
depend on N, t / N and k / N); the interval N / 3 < t < 5 N (bound and
simulation only); fluctuations of the frontier under cost and under a
ceiling (simulated only); the minority alternative (simulated only).

## Relation to what was already known

How each entry the brief listed constrained the work.

- `knowledge/Q4.1.md`, Roberts 2013: taken as given and reproduced as
  case (c). R1 and check 6 make its warning precise: the linear advance
  needs exponential growth in numbers, and matching births does not match
  the null.
- McShea 1994 (abstract only): its three tests are restated above. Its
  setting is case (c); this is why the minimum test fails here.
- X01: confirmed and extended. Under the null the exponent is 1/2 at
  long times, close to 1/2 early, 1 with exponential growth or
  upward-biased variation, 0 with a cost; per run it has no power.
- K07: a rise in the mean is not evidence, and the same holds for the
  frontier. The selection term of K07 gives the downward drift c N mu
  used in R9.
- K08: not treated beyond the exponent.
- K20, P16: the test is specified for them and not applied; their N, mu
  and step rule were not extracted. No inference about P16 is drawn (see
  "Withdrawn").
- P15: its ablation (0 of 8 runs against 16 of 16) is route B below; the
  outcome is all or none (exact probability under exchangeability 1 in
  735,471). Whether the two arms had the same population size and number
  of births is not known to me, and route B needs it (below). The
  reservations recorded against P15 stand. Its classes run from 0 to 12
  bits, so the ceiling matters there.
- P03: concerns which types persist. Under null (a) the simplest are
  still present at time t with probability about erf(1.34 sqrt(N / t));
  under (b) and (c) they persist.
- Leaf 6.4: route B is its decisive test but does not hold population
  history fixed when capacity changes the environment; route A does.
- N002 and D017: the procedure is run separately on each of the three
  reported quantities, with the multiplicity rule below.

Restated from the literature (reading levels in the theory note, section
9): the many-to-one identity; the neutral cloud, its variance and its
wandering centre (the genetics sources, and Lawson and Jensen, who treat
the overlapping-generations version on the integers); the neutral rate
of substitution and the ratio of fixation probabilities; the speed and
logarithmic correction of a branching random walk; shorter lines of
descent under selection; the scaled population size of the fitness-wave
literature; the passive trend against a boundary and McShea's tests; the
neutral shadow; gene dropping; Monte Carlo tests.

Still from memory, not checked against the source, and needing
verification: Moran 1975; Kimura 1962; Kimura 1968; Haigh 1978; Brunet
and Derrida 1997; Desai and Fisher 2007; Lévy's identity; Dawson and
Hochberg 1982; Barnard 1963; Stanley 1973 and Gould on the passive rise
of a maximum; the many-to-one formula and the Airy solution for a linear
potential with a wall (no named source). Kingman 1976, Ohta and Kimura
1973 and Aïdékon 2013 were confirmed by the reviewer by title only.
Hammersley 1974, Kingman 1975, Biggins 1976, Bramson 1978 and Hu and Shi
2009 are known only through the credits in Addario-Berry and Reed 2009,
which the reviewer read through a tool's account. No paper was read in
the original by me or by the reviewer.

## Novelty

After my eight searches and the reviewer's, which together are not a
survey:

1. **New in this form:** the sustained maximum under a persistence
   window as a statistic with a stated null (one line's walk, a cloud
   term, a window term, a proved tail bound), for a population with a
   floor. The neutral cloud and its wandering centre are not new (the
   genetics literature; Lawson and Jensen). The floor, the sustained
   maximum and the window were not found there or in two papers on
   fixed-size particle systems the reviewer read. The passive rise of a
   maximum away from a lower wall is an old idea in palaeobiology.
2. **Assembled, not new in its parts:** the cost-and-no-return null. The
   Airy profile is the textbook solution for a linear potential with a
   wall; G is the fitness-wave literature's control parameter cubed. The
   stationary case as a null was not found in a source.
3. **A known method applied to a new statistic:** the shadow rank test.
   It is gene dropping combined with a Monte Carlo rank test; exact size
   is the standard property of such tests. Its application to a
   sustained maximum, and the first-passage form under a ceiling, are
   the new part.
4. **Not found in a source, plausible as new:** that McShea's minimum
   test gives false positives in a population of limited size; that the
   up-fraction is biased on the frontier holder's line; that the no-cost
   null shows "frontier up, simplest still present" with probability
   about erf(1.34 sqrt(N / t)).

## Test procedure

For a later iteration that has a model with heritable capacity and a
claimed moving frontier. It can be followed from this section alone.
Code: `lib/frontier_null.py` (imported below as `fn`).

### 0. What is being tested, and what a rejection means

- Route A tests the null **"capacity affects nothing"**: not who
  reproduces, not when, not how many are born.
- A rejection shows that **capacity affects the genealogy**. It does not
  show that capacity gives its bearer an advantage, and it does not show
  that an advantage comes from forecasting. Only route B removes
  forecasting.
- A rise of the frontier, of the mean or of the record high is not
  evidence by itself. Only the comparisons below are.

### 1. Fix in the pre-registration

1. **The quantity.** One of the three of proposal N002: what a subsystem
   holds; what it holds together with its record; capability on a common
   task. A shadow can be defined only for a quantity that is a heritable
   trait with its own variation rule. For a quantity derived from the
   heritable state, for a record held in the environment, and for
   capability scored on a task, there is no shadow and only route B
   applies.
2. **Time unit.** One generation is the time in which the number of
   births equals the population size (`fn.generations(births, N)`).
3. **The window w.** A single new variant with no advantage is still
   present after tau generations with probability about 2 / (V tau), V
   the variance of offspring number per generation. Choose the
   probability p that such a variant outlasts the window and set w =
   2 / (V p): `fn.choose_window(p)`. Default p = 0.1, giving **w = 20
   generations** (10 if individuals are replaced one at a time). Cap w
   at t / 10. The checks here used w = 10.
4. **The occupancy k.** At least 2, so that one variant cannot set the
   frontier; default **k = 5**. Routes A and B are valid for any k; the
   constants quoted for route C were measured for k of 1 to 5 and for
   k = N / 10.
5. **The read time t,** or a short list of times.
6. **The level and the multiplicity.** Overall level 5%, one-sided. If m
   comparisons are made (quantities times read times), each is tested at
   0.05 / m. For one run with S shadows the smallest attainable level is
   1 / (S + 1), so use **S = 20 m - 1** shadows: 19 for one comparison,
   59 for the three quantities at one time. Alternatively name one
   primary quantity and time and report the others as description. A
   rejection for one quantity says nothing about the other two.
7. **The ceiling, if capacity has one.** State it and apply step 4 of
   route A.

### 2. The statistic

F(t; w, k): at each generation in [t - w, t] take the k-th largest value
in the population; F is the smallest of these.
`fn.sustained_max(snapshots, w, k)`, with `snapshots[g]` the capacities
of everyone alive at generation g. Report the median and mean beside it.

### 3. Route A: shadow traits (preferred)

1. Give each individual S extra numbers, equal at the start to its
   capacity. At each birth the offspring copies its parent's shadows and
   then applies to each, independently, the model's own variation rule
   for capacity: same probabilities, same floor, same ceiling, applied
   at the same moments. The model never reads them.
   `fn.Shadows(capacity, S, up, down, ceiling)` with `.inherit(parents)`
   and `.vary(rng, born)` does this; pass `rule=` for any other
   variation rule. If the model cannot be changed, log every birth
   (time, parent, offspring) and replay.
2. At time t compute F for capacity and for each shadow.
3. **One run:** reject if F for capacity exceeds every shadow
   (`fn.shadow_rank(F, shadows) == S + 1`; ties count against
   rejection). This rule kept its size in every case tried, including
   one where capacity changed everyone's turnover.
4. **Ceiling.** Compute `fn.ceiling_check(N, k, up, down, t, w, C)`. If
   it is 0.05 or more, or if any shadow's F is at the ceiling, heights
   cannot be compared at t. Either read F earlier, or rank the first
   time at which F reaches the ceiling or a level fixed in advance
   (`fn.first_passage`), rejecting if capacity is strictly earlier than
   every shadow.
5. **Several independent runs.** Report the number of runs rejected by
   rule 3; under the null it is at most Binomial(R, 1 / (S + 1)). A
   summed-rank rule is also available: add the ranks over the R runs and
   reject if the total reaches the critical value
   (`fn.summed_rank_critical(R, S)`, `fn.summed_rank_pvalue`):

   | Runs R (S = 19) | 1 | 2 | 4 | 8 | 16 | 32 |
   | --- | --- | --- | --- | --- | --- | --- |
   | Total needed at 5% | 20 | 36 | 62 | 112 | 207 | 391 |
   | Null mean | 10.5 | 21 | 42 | 84 | 168 | 336 |

   **Warning on summed ranks.** They detect small consistent shifts, and
   such shifts arise with no advantage to any bearer when capacity
   changes the whole population's size or rate of turnover (a shift of
   about one rank per run, enough to reject by about 150 runs;
   reviewer). Use the summed-rank rule only when capacity cannot affect
   population-wide turnover, and always report the mean rank beside the
   count of single-run rejections. A significant sum with few
   single-run rejections is a sign of this effect, not of advantage.
6. Any statistic may be ranked against its shadows in the same way: the
   mean, the median, a first-passage time. The warning against the
   growth exponent, the minimum, the range and the record high applies
   to their raw values, not to their shadow ranks.

Route A matches population size, its history, structure and any
selection on other traits exactly. A cost of capacity makes it
conservative, because the shadows carry no cost.

### 4. Route B: ablation (leaf 6.4)

1. Run the model R times as is and R times with the return to capacity
   removed and everything else kept: supply, costs, variation, starting
   state, duration. R of at least 8 each.
2. Compute F at t in each run.
3. Reject if the real runs exceed the ablated runs by a one-sided
   rank-sum test at the level of step 1.6.
4. **Report for each arm the population size over time and the number
   of births.** Removing the return can change both, and a larger or
   faster population has a higher null frontier, so the arms may differ
   for that reason alone. Where they differ, apply route A within each
   arm and report both.

### 5. Route C: reference null (when the model cannot be rerun)

1. Map the model: generations as in 1.2; N as the **coalescent size**,
   `fn.coalescent_size(census N, V)`; `up`, `down` per birth; cost c if
   the comparison is cost and no return; the ceiling if any.
2. Simulate: `fn.simulate_null(N, up, down, T, R, cost, ceiling)` with
   at least 200 replicates. N may be a list giving the population size
   at every generation.
3. Reject if the observed F exceeds the 95% point (or the level of
   1.6).
4. **Direction of error.** If offspring numbers vary more than assumed,
   the true null frontier is lower and the test is conservative. If
   they vary less, or if individuals persist and vary in place without
   being replaced, the true null frontier is higher (up to the level of
   independent lines, about sqrt(2 mu t ln N), at all times) and this
   route rejects too often. When in doubt use the bound of step 5 or
   routes A and B.
5. A screen that needs no simulation and is valid in all these cases:
   reject if `fn.tail_bound(N, k, up, down, t, w, F)` is below the
   level, with N the census size and `up`, `down` those of a line of
   descent in the model's own scheme. It is very conservative.

### 6. Supplement: direction of steps

On the line of descent of one individual drawn at random at time t,
count upward and downward steps taken from capacity 1 or more. Reject if
the upward count is in the top 5% of Binomial(n, 1/2). The reference is
conservative (size 0.001 to 0.045). Never draw the line from the
frontier.

### 7. What the test cannot detect, and what a rejection does not show

- A frontier whose speed v satisfies v sqrt(t / mu) below about 2 in one
  run (below 2 / sqrt(R) with R runs). With rare variation that is
  N s sqrt(mu t) below about 2.5.
- Under route A, or C with null (a), a return that only offsets a cost.
  Use route B or `cost = c`.
- **An effect of capacity on the whole population's size or turnover.**
  If turnover speeds up with capacity, capacity ranks lower among its
  shadows and a real advantage can be hidden; if it slows, capacity
  ranks higher with no advantage to any bearer (reviewer).
- **A frontier at a ceiling**, once the null has reached it (route A,
  step 4).
- **A weak advantage confined to a minority.** Detected in 71 to 89% of
  runs when the preference inside the niche was strong and variation
  frequent, in at most 7% (45% against the cost-matched null) when it
  was moderate, and not at all when it was weak (check 9). An advantage
  that depends on what others hold was not otherwise examined.
- Why capacity matters. No route but B removes forecasting.
- Anything about predictive information or reach from a test on
  capacity (section 4 of the programme; N002).
- Variation that is itself biased or evolving, unless the shadow uses
  the same rule. Upward-biased variation alone makes frontier and
  minimum rise linearly with no advantage; the shadows rise with them.

## What it does not show

- Nothing about any model of the programme: no test was applied, and
  nothing is inferred about P16.
- Scope is heredity assumed; asexual; one well-mixed population. Steps
  of one unit with equal rates and discrete generations in my checks;
  other step sizes, unequal rates and overlapping generations in the
  reviewer's.
- The constants (h, b, the offsets under cost) are simulated, with the
  ranges given, and depend on N, t / N and k / N.
- The Airy regime needs mu of about 2c or more and was checked to N =
  10^7.
- Power figures are for N = 100 (30 and 300 by the reviewer), two
  constructed alternatives, one choice of w and k.
- Values set by hand: listed in the pre-registration; the minority
  alternative's share (0.1), cost (N c = 5) and strengths; the ceiling
  (12).
- The literature search was short and no source was read in the
  original.

## Suggested next question

Does the partner model's frontier (P15, P16) reach each class earlier
than its own shadows, and earlier than in its ablated runs, at the
supply values where 5 and 12 bits were sustained? Its classes stop at 12
bits, so the first-passage form of route A is the one to pre-register,
after `ceiling_check` with that model's N, variation rule and run
length; and its population size and births must be reported per arm. A
smaller theoretical step: derive the law of the cloud's half-width from
the walk on the coalescent tree, which would replace the measured
constants and their ranges.

## Response to review

Nothing in the review is disputed. Two of its findings were rechecked
independently and agree: the persistence of capacity 0 and the frequency
of "frontier up, simplest present" under the null (check 3, part vi),
for which the report now also gives the one-line derivation of the
reviewer's erf formula; and the constant in the growing-population
formula (check 6, part iv: -0.3, -0.7, +0.3 to +0.4 with Poisson
offspring, the middle value slightly outside the reviewer's range of
-0.5 to +0.4 because the case differs).

Where each objection is resolved.

| Objection | Resolved in |
| --- | --- |
| "Frontier moves while the simplest persist" outside all nulls | Withdrawn: "What the nulls do and do not exclude"; theory 4.5 |
| "The mean does not separate" | "Which statistics separate", first paragraph and table; check 9; theory 7.1, 7.5 |
| What a rejection shows; summed ranks | Test procedure 0, 3.5, 7; theory 7.3 |
| Ceiling on capacity | "With a ceiling"; check 10; procedure 1.7, 3.4; `ceiling_check`, `first_passage`; theory 4.6, 7.6 |
| Airy regime, (ln N)^(2/3) | Case (b); theory 5, 5.1 |
| Fixed-size constants; meaning of N | Constants paragraph; conventions; theory 1, 3, 4.1, 4.4 |
| Pre-registered 10% criterion | Table under the predictions; check 3 part v; theory 4.1 |
| Route C: history of N, unsafe direction, code in `lib/` | `fn.simulate_null`; procedure 5; `lib/frontier_null.py`, `lib/tests/` |
| Route B and population history | Procedure 4.4 |
| Poisson offspring; "no fitted constant" | Deviations; check 6 part iv; prediction 8; theory 6 |
| Up-fraction exactness | Table; procedure 6; theory 7.2 |
| Report figures (bound, third time point, 4.06 against 4.69, range power) | Predictions 1 and 5; case (b); statistics table |
| R1 conditions and Moran form | Prediction 1; theory 2 |
| Citations (Lawson and Jensen, gene dropping, scaled population size) | Relation to what was already known; Novelty; theory 9 |
| Unverified citations | Listed under "Relation to what was already known" and in theory 9 |
| Use to the programme, items 1 to 9 | 1: `lib/`; 2, 3: procedure 1.2, 1.3; 4: procedure 3.5; 5: procedure 5.1, 5.4; 6: procedure 1.7, 3.4; 7: procedure 1.6; 8: procedure 3.6; 9: check 9 |
