---
id: I004
date: 2026-12-18
status: reviewed
---

# Review: the neutral null for a moving frontier

Written by a reviewer who did not build the work. Reviewer's scripts are in
`review/`, their printed outputs in `review/out/`; each script names its
seed. Symbols as in the report: N individuals; capacity x = 0, 1, 2, ...;
mu, the chance that a birth changes capacity; t, time in generations; c,
cost per unit of capacity; s, return per unit of capacity; w, persistence
window; k, occupancy threshold; F(t; w, k), the sustained maximum (the
smallest, over the window, of the k-th largest capacity); Y_t, capacity
along one line of descent with no selection; l = (mu / (2c))^(1/3);
G = N^3 mu c^2; h, the cloud half-width in units of sqrt(N mu).

## Summary of verdicts

| Result | Verdict | Reason in one line |
| --- | --- | --- |
| Order of work (rule 1) | Stands | `prereg.md` committed at 00:34:44, first check at 01:13:11, not edited since |
| R1 many-to-one identity and tail bound | Stands | Proof is right; survives overlapping generations, a reflecting bound, steps of any size and unequal rates, provided Y is the walk of the scheme in use |
| R2 neutral cloud (variance, centre) | Stands | Proofs right for the Wright-Fisher scheme; under the Moran scheme the variance is mu N / 2 |
| R2 half-width "about 1.9", "does not keep growing" | Stands narrowed | h runs from 1.6 to 1.9 with N and t / N at k = 1 and is about 1.0 at k = N / 10 |
| R3 long-time frontier formula | Stands narrowed | Mean holds within about 15% out of sample for k <= 5; the spread and 95% formulas overstate by 5 to 20%; N is the coalescent size, not the census size; the pre-registered 10% criterion is failed in some rows and this is not said |
| R4 rare variation | Stands | Reproduced; third time point (9.97 against 9.28) omitted from the report |
| R5 short times | Stands | Reproduced |
| R6 window loss, 0.9 sqrt(mu w) | Stands narrowed | 0.8 to 1.0 for N mu >= 9; 1.0 to 1.5 at N mu of 1 to 3 with k = 1 |
| R7 stationarity with a cost | Stands | Shown for G much greater than 1; asserted, with two time points, for G much less than 1 |
| R8 Airy profile, (ln N)^(2/3) | Stands with a missing condition | Needs l of about 1 or more (mu of about 2c or more); for mu less than c the pre-registered Poisson form is the right one; (ln N)^(2/3) is not the large-N law |
| R9 drift limit, geometric law | Stands | The ratio exp(-2 (N - 1) c) matches exact fixation probabilities to four figures |
| R10 growing population | Stands narrowed | Formula right; "to 0.1 step with no fitted constant" holds only for the two cases run; Poisson offspring was pre-registered and not run |
| Shadow rank test: size | Stands | Size 0.037 to 0.050 in 3,000 runs each, including larger steps, unequal rates and selection on a second trait |
| Shadow rank test: power | Stands | Reproduced within sampling error; depends on N mu, N s and t / N only (N = 30, 100, 300) |
| Shadow rank test: what a rejection shows | Does not stand as worded | It shows that capacity affects the genealogy, not that it gives its bearer an advantage; summed ranks shift when capacity changes everyone's rate of turnover |
| Up-fraction test | Stands | Conservative in every case tried; the stated condition for exactness is wrong |
| "Growth exponent, minimum, range, skewness, record high do not separate" | Stands | Reproduced at N = 200; range has power up to 0.22, not 0.06 |
| "The mean does not separate" | Does not stand as worded | Against the same simulated null the mean has the same power as F under the alternative used |
| "The frontier moves while the simplest persist lies outside all three nulls" | Does not stand | Null (a) gives exactly this in 90% of runs at t = N, 53% at 5 N, 17% at 50 N |
| Test procedure usable without the derivation | Stands narrowed | Routes A and B can be followed; several things a user needs are missing (below) |

## Reproduction

All ten scripts in `checks/` were copied to a scratch folder and rerun
with the committed seeds. All ten outputs are byte-identical to the
committed files in `checks/out/`. Total running time was under seven
minutes on one core, so the report's "under four minutes" each is true.

