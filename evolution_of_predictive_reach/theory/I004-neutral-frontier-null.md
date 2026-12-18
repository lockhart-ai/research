# The neutral null for a moving frontier (I004)

Bears on: leaf 4.1 (`knowledge/Q4.1.md`, sections 5 and 6), leaf 6.4, dead
end X01, known results K07 and K08, candidates P15 and P16. No principle ID
is claimed. Scope: heredity assumed.

Every statement carries one of four labels.

- **Proved**: an exact argument is given here.
- **Derived**: follows from a stated approximation; the check says how
  large the error was where it was tried.
- **Simulated**: a number or a law read off simulation only.
- **Published**: a result from the literature, with what was read
  (section 9). Where a published result is only remembered and was not
  opened in this iteration, it says "from memory".

Scripts are in `iterations/I004-neutral-frontier-null/checks/`; their
printed outputs are in `checks/out/`.

## 1. The model and its assumptions

Symbols. N: number of individuals. x: capacity, a non-negative integer.
mu: probability that a birth changes capacity by one step (the variation
rate). t: time in generations. c: cost per unit of capacity per
generation. s: return per unit of capacity (zero under every null). w:
persistence window in generations. k: occupancy threshold in individuals.
theta = N mu: new variants per generation.

Assumptions.

- **A1. Heredity.** Each individual has one parent and inherits its
  capacity.
- **A2. Variation.** After inheritance, with probability mu the capacity
  moves one step, up or down with equal probability, independently of
  everything else.
- **A3. Lower bound.** A step down from 0 is suppressed (the individual
  stays at 0). Capacity 0 is the simplest viable form.
- **A4. Fixed size, discrete generations** (cases a and b). Each of the N
  offspring chooses its parent independently (the Wright-Fisher scheme).
- **A5. Neutrality** (case a). The parent is chosen uniformly.
- **A6. Cost and no return** (case b). The parent is chosen with weight
  exp(-c x). Capacity affects nothing else.
- **A7. Growth** (case c). Each individual leaves a number of offspring
  drawn independently of its capacity, with mean m > 1; optionally numbers
  stop growing at a ceiling K and A4 and A5 take over.
- **A8. Start.** Everyone starts at capacity 0.

Write Y_t for the capacity along one line of descent under A2 and A3 alone:
a lazy random walk on 0, 1, 2, ..., reflected at 0, started at 0. Its law
is computed exactly by iterating the step rule (`common.walk_dist`). For
mu t much greater than 1, Y_t is close to |Normal(0, mu t)| - 1/2, so
E[Y_t] is close to sqrt(2 mu t / pi) - 1/2 and its standard deviation to
0.603 sqrt(mu t). (Derived; the exact means in check 3 are 0.49 to 0.50
below sqrt(2 mu t / pi).)

Statistics. M(t) is the greatest capacity present; M_k(t) the k-th
largest. The **sustained maximum** is

  F(t; w, k) = the largest x held or exceeded by at least k individuals at
  every generation from t - w to t = the minimum of M_k over that window.

It can fall. The record high is the maximum of M over all time so far and
cannot. The variant that asks for a share q < 1 of the window is the
(1 - q) quantile of M_k over the window; it is not treated further.

## 2. One exact identity and the bound it gives (cases a and c)

**R1 (proved).** Under A1 to A3, if the number of offspring an individual
leaves does not depend on its capacity, then for every t and x the
expected number of individuals with capacity at least x is

  E[Z_t(x)] = E[N_t] P(Y_t >= x),

with N_t the population size. Proof: let e_t(y) be the expected number at
capacity y. Each individual at t + 1 has a parent whose choice does not
depend on capacity and then steps by the rule of A2 and A3, so e_{t+1} =
(mean offspring number) e_t K, with K the one-step kernel. By induction
e_t is E[N_t] times the law of Y_t. This is the many-to-one formula of
branching processes (published, from memory); it is stated here for the
fixed-size case because everything below leans on it.

Three consequences, all proved.

- The expected mean capacity of the population is E[Y_t] exactly, for any
  N. Under the null the mean rises as about sqrt(2 mu t / pi) only
  because of the lower bound. This is the passive trend of McShea 1994 in
  this model, and it is why the mean cannot decide (K07).
- Since F >= x requires Z_s(x) >= k at each s in the window, Markov's
  inequality gives the tail bound

    P(F(t; w, k) >= x) <= (N / k) P(Y_{t-w} >= x).

  (The walk started at the bottom is stochastically increasing in time for
  mu <= 1, so the smallest of the bounds over the window is the one at
  t - w.) No approximation is involved, so this is a safe critical value
  at any t.
