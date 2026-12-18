---
id: I004
date: 2026-12-18
question: Q4.1
scope: heredity-assumed
standard: explanation
models: []
seeds: [check1: 1001, check2: 1002, check2b: 5 and 21, check3: 1003, check4: 1004, check5: 1005, check5b: 1009, check6: 1006, check7: 1007, check8: 1008]
status: run
verdict: pending
---

# Report: the neutral null for a moving frontier

The derivation is in `theory/I004-neutral-frontier-null.md` (assumptions
A1 to A8, results R1 to R10, sources). Every number below is printed by a
script in `checks/` into `checks/out/`; each script names its seed and
reruns in under four minutes on one core. Labels: **proved**, **derived**
(under a stated approximation), **simulated**, **published**.

Symbols: N individuals; capacity x = 0, 1, 2, ...; mu, the chance that a
birth changes capacity by one step up or down; t, generations; c, cost
per unit of capacity; s, return per unit of capacity (zero in every
null); w, persistence window; k, occupancy threshold. The **sustained
maximum** F(t; w, k) is the largest capacity held or exceeded by at least
k individuals at every generation from t - w to t. Y_t is the capacity
along one line of descent with no selection: a random walk reflected at
0, whose exact law `checks/common.py` computes.

## Result

Against the ten predictions of `prereg.md`.

| # | Prediction | Outcome | Status | Check |
| --- | --- | --- | --- | --- |
| 1 | Expected number at or above x equals population size times P(Y_t >= x); hence P(F >= x) <= (N / k) P(Y_{t-w} >= x) | Held. Largest deviation 2.3 standard errors over 88 levels; bound not exceeded in 1,805 cells | Proved | 1, 6 |
| 2 | Without the bound: a cloud of variance mu (N - 1), centre diffusing at mu per generation, half-width of order sqrt(N mu) with no growing factor | Held. Mean half-width 1.76, 1.95, 1.97 times sqrt(N mu) at N = 100, 1,000, 10,000; s.d. 0.7 | Variance and centre proved; half-width simulated; picture published | 2, 2b |
| 3 | Fixed size, t much greater than N: F is about \|Normal(0, mu t)\| plus a cloud term; leading term independent of N; coefficient of variation near 0.76 | Held, with two refinements: the exact mean of the walk is 1/2 below sqrt(2 mu t / pi), and the coefficient of variation is only 0.41 to 0.65 for t of 5 to 30 N, and 0.69 to 0.78 at 100 N | Derived; constants simulated | 3 |
| 4 | t much less than N: maximum near the level where the bound equals one | Held: the maximum is within one step of that level in the earliest rows, up to 15% below it for t up to N / 10, 22% below at N / 3. The Gaussian shortcut sqrt(2 mu t ln N) is off by up to 15% | Bound proved; location simulated | 4 |
| 5 | Rare variation (N mu much less than 1): F follows the single fixed type, independent of N | Held: 4.43 and 6.46 against exact 4.40 and 6.42 | Derived | 3 |
| 6 | The window lowers F by about sqrt(mu w) | Held: 0.80 to 1.06 times sqrt(mu w) for w from 10 to 3,000 when N mu >= 10; 0.64 to 0.78 when N mu = 0.09 (k = 1) | Derived in the Brownian limit (0.80); otherwise simulated | 3 |
| 7 | Cost and no return: frontier stationary; geometric law when variation is rare; Poisson-like tail with mean (mu/2)/c when frequent | Stationarity and the geometric law held. **The Poisson form was wrong.** The law is an Airy profile of width (mu / (2c))^(1/3); the frontier grows as (ln N)^(2/3), not ln N / ln ln N | Derived; checked against an exact eigenvector and simulation | 5, 5b |
| 8 | Growing numbers: linear advance with a logarithmic correction; small head start | Held to 0.1 step with no fitted constant. The head start is not small but absent | Published; checked | 6 |
| 9 | Growth law, mean and single-run position separate poorly; up-fraction, range and replicated position separate well; the minimum test fails | Held except for range, which has **no** power (0.00 to 0.06) and shrinks under a driven frontier | Simulated | 7 |
| 10 | Position test needs t of about 6.2 mu / v^2; up-fraction about ten steps | Right order at N s = 1 (power 0.41 at 50 N where 62 N was predicted for 0.80); wrong at N s = 5 with rare variation (10 N against 2.5 N), where mu t is below 1 and the formula does not apply | Simulated | 7 |