The figures in the report's tables were compared with the outputs. They
match, with these exceptions.

- "Bound not exceeded in 1,805 cells" should read "not exceeded by more
  than three standard errors". The output records simulated-to-bound
  ratios up to 1.57 in far-tail cells, which is noise, but it is not "not
  exceeded".
- Row 5 quotes two of the three time points. The third (t = 50,000) gives
  9.97 against an exact 9.28, 1.5 standard errors high.
- Check 5 (iii) at N c = 0.1 gives a simulated mean of 4.06 against a
  predicted 4.69. The report quotes only the class probabilities. The
  prediction itself is right (reviewer check F), so the gap is the
  finite value of N mu (0.09) or noise; it should be reported.
- "The minimum leaves the bound once t exceeds a few N" is contradicted by
  check 3 itself: at t of 5 to 7.5 N the minimum is still 0 in 58 to 61%
  of runs, at 20 to 30 N in 33 to 38%.

## Built-in answers

No rule refers to prediction or rewards it. Capacity is a label that may
carry a cost. The driven alternative (parent weight exp(s x)) builds in an
advantage on purpose, for power only. One consequence is not stated: under
that alternative every individual is driven and the whole population
climbs. That is the opposite of the pattern leaf 4.1 asks about (the
frontier moves while most stay simple), so the power figures say nothing
about an alternative in which only a minority climbs.

## Tuning

Set by hand: steps of one unit, equal up and down rates, the Wright-Fisher
scheme, exponential cost, w = 10, k = 5, 19 shadows, N = 100 for power.
The reviewer moved each.

- **Population size, variation rate, window, occupancy (check A).** N =
  300, 400, 500, 2,000, 3,000; N mu = 1, 3, 9, 250, 900; w up to 2 N; k up
  to N / 10. For k = 1 and w = 0 the implied h is 1.6 to 1.9 once t is at
  least 4 N and N mu at least 3 (1.3 to 2.2 at N mu = 1; 1.5 at t of N to
  2 N). The formula with h = 1.9 is too high in 18 of 20 rows, by up to 6
  steps. The spread formula sqrt(0.36 mu t + 0.5 N mu) and the 95% point
  are too high by 5 to 20% (more when w is comparable to t). For a test
  this is the safe direction. At k = N / 10, h is 0.8 to 1.2; the report
  gives h only for k of 1 and 5. The window coefficient is 0.8 to 1.0 for
  N mu of 9 or more, and 1.0 to 1.5 for N mu of 1 to 3 at k = 1, outside
  the stated 0.64 to 1.06. The constants were not tuned to the runs shown,
  but "about 1.9" is the top of the range, not its middle.
- **Reproduction scheme (check B).** Under the Moran scheme (one birth and
  one death per event) the identity R1 holds (largest |z| 1.2 and 2.5 over
  59 levels) when Y is the Moran line of descent. The cloud variance is
  4.6 and 12.5 where mu (N - 1) is 9.9 and 29.9 and mu N / 2 is 5 and 15.
  The report's formula with the census N overstates the mean frontier by
  1.7 to 4.3 steps (implied h 1.1 to 1.4); with N / 2 it is within 0.7
  steps in five rows of six (1.3 steps high at t = 3 N). So N in every fixed-size formula is the
  coalescent size, N divided by the variance of offspring number.
- **Step sizes and unequal rates (check C).** The identity and the bound
  hold for steps of 1 and 2, rare jumps of 5, and unequal rates (largest
  |z| 2.9 over 550 cells; no violation of the bound in 984 cells). With mu
  replaced by the variance of the step per birth, the long-time formula
  gives h of 1.7 to 2.0 at t of 5 N or more. With 60% of steps upward and
  no advantage, the frontier rises linearly, its log-log slope has median
  0.74 (5% and 95% points 0.53 and 0.89), and the minimum is above 0 in
  99 to 100% of runs from 5 N on. With 60% of steps downward the frontier
  is stationary near 8.7 and the minimum stays at 0. A first version of
  this check produced z-scores of 37 to 71; they came from far-tail levels
  where the count is 0 in all but one run, not from the identity. The
  script now compares only levels holding 3 to 97% of the population, and
  says so. `checks/check1_many_to_one.py` has the same weakness in
  principle (it includes levels with an expected count of 0.05) but its
  runs are short and its z-scores are sound.