- The expected count depends on the population's history only through its
  present size. A growth phase leaves no lasting head start (section 6).

Check 1: the identity holds within Monte Carlo error at three parameter
sets (largest |z| 2.3 over 88 levels); the bound was not exceeded in any
of 1,805 cells of (t, w, k, x). The bound is loose in the body of the
distribution (median ratio of the simulated probability to the bound 0.09
to 0.15) and is meant for the far tail.

## 3. The neutral cloud (case a without the lower bound)

**R2.** Let V be the variance of capacity within the population and C its
mean.

- (Proved.) E[V_{t+1} | V_t] = (1 - 1/N)(V_t + mu), so E[V_t] = mu (N - 1)
  (1 - (1 - 1/N)^t), which settles at mu (N - 1) after a few N
  generations.
- (Proved.) C is a martingale whose increments have conditional variance
  (V_t + mu) / N; once V has settled the variance of C grows by exactly mu
  per generation, the same as one line of descent.
- (Simulated.) The half-width H = (M - C) / sqrt(N mu) is a random
  variable of order one. For theta >= 10 its mean is 1.76 at N = 100,
  1.91 to 1.99 at N = 1,000 and 1.93 to 2.02 at N = 10,000; its standard
  deviation is 0.68 to 0.80 and its 5% and 95% points about 1.0 and 3.4.
  For the fifth largest the means are 1.42 to 1.45, 1.79 to 1.89 and 1.89
  to 1.96. The mean does not keep growing with N.
- (Simulated.) The skewness of one snapshot of the cloud has mean 0 and
  standard deviation 0.69: the cloud is lumpy.

These are the published picture of neutral stepwise variation in a finite
population: a coherent cloud that wanders (Ohta and Kimura 1973, Moran
1975, Kingman 1976, from memory; Kimura and Ohta 1978, abstract), with
variance and divergence rate as in Lynch and Hill 1986 (from memory), and
with bounded support in the large-N limit (Dawson and Hochberg, as
credited by Liu and Zhou 2013). The numerical law of H for the finite
model is the part measured here. Check 2 and check 2b. In check 2b the
centre's rate is 0.998 +- 0.019 and 0.988 +- 0.012 of mu in two runs. The
settled variance was 2 to 4 standard errors below mu (N - 1) in the first
run (6,000 replicates) and within 1.5 standard errors of the exact curve
at every time in a second, larger run (14,000 replicates); a cross-check
against an individual-based simulator at N = 20 agreed. I read the first
run as a fluctuation shared across its correlated time points, and say so
because the statement is labelled proved.

## 4. Case (a): fixed size, no cost, reflecting bound

Time is measured against N, the scale on which lines of descent merge.

### 4.1 Long times, t much greater than N

**R3 (derived; constants simulated).** The population is one cloud whose
centre follows the single-line walk, so

  F(t; w, k) is distributed approximately as Y_t + H_k sqrt(N mu) - B_w,

with Y_t the reflected walk of section 1, H_k the half-width of section 3
and B_w the loss from the window (4.4). Hence

- mean: E[F] = E[Y_t] + h_k sqrt(N mu) - b sqrt(mu w), with E[Y_t] about
  sqrt(2 mu t / pi) - 1/2, h_1 about 1.8 to 2.0, h_5 about 1.4 to 1.9
  (section 3), b about 0.9;
- spread: sd(F) = sqrt(Var(Y_t) + Var(H) N mu), about sqrt(0.36 mu t +
  0.5 N mu);
- tail: P(F >= x) is about 2 (1 - Phi((x - a) / sqrt(mu t))) with a =
  h_k sqrt(N mu) - b sqrt(mu w); the 95% point is about 1.96 sqrt(mu t)
  + a.

Scalings: sqrt(t) in time, sqrt(mu) in the variation rate (every term),
and in N only through the additive cloud term, which becomes negligible
when t is much greater than N. The coefficient of variation tends to 0.76.
A single run at long times is therefore a weak test: the 95% point is
about 2.5 times the mean.