### The null in each case

**(a) Fixed size, no cost, reflecting bound.**

| Regime | Mean of F(t; w, k) | Spread | Tail | Scaling |
| --- | --- | --- | --- | --- |
| t < N / 10 | the level x with (N / k) P(Y_{t-w} >= x) = 1, or up to 15% below it | 0.5 to 3.5 steps | bounded by (N / k) P(Y_{t-w} >= x) (proved) | sqrt(mu t ln N) |
| t > 5 N, N mu >= 10 | E[Y_t] + h sqrt(N mu) - 0.9 sqrt(mu w); E[Y_t] = sqrt(2 mu t / pi) - 1/2; h about 1.9 (k = 1) or 1.4 to 1.9 (k = 5) | sqrt(0.36 mu t + 0.5 N mu) | 95% point 1.96 sqrt(mu t) + h sqrt(N mu) - 0.9 sqrt(mu w) | sqrt(mu t); N enters only through the additive sqrt(N mu) |
| N mu much less than 1, w >= 10 | E[Y_t] | 0.60 sqrt(mu t) | that of Y_t, exactly computable | sqrt(mu t); no dependence on N |

The record high is 1.45 to 1.62 times the current frontier on average.
The minimum leaves the bound once t exceeds a few N.

**(b) Fixed size, cost and no return.** The frontier does not move. With
G = N^3 mu c^2:

- G much greater than 1: class frequencies follow Ai((x + 1/2) / l -
  1.0188), l = (mu / (2c))^(1/3); mean capacity 1.019 l - 1/2; the
  instantaneous maximum is within 1.5 steps of the largest x with
  N P(>= x) >= 1 (s.d. 0.6 to 1.8 steps). Scaling (mu / c)^(1/3) and
  (ln N)^(2/3).
- G much less than 1: the mean capacity is exponential (geometric when
  N mu is small, ratio exp(-2 (N - 1) c)) with mean 1 / (2 N c); the
  frontier adds the cloud half-width. Scaling 1 / (N c).

**(c) Growing numbers.** While numbers multiply by m each generation the
maximum is v t - (3 / (2 theta*)) ln t with v = min over theta of
(ln m + ln(1 - mu + mu cosh theta)) / theta. It is linear in time and
logarithmic in births. After numbers stop at a ceiling the frontier is
that of case (a) with no memory of the growth phase.

### Which statistics separate a driven frontier from the null

One run, N = 100, 5% one-sided, return s per unit of capacity
(`out/check7.txt`, `out/check8.txt`).