## Measurement

F is computed correctly in both code bases (the k-th largest from
cumulative counts; the minimum over the window). The exact walk law was
checked against simulated population means in every reviewer run.

Rule 3 is not met for later use: the functions a later iteration is told
to call (`simulate_wf`, `walk_dist`, `sustained`) live in an iteration's
`checks/` folder, not in `lib/` with tests.

Critical values in check 7 are the 95% points of 300 null runs. For the
discrete statistics at N mu = 0.1 (F of 0 to 5) the size is then below 5%
and power moves in jumps (0.36 at 20 N, 0.41 at 50 N); this is a property
of the statistic, not an error.

## Each derivation

**R1, the many-to-one identity.** Correct. The induction needs only that
the choice of parent does not depend on capacity and that every birth
applies the same kernel; the kernel may reflect, take steps of any size or
be biased. With overlapping generations the walk must be the one a line of
descent actually follows: a line passes through a birth with probability
1 / N per event, so the number of steps in a generation is random. The
proof as written says "mean offspring number times e_t K", which is the
discrete-generation case; the Moran case is e_(t+1) = e_t ((1 - 1/N) I +
K / N) and should be stated. One condition is missing from the statement:
population size must not depend on the capacities present. If it does
(capacity changes how many are born), E[N_t] cannot be factored out. The
tail bound is valid for any time in the window, so the remark on
stochastic monotonicity is not needed for validity; it is correct for mu
at most 1 and a start at 0.

**R2, the cloud.** Both exact statements are correct for the Wright-Fisher
scheme without a bound. The half-width is measured, and "does not keep
growing" rests on two decades of N. It is expected on theoretical grounds
(the genealogy comes down from infinity and the sum over time scales
converges), with a correction of order ln(N mu) / ln ln(N mu) steps that
vanishes relative to sqrt(N mu). h depends on N at fixed N mu (1.76 at
N = 100, about 1.95 at 1,000 and above) and on k / N.

**R3, long times.** Correct as an asymptotic statement. Two conditions are
missing. First, N is the coalescent size (check B). Second, the error of
the formula is of relative order sqrt(N / t): at t = 5 N the cloud term
(1.9 sqrt(N mu)) is larger than the walk term (1.78 sqrt(N mu)), so the
statement that the frontier is "almost independent of population size" is
true only for t of about 100 N or more. The pre-registration said the
approximation would be "reported as failed" where the mean differs from
the formula at fixed h by more than 10% of the leading term. In the
theorist's own check 3 this happens at N = 1,000, mu = 0.1, t = 10 N
(41.1 against 44.2, leading term 25.2) and N = 1,000, mu = 0.01, t = 30 N
(18.3 against 19.8, leading term 13.8), both within two standard errors.
In check A it happens clearly at N = 300, mu = 0.03, t = 5 N and 10 N
(10.0 against 11.1 and 12.1 against 13.3, leading terms 5.4 and 7.6,
standard errors 0.3). The report says "held" without applying its own
criterion.

**R4, rare variation.** Correct. The claim that a window of 10 removes
doomed variants is approximate: a new variant survives 10 generations
with probability near 0.2, so at k = 1 a small excess remains (0.03 to
0.7 here, inside the noise). k of at least 2 removes most of it.

**R5, short times.** Correct.

**R6, the window.** The Brownian limit is correct (the drop of the running
minimum of a path with variance mu per generation has mean
sqrt(2 mu w / pi)). The frontier is not such a path at short windows: its
short-time fluctuations come from the edge of the cloud. The measured
coefficient is therefore empirical; see Tuning for its range.

**R7 to R9, cost and no return.** The continuum balance, the no-flux
condition, the consistency of the mean and the tail exponent were
rederived and are correct. Three points.