Check 3, at N mu = 10 and 100 and t / N from 5 to 100: the population
mean agrees with the exact E[Y_t] within 1.2 standard errors in all twelve
rows; (E[M] - E[Y_t]) / sqrt(N mu) is 1.5 to 2.0; the standard deviation
of F is within 12% of sd(Y_t) combined with the cloud term; the 95%
points agree with the formula within 8 steps, which is the sampling error
of a 95% point from 120 to 300 replicates (for example 104 simulated
against 87 + 19 predicted at N = 1,000, mu = 0.1, t = 20 N; 72 against
61 + 19 at t = 10 N). The
coefficient of variation rises from 0.41 at t = 5 N to 0.75 at t = 100 N.
Mean with the window term, same case, k = 1, w = 100: predicted 51.7,
simulated 49.5 +- 2.4.

### 4.2 Rare variation, N mu much less than 1

**R4 (derived; the neutral substitution rate is published, Kimura 1968,
from memory).** The population is almost always of one type. New variants
arise at rate N mu per generation and each fixes with probability 1/N, so
the fixed type steps at rate mu per generation with the same reflecting
rule: it is Y_t, independent of N. The instantaneous maximum M is raised
by short-lived variants; a window longer than their lifetime (a few
generations, at most of order N) removes them, and F follows the fixed
type. Check 3 at N = 30, mu = 0.003: E[F(w = 10, k = 1)] = 4.43 and 6.46
against exact E[Y_t] = 4.40 and 6.42 (standard error 0.2 to 0.3); M is
higher by 0.11 to 0.13. This is the one place where the persistence
criterion changes the answer in kind and not only by an offset.

### 4.3 Short times, t much less than N

**R5 (bound proved; location simulated).** Lines of descent have not yet
merged, the bound of section 2 is nearly attained, and M sits at or just
below the first-moment level

  x1(t) = the largest x with N P(Y_t >= x) >= 1,

which is about sqrt(2 mu t ln N) where steps are frequent (within 15% in
the cases run; use the exact walk). Check 4: M is within one step of x1
in the earliest rows, up to 15% below it for t up to N / 10 and 22% below
at t = N / 3; its standard deviation is 0.5 to 3.5 steps (coefficient of
variation 5 to 15%). So at short times the null is narrow and grows as sqrt(t ln N); it
depends on N only logarithmically. The same recipe with N / k and t - w
places F(t; w, k) within about two steps in the rows run (t up to
N / 30). The crossover to 4.1 is near
t = N: at N = 1,000, mu = 0.1 the mean of M is 21 at t = N (x1 = 33;
long-time formula 26) and 37 at t = 5 N (long-time formula 36).

### 4.4 What the window costs

**R6 (derived in one limit; otherwise simulated).** B_w = M_k(t) - F(t;
w, k) is the drop of the running minimum. When the window is long and the
cloud narrow, the frontier is a Brownian path with variance mu per
generation and E[B_w] = sqrt(2 mu w / pi) = 0.80 sqrt(mu w) (Lévy's
identity, published, from memory). Check 3: for N mu >= 10, E[B_w] is
0.80 to 1.06 times sqrt(mu w) for w from 10 to 3,000 generations,
including windows shorter and longer than N; for N mu = 0.09 and k = 1 it
is 0.64 to 0.78. So b is about 0.9 with a spread of 0.15, and the deficit scales
as sqrt(mu w) and does not depend on N. This holds while the frontier is
further than B_w above the bound.

### 4.5 Record high and minimum

(Derived and simulated, check 3.) The record high exceeds the current
frontier by a factor 1.45 to 1.62 on average (pi / 2 for a reflected
Brownian path), and never falls, so it overstates the frontier under the
null. The minimum leaves the bound: at t = 20 N to 1,700 N it is above 0
in 62 to 92% of runs. The range M - min is stationary, 3.2 to 3.6 times
sqrt(N mu) on average for N mu >= 10.

## 5. Case (b): cost and no return

**R7 (derived).** The frontier is stationary: after a relaxation time its
distribution no longer changes with t. Check 5: means of M at T/4, T/2
and T agree within 0.4 steps in six parameter sets. Which stationary law
applies depends on one number, G = N^3 mu c^2.

### 5.1 Selection-dominated, G much greater than 1

**R8 (derived; the Airy form for diffusion with a linear gradient is
standard, from memory; this stationary case against a wall was not found
in a source).** For large N the class frequencies p_x satisfy the
mutation-selection balance. In the continuum limit it reads
(mu / 2) p'' = c (x - mean) p with no flux through the wall at -1/2, whose
solution is

  p_x proportional to Ai((x + 1/2) / l - 1.0188),  l = (mu / (2 c))^(1/3),

