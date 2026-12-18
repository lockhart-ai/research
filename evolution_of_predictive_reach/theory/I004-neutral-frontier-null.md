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
printed outputs are in `checks/out/`. The statistic, the shadow test and
the reference simulator are in `lib/frontier_null.py`, tested in
`lib/tests/test_frontier_null.py`.

Revised after the independent review (`iterations/I004-neutral-frontier-
null/review.md`). "Reviewer's check X" refers to `review/rev_X_*.py` and
its output. Checks 9 and 10, and the additions to checks 3 and 6, were
made after the review.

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

Conventions that matter when these results are applied to another
model.

- **Generation.** With overlapping generations or continuous time, one
  generation is the time in which the number of births equals the
  population size.
- **N is the coalescent size.** In every fixed-size formula below N is
  the census size divided by the variance of the number of offspring an
  individual leaves per generation. That variance is 1 under A4. When
  individuals are replaced one birth and one death at a time (the Moran
  scheme) it is 2: the cloud's variance is then mu N / 2, and the
  formulas hold with N / 2 (reviewer's check B: within 0.7 steps in five
  rows of six; with the census N they are 1.7 to 4.3 steps too high).
- **Other step rules.** With steps of other sizes, mu is replaced by the
  variance of the step per birth (reviewer's check C). Unequal up and
  down rates add a drift to Y_t; with 60% of steps upward and no
  advantage the frontier rises linearly and the minimum leaves 0 in 99
  to 100% of runs (reviewer's check C). Y_t must always be the walk that
  a line of descent follows in the scheme in use.

Statistics. M(t) is the greatest capacity present; M_k(t) the k-th
largest. The **sustained maximum** is

  F(t; w, k) = the largest x held or exceeded by at least k individuals at
  every generation from t - w to t = the minimum of M_k over that window.

It can fall. The record high is the maximum of M over all time so far and
cannot. The variant that asks for a share q < 1 of the window is the
(1 - q) quantile of M_k over the window; it is not treated further.

## 2. One exact identity and the bound it gives (cases a and c)

**R1 (proved).** Under A1 to A3, if the number of offspring an individual
leaves does not depend on its capacity, and the population size does not
depend on the capacities present, then for every t and x the expected
number of individuals with capacity at least x is

  E[Z_t(x)] = E[N_t] P(Y_t >= x),

with N_t the population size. Proof: let e_t(y) be the expected number at
capacity y. Each individual at t + 1 has a parent whose choice does not
depend on capacity and then steps by the rule of A2 and A3, so e_{t+1} =
(mean offspring number) e_t K, with K the one-step kernel. By induction
e_t is E[N_t] times the law of Y_t. With one birth and one death per
event (Moran) the recursion is e_{t+1} = e_t ((1 - 1/N) I + K / N) per
event and the conclusion is the same with Y the Moran line of descent,
on which the number of steps per generation is random. The kernel K may
reflect, take steps of any size or be biased (reviewer's checks B and C).
If capacity changes how many are born, E[N_t] cannot be factored out and
the identity fails. This is the many-to-one formula of branching
processes (from memory, not checked against a source); it is stated here
for the fixed-size case because everything below leans on it.

Three consequences, all proved.

- The expected mean capacity of the population is E[Y_t] exactly, for any
  N. Under the null the mean rises as about sqrt(2 mu t / pi) only
  because of the lower bound. This is the passive trend of McShea 1994 in
  this model, and it is why the mean cannot decide (K07).
- Since F >= x requires Z_s(x) >= k at each s in the window, Markov's
  inequality gives the tail bound

    P(F(t; w, k) >= x) <= (N / k) P(Y_{t-w} >= x).

  The same holds with any generation of the window in place of t - w;
  for a start at 0 and mu <= 1 the walk is stochastically increasing, so
  t - w gives the smallest bound. No approximation is involved, so this is
  a safe critical value at any t, and it needs the census size, not the
  coalescent size.
- The expected count depends on the population's history only through its
  present size. A growth phase leaves no lasting head start (section 6).

Check 1: the identity holds within Monte Carlo error at three parameter
sets (largest |z| 2.3 over 88 levels); the bound was not exceeded in any
of 1,805 cells of (t, w, k, x) by more than three standard errors
(simulated-to-bound ratios up to 1.57 occur in far-tail cells, which is
noise). The bound is loose in the body of the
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
  variable of order one. Without the bound and for theta >= 10 its mean
  is 1.76 at N = 100, 1.91 to 1.99 at N = 1,000 and 1.93 to 2.02 at
  N = 10,000; its standard deviation is 0.68 to 0.80 and its 5% and 95%
  points about 1.0 and 3.4. For the fifth largest the means are 1.42 to
  1.45, 1.79 to 1.89 and 1.89 to 1.96. Over two decades of N the mean
  does not keep growing; a correction of order ln(N mu) / ln ln(N mu)
  steps, vanishing relative to sqrt(N mu), is expected (review). With
  the bound, out of sample (reviewer's check A; N of 300 to 3,000), the
  value implied by the frontier is 1.6 to 1.9 for k = 1 once t is at
  least 4 N and N mu at least 3, about 1.5 at t of N to 2 N, and 0.8 to
  1.2 at k = N / 10. So h depends on N at fixed N mu, on t / N and on
  k / N; "1.9" is the top of its range for k = 1 and 1.75 its middle.
- (Simulated.) The skewness of one snapshot of the cloud has mean 0 and
  standard deviation 0.69: the cloud is lumpy.

These are the published picture of neutral stepwise variation in a finite
population: a coherent cloud that wanders (Ohta and Kimura 1973, Moran
1975, Kingman 1976, from memory; Kimura and Ohta 1978, abstract; Lawson
and Jensen, arXiv q-bio/0609009, a tool's account of the paper: the Moran
version on the integers, a peak of width near sqrt(N mu / 2) whose centre
performs a random walk at a rate independent of N, with no boundary and
no treatment of the maximum), with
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
  sqrt(2 mu t / pi) - 1/2, h_1 of 1.6 to 1.9, h_5 of 1.4 to 1.9, h of 0.8
  to 1.2 at k = N / 10 (section 3), b about 0.9 (4.4);
- spread: sd(F) = sqrt(Var(Y_t) + Var(H) N mu), about sqrt(0.36 mu t +
  0.5 N mu);
- tail: P(F >= x) is about 2 (1 - Phi((x - a) / sqrt(mu t))) with a =
  h_k sqrt(N mu) - b sqrt(mu w); the 95% point is about 1.96 sqrt(mu t)
  + a.

Scalings: sqrt(t) in time, sqrt(mu) in the variation rate (every term),
and in N only through the additive cloud term. The relative size of that
term is of order sqrt(N / t): at t = 5 N it (1.9 sqrt(N mu)) is larger
than the walk term (1.78 sqrt(N mu)), so the frontier is close to
independent of N only for t of about 100 N or more. The coefficient of
variation tends to 0.76. A single run at long times is therefore a weak
test: the 95% point is about 2.5 times the mean.

Range of validity and direction of error (reviewer's check A, N of 300 to
3,000, N mu of 1 to 900, w up to 2 N, k up to N / 10). N is the
coalescent size (section 1). With h = 1.9 the mean formula is too high
in 18 of 20 rows, by up to 6 steps; for k <= 5 it holds within about
15%. The spread and 95% formulas are too high by 5 to 20%, more when w
is comparable to t. For a test all of these err on the safe side (a
higher critical value).

The pre-registered criterion. `prereg.md` said the approximation would be
reported as failed where the mean differs from sqrt(2 mu t / pi) +
a sqrt(N mu) at fixed a by more than 10% of the leading term. Applied
literally with a = 1.9 to the nine rows of check 3 with N mu >= 10
(check 3, part v): it **fails in two**, N = 1,000, mu = 0.1, t = 10 N
(41.1 against 44.2, 12% of the leading term 25.2) and N = 1,000,
mu = 0.01, t = 30 N (18.3 against 19.8, 11% of 13.8), both within two
standard errors; the other seven are 3 to 9% low. With a = 1.75 none of
the nine fails (1 to 7%). In the reviewer's runs it fails clearly at
N = 300, mu = 0.03, t = 5 N and 10 N (10.0 against 11.1 and 12.1 against
13.3; leading terms 5.4 and 7.6; standard errors 0.3). So by its own
criterion the formula with a single constant fails for t up to about
10 N at small N, and holds with a constant that depends on N and t / N.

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
type. Check 3 at N = 30, mu = 0.003: E[F(w = 10, k = 1)] = 4.43, 6.46 and
9.97 against exact E[Y_t] = 4.40, 6.42 and 9.28 (standard errors 0.21,
0.29, 0.45; the third is 1.5 standard errors high); M is higher by 0.11
to 0.13. A window of 10 does not remove every doomed variant: a new
variant survives tau generations with probability about 2 / tau, so at
k = 1 a small excess remains; k of at least 2 removes most of it. This is the one place where the persistence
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
is 0.64 to 0.78. Out of sample (reviewer's check A) the coefficient is 0.8 to 1.0 for
N mu of 9 or more and 1.0 to 1.5 for N mu of 1 to 3 at k = 1. At short
windows the frontier is not a Brownian path (its fluctuations come from
the edge of the cloud), so the coefficient is empirical: about 0.9 for
N mu >= 9, larger for N mu of 1 to 3. The deficit scales as sqrt(mu w)
and does not depend on N. This holds while the frontier is
further than B_w above the bound.

### 4.5 Record high, minimum, and how long the simplest persist

(Derived and simulated; checks 3 and 9, reviewer's checks A and E.)

- The record high never falls and overstates the frontier. Its ratio to
  the current maximum is near pi / 2 only when mu t is much greater than
  1 (1.45 to 1.62 in check 3); the reviewer finds 1.2 to 1.5 at N mu = 10
  over shorter times and 2.1 to 3.0 at N mu = 0.1.
- **How long capacity 0 stays present (derived from R3).** The simplest
  form is present while the cloud still reaches the floor, that is while
  the centre is within one half-width of it:

    P(capacity 0 present at t) = P(|Normal(0, mu t)| < h sqrt(N mu))
                               = erf(1.34 sqrt(N / t))   for h = 1.9.

  This is the reviewer's formula; the line above is its derivation. It
  gives 0.94 at t = N, 0.60 at 5 N, 0.33 at 20 N, 0.21 at 50 N. Check 3
  (part vi): simulated 0.98, 0.57 to 0.69, 0.33 to 0.41, 0.23 for N mu of
  10 and 100; for N mu = 0.09 the simulated values are higher (0.90 at
  5 N, 0.46 at 50 N). The reviewer finds agreement within 0.08 for N mu
  of 9 or more and an excess of up to 0.2 for N mu of 1 to 3.
- **So the no-cost null produces "the frontier has moved and the simplest
  are still there" for a long time.** The share of null runs with F(w =
  10, k = 5) at least 3 and at least five individuals at capacity 0
  throughout the window is 0.90 at t = N, 0.53 at 5 N, 0.36 at 10 N and
  0.17 at 50 N (reviewer's check E, N = 200, N mu = 10); 0.75 to 0.97 at
  N, 0.45 to 0.57 at 5 N, 0.13 at 50 N in check 3 (N of 100 and 1,000).
  With variation biased downward the null gives a stationary version of
  the same pattern (reviewer's check C). My first report said the
  simplest "are lost after a few N generations" and that this pattern
  lies outside the nulls. That was wrong and is withdrawn.
- The range M - min is stationary, 3.2 to 3.6 times sqrt(N mu) on
  average for N mu >= 10.

### 4.6 A ceiling on capacity (two walls)

If capacity cannot exceed C, the same step rule applies with steps above
C suppressed. (Proved, from R1 with the two-wall kernel.) Each line of
descent tends to the uniform law on 0..C, so the expected mean capacity
tends to C / 2 and the expected share at the ceiling to 1 / (C + 1), for
any N. The slowest mode of the walk relaxes in about 2 (C + 1)^2 /
(pi^2 mu) generations (derived): 342 generations for C = 12, mu = 0.1.
The proved bound of section 2 applies unchanged:

  P(null F at the ceiling at t) <= (N / k) P(Y_{t-w} >= C)

(`frontier_null.ceiling_check`). Check 10 with C = 12, w = 10, k = 5:

| N, mu | bound first reaches 0.05 at | simulated share of null runs with F at the ceiling |
| --- | --- | --- |
| 100, 0.1 | 170 generations (1.7 N) | 0.00 at N, 0.03 at 2.5 N, 0.18 at 5 N, 0.25 to 0.30 from 10 N on |
| 10,000, 0.1 | 83 generations | 0.14 at 120 generations, 1.00 from 300 on |
| 100, 0.001 | 15,890 generations (159 N) | 0.00 up to 100 N, 0.02 at 200 N |

Once the null reaches the ceiling, the height of the frontier cannot
separate anything (7.6).

## 5. Case (b): cost and no return

**R7 (derived).** The frontier is stationary: after a relaxation time its
distribution no longer changes with t. Check 5: means of M at T/4, T/2
and T agree within 0.4 steps in six parameter sets, all with G much
greater than 1; for G much less than 1 stationarity rests on two time
points per case (check 5b) and on the argument of 5.2. Which stationary
law applies depends on two numbers: G = N^3 mu c^2, and l = (mu /
(2c))^(1/3). G is not new: the literature on fitness waves uses the
scaled population size N D^(1/3), D the diffusion constant in fitness
(Hallatschek 2011, as read by the reviewer); here D = mu c^2 / 2 and
G = 2 (N D^(1/3))^3.

### 5.1 Selection-dominated, G much greater than 1, and l of about 1 or more

**R8 (derived; the Airy function is the textbook solution for a linear
potential with a wall, from memory; this stationary case assembled as a
null was not found in a source).** Condition: the continuum form needs
l of about 1 or more, that is mu of about 2c or more. Every case in
check 5 has l >= 1. For mu less than c the Airy form fails and the
Poisson law with mean (mu / 2) / c is the right one (reviewer's check F:
at mu = 0.001, c = 0.01 the Airy mean is -0.125, the exact mean 0.048,
the Poisson mean 0.050). For large N the class frequencies p_x satisfy the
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

Scalings: (mu / c)^(1/3) in the rates, none in time. In size, (ln N)^(2/3)
is an intermediate law, good for N up to about 10^7 and l of at least 1,
the range checked. Further out the exact tail ratio p_x / p_(x-1) falls
as (mu / 2) / (mu + c (x - mean)) and then as exp(-c x), more slowly
than the Airy form, and the Airy level is low by 1 at N = 10^6 to 10^15
and by 2 at N = 10^30 for l = 1.7 (reviewer's check F).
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

My pre-registered guess here (a Poisson-like law with mean (mu/2)/c) is
wrong for mu greater than c, which is every case I ran: it ignores steps
down, and its frontier level is too high by 1 to 30 steps (check 5, last
column). It is right for mu less than c, where steps down are rare
because almost everyone is at 0.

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
The ratio equals exact Wright-Fisher fixation probabilities to four
figures (reviewer's check F); for the Moran scheme the exponent is N - 1
(Sella and Hirsh 2005 through Manhart and Morozov 2012, as read by the
reviewer). Checks 5 and 5b: geometric law confirmed at N c = 0.1 and 0.5
(class probabilities within 0.014; at N c = 0.1 the simulated mean of
the most common class is 4.06 against a predicted 4.69, a gap that is
either the finite N mu of 0.09 or noise); population mean 24.2 +- 1.9 against 25 and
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
spread is under 1.2 steps at all times. That agreement is particular to
these two cases. The theory allows a constant of order one: with Poisson
offspring (check 6, part iv, runs that survive) the mean differs from
the formula by -0.3 (mu = 0.1, m = 2), -0.7 (mu = 0.5, m = 2) and +0.3
to +0.4 (mu = 0.1, m = 1.3), with a spread of 0.9 to 1.7 steps; the
reviewer's check H gives -0.5 to +0.4 over other values. The theorem as
read by the reviewer (Addario-Berry and Reed 2009) assumes a bounded
number of offspring and is written for steps not on a lattice; steps of
one unit and Poisson offspring are outside what that paper proves.

Three remarks.

- The advance is linear in time only because numbers grow exponentially.
  Per birth it is logarithmic: M is about v log_m(births). With fixed N,
  births are N t and the frontier is about sqrt(mu births / N). "Matched
  births" therefore does not match the null; the history of population
  size has to be matched. This is the content of X01's warning and of the
  remark on Roberts 2013 in `knowledge/Q4.1.md`.
- (Simulated for one history, growth from one individual; R1 gives it
  only for expected counts.) Growth to a ceiling K followed by fixed
  size leaves no head start: from three doubling times on, the mean
  of M equals that of a population held at K from the start (check 6,
  K = 10^3 and 10^5, differences under 0.5 steps).
- In a growing population with the lower bound the minimum stays at 0,
  because nothing removes the simple forms. McShea's minimum test
  presupposes this case (section 7.2).

## 7. Telling a driven frontier from the null

Two alternatives are used for power. **Uniform drive**: every parent is
chosen with weight exp((s - c) x), so every individual is driven and the
whole population climbs. **Minority drive** (check 9): a share f = 0.1 of
births are into a contested niche where the parent is chosen with weight
exp(s x); all other births choose the parent with weight exp(-c x), cost
and no return. With a strong preference in the niche (s = 0.5 per unit)
about a tenth of the population climbs and half stays at capacity 0,
which is the pattern leaf 4.1 asks about.

### 7.1 A rise alone is not evidence, for any statistic

Under the null the mean rises (as E[Y_t], exactly), the frontier rises
(sections 4 and 6), the minimum rises once the cloud leaves the floor,
and the record high rises faster than any of them. So the raw value or
raw growth of none of these is evidence of an advantage. This is what
K07 shows for the mean, and it is equally true of the frontier.

Against a matched null the picture is different, and my first report had
it wrong for the mean. Compared with the same simulated null, or ranked
against its own shadows (7.3), the mean has the same power as the
frontier under uniform drive: 0.20, 0.26, 0.59 (N s = 1) and 0.90, 0.99,
1.00 (N s = 5) at N mu = 0.1, against 0.11, 0.18, 0.55 and 0.79, 0.98,
1.00 for F (reviewer's check E); in check 9 (N s = 5, N mu = 0.1, t = N,
5 N, 10 N, 20 N) the mean ranked against its shadows rejects in 0.20,
0.57, 0.82, 0.98 of runs and F in 0.07, 0.44, 0.76, 0.97.

Why the frontier is still the quantity of interest: it is the object of
leaf 4.1, and it responds when only a minority climbs. Under minority
drive at N mu = 10 (check 9; t = N, 5 N, 10 N, 20 N), F ranked against
shadows rejects in 0.89, 0.80, 0.71, 0.78 of runs and the mean in 0.24,
0.19, 0.42, 0.72; against simulated null (a), F rejects in 0.94, 0.80,
0.71, 0.78 and the mean in 0.29, 0.06, 0.32, 0.79. Against the
cost-matched null (b) both do well (F 0.90 to 0.99, the mean 1.00),
because under that null the mean hardly varies.

Statistics that do not separate even against a matched null:

- **The growth law** (X01). Under the null the frontier grows as
  sqrt(t ln N) early, sqrt(t) late, linearly with exponential growth in
  numbers or with upward-biased variation, and not at all with a cost.
  Per run, the log-log slope of F between t = 10 N and 50 N has null
  median 0.4 and 5% and 95% points -0.4 and 1.1 to 1.25; a driven
  frontier gives 1.0. Power 0.00 to 0.33 (check 7; reviewer's check E).
- **Acceleration** (K08). Not simulated by me or the reviewer; the
  exponent result is the nearest evidence.
- **Range and skewness of one population.** Range has power 0.00 to 0.06
  in check 7 and up to 0.22 in the reviewer's check E; it falls under a
  driven frontier (5.7 against 6.8 at N mu = 10), consistent with
  shorter lines of descent under selection (Brunet, Derrida, Mueller and
  Munier 2006, abstract). Skewness of a snapshot has null standard
  deviation 0.69 and power 0.00 to 0.05.

### 7.2 McShea's three tests, restated for a sustained maximum

(McShea 1994 was read as an abstract only, by me and by the reviewer;
the description of the tests also draws on Gregory 2008, through a
tool's account.)

- **Minimum test.** As stated it is a test for a population that
  diversifies without replacement (case c). In a population of limited
  size the cloud is coherent, and the sustained minimum is above 0 in 58
  to 89% of null runs at t = 50 N (check 7; 59 and 83% in the reviewer's
  check E), and in 99 to 100% with upward-biased variation and no
  advantage. It would call the null "driven". What replaces it: compare
  the frontier with shadows on the same lines of descent (7.3).
- **Ancestor and descendant test.** Becomes: on a line of descent chosen
  without regard to capacity, count the steps up and down taken from
  capacity 1 or more. Under null (a) each counted step is a fair coin
  given the past (proved: the direction of a step is independent of the
  genealogy and of which line was drawn). The number of counted steps is
  random and depends on earlier outcomes, so the count of ups is not
  exactly binomial. (My earlier sentence, that it is exactly binomial if
  the line never returns to 0, was wrong: conditioning on never
  returning favours upward steps.) The binomial reference was
  conservative in every case tried: size 0.001, 0.018, 0.034, 0.039,
  0.045 for mu t of 3, 10, 30, 100, 500 on 200,000 walks (reviewer's
  check G); 0.00 to 0.05 in check 7. Under null (b) the up-fraction is
  below 1/2 (0.05 to 0.32 in check 7), so the test against 1/2 stays
  valid. The line must not be chosen by its capacity: on the line of a
  holder of the greatest capacity the up-fraction under null (a) is 0.51
  to 0.54 at N mu = 10 and 0.55 to 0.75 at N mu = 0.1, and the test
  rejects in 8 to 11% of null runs at N mu = 10 instead of 5% (check 7).
- **Subclade test.** McShea's test is on subclades drawn from the tail.
  Mapping it to the skewness of a whole population clear of the floor is
  my interpretation. Mean 0 under the null by symmetry (proved), but one
  population is one lumpy sample (7.1). It needs many independent
  populations and was not taken further.

### 7.3 The shadow comparison, and what a rejection shows

Give every individual S extra traits that start equal to its capacity, are
inherited through the same births, vary by the same rule (A2, A3, and a
ceiling if there is one) and affect nothing. The null of this comparison
is **"capacity affects nothing"**: not who reproduces, not when, not how
many are born. Under it, given the genealogy and everything else in the
model, capacity and each shadow are independent copies of one variation
process, so they are exchangeable and, for any statistic T computed in
the same way from each trait,

  P(T of capacity > T of every shadow) <= 1 / (S + 1)   (proved),

whatever the population's size history, structure, or selection on other
traits. T may be the frontier F, the mean, a first-passage time (with
"earlier than every shadow"), or anything else; the statistics of 7.1
are useless as raw values, not as shadow ranks. This is the comparison
leaf 6.4 asks for with population history held fixed exactly.

Known under other names: simulating neutral markers down a realised
pedigree is "gene dropping" (credited to MacCluer and others 1986, as
read by the reviewer), ranking an observed statistic among exchangeable
simulated ones is a Monte Carlo test (Barnard 1963, from memory, not
checked), and its exact size is the standard property of such tests. A
neutral twin that copies the timing of births and deaths is the "neutral
shadow" of Bedau, Snyder and Packard 1998, which carries no extra traits
and uses no rank test. What is new here is the application to a
sustained maximum.

Size. Check 8 with S = 19: rejection 0.040, 0.045, 0.055 under null (a)
at N mu = 10 (nominal 0.05, standard error 0.015), 0.000 to 0.015 at
N mu = 0.1 (ties), 0.000 to 0.005 under null (b). Reviewer's check D,
3,000 runs each: 0.037 to 0.050, including steps of two sizes, 60% of
steps upward, and a second heritable trait under selection.

**What a rejection shows.** That capacity affects the genealogy: who
reproduces, or when. It does not show that capacity gives its bearer an
advantage, and it does not show that any advantage comes from
forecasting. The reviewer's check D4 makes the first gap concrete: no
individual is given any advantage, but the whole population's rate of
turnover depends on mean capacity.

- When turnover slows as capacity rises, capacity's mean rank among 19
  shadows is 10.4 and 10.7 (null 9.5); when it speeds up, 8.9 and 8.1.
  The single-run rule kept its size (0.028 to 0.051).
- A rule that sums ranks over R runs does not: a shift of about 1.2
  ranks per run would reject in most cases by about 150 runs, with no
  advantage to any bearer.
- In the other direction, capacity that speeds everyone's turnover
  lowers its own rank, so the comparison is biased against a real
  advantage in models where captured energy is spent on faster
  reproduction by all.

### 7.4 Power under uniform drive (simulated; N = 100, one run, 5% one-sided)

| N mu | N s | t | frontier vs simulated null (a) | shadow rank, S = 19 | up-fraction, one line |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 1 | 10 N | 0.11 | 0.16 | 0.00 |
| 0.1 | 1 | 20 N | 0.36 | 0.21 | 0.01 |
| 0.1 | 1 | 50 N | 0.41 | not run | 0.31 |
| 0.1 | 5 | 10 N | 0.81 | 0.81 | 0.20 |
| 0.1 | 5 | 20 N | 1.00 | 0.95 | 0.84 |
| 10 | 1 | 5 N | not run | 0.95 (0.92 in the reviewer's 1,000 runs) | not run |
| 10 | 1 | 10 N | 1.00 | 1.00 | 1.00 |
| 10 | 5 | 10 N | 1.00 | 1.00 | 1.00 |

Checks 7 and 8. The reviewer reproduced these with new seeds within
sampling error and found that power depends on N mu, N s and t / N only
(N = 30, 100, 300). Critical values in check 7 are 95% points of 300
null runs; for the discrete statistics at N mu = 0.1 the size is then
below 5% and power moves in jumps.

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

### 7.5 Power under minority drive (simulated; check 9)

N = 100, f = 0.1, N c = 5, 200 runs, F with w = 10 and k = 5, at t = N,
5 N, 10 N, 20 N. "Shadows": rank above all 19; "(a)", "(b)": above the
95% point of that simulated null.

| N mu | preference in the niche, s per unit | F reached | share at capacity 0 | F: shadows | F: (a) | F: (b) | mean: shadows | mean: (a) | mean: (b) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 | 0.5 | 13, 68, 125, 273 | 0.43 to 0.53 | 0.89, 0.80, 0.71, 0.78 | 0.94, 0.80, 0.71, 0.78 | 0.99, 0.92, 0.90, 0.91 | 0.24, 0.19, 0.42, 0.72 | 0.29, 0.06, 0.32, 0.79 | 1.00 throughout |
| 10 | 0.2 | 2.5, 3.1, 5.0, 11.2 | 0.47 to 0.48 | 0.00 to 0.07 | 0.00 to 0.07 | 0.40 to 0.45 | 0.00 to 0.01 | 0.00 to 0.01 | 0.31 to 0.55 |
| 10 | 0.05 | 1.8 to 1.9 (null (b): 1.7) | 0.54 to 0.55 | 0.00 | 0.00 | 0.07 to 0.13 | 0.00 | 0.00 | 0.10 to 0.17 |
| 0.1 | 0.5 | 0.2, 0.7, 1.4, 2.8 | 0.90 down to 0.30 | 0.03, 0.10, 0.13, 0.34 | 0.01, 0.03, 0.16, 0.30 | 0.23, 0.17, 0.74, 0.87 | 0.12, 0.14, 0.15, 0.28 | 0.14, 0.14, 0.11, 0.32 | 0.25, 0.52, 0.77, 0.89 |

Reading. A minority climbs only when the preference inside the niche is
strong; with s = 0.05 per unit (the N s = 5 that sufficed under uniform
drive) nothing climbs and nothing is detected. When a minority does
climb with frequent variation, the frontier against its shadows detects
it in 71 to 89% of runs from t = N on, and the mean much less often
until late. Against the cost-matched null both statistics do better
than against shadows or null (a), because the shadows carry no cost. A
weakly climbing minority (s = 0.2) is seen only against the cost-matched
null, and then in under half of runs. Power below 1 at s = 0.5 although
the average F is far above the null is not explained here; the
distribution of F across runs was not examined.

### 7.6 Under a ceiling (simulated; check 10)

Uniform drive, N = 100, ceiling 12, S = 19, w = 10, k = 5.

| N mu | N s | height of F above all shadows, at t = N/2, N, 2 N, 5 N, 10 N, 20 N | time at which F first reaches the ceiling earlier than all shadows, within 20 N |
| --- | --- | --- | --- |
| 10 | 0 (null) | 0.01, 0.04, 0.03, 0.01, 0.00, 0.00 | 0.04 |
| 10 | 1 | 0.05, 0.23, 0.36, 0.04, 0.00, 0.00 | 0.49 |
| 10 | 5 | 0.47, 0.92, 0.69, 0.04, 0.00, 0.00 | 0.99 |
| 0.1 | 5 | 0.05, 0.05, 0.14, 0.40, 0.74, 0.98 | 0.09 (the ceiling is reached in 9% of runs) |

With frequent variation the shadows reach the ceiling within a few N
(section 4.6) and the height test loses all power from 5 N on; the
first-passage form keeps it. With rare variation neither the null nor
the driven frontier is near the ceiling within 20 N and the height test
is the one to use. `ceiling_check` says which regime applies.

## 8. Where this is incomplete

- The laws of the half-width H_k and of the window loss B_w are measured,
  not derived, apart from the Brownian limit of B_w. Their dependence on
  N, t / N and k / N (sections 3, 4.1, 4.4) is a property of a walk on
  the population's genealogy and would follow from the extreme of a walk
  indexed by the Kingman tree at finite N.
- Between t = N / 3 and t = 5 N only the bound and simulation are
  available.
- In case (b) the fluctuations of the frontier and the effect of the
  window are simulated only; stationarity for G much less than 1 rests
  on two time points; the regime of l below 1 was examined by the
  reviewer, not by me.
- Under a ceiling the stationary law of F is simulated for one case.
- The minority alternative is one construction with one f, one cost and
  three strengths; why F fails to reject in 10 to 30% of runs at the
  strongest was not examined. An advantage that depends on what others
  hold was not otherwise modelled.
- The share-of-window variant (q < 1), acceleration (K08), recombination
  and spatial structure are not treated.
- The second half of the smallest next question in `knowledge/Q4.1.md`,
  whether the nested ladder exceeds the null, was outside the brief.
- No source was read in the original; every reading is a tool's account,
  an abstract or the repository's notes.

## 9. Sources and what was read

Read by me, before web access was suspended (a search tool's account
unless stated):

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

Read by me after the review, when web access was restored:

- Lawson and Jensen, "Evolution as diffusion in type space", arXiv
  q-bio/0609009: a tool's account of the paper. Fixed size N on the
  integers, one death and one birth per step, unit steps; a peak of
  width of order sqrt(N p) and a centre that performs a random walk
  whose rate per generation does not depend on N. No boundary, no
  extreme of the population, no persistence window.

Confirmed by the reviewer against a source (reading levels as the review
gives them; I did not open these):

- Addario-Berry and Reed 2009, arXiv 0712.2582 (a tool's account of the
  full text): the expected extreme of a branching random walk is linear
  with a correction of 3 / (2 theta) times ln t; credits Hammersley,
  Kingman and Biggins for the speed and Bramson 1978 for the Brownian
  case, and cites Hu and Shi. Assumes bounded offspring numbers and is
  written for steps not on a lattice.
- Sella and Hirsh 2005, through Manhart and Morozov 2012 (a tool's
  account): exponent 2 (N - 1) for haploid Wright-Fisher, N - 1 for
  Moran.
- Lynch and Hill 1986 (abstract): variance and divergence of a neutral
  trait, consistent with R2.
- Hallatschek 2011, arXiv 1105.5581 (a tool's account): the scaled
  population size N D^(1/3); credits Tsimring, Levine and Kessler 1996,
  Cohen, Kessler and Levine 2005 and Rouzine and others for the
  fitness-wave models.
- MacCluer and others 1986, gene dropping (credited in a paper the
  reviewer read through a tool's account).
- Feng and Xiong 2013; Boenkost and Tourniaire, arXiv 2404.17527 (tools'
  accounts): fixed-size particle systems; no sustained maximum or window
  found there.
- By title in search listings only: Kingman 1976, "Coherent random walks
  arising in some genetical models"; Ohta and Kimura 1973; Aïdékon 2013.

Could not be opened: Dawson and Hochberg 1982 at Project Euclid and
Kingman 1976 at Scilit (both returned an automated-access challenge).

Still from memory, not checked against the source, and needing
verification before they are relied on: Moran 1975; Kimura 1962; Kimura
1968; Haigh 1978 (the Poisson balance, which is the right form for mu
below c); Brunet and Derrida 1997; Desai and Fisher 2007; Lévy's
identity for the running maximum of Brownian motion; Dawson and Hochberg
1982; Barnard 1963 (Monte Carlo tests); Stanley 1973 and Gould (the
passive rise of a maximum away from a lower wall); the many-to-one
formula and the Airy solution for a linear potential with a wall (no
named source). Hammersley 1974, Kingman 1975, Biggins 1976, Bramson 1978
and Hu and Shi 2009 are known here only through the credits in
Addario-Berry and Reed.