1. *Missing condition.* The continuum form needs l of about 1 or more.
   Check F against the exact balance: at mu = 0.001, c = 0.01 (l = 0.37,
   G above 100 for any N above 1,000) the Airy mean is -0.125, the exact mean
   0.048 and the pre-registered Poisson mean 0.050; at mu = 0.02, c =
   0.05 they are 0.096, 0.173 and 0.200. So "the Poisson form was wrong"
   is true for mu greater than c and false for mu less than c, where it
   is the Airy form that fails. The report's regime label is G alone.
2. *The size law.* (ln N)^(2/3) is an intermediate law. On the lattice
   the exact tail ratio p_x / p_(x-1) falls as (mu / 2) / (mu + c (x -
   mean)) and then as exp(-c x), more slowly than the Airy form at first.
   At mu = 0.1, c = 0.01 the exact ratio at x = 30 is 0.118 against the
   Airy 0.093. The frontier level from the Airy profile is then low by 1
   at N = 10^6 and 10^15 and by 2 at N = 10^30 (l = 1.7); by 2 to 3 at
   N = 10^15 to 10^30 for l = 1. For N up to 10^7 and l of at least 1 the
   profile is right to within one step, which is the range the checks
   covered. The sentence "grows as (ln N)^(2/3), not ln N / ln ln N"
   should be limited to that range.
3. *The drift limit.* Correct. Exact fixation probabilities in a
   Wright-Fisher population of 30 give ratios 0.8242, 0.3803 and 0.0209
   at N c = 0.1, 0.5 and 2, equal to exp(-2 (N - 1) c) to four figures.

**R10, growing numbers.** The speed and the coefficient 3 / (2 theta*) are
the published ones (see Novelty). Check H: with other values the mean of
the maximum differs from v t - (3 / (2 theta*)) ln t by a constant of
-0.1 (mu = 0.02, m = 2), -0.2 (mu = 0.3, m = 3), -0.5 (mu = 0.9, m = 2),
-0.3 (Poisson offspring, m = 2) and +0.3 to +0.4 (Poisson, m = 1.3); the
spread reaches 1.4 to 1.6 steps. The theory allows a constant of order
one, so the agreement "to 0.1 step with no fitted constant" is particular
to the two cases run. The pre-registration named Poisson offspring; it was
not run and the deviation is not listed. "No head start" is simulated for
one history (growth from one individual); it follows from R1 only for
expected counts.

## The test procedure

**Size of the shadow test (check D).** The exchangeability argument is
right: given the genealogy and everything else in the model, capacity and
each shadow are independent copies of the same variation process, so
shared ancestry correlates them without favouring any. Measured rejection
rates, 3,000 runs each, nominal 0.05: 0.041 and 0.037 (N = 50, mu = 0.3);
0.041 and 0.050 (N = 60, mu = 0.05, w = 30, k = 2); 0.042 and 0.037
(steps of 1 and 2, 60% upward); 0.041 and 0.047 (a second heritable trait
under selection with N s = 5). Standard errors are 0.004. The size is at
or below nominal in every case, and the mean rank of capacity among the
shadows is 9.4 to 9.7 against 9.5.

**Power (checks D, D2).** Report against reviewer, new seeds: 0.81 and
0.95 against 0.76 and 0.96 (N mu = 0.1, N s = 5, t = 10 N and 20 N); 0.16
and 0.21 against 0.13 and 0.21 (N s = 1); 0.95 against 0.92 in 1,000 runs
and 0.93 with the theorist's own function in 500 runs (N mu = 10, N s = 1,
t = 5 N). At N = 30 and N = 300 with N mu, N s and t / N held, power is
0.72 and 0.75 at 10 N and 0.95 and 0.94 at 20 N. The stated power is
reproducible; 0.95 at N mu = 10 is better quoted as 0.92.

**A model where capacity changes what others meet (check D, part D4).**
No individual is given any advantage; the chance that a time step is a
generation for the whole population depends on mean capacity. When
turnover speeds up with capacity, the mean rank of capacity among 19
shadows is 8.9 and 8.1 (null 9.5) and the rejection rate 0.035 and 0.028.
When turnover slows with capacity, the mean rank is 10.4 and 10.7 and the
rejection rate 0.051 and 0.049. A control with constant turnover gives 9.6
and 9.5. The standard error of a mean rank is 0.13. So:

- The single-run rule (capacity above all 19 shadows) kept its size here.
- The summed-rank rule for R runs does not: a shift of 1.2 ranks per run
  is 0.2 standard deviations, enough to reject in most cases by about 150
  runs, with no advantage to any bearer.
- In the other direction, capacity that speeds everyone's turnover lowers
  its own rank, so the test is biased against a real advantage in models
  where captured energy is spent on faster reproduction by all.

The null of route A is "capacity affects nothing". A rejection shows that
capacity affects who reproduces or when. The report's "routes A and C
show an advantage to capacity" is stronger than that.

**Route B in such a model.** Removing the return changes the population's
size and turnover as well as the advantage, so the two arms differ in
population history. The rank-sum test is still valid as a test that the
ablation changes F, but leaf 6.4's "population history fixed" is not met
by route B, and a larger or faster population has a higher null frontier
(R3, R5). The procedure should say that N and the number of births are to
be reported for both arms and, where they differ, route A applied within
each arm.

**Route C.** Three problems. (1) `simulate_wf` takes one fixed N; the
procedure's "or its history of N" cannot be done with it. (2) The warning
covers only offspring numbers that vary more than in A4, which is the
safe direction (smaller coalescent size, lower null). The unsafe
direction is not mentioned: if offspring numbers vary less, or
individuals persist and vary in place without replacement, the null
frontier is higher (up to sqrt(2 mu t ln N) for all t) and the reference
null rejects too often. (3) The quick screen with the bound is valid in
all these cases provided Y is the walk of the model's own scheme.

**Up-fraction (check G).** The line of descent of an individual drawn at
random is exactly Y under null (a), so the size was measured on 200,000
single walks: 0.001, 0.018, 0.034, 0.039, 0.045 for mu t of 3, 10, 30,
100, 500. It is conservative throughout. The statement that the count is
"exactly Binomial(n, 1/2) if the line never returns to 0" is wrong as
written (conditioning on never returning favours upward steps); the right
statement is that each counted step is a fair coin given the past, the
number of counted steps is random, and the binomial reference was
conservative in every case tried.

**What it cannot detect.** Stated: slow frontiers, a return that only
offsets a cost, the reason for an advantage, anything about predictive
information. Not stated:

- An effect of capacity on the whole population's size or turnover
  (above).
- A ceiling on capacity. Check 4 has the null maximum at 11 by t = 100
  and 18 by t = 300 for N = 10^4, mu = 0.1. A model whose capacity stops
  at 12 would have capacity and shadows all at the ceiling within a few
  hundred generations, and no route has power. This matters for the
  suggested next question (the partner model's classes run from 0 to 12
  bits).
- An advantage confined to a minority, or one that depends on what
  others hold. No power was computed for it.
- Capacity that is not a trait with its own variation rule but a
  quantity derived from the heritable state. No shadow can be defined;
  the report says this only for capability on a common task.

## The negative claims

Reproduced with the reviewer's simulator at N = 200 (check E).

- **Growth exponent.** Null median 0.35 to 0.43, 95% point 1.11 to 1.25;
  power 0.00 to 0.01 at N mu = 10 and 0.25 to 0.33 at N mu = 0.1.
  Confirmed.
- **Minimum test.** The sustained minimum is above 0 in 83% of null runs
  at 50 N (N mu = 10) and 59% (N mu = 0.1). Confirmed. With upward-biased
  variation and no advantage it is 99 to 100% (check C).
- **Range.** Power 0.06 to 0.12 at N mu = 10 and up to 0.22 at N mu =
  0.1, against the report's 0.00 to 0.06. Still not a usable statistic.
- **Record high.** Ratio to the current maximum 1.2 to 1.5 at N mu = 10
  and 2.1 to 3.0 at N mu = 0.1; "near pi / 2" holds only when mu t is
  much greater than 1.