Ai the Airy function and -1.0188 the first zero of its derivative. Hence
mean capacity 1.0188 l - 1/2, and a tail that falls as
exp(-(2/3) ((x - mean) / l)^(3/2)). The frontier is where N times the tail
is one:

  M is about the largest x with N P(>= x) >= 1, which to leading order is
  mean + l (1.5 ln N)^(2/3).

Scalings: (mu / c)^(1/3) in the rates, (ln N)^(2/3) in size, none in time.
Check 5: the Airy profile reproduces the exact deterministic balance
(leading eigenvector) in mean, standard deviation and frontier level for
seven (mu, c) pairs and N up to 10^7 (means within 0.05; levels equal).
Simulated means of M are within 1.5 steps of the level (7.1 against 8;
4.4 against 4; 9.3 against 9; 14.5 against 16; 10.8 against 11; 7.8
against 8), with standard deviation 0.6 to 1.8 steps. The leading-order
formula is 10 to 25% too high; use the profile. F(w = 100, k = 1) is 1.4
to 2 steps below M, and F(w = 100, k = 5) is 0.1 to 2.2 steps below the
level with N P(>= x) >= 5 (simulated only). Relaxation took 74
generations where 1 / c = 100.

My pre-registered guess here (a Poisson-like law with mean (mu/2)/c) was
wrong: it ignores steps down. Its frontier level is too high by 1 to 30
steps (check 5, last column).

### 5.2 Drift-dominated, G much less than 1

**R9 (derived; the fixation-probability ratio is published, from
memory).** The cloud is narrower than the distance over which cost
matters and moves as a unit. Its centre drifts down at c V = c N mu per
generation (the selection term of K07) and diffuses with variance mu per
generation, against the wall: the stationary law is exponential with mean
1 / (2 N c). For N mu much less than 1 the same follows from fixation
probabilities: steps up and down fix in the ratio exp(-2 (N - 1) c), so
the fixed type is geometric with that ratio. The frontier is that plus
the cloud half-width of section 3. Scalings: 1 / (N c), no dependence on
mu in the mean, none on t once t exceeds about (1 / (2 N c))^2 / mu.
Checks 5 and 5b: geometric law confirmed at N c = 0.1 and 0.5 (class
probabilities within 0.014); population mean 24.2 +- 1.9 against 25 and
16.7 +- 1.0 against 16.67 at N mu = 100 and 30.

### 5.3 Between

At G = 4 the simulated mean is 6.5 against 5.9 (Airy) and 2.5 (drift); at
G = 400, 2.59 against 2.48. The larger of the two formulas is within 10%
in the four cases run (simulated only).

### 5.4 Consequence

With a cost and no return the null frontier is low and does not move, so
a frontier that keeps rising in a model with a cost is far outside it.
Testing such a model against the cost-free null (a) is valid but wastes
power (section 7.4).

## 6. Case (c): a growing population

**R10 (published; checked).** While every individual leaves m offspring on
average and numbers grow as m^t, the model is a branching random walk and

  M_t = v t - (3 / (2 theta*)) ln t + O(1),
  v = min over theta > 0 of (ln m + ln(1 - mu + mu cosh theta)) / theta,

theta* the minimiser (Hammersley, Kingman and Biggins for v; Bramson for
the logarithm in the Brownian case, as reported by Roberts 2013; Hu and
Shi, Addario-Berry and Reed, Aïdékon for walks; all but Roberts from
memory). For small steps v is about sqrt(2 mu ln m). Check 6 with m = 2:
mu = 0.1 gives v = 0.4415 and means of M of 7.17, 11.36, 15.67, 22.11 at
t = 20, 30, 40, 55 against 7.15, 11.33, 15.59, 22.03 from the formula with
its logarithm and no fitted constant; mu = 0.5 likewise within 0.1. The
spread is under 1.2 steps at all times.

Three remarks.

- The advance is linear in time only because numbers grow exponentially.
  Per birth it is logarithmic: M is about v log_m(births). With fixed N,
  births are N t and the frontier is about sqrt(mu births / N). "Matched
  births" therefore does not match the null; the history of population
  size has to be matched. This is the content of X01's warning and of the
  remark on Roberts 2013 in `knowledge/Q4.1.md`.
- (Simulated, and expected from R1.) Growth to a ceiling K followed by
  fixed size leaves no head start: from three doubling times on, the mean
  of M equals that of a population held at K from the start (check 6,
  K = 10^3 and 10^5, differences under 0.5 steps).