| Statistic | Under the null | Power at N s = 1 | Power at N s = 5 | Verdict |
| --- | --- | --- | --- | --- |
| F against shadows on the same lines of descent (rank, 19 shadows) | size at most 0.05 (proved); observed 0.00 to 0.055 | 0.16, 0.21 at 10 N, 20 N (N mu = 0.1); 0.95 at 5 N (N mu = 10) | 0.81, 0.95 at 10 N, 20 N (N mu = 0.1); 1.00 (N mu = 10) | separates |
| F against the simulated null (a) | by construction 0.05 | 0.11, 0.36, 0.41 at 10, 20, 50 N (N mu = 0.1); 1.00 (N mu = 10) | 0.81 at 10 N, 1.00 from 20 N | separates |
| F against the cost-matched null (b), N c = 1, net advantage 1 / N | 0.05 | 0.33, 0.68, 0.95 at 10, 20, 50 N (N mu = 0.1) | not run | separates, and better than (a) when there is a cost |
| Fraction of upward steps on a line of descent drawn at random | each step a fair coin under (a) (proved); binomial test size 0.00 to 0.05 observed; up-fraction 0.05 to 0.32 under (b) | 0.31 at 50 N (N mu = 0.1); 1.00 (N mu = 10) | 0.84 at 20 N (N mu = 0.1) | separates once the line has enough steps (five at the least) |
| The same on the line of the frontier holder | up-fraction 0.51 to 0.75; rejects in 8 to 11% of null runs at N mu = 10 | | | biased, do not use |
| Growth exponent of F | median 0.4, 95% point 1.1 to 1.25 | 0.01 to 0.30 | 0.00 to 0.32 | does not separate |
| Mean capacity | rises as E[Y_t] exactly | | | does not separate |
| Sustained minimum above 0 (McShea's minimum test) | true in 58 to 89% of null runs at 50 N | | | false positives |
| Range, skewness of one population | range 3.2 to 3.6 sqrt(N mu); skewness s.d. 0.69 | 0.00 to 0.05 | 0.00 to 0.05 | does not separate |
| Record high | exceeds F by a factor near pi / 2 | | | overstates |

McShea's three tests for a sustained maximum: the minimum test belongs to
populations that diversify without replacement and misfires in a
population of limited size; the ancestor and descendant test becomes the
up-fraction on a line of descent chosen without regard to capacity; the
subclade test becomes the skewness of a population clear of the bound,
which one population cannot estimate.

One qualitative point follows from the three cases together (derived
from the results above, not separately simulated). In one competing
population none of the nulls gives "the frontier moves while the simplest
persist": in (a) the frontier moves and the simplest are lost after a few
N generations; in (b) the simplest persist and the frontier is still; in
(c) both happen, but only while numbers grow without limit. P16's pattern
is therefore outside these nulls as a pattern. What it then indicates is
either an advantage to capacity or a population that is not one
competing pool; the shadow comparison below distinguishes the two.

## Ablation

The nulls are the ablations. Null (a) removes the return and the cost;
null (b) removes only the return, which is leaf 6.4's comparison. They
differ greatly: at N = 1,000, mu = 0.1, c = 0.01 the frontier under (b)
stays near 7 while under (a) it reaches 37 by t = 5 N and keeps rising.

## Deviations

- The session's server restarted about 12 minutes in. Nothing was lost;
  the pre-registration was already committed and pushed.
- Added after the pre-registration: check 5b (case b between its two
  limits), check 8 (the shadow test), the frontier-holder line in check
  7, and a second seed in check 2b. The second seed was added because the
  first put the settled variance 2 to 4 standard errors below a value
  labelled proved; the larger second run and a cross-check agree with the
  proof. Both runs are reported.
- Prediction 7's Poisson form was wrong and is replaced (R8).
- Power was simulated at N = 100 only, w = 10, k = 5, and at two values
  of N mu, to stay within the compute limit. N = 10,000 appears only in
  checks 2, 4 and 5.
- The share-of-window variant of the frontier was defined and not
  computed.
- Scripts were run from the shell in the worktree.

## Candidate principle

No principle is claimed. The finding stated without the model: in a
population of limited size whose members vary without bias above a
floor, the greatest sustained capacity rises with no advantage at all, as
the square root of variation rate times time and almost independently of
population size; with a cost and no return it stands still at a level set
by the cube root of variation over cost. A rising frontier is therefore
evidence of an advantage only against a comparison that shares its lines
of descent or its costs.

## Attempted derivation

`theory/I004-neutral-frontier-null.md`. It breaks at three places: the
law of the cloud's half-width and of the window loss at finite N
(measured, not derived); the interval N / 3 < t < 5 N (bound and
simulation only); fluctuations of the frontier under cost (simulated
only).

## Relation to what was already known

How each entry the brief listed constrained the work.

- `knowledge/Q4.1.md`, Roberts 2013: taken as given and reproduced as
  case (c). R1 and check 6 make its warning precise: the linear advance
  needs exponential growth in numbers, and matching births does not match
  the null.
- McShea 1994 (abstract only): its three tests are restated above. Its
  setting is case (c); this is why the minimum test fails here.
- X01: confirmed and extended. Under the null the exponent is 1/2 at
  long times, close to 1/2 early, 1 with exponential growth, 0 with a
  cost; per run it has no power.
- K07: the mean rises under the null with exactly the mean of one line of
  descent. The selection term of K07 gives the downward drift c N mu used
  in R9.
- K08: not treated beyond the exponent.
- K20, P16: the test is specified for them and not applied; their N, mu
  and step rule were not extracted. The remark on the pattern (above)
  applies to P16.
- P15: its ablation (0 of 8 runs against 16 of 16) is route B below; the
  outcome is all or none, so no null distribution is needed to read it
  (exact probability under exchangeability 1 in 735,471). The reservations
  recorded against P15 stand.
- P03: concerns which types persist. The nulls say when simple types
  persist without any nested access: always under (b) and (c), not under
  (a).
- Leaf 6.4: route B is its decisive test; route A holds population
  history fixed exactly.
- N002 and D017: the procedure is run separately on each of the three
  reported quantities; see its limits.

Restated from the literature (what was read is in the theory note,
section 9): the many-to-one identity; the neutral cloud, its variance and
its wandering centre; the neutral rate of substitution and the ratio of
fixation probabilities; the speed and logarithmic correction of a
branching random walk; shorter lines of descent under selection; the
passive trend against a boundary and McShea's tests; the neutral shadow.
Nineteen of these citations are from memory, not checked against the
source, and need verification before they are relied on: Ohta and Kimura
1973; Moran 1975; Kingman 1976 (neutral stepwise variation as a wandering
cloud); Lynch and Hill 1986 (variance and divergence of a neutral trait);
Kimura 1962 and Kimura 1968 (fixation probability; neutral substitution
rate); Sella and Hirsh 2005 (ratio of fixation probabilities as a
stationary law); Haigh 1978 (the Poisson balance behind my wrong guess);
Hammersley 1974, Kingman 1975 and Biggins 1976 (speed of a branching
random walk); Bramson 1978, Hu and Shi 2009, Addario-Berry and Reed 2009
and Aïdékon 2013 (its logarithmic correction); Brunet and Derrida 1997,
Tsimring, Levine and Kessler 1996 and Desai and Fisher 2007 (fronts and
travelling waves under selection); Lévy's identity for the running
maximum of Brownian motion. The many-to-one formula and the Airy form for
diffusion with a linear gradient are also stated from memory, without a
named source.

All searches and fetches in this iteration were made before the
coordinator's instruction, received after the work was complete, to stop
using the web. None was made after it.

## Novelty

To my knowledge after eight searches, which is not a survey:

1. The sustained maximum under a persistence window as a statistic with
   a stated null: the decomposition into one line's walk, a cloud term
   and a window term, with measured constants and an exact tail bound.
2. The cost-and-no-return null assembled for this purpose: Airy profile
   against a wall, the drift limit, and the number G that separates
   them. Each ingredient is standard.
3. The shadow rank test on the sustained maximum, with exact size.
4. That the minimum test gives false positives and that range and
   skewness have no power in a population of limited size, and that the
   up-fraction is biased on the frontier holder's line.

None of 1 to 4 was found in a source. I did not find, and did not rule
out, earlier treatments in the literature on particle systems of fixed
size.

## Test procedure

For a later iteration that has a model with heritable capacity and a
claimed moving frontier. No derivation is needed to follow it.

**Fix in advance** (in the pre-registration): the quantity (capacity
held, capacity held with the record, or capability on a common task;
one test each); the window w and occupancy k (used here: w = 10
generations, k = 5; k of at least 2, and w at least the lifetime of a
doomed variant); the time or times t at which F is read (one time, or
divide the significance level by the number of times); the level, 5%
one-sided.

**Statistic.** F(t; w, k): at each generation in [t - w, t] take the k-th
largest value in the population; F is the smallest of these.

**Route A, shadow traits (preferred; tests "no advantage and no cost").**
1. In the model, give each individual S = 19 extra numbers. At the start
   each equals the individual's capacity. At each birth the offspring
   copies its parent's shadows and then applies to each, independently,
   the model's own variation rule for capacity (same probabilities, same
   bound). Shadows are never read by the model. If the model cannot be
   changed, log every birth (time, parent, offspring) and replay.