- **Mean.** The mean under the null equals E[Y_t] (confirmed in every
  run). The verdict "does not separate" does not follow. Tested against
  the same simulated null, the mean has power 1.00 at N mu = 10 and 0.20,
  0.26, 0.59 (N s = 1) and 0.90, 0.99, 1.00 (N s = 5) at N mu = 0.1,
  against 0.11, 0.18, 0.55 and 0.79, 0.98, 1.00 for F. What K07 shows is
  that a rise in the mean is not evidence; exactly the same is true of F.
  The frontier is preferred for a different reason (it is the object of
  leaf 4.1 and it responds when only a minority climbs), and that reason
  was not tested.

**The qualitative claim.** The report says that in one competing
population none of the nulls gives "the frontier moves while the simplest
persist", because in (a) "the simplest are lost after a few N
generations", and concludes that P16's pattern lies outside the nulls.
Under null (a), N = 200, N mu = 10, the fraction of runs with F at least
3 and at least five individuals at capacity 0 throughout the window is
0.83 at t = N / 2, 0.90 at N, 0.70 at 2 N, 0.53 at 5 N, 0.36 at 10 N,
0.27 at 20 N and 0.17 at 50 N. Across check A the fraction of runs with
capacity 0 still present follows erf(1.34 sqrt(N / t)) within 0.08 for
N mu of 9 or more, and exceeds it by up to 0.2 for N mu of 1 to 3. For
any t up to about N the pattern is what null (a) produces almost always.
Downward-biased variation gives a stationary version of it. The claim
does not stand, and the inference drawn for P16 should be withdrawn until
P16's N, mu and run length are known.

## Alternative explanations

The work is a derivation, so the question is whether simpler accounts of
the simulated constants exist. h and the window coefficient are properties
of a walk on the population's genealogy; their dependence on N, k and the
reproduction scheme (above) is the simpler account of the spread the
report attributes to noise.

## Novelty

The nineteen citations given from memory were examined. The coordinator
opened web access during the review; sources were then read through
search and fetch tools only. Reading levels are given. Nothing was
downloaded from the shell.

Confirmed against a source:

- Addario-Berry and Reed 2009, arXiv 0712.2582 (a tool's account of the
  full text). The expected extreme of a branching random walk is linear
  in time with a correction of 3 / (2 theta) times the logarithm of time
  and a bounded remainder; the paper credits Hammersley, Kingman and
  Biggins for the speed and Bramson 1978 for the Brownian case, and cites
  Hu and Shi. Two conditions bear on check 6: the theorem assumes a
  bounded number of offspring and is written out for steps that are not
  on a lattice (the lattice case is said to be nearly identical). Steps
  of plus or minus one are on a lattice, and Poisson offspring are not
  bounded; the formula is used here outside what that paper proves,
  though within what Hu and Shi are said to cover for offspring numbers.
- Sella and Hirsh 2005, through Manhart and Morozov 2012 (a tool's
  account of the full text). The exponent is 2 (N - 1) for the haploid
  Wright-Fisher scheme and N - 1 for the Moran scheme; exact for Moran,
  approximate for Wright-Fisher. R9 uses it correctly.