- In a growing population with the lower bound the minimum stays at 0,
  because nothing removes the simple forms. McShea's minimum test
  presupposes this case (section 7.2).

## 7. Telling a driven frontier from the null

The driven alternative used for power is parent weight exp((s - c) x).

### 7.1 Statistics that do not separate

- **The growth law** (X01). Under the null the frontier grows as
  sqrt(t ln N) early, sqrt(t) late, linearly with exponential growth in
  numbers, and not at all with a cost. Per run, the log-log slope of F
  between t = 10 N and 50 N has null median 0.4 and 5% and 95% points
  -0.4 and 1.1 to 1.25; a driven frontier gives 1.0. Power 0.00 to 0.32
  (check 7).
- **The mean** (K07). Rises under the null (section 2).
- **Acceleration** (K08). Not simulated separately; the exponent result
  covers it.
- **The minimum.** Rises under the fixed-size null (4.5).
- **Range and skewness of one population.** Range has power 0.00 to 0.06
  and falls under a driven frontier (5.7 against 6.8 at N mu = 10),
  consistent with shorter lines of descent under selection (Brunet,
  Derrida, Mueller and Munier 2006, abstract). Skewness of a snapshot has
  null standard deviation 0.69 and power 0.00 to 0.05.
- **The record high.** Overstates the frontier by about pi / 2 under the
  null.

### 7.2 McShea's three tests, restated for a sustained maximum