2. At time t compute F for capacity and for each shadow.
3. Reject the null if F for capacity exceeds all 19 shadow values. With
   R independent runs, reject if capacity's rank among the 20 is higher
   than chance: sum the ranks and compare with their exact null law
   (uniform on 1 to 20 per run, ties broken against rejection).
This matches population size, its history, structure and any selection
on other traits exactly. A cost of capacity makes it conservative.

**Route B, ablation (tests "the return to forecasting moves the
frontier"; leaf 6.4).**
1. Run the model R times as is and R times with the return to capacity
   removed and everything else kept: supply, costs, variation, starting
   state, duration. R of at least 8 each.
2. Compute F at t in each run.
3. Reject if the real runs exceed the ablated runs by a one-sided
   rank-sum test at 5%. Report the median and mean alongside.

**Route C, reference null (when the model cannot be rerun).** Simulate
`checks/common.simulate_wf` at the model's N (or its history of N), mu,
bound and cost (`sel = -c`), with at least 200 replicates, and reject if
the observed F exceeds the 95% point. A quick screen with no simulation:
reject if (N / k) P(Y_{t-w} >= F) < 0.05, using `common.walk_dist`; this
bound is valid for null (a) at any t and is very conservative. The
tables above give what to expect. Route C assumes one well-mixed
population reproducing as in A4; if offspring numbers vary more than
that, or the population is structured, prefer A or B.

**Supplement.** On the line of descent of one individual drawn at random
at time t, count upward and downward steps taken from capacity 1 or
more. Reject if the upward count is in the top 5% of Binomial(n, 1/2).
The binomial reference is exact only if the line never returns to 0;
otherwise it is an approximation whose size was 0.00 to 0.05 here. Never
draw the line from the frontier.

**What the test cannot detect, and what a rejection does not show.**
- A frontier whose speed v satisfies v sqrt(t / mu) below about 2 in one
  run (below 2 / sqrt(R) with R runs). With rare variation that is
  N s sqrt(mu t) below about 2.5.
- Under route A or C with null (a), a return that only offsets a cost.
  Use route B or `sel = -c`.
- Why capacity is favoured. Routes A and C show an advantage to capacity,
  not that the advantage comes from forecasting. Only route B removes
  forecasting.
- Anything about predictive information or reach from a test on
  capacity (section 4 of the programme; N002). For capability scored on a
  common task there is no variation rule to give a shadow, so only route
  B applies.
- Variation that is itself biased or evolving. The shadow must use the
  same rule; if the rule depends on other evolving traits, the shadow
  inherits that dependence only if it is implemented so.
- Do not use the growth exponent, the mean, the minimum, the range, the
  skewness or the record high as evidence.

## What it does not show

- Nothing about any model of the programme: no test was applied.
- Scope is heredity assumed; steps of one unit, equal up and down;
  asexual; one well-mixed population; discrete generations. Constants (h,
  0.9, the 1.5-step offsets) are from simulation at N of 30 to 10^6 and
  mu of 0.001 to 0.5 and are not derived.
- Power figures are for N = 100, one driven alternative (weight
  exp(s x)), one choice of w and k.
- Values set by hand: listed in the pre-registration.
- The literature search was short; nineteen citations are from memory.

## Suggested next question

Does the partner model's frontier (P15, P16) exceed its own shadows, and
its ablated runs, at the supply values where 5 and 12 bits were
sustained? It needs births logged or shadows carried in that model, and
answers the second half of the smallest next question in
`knowledge/Q4.1.md` for the model whose pattern lies outside all three
nulls. A smaller theoretical step: derive the law of the cloud's
half-width from the walk on the coalescent tree, which would remove the
measured constants.