- Bedau, Snyder and Packard 1998 (a tool's account of the full text). The
  neutral shadow copies the timing and number of births and deaths and
  chooses parents and victims at random; it carries no extra traits and
  uses no rank test. The report's description is accurate.
- McShea 1994 (abstract, through a tool). The three tests are as the
  report gives them. The subclade test is on subclades drawn from the
  tail, not on the whole population; the report's mapping to "skewness of
  a population clear of the bound" is an interpretation.
- Lynch and Hill 1986 (abstract, through a tool; the page did not show
  the authors). Within-population variance of order 2 N times the
  mutational variance and between-line divergence of twice the mutational
  variance per generation, independent of N. Consistent with R2.
- Tsimring, Levine and Kessler 1996, Cohen, Kessler and Levine 2005 and
  Rouzine and others: credited as the fitness-wave models in Hallatschek
  2011, arXiv 1105.5581 (a tool's account).
- Titles confirmed in search listings only, not opened: Kingman 1976,
  "Coherent random walks arising in some genetical models"; Ohta and
  Kimura 1973; Aïdékon 2013.

Not checked against any source (from the reviewer's memory they look
right in author, year and content): Moran 1975; Kimura 1962; Kimura 1968;
Haigh 1978; Brunet and Derrida 1997; Desai and Fisher 2007; Lévy's
identity; and, outside the nineteen, Dawson and Hochberg 1982. No
attribution looks wrong.

Claimed as new, and what is known under another name:

1. *The neutral cloud and its wandering centre.* Besides the genetics
   sources, Lawson and Jensen, arXiv q-bio/0609009 (a tool's account),
   treat exactly the Moran version on the integers: a peak of width near
   sqrt(N mu / 2) whose centre performs a random walk at a rate
   independent of N. It should be cited; it agrees with check B. The
   reflecting bound, the sustained maximum and the window were not found
   there or in two papers on fixed-size particle systems that a search
   returned (Feng and Xiong 2013; Boenkost and Tourniaire, arXiv
   2404.17527; tools' accounts). The passive rise of a maximum against a
   lower wall is an old idea in palaeobiology (Stanley 1973 and Gould,
   from memory, not checked).
2. *The number G.* Hallatschek 2011 (a tool's account) plots wave speed
   against the scaled population size N D^(1/3), D the diffusion constant
   in fitness. Here D = mu c^2 / 2, so G = 2 (N D^(1/3))^3. G is that
   literature's control parameter cubed, not a new number. The Airy
   profile against a wall is the textbook solution for a linear potential
   with a wall (from memory). The assembled stationary case was not found
   in a source.
3. *The shadow rank test.* Simulating neutral markers down the realised
   pedigree to get a null distribution is "gene dropping" in pedigree
   analysis (credited to MacCluer and others 1986 in a paper read through
   a tool's account), and ranking an observed statistic among
   exchangeable simulated ones is a Monte Carlo test (Barnard 1963, from
   memory, not checked). The application to a sustained maximum is the
   new part, and "exact size" is the standard property of such tests.
4. *False positives of the minimum test in a population of limited
   size.* Not found in a source; plausible as new in this form.

## Does the claim match the evidence

The standard claimed is explanation. For the nulls themselves it is met
within the stated model. Headline wording is stronger than the evidence
in five places.

- "Almost independently of population size" (candidate-principle
  paragraph): true for t of about 100 N or more; at 5 N the N-dependent
  term is half the mean, and for t below N the frontier grows with ln N.
- "It stands still at a level set by the cube root of variation over
  cost": true only for G much greater than 1 and mu greater than about
  2c.
- "Mean capacity: does not separate" and "P16's pattern is outside these
  nulls": see above.
- "Routes A and C show an advantage to capacity": see above.
- "Held" for prediction 3 without applying the pre-registered criterion.

Status labels (proved, derived, simulated, published) are otherwise
right. "Proved" for the up-fraction should be limited to the fair-coin
property.

## Use to the programme

A later iteration can follow routes A and B from the report alone. To be
safe it also needs:

1. The statistic and the reference simulator in `lib/` with tests
   (rule 3), and a version that accepts a history of N.
2. A definition of "generation" for models with overlapping generations
   or continuous time (N births, or the mean time between births on a
   line), since w is given in generations.
3. A rule for choosing w. "At least the lifetime of a doomed variant" is
   not a number; a neutral variant survives tau generations with
   probability about 2 / tau.
4. Critical values or code for the summed-rank rule, and the warning
   above about using it across many runs.
5. The meaning of N in route C (coalescent size) and both directions of
   error.
6. What to do when capacity has a ceiling, and a check that the null has
   not reached it by time t.
7. A statement of multiplicity across the three quantities of N002, not
   only across times.
8. The fact that any statistic, including the mean, can be ranked
   against its shadows; the list of statistics "not to use as evidence"
   applies to their raw values, not to their shadow ranks.
9. Power for an alternative in which a minority climbs and most stay
   simple.

## Not done

- Acceleration (K08) was not simulated by the theorist or the reviewer.
- The share-of-window variant of F was not examined.
- No model of the programme was run.
- Seven of the nineteen citations were not checked against a source
  (listed above, with Dawson and Hochberg 1982, which is not one of the
  nineteen). Twelve were confirmed, three of them by title only. No paper was read in the original; every reading is a
  tool's account or an abstract.
- Power under an alternative with a driven minority was not computed.

## Reviewer's checks

| Script | What it tests | Output |
| --- | --- | --- |
| `review/rev_A_outofsample.py` | Fixed-size formulas at other N, mu, w, k; how long capacity 0 persists | `out/rev_A.txt` |
| `review/rev_B_moran.py` | Overlapping generations: identity, cloud variance, frontier | `out/rev_B.txt` |
| `review/rev_C_steps.py` | Steps of 2 and 5, unequal rates: identity, bound, formula, exponent, minimum | `out/rev_C.txt` |
| `review/rev_D_shadow.py` | Shadow test: size (3,000 runs), hitch-hiking, turnover that depends on capacity, power at three N | `out/rev_D_size.txt`, `rev_D_tempo.txt`, `rev_D_power.txt` |
| `review/rev_D2_power_recheck.py` | One power figure with 1,000 runs and with the theorist's function | `out/rev_D2.txt` |
| `review/rev_E_negatives.py` | Exponent, minimum, range, record high, mean; frontier with the simplest present | `out/rev_E.txt` |
| `review/rev_F_cost.py` | Exact balance against the Airy and Poisson forms to N = 10^30; exact fixation ratio | `out/rev_F.txt` |
| `review/rev_G_upfraction.py` | Size of the up-fraction test on 200,000 walks | `out/rev_G.txt` |
| `review/rev_H_brw.py` | Constant term and spread for other m, mu and Poisson offspring | `out/rev_H.txt` |

`review/revlib.py` holds the reviewer's two simulators, written without
`checks/common.py`. All runs were one process on one core; the longest
took four minutes.

## Objections and resolution

| Objection | Severity | Resolution |
| --- | --- | --- |
| "The frontier moves while the simplest persist" is said to lie outside all nulls; null (a) produces it in 90% of runs at t = N and 17% at 50 N | Major | Open. Withdraw the paragraph and the inference for P16; replace "lost after a few N" with the probability erf(1.34 sqrt(N / t)) |
| "The mean does not separate" although against a matched null it has the power of F | Major | Open. Reword: a rise alone is not evidence, for the mean or for F; say why the frontier is used; add power for a driven minority |
| A rejection by route A is read as an advantage to capacity; summed ranks shift with no advantage when capacity changes everyone's turnover | Major | Open. Restate the null and what a rejection shows; add to "cannot detect"; warn on summed ranks |
| No treatment of a ceiling on capacity, which the next model has | Major for use | Open. Add the two-wall case or a check that the null is below the ceiling at t |
| Airy regime stated by G alone; fails for mu below about 2c, where the Poisson form holds; (ln N)^(2/3) is not the large-N law | Moderate | Open. Add the condition and the range of N |
| Fixed-size constants: h is 1.6 to 1.9 and about 1.0 at k = N / 10; spread and 95% formulas high by 5 to 20%; window coefficient up to 1.5 at N mu of 1 to 3; N is the coalescent size | Moderate | Open. Give ranges, state the direction of error, state the meaning of N |
| Pre-registered 10% criterion for prediction 3 not applied; exceeded in two of the theorist's rows and at N = 300 | Moderate | Open. Apply it and report the rows |
| Route C: no history of N in the code; unsafe direction of offspring variance not stated; code not in `lib/` | Moderate | Open |
| Route B does not hold population history fixed when capacity changes the environment | Moderate | Open. Report N and births per arm |
| Poisson offspring pre-registered and not run; "no fitted constant" particular to two cases | Minor | Open. List the deviation; give the range -0.5 to +0.4 |
| Up-fraction: stated exactness condition is wrong | Minor | Open. Reword; the test is conservative |
| Report figures: "bound not exceeded"; third time point of row 5; mean 4.06 against 4.69; range power | Minor | Open |
| R1 statement lacks the condition that population size does not depend on capacity, and the Moran form of the proof | Minor | Open |
| Lawson and Jensen; gene dropping; the scaled population size of the fitness-wave literature not cited | Minor | Open. Cite and adjust the novelty list |
| Seven of the nineteen citations still unverified | Minor | Open |