(McShea 1994 was read as an abstract only; the description of the tests
also draws on Gregory 2008, through a tool's account.)

- **Minimum test.** As stated it is a test for a population that
  diversifies without replacement (case c). In a population of limited
  size the cloud is coherent, and the sustained minimum is above 0 in 58
  to 89% of null runs at t = 50 N (check 7). It would call the null
  "driven". What replaces it: compare the frontier with a shadow that has
  the same lines of descent (7.3).
- **Ancestor and descendant test.** Becomes: on a line of descent chosen
  without regard to capacity, count the steps up and down taken from
  capacity 1 or more. Under null (a) each counted step is a fair coin
  (proved: the direction of a step is independent of the genealogy and of
  which line was drawn). The number of ups is then exactly
  Binomial(n, 1/2) if the line never returns to 0; if it does, the number
  of counted steps n depends on earlier outcomes and the binomial
  reference is an approximation. Its observed size was 0.03 to 0.05 at
  N mu = 10 and 0.00 at N mu = 0.1 (check 7, 300 runs each). McShea's
  "far from the boundary" serves the same purpose. Under null (b) the up-fraction
  is below 1/2 (0.05 to 0.32 in check 7), so the test against 1/2 stays
  valid. The line must not be chosen by its capacity: on the line of a
  holder of the greatest capacity the up-fraction under null (a) is 0.51
  to 0.54 at N mu = 10 and 0.55 to 0.75 at N mu = 0.1, and the test
  rejects in 8 to 11% of null runs at N mu = 10 instead of 5% (check 7).
- **Subclade test.** Becomes skewness of the population once it is clear
  of the bound. Mean 0 under the null by symmetry (proved), but one
  population is one lumpy sample (7.1). It needs many independent
  populations and was not taken further.

### 7.3 The shadow comparison

Give every individual S extra traits that start equal to its capacity, are
inherited through the same births, vary by the same step rule (A2, A3)
and affect nothing. Under null (a), capacity and the shadows are
exchangeable given the genealogy, so

  P(F of capacity > F of every shadow) <= 1 / (S + 1)   (proved),

whatever the population's size history, structure, or selection on other
traits. This is the comparison leaf 6.4 asks for with population history
held fixed exactly. The idea of a neutral twin that copies the birth and
death events is Bedau, Snyder and Packard 1998 (the "neutral shadow"); a
shadow trait on the realised genealogy with a rank test on the sustained
maximum is the form proposed here. Check 8 with S = 19: rejection 0.040,
0.045, 0.055 under null (a) at N mu = 10 (nominal 0.05, standard error
0.015), 0.000 to 0.015 at N mu = 0.1 (ties), 0.000 to 0.005 under null (b).

### 7.4 Power (simulated, checks 7 and 8; N = 100, one run, 5% one-sided)

| N mu | N s | t | frontier vs simulated null (a) | shadow rank, S = 19 | up-fraction, one line |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 1 | 10 N | 0.11 | 0.16 | 0.00 |
| 0.1 | 1 | 20 N | 0.36 | 0.21 | 0.01 |
| 0.1 | 1 | 50 N | 0.41 | not run | 0.31 |
| 0.1 | 5 | 10 N | 0.81 | 0.81 | 0.20 |
| 0.1 | 5 | 20 N | 1.00 | 0.95 | 0.84 |
| 10 | 1 | 5 N | not run | 0.95 | not run |
| 10 | 1 | 10 N | 1.00 | 1.00 | 1.00 |
| 10 | 5 | 10 N | 1.00 | 1.00 | 1.00 |

Against the cost-matched null (b) with N c = 1 and net advantage 1 / N,
the frontier test has power 0.33, 0.68, 0.95 at t = 10 N, 20 N, 50 N for
N mu = 0.1, against 0.11, 0.36, 0.41 with null (a).

A rule of thumb (derived): at long times the null 95% point is about
1.96 sqrt(mu t) + a, and a driven frontier is at about v t + a, so one run
detects a speed v when v sqrt(t / mu) exceeds about 2 to 2.5. With rare
variation v = (N mu / 2)(p_up - p_down), about N mu s, so the condition is
N s sqrt(mu t) >= 2.5: for N mu = 0.1 and N s = 1, t of about 60 N (the
table gives 0.41 at 50 N). R independent runs divide the required v by
sqrt(R). The rule needs mu t much greater than 1; it fails for N s = 5 at
N mu = 0.1, where it gives 2.5 N and the table shows 10 N. With frequent
variation v is at most s N mu (K07 with V at most N mu) and was 0.05 and
0.13 per generation for N s = 1 and 5 at N mu = 10, half and a quarter of
that ceiling.

## 8. Where this is incomplete

- The laws of the half-width H_k and of the window loss B_w are measured,
  not derived, apart from the Brownian limit of B_w. A derivation would
  need the extreme of a walk indexed by the Kingman tree at finite N.
- Between t = N / 3 and t = 5 N only the bound and simulation are
  available.
- In case (b) the fluctuations of the frontier and the effect of the
  window are simulated only. A birth, death and immigration model of the
  top classes would give them.
- The share-of-window variant (q < 1), steps of other sizes, unequal up
  and down rates, recombination and spatial structure are not treated.
  Unequal rates only add a drift to Y_t; the shadow comparison handles
  all of them if the shadow uses the model's own step rule.
- The second half of the smallest next question in `knowledge/Q4.1.md`,
  whether the nested ladder exceeds the null, was outside the brief.
- McShea 1994 was not read in full.

## 9. Sources and what was read

Read in this iteration (through a search tool's account unless stated):

- Roberts 2013, and McShea 1994: the repository's notes
  (`literature/notes/`), which record a tool's account of the preprint and
  the abstract respectively.
- Gregory 2008, "Evolutionary trends", Evolution: Education and Outreach
  1, 259-273: a tool's account of the full page. A review; describes
  McShea's tests; says nothing on how the maximum behaves in each case.
- Brunet, Derrida, Mueller and Munier 2006, "Noisy traveling waves:
  effect of selection on genealogies", arXiv cond-mat/0603160: abstract.
  Coalescence times scale as a power of log N under selection and as N
  when neutral.
- Kimura and Ohta 1978, PNAS 75, 2868-2872: abstract. Stepwise mutation
  in a finite population.
- Liu and Zhou 2013, arXiv 1307.3990: a tool's account of the first part.
  Credits Dawson and Hochberg with compact support of the Fleming-Viot
  process; gives a modulus sqrt(t log(1/t)) for the support.
- Bedau, Snyder and Packard 1998, Artificial Life VI: a tool's account of
  the paper. Defines the neutral shadow.

Could not be opened: Dawson and Hochberg 1982 at Project Euclid and
Kingman 1976 at Scilit (both returned an automated-access challenge).

Cited from memory, not checked against the source; each needs
verification before it is relied on: Ohta and Kimura 1973; Moran 1975;
Kingman 1976; Lynch and Hill 1986; Kimura 1962 and 1968; Sella and Hirsh
2005; Haigh 1978 (the source of the wrong guess in 5.1); Hammersley 1974; Kingman 1975; Biggins 1976; Bramson
1978; Hu and Shi 2009; Addario-Berry and Reed 2009; Aïdékon 2013; Brunet
and Derrida 1997; Tsimring, Levine and Kessler 1996; Desai and Fisher
2007; Lévy's identity for the running maximum of Brownian motion.
