---
id: I006
date: 2026-12-18
status: reviewed
---

# Review: the commitment lead

Written by a reviewer who did not build the work. Everything I computed is in
`review/` beside this file: six scripts (`R1` to `R5` and `R4b`) and their
outputs (`out_R*.txt`). Numbers quoted as mine come from those outputs.

Symbols, as in the report. The **supply** is what arrives for a consumer to
take; u is its deviation from the mean. The **lead** L is the time between
committing capacity and using it. a is a one-step correlation of the supply
and tau = -1/ln a the matching timescale; tau_c is the supply's correlation
time. P(L) is the fraction of the supply's variance that can be forecast at
lead L (P_F from the full state, P_inf from the whole own record), rho(L)^2
the fraction forecast from the present value alone (the **reactive**
consumer). K is capacity, H uptake, U the stock, F the feed. lambda is the
rate at which capacity is lost per unit of capacity, eta the yield of
capacity per unit taken up, R0 = eta phi Ubar / lambda the return number
(phi the uptake coefficient, Ubar the mean stock). beta = d ln H / d ln K is
the local returns to scale of uptake. tau_r is the time capacity takes to
relax after a change in supply (the **response time**); 1/lambda is the
**turnover time** of capacity. g is the strength with which a crowd modulates
its effort on a forecast; theta is I003's crowding coefficient (0.4585 at the
mean effort 0.5), so 1/theta is the activity at which a shared forecast has
lost its value (open access). eps is the relative amplitude of a two-state
supply. cv is the supply's or feed's coefficient of variation. In M01, T =
100 is the interval between switches of the feed, c = 0.25 the speed of the
travelling pattern, and "upstream" means toward smaller x, where the pattern
comes from.

## Summary of verdicts

| # | Result | Verdict | One-line reason |
| --- | --- | --- | --- |
| 1 | Reacting against committing: the loss is the variance, across the supply's components, of each component's decay over the lead; zero for one timescale | **Stands narrowed** (correct with three missing conditions) | Algebra right and rederived. "Tracking suffices for one timescale" needs: the supply read without noise; "one timescale" meaning one decaying mode of the supply as seen, not one physical source; and a cost on the size of the commitment. Known in substance (Becker, Mugler and ten Wolde 2015, which states the noise condition) |
| 2 | The access curve at lead L for one timescale, several, and long memory | **Stands**, as restated linear prediction theory | Formulas rederived; no error found. Same three conditions as Result 1. No check of it could fail except through a coding error, and no nonlinear case was run |
| 3 | The lead is the turnover time of what is built, and securing more shortens it; it lengthens only at fixed supply or through durability, which is set by hand | **Does not stand as worded.** The algebra of the two accounts stands | The sign belongs to one assumption: loss proportional to capacity at a rate that does not depend on size. With loss through a surface the turnover time and the response time both rise with what is secured, in a mass-conserving nonlinear simulation, with nothing set per consumer (R2). With heredity, which the theorist assumes where designs are compared, the account itself selects for durability under every feed tried (R2 part D). The headline also joins two different times |
| 4 | No loop: available value never rises with lead; memory's value peaks at a lead set by the supply; a greatest viable lead; a forecast lowers the persistence threshold | **Stands narrowed** | 4a and 4b stand. The exclusion covers less than its wording. (4.4) is not only an upper bound: it is attained (R3 part A), and "exact" (4.5) is the condition for one rule. "Greatest viable scale" does not follow. The lowered threshold needs a store that loses less than a few per cent per step (R3 part B) |
| 5 | Crowding factor and factor of two unchanged; structure shorter than a crowd's lead stays private to whoever commits later | **Stands narrowed** | 5a stands (restated control theory). The agreement of 0.467 with 0.467 is not a test: the "prediction" is computed from the same run's sample moments. Privacy by timing holds for a lone late committer and survives an early crowd with limited memory (R4 part C). It does not survive a late crowd: under entry at both leads the late crowd takes everything and the early crowd's forecast is driven out (R4 parts A and B). "With carry-over it keeps more" is wrong in the sense stated (R4b) |
| 6 | The prediction for M01 | **Stands in part.** 6a does not stand as "proved" | M01's switching drives change level on a fixed clock, so the feed at a point is not first-order Markov in its present level; a reader that holds the time since the last switch secures more (R1 part C). The percentages are conversions by analogy from figures under review. The displacement test is a good test; its direction is ambiguous as written and by one natural reading reversed (R5) |

No algebraic error was found in the formulas I rederived (listed below).
Every figure in the report that I traced matches the committed outputs. The
problems are (i) Result 3's headline, which is a property of one assumption
about loss and overturns the brief's conjecture only inside that assumption;
(ii) the exclusion of the loop, which inherits (i) and whose second half is a
statement per unit of supply variance at fixed scale; (iii) conditions
missing from Results 1, 4 and 5; (iv) one statement marked "proved" that is
false for M01 as specified; and (v) several checks that cannot fail,
including the only "nonlinear" check of Result 1 and the headline agreement
of Result 5.

## Reproduction

All six scripts in `checks/` were rerun (Python 3.13, one process).

| Script | Time | Outcome |
| --- | --- | --- |
| `check_Q1_react_vs_commit.py` | 43 s | Output identical to `out_Q1_react_vs_commit.txt` |
| `check_Q2_access_vs_lead.py` | 2 s | Identical |
| `check_Q3_building.py` | 32 s | Identical |
| `check_Q4_loop_ceiling.py` | 116 s | Identical |
| `check_Q5_competitors.py` | 140 s | Identical |
| `check_Q6_m01_numbers.py` | 54 s | Identical |

Independent recomputation. R4 part A is an implementation of Result 5 that
shares no code with `check_Q5`: at a fluctuation of 2 per cent, without
carry-over, a lead-1 consumer facing a lead-4 crowd at open access keeps
0.467 +- 0.003 and a same-lead consumer 0.004 +- 0.004; at 25 per cent,
0.529 and 0.106 (the theorist: 0.467, 0.004, 0.520, 0.110). R5 reproduces
the displacement table of 6e to within the difference in time step (+0.66 to
+3.16 and -0.44 to -0.80 against +0.76 to +3.79 and -0.52 to -0.94). R1 part
D reproduces (1.3) in four cases.

### Order (rule 1)

`prereg.md` has one commit, 3ee5e64 at 02:24:27, seven minutes after the
brief (02:17:33). The first scripts and outputs were committed at 02:31:28
(9d18e24), the remaining checks at 02:45:16 and 02:48:41, the theory note at
02:53:17 and the report at 02:55:13. The pre-registration was not edited
afterwards. It says that its expectations came from reasoning on paper, and
the closeness of E1 to E3 to the final formulas is consistent with that.
Rule 1 is met.

### Expectations that failed

The report lists them fairly: the greatest-viable-lead formula of E4, the
numbers of E6, the limit of the one-symbol share against the own record
(E2), and E3's expectation that indivisible units would lengthen the lead.
Three things are not listed.

- **Account B4 changed.** The pre-registration's B4 is an allocation: a
  consumer splits uptake between building and its load, and a forecaster
  modulates the split. The theory's assumption 13 is a lossless store built
  at will. The change is not under Deviations, and the lossless store is
  what carries Result 4c (R3 part B).
- **"With carry-over it keeps more"** was not an expectation, but it is a
  finding stated against a normalisation that changed between the two cases
  (below, Result 5).
- **E6's first sentence** ("under D1 and D3 advance information can change
  nothing whatever the response time (the feed is Markov at a point)") is
  reported as having held. It did not: see Result 6.

### The three rewritten checks

1. **`check_Q3` part A** (a 1 per cent step replaced by 0.01 per cent).
   **Justified.** The formula under test is a linearisation, and near the
   threshold the steady state moves 1/(1 - beta) times the step (50 times at
   R0 = 1.02). The first output is kept and the 1 per cent column is still
   printed. What the rewrite shows, and the report understates, is how
   narrow the linear range is near the threshold: at a 50 per cent step the
   measured time at R0 = 1.02 is 85 against 563. Part B, the sign, was not
   changed.
2. **`check_Q4` part E** (the timing error; (4.4) replaced by (4.5)). The
   timing correction is a real bug fix. The second change is **partly
   justified**. (4.5) is a correct derivation for a consumer that commits
   its whole store, and it was derived after the simulation failed, then
   tested on the same four cases that prompted it, within one step. That is
   a fit confirmed on its own data. More important, the failure was of the
   simulated **rule**, not of (4.4): under the theorist's own assumption 13
   a consumer may commit a fraction of its store, and then the greatest
   viable lead rises from the (4.5) value to the (4.4) value (R3 part A: 6,
   7, 7, 8, 9 as the committed fraction falls from 1 to 0.01, against 6.7
   from (4.5) and 9.4 from (4.4); the same in three other cases). So the
   pre-registered formula was right for the best rule and the report now
   calls it "an upper bound" and the rule-specific one "exact". The labels
   should be exchanged.
3. **`check_Q5` parts B and C** (a control variate). **Justified** as a
   change of estimator: the subtracted term has zero mean and the estimand
   is unchanged. But the amended check still cannot fail at 2 per cent
   fluctuation, for a different reason: see "Measurement".

## Line-by-line check of the derivations

**(1.1a), (1.1b), (1.2), (1.2'). Correct.** The loss is the variance of
a_i^L over the variance shares, by the law of total variance. The statement
that it is zero "for a supply with one timescale at every lead" is correct
under the condition that 1a states and the headline drops: the supply is
first-order Markov **in what the consumer sees**, and its conditional mean
is proportional to the present value. Three cases where that fails:

- *Noise in reading* (R1 part A). With a one-timescale supply read through
  white noise of the supply's own variance, a window of 40 readings secures
  1.39 times what the present reading does (a = 0.9) and 1.67 times (a =
  0.98), at every lead from 0 to 20, by the same factor. So memory has value
  for a one-timescale supply; what remains true is narrower and worth
  saying: the commitment is proportional to one number, the estimate of the
  present state, and nothing about the lead enters the memory. This is the
  theorist's own 2f, and it is in Becker, Mugler and ten Wolde 2015.
- *A nonlinear supply* (R1 part B). u = x^3 with x first-order Gaussian is
  first-order Markov in its present value, and the proportional consumer
  still loses: 0.036 of the variance at L = 5 (a = 0.9) and 0.038 at L = 20
  (a = 0.97). The theorist's (1.2) gives these figures to within sampling
  error once "components" are read as the supply's decaying modes (here
  two, with shares 0.6 and 0.4 and decays a^L and a^(3L)). So the formula is
  more general than its statement and the condition "one timescale" has to
  mean **one decaying mode**. A two-state supply has one; M01's clocked
  drives do not (Result 6).
- *The reactor's own response time* (R1 part D). (1.3) and (1.4) are
  correct. "No forecast recovers the rest" is true for the stated cost on
  the commitment. But the lag's loss in correlation is recovered completely,
  to the one-step limit a^2, by a controller that holds only the present
  value and its own state and drives its commitment harder (0.980 against
  0.904 at tau_c = 100, tau_r = 9.5, with commitment swings 1.7 times as
  large; 0.810 against 0.446 at tau_c = tau_r, with swings 3.9 times as
  large and removal of capacity needed on a fifth of steps at 30 per cent
  fluctuation). So what limits a lagging consumer is neither information
  nor the lag itself but the cost and sign constraint on its commitment.
  The theorist's 3e says this for a sinusoid; the headline of Result 1 does
  not.

**(1.3). Correct.** Rederived: Cov = (1 - b) a / (1 - a b), Var = (1 - b)
(1 + a b) / ((1 + b)(1 - a b)), ratio a^2 (1 - b^2)/(1 - a^2 b^2), limit
tau_c/(tau_c + tau_r).

**(2.1), 2b, (2.2) and its proof, (2.3). Correct.** The proof that the
one-symbol share is non-increasing is a statement that a mean under more
tilted weights is larger; it holds. (2.3) follows from P_inf ~ L^(2d-1) and
rho ~ L^(2d-1).

**3a. Correct, and an identity.** Stock over throughput.

**(3.1), (3.2). Correct.** Rederived: at a steady state of dK/dt = eta H -
lambda K the relaxation rate is lambda (1 - beta); in the depleted-stock
form the slow root is lambda times the share secured. Both are special cases
of a two-line general form (R2): if the loss is ell(K) with local exponent
c = d ln ell / d ln K, and T = K/ell(K) is the turnover time, then

    tau_r = T / (c - beta).                                                  (R2.1)

The theorist's accounts are c = 1, T = 1/lambda, with beta falling as
capacity rises. **The sign of "scale against lead" is set by two things
fixed by assumption: that the specific loss rate does not depend on size
(c = 1), and that returns to scale of uptake fall with size.** See "Result
3" below.

**4a. Correct** (nested information). **(4.1). Correct** (rederived, both
forms). **(4.2), (4.3). Correct** for expected repayment. **(4.4). Correct**
algebra, defined only for 1/(1 + eps) < R0 < 1. **(4.5). Correct** for a
consumer that commits its whole store each time, and only for that rule.

**"Greatest viable scale: by 3d, at most eta H L_max per consumer". Does not
follow.** L_max exists only for consumers that are not viable without a
forecast (R0 < 1). For R0 >= 1 every lead is viable. And 3d's route to a
longer lead is a lower loss rate, which **raises** R0 = eta phi Ubar /
lambda: the designs that are large and long-lead by 3d are exactly the ones
to which L_max does not apply. The pure delay of 4d (one-step lifetime,
delay L) and the turnover time of 3d are different leads.

**5a. Correct**, and it is the minimum-variance result of control theory, as
the theorist says. **(5.2), (5.3), (5.5) to (5.7). Correct to first order.**

**5c, "with carry-over it keeps more (0.704 at r0 = 0.6)". Wrong in the
sense stated.** The sentence before it is about the fraction of the
consumer's **undisturbed value**. `check_Q5` divides by the variance of the
lead-1 forecast in the same, disturbed run. With carry-over the crowd's
activity damps the stock: the stock's variance falls to 0.635 of its
undisturbed value and the lead-1 forecast's to 0.602 (R4b). Per unit of
forecast variance the consumer keeps 0.702; of the value it had before the
crowd forecast, it keeps 0.423, which is less than the 0.469 without
carry-over.

**(6.1), (6.2). Correct** for the lag model.

## Result by result

### Result 3: where the lead comes from

This result overturns the conjecture that motivated the iteration, so I
tested it hardest. Four findings.

**(a) The headline joins two times.** 3a is about the turnover time 1/lambda
and says it carries no scale. 3b is about the response time tau_r =
1/(lambda (1 - beta)) and says it falls toward 1/lambda as more is secured.
"The lead is the turnover time of what is built, and securing more shortens
it" reads as if securing more shortens the turnover time. It does not: in B1
the turnover time is the parameter lambda and cannot move. What shortens is
the critical slowing near the threshold of viability. A consumer far above
threshold has tau_r = 1/lambda whatever it secures.

**(b) Within B1 the sign is algebra, so the check of it could not have
supported the conjecture.** For mass action beta = E/(exp(E) - 1) falls
monotonically in E and E rises with R0. Part B of `check_Q3` measures
relaxation times at large steps in two models that share c = 1 and
saturating uptake. Its docstring says a rise "would support the brief's
conjecture"; no parameter value in those models could have produced one. The
test of the conjecture is the choice of account, and the "variation" the
brief's constraint 2 asked for was confined to accounts with c = 1.

**(c) A physically reasonable account with the opposite sign (R2 parts A and
C).** Let capacity be lost through its surface: ell = lambda0 K^(2/3)
(erosion, leakage or attack at a boundary; the specific loss rate falls as
K^(-1/3)). Uptake is the theorist's mass action. lambda0 is one constant for
all sizes; nothing is set per consumer. Then:

- On a stock without carry-over (part A): as the supply rises from 1.02 to
  100 times the least that supports a builder, the amount secured rises 150
  times, the turnover time rises from 11.4 to 139 in every row, and the
  measured relaxation time (step of 0.01 per cent, and of +30 and -20 per
  cent) falls from 99.5 to 30.5 over the first four rows, which is critical
  slowing at the fold, and then rises to 208.5. (R2.1) matches the small-step
  measurement to three figures in all eight rows.
- In a **mass-conserving nonlinear simulation** on a stock the builder
  depletes (part C; feed fluctuating by 20 per cent with correlation time
  100; mass-budget residual below 2e-14 of the feed), as the mean feed rises
  from 0.4 to 64: share of the feed secured 0.879 to 1.000; turnover time
  22 to 296; slow relaxation time 40 to 445; lag at which capacity is best
  correlated with the feed 24 to 114; squared correlation of capacity with
  the present feed 0.68 to 0.12. **Exact information** (the feed is Gaussian
  and exogenous): the feed's present state holds 0.515 nats about the feed
  one turnover time ahead for the smallest builder and 0.0013 nats for the
  largest.

So in this account a consumer that secures more is larger, turns over more
slowly, commits further ahead and has less information available at its own
lead: the brief's conjectured sign for scale against lead, with durability
tied to scale by a loss law and not dialled per consumer. Whether a loss law
with c < 1 is "set by hand" is a fair question; it is set by hand exactly as
much as c = 1 is. The empirical regularity in biology runs this way:
mass-specific turnover and mortality fall, and biological times rise, as
about the quarter power of body mass (Brown et al. 2004, tool summary).

**(d) What did not reverse the sign (R2 part B').** A minimum size before
anything functions, and cooperative uptake, each with proportional loss and
a saturating supply: the response time still falls toward 1/lambda. With
power-law (boundary-limited) uptake and proportional loss the response time
is 1/(lambda (1 - b)) at every scale, to three figures over five decades of
scale (part B): no relation of either sign. So the theorist's sign is robust
to the uptake law among saturating forms and is specific to the loss law.

**(e) Durability is not a free dial once heredity is assumed (R2 part D).**
The theorist compares designs that differ in lambda in 3d, 4e and 5d, says
heredity is assumed there, and concludes that "nothing in the account moves
it". But put two such designs on one depletable stock in the theorist's own
B1b and ln(K2/K1) changes at exactly lambda1 - lambda2 whatever the stock
does, because both designs see the same uptake per unit of capacity. In
simulation the more durable design displaces the other at 0.04502 per unit
time against lambda1 - lambda2 = 0.04500 under a constant feed, a feed
fluctuating by 30 per cent with correlation time 100 or 5, and a two-state
feed of +-60 per cent. Successive replacements raise scale (1, 3, 7, 15) and
turnover time (11, 22, 44, 89) together. This is the minimum-resource rule
of consumer-resource theory and is not new. Its bearing here is that under
heredity the account has a **pressure** on durability with a definite sign
and no opposing term; what it lacks is a **limit** (a cost of durability).
Section 8 item 1 of the theory note says the opposite. With uptake linear in
the stock, fluctuation gives a fast responder no compensating advantage,
which is the textbook condition under which fast and slow consumers do not
coexist (relative nonlinearity is needed; Letten and Yamamichi 2021, tool
summary).

**(f) Accounts I did not compute and the setting excludes.** Build time
limited by a per-unit process and not by supply: growth at a front of fixed
speed, sequential assembly of a hierarchy, or transport across the
structure. In a well-mixed stock none of these can be expressed, because
size has no extent. In a spatial medium the time to assemble or to
coordinate a structure of extent l is at least l over a transport speed (or
l^2 over a diffusion constant), and securing more supply means spanning more
of the medium. That is the account most likely to tie lead to scale without
a dial, it is the setting of M01, and P07 already names a horizon set by
transport. The exclusion says nothing about it.

**Verdict on Result 3.** Correct for the class: a builder whose specific
loss rate does not depend on its size, with uptake whose returns to scale
fall with size, on a well-mixed supply, without heredity. Wrong as a general
statement about self-financed building, and wrong that the lead lengthens
"only" at fixed supply or through a hand-set parameter.

### Result 4: the exclusion of the loop

**The narrowest accurate version.** For a builder whose loss per unit of
capacity does not depend on its size, taking up by mass action from a
well-mixed stock, without heredity, the response time of capacity does not
rise with what is secured. For any supply, a reader that keeps everything it
had cannot forecast a larger fraction of the supply's variance at a longer
lead. Under those conditions together there is no loop from more secured, to
a longer lead, to more valued information.

**The gap analogous to I005's.** The pre-registered exclusion had two parts
and "both occurred". Part (a) is Result 3 and fails as soon as the loss law
is changed or heredity is allowed to act (above). Part (b) is true as
stated, but it is a statement about the **fraction of the supply's
variance**, at fixed scale. The quantity a loop would feed on is what a
consumer can secure with a forecast, which is its scale times the
forecastable part. The theorist's own 3d makes scale proportional to lead
across designs (K = eta H x lead). Then the product behaves as L P(L) (cost
on modulation) or L sqrt(P(L)) (fixed depth of modulation). For one
timescale it peaks at L = tau_c/2 or tau_c and falls, so the range is
bounded by the supply, as the pre-registration required for an exclusion.
For long memory it rises without bound, as L^(2d): fitted slopes 0.400,
0.600 and 0.800 at d = 0.2, 0.3, 0.4 over leads to 10,000 (R3 part C). That
is the pre-registration's own criterion for a loop being supported ("the
value of the next unit of information rises with the lead over a range not
bounded by the supply's own correlation times"), met for one supply family
on the condition that something moves scale and lead together. Under the
theorist's B1 without heredity nothing does. Under R2's accounts something
does. I do not claim a loop: a larger, slower consumer is also better
buffered, and whether its absolute return to information rises net of that
was not computed by anyone. I claim that the exclusion is drawn from the
case in which scale and lead cannot co-vary, and stated as if it covered the
cases in which they can.

The same product is the place where X23's warning applies in reverse: value
that scales with size against a cost of memory that does not is an
assumption about what is fixed, and should be stated as one.

**(4.4) and (4.5).** Covered under the rewritten checks. (4.4) is the
condition for the best rule under a lossless store, attained as the
committed fraction becomes small. It is defined only for 1/(1 + eps) < R0 <
1 and the report should say so wherever "a greatest viable lead" appears:
it is a statement about consumers that could not persist without the
forecast.

**"A forecast lowers the persistence threshold": shown, for a store that
barely leaks.** In the two-state supply the "forecast" is the present state,
so this is a result about conditioning on the present, which is consistent
with Result 1 and should be said. The controls (white supply, always
building) are sound. But the consumer that waits must hold what it takes up
while it waits. With the store losing 2 per cent per step the forecaster's
simulated threshold rises from 0.850 to 0.923; at 10 per cent it is 1.25,
above the always-builder's 1.02 (R3 part B; p = 0.95, eps = 0.3, lambda =
0.2; the search stops at 1.6, and the row for a store that keeps nothing
hits that cap). The theorist lists the lossless store as a stop (section 8
item 3); the report's candidate principle 5 states the lowering without it.

### Result 5: competitors

**The agreement of 0.467 with 0.467 could not have failed.** See
"Measurement".

**A late crowd.** 5c and the report's principle 4 say that structure
shorter than a crowd's lead "stays private to whoever commits later". The
derivation is for one consumer of negligible size. I put a second crowd at
lead 1, with activity g1, beside the crowd at lead L = 4 with activity gL
(R4, nonlinear, mass conserving, mass residual below 1e-15; each crowd's
forecast is its conditional mean given the other's rule). First order,
without carry-over: the late test consumer keeps 1 - theta g1 - theta gL
a^(2(L-1)) and the early one 1 - theta (gL + g1).

| gL theta, g1 theta | Late consumer, cv 0.02 | Early consumer, cv 0.02 | Late, cv 0.25 | Early, cv 0.25 |
| --- | --- | --- | --- | --- |
| 1, 0 (the theorist's case) | +0.467 +- 0.003 | +0.004 +- 0.004 | +0.529 | +0.106 |
| 1, 0.5 | -0.032 +- 0.001 | -0.496 +- 0.002 | +0.208 | -0.153 |
| 1, 1 | -0.532 +- 0.004 | -0.995 +- 0.006 | -0.018 | -0.326 |
| 0, 1 | +0.001 +- 0.001 | +0.001 +- 0.001 | +0.190 | +0.190 |

(Values as fractions of the same consumer's value with no crowd forecasting;
no carry-over.) At small fluctuations half the open-access activity among
late committers is enough to remove the late consumer's value and to make
the early crowd's forecast a loss; at 25 per cent the early forecast is
already a loss there and the late consumer's value is gone by g1 = 1/theta.
With carry-over (r0 = 0.6, cv = 0.02) the same two rows read +0.077 and
-0.079 at g1 theta = 0.5, and -0.029 and -0.051 at gL theta = 0.5, g1 theta
= 1. When each crowd's activity follows its own test consumer's
valued part, from the theorist's configuration (part B), the system goes to
gL = 0, g1 = 1/theta: after 30 rounds gL theta = 0.005 and g1 theta = 0.998
at cv = 0.02 without carry-over; 0.258 and 0.894 and still moving the same
way with carry-over; 0.031 and 1.364 at cv = 0.25. So:

- "Private" is the wrong word once more than a few can commit late. The
  shorter lead is a **shared** forecast among those who hold it, and P22
  applies to it unchanged.
- The grading by lead is not a set of layers that coexist. A late crowd
  erases everything an early crowd can see and makes the early forecast
  worth less than nothing. With free entry at both leads only the shortest
  lead forecasts. The theorist's 5d says that in information the short lead
  dominates; the report's principle 4 does not carry the consequence.
- What could keep a long-lead forecaster in existence is then not
  information but whatever ties a short lead to a cost. By 3d that is a high
  loss rate, and by R2 part D the high loss rate loses under heredity. That
  joint question (lead against durability under competition) is the one
  left open, and it is the gleaner and opportunist question of resource
  competition theory.

**An early crowd with limited memory, with carry-over (R4 part C).** This is
the case section 8 item 4 leaves open. The early crowd reads one symbol,
the stock L steps back, with a self-consistent coefficient (damped
iteration, converged to four figures). Undisturbed, that one symbol is worth
0.987 of the full state at the same lead. At open access among the crowd
the reader sharing its symbol keeps -0.000 +- 0.004, a full-state reader at
the **same** lead keeps 0.273 +- 0.003 of its undisturbed value, and a
full-state reader at lead 1 keeps 0.647 +- 0.003 (0.289 and 0.667 at cv =
0.25). So privacy by timing does survive an early crowd with limited
memory, and so does the theorist's 5c' with carry-over. It also repeats
I005's lesson in a new place: information that was worth 1.3 per cent more
than the crowd's before exploitation is worth 27 per cent of its value
after, when the crowd's is worth nothing.

**The factor of two.** The zero at g = 1/theta is measured. The sole
owner's optimum at g = 1 is "argued; not rechecked", as the theory note
says; the report's table reads as if both were measured.

### Result 6: M01

**6a is false as worded for M01 as specified.** `SPEC.md` defines D1 and D3
by a switch "every t_switch": the level can change only at multiples of 100.
The feed at a point is then a first-order Markov chain **sampled at the
switch times**, and between them the time since the last switch is state
that the present level does not contain. The theorist's own (6.2) uses the
triangular autocorrelation of a clocked feed, which no first-order Markov
process in continuous time has. A reader that holds the level and the time
since the last switch (which is in the feed's own record) secures at a pure
lead L under D3 the fraction 1 - L/T against the reactive (1 - L/T)^2; the
loss is (L/T)(1 - L/T), 0.098 at L = 11 and 0.250 at L = 50, confirmed by
simulation to three figures (R1 part C). For a capacity that follows the
feed as a lag, by the theorist's assumption 6, the clock is worth 4.9 per
cent in value at tau = 11 and 29 per cent at tau = 300 under D3 (2.4 and 14
per cent in covariance at equal depth of modulation), which is the same
size as the "directed preview" of 6c (3.8 and 36 per cent). Under D1 it is
0.2 to 0.4 per cent, because the level usually survives the switch.

So under D3 there **is** information beyond the present level that would
change what a consumer secures, it is about timing and not about the next
level, and it needs memory, not a carrier. Whether a pulse can hold a clock
is the same kind of question as whether it can read a preview. 6a should
read: nothing predicts **which** level comes next better than the present
level; **when** it comes is fully predictable from the record. This also
bears on I002's reading of its "D3 inside an interval" arms.

**6b (D2 as built: no effect) is argued, and the argument is reasonable but
not a calculation.** Symmetric smoothing of a concave autocorrelation gives
a tracker a second-order loss and no first-order gain; I agree. It ignores
the two things the theorist names as doubts: pulses that drift up a
substrate gradient, and the substrate's own refill lag of 20 to 100, which
is as long as the preview.

**The numbers.** Which a simulation could test and which rest on analogy:

| Statement | Basis | Testable in M01? |
| --- | --- | --- |
| A directed preview adds 0.2 per cent of consumption (amplitude) and 1.9 to 3.2 per cent of pulse number | The lag model (assumption 16); a linear conversion to I002's units (assumption 17) using I002's 5.3 per cent, whose interval is 1.5 to 9.1 and which is under review; a response time of 300 for pulse number taken from a half-closing time when I002 found gains and losses of pulses to run at different speeds (326 against 46) | **No**, as built: M01 has no directed carrier and no response to one. These are guides to an order of magnitude for a model that does not exist yet |
| D2 as built: removing the upstream relation changes nothing | Argued | **Yes**, and I002's comb is that test; it was inconclusive |
| Displacement by d: the leading arm gains, the lagging arm loses 0.52 to 0.94 of the independent arm's loss (2.7 to 5.0 per cent of pulses) | The lag model for pulse number | **Yes**, with the restart facility. The sign and the asymmetry are a real prediction. The percentages inherit assumption 17 and I002's interval, so 2.7 to 5.0 should carry an interval of roughly 0.8 to 8.6 |

**The direction of the displacement test (R5).** The report says "upstream
displacement ... gains". In the lag model on a ring with the pattern moving
toward larger x, the arm that gains is the one in which each point receives
the arrangement that stood upstream of it, new(x) = old(x - d): the fields
are carried **with** the pattern (+0.66 to +3.16 of the independent arm's
loss at d = 6 to 25; the opposite arm -0.44 to -0.80). The theorist's
figures are for this arm, so the calculation is right. But "displace both
fields upstream" most naturally means moving them toward smaller x, which
is the losing arm. Since the firm prediction is a sign, and the report says
that the wrong sign would show assumption 16 false, the test must be stated
as an index map. Second, both fields are displaced, so the amplitude state
moves too: in the same lag model at tau = 11 the leading arm gains +0.13 at
d = 6, nothing at d = 10, and **loses** 0.37 and 0.74 of its independent
arm's loss at d = 18 and 25. The test should be run at d of 6 to 10, where
the two capacities do not pull in opposite directions.

## Built-in answers

- Rule 7. Stated correctly: Results 1, 2, 4c, 4d and 5 are about supplied
  predictors. In Result 4c the "forecast" is the present state of a
  two-state supply; the consumer is a conditional builder.
- Result 3's sign is prescribed by the loss term lambda K (above).
- The reactive consumer's commitment is "proportional to the present value"
  with the best coefficient for the lead, which is rho(L): it knows one
  number about the supply's statistics at its own lead. Harmless, but it is
  not a consumer with "no model of the supply".
- Part (b) of the exclusion is a theorem (nested information). Listing it
  as one of two outcomes that "occurred" gives it the look of a finding.

## Tuning

Set by hand, and what moves when they move.

| Placed by hand | Where it matters | What happens when it moves |
| --- | --- | --- |
| Loss proportional to capacity (exponent c = 1) | Result 3, exclusion part (a) | c = 2/3: the sign reverses (R2) |
| Uptake by mass action (returns to scale fall with size) | Result 3 | Power-law uptake: no relation of scale to response time (R2 part B) |
| No heredity acting on the loss rate | Result 3d, 4e | With it, durability is selected under every feed (R2 part D) |
| Quadratic cost on the commitment | Results 1c, 2 (value proportional to P, not to its root) | Without it a lagging consumer recovers the lag by overdriving (R1 part D) |
| Exact reading of the supply | Results 1, 2 | Memory has value at every lead (R1 part A) |
| A lossless store | Result 4c, 4d | Threshold lowering gone at a loss of 10 per cent per step (R3 part B) |
| The whole store committed | (4.5) | Fractional commitment reaches (4.4) (R3 part A) |
| A lone forecaster of negligible size (effort 0.01 or 0.001 against 0.5) | Results 1, 5c | A late crowd removes the privacy (R4) |
| Mean effort 0.5, so theta = 0.4585 | Result 5 | Not varied by the theorist or by me |
| Response time 300 for pulse number; I002's 5.3 and 4.9 per cent; proportional conversion | Result 6 | The percentages scale with each |
| Supply families and their parameters | Results 1, 2, 4b | Classified, not tuned; fine |

## Measurement

Checks that cannot fail, or cannot fail for the reason given.

- **`check_Q1` part D, the only nonlinear check of Result 1.** The test
  consumer is negligible and there is no carry-over, so its uptake is a
  function of its own signal times the exogenous supply. For jointly
  Gaussian signal and supply, the covariance of any function of the signal
  with the supply is the covariance of the signal with the supply times the
  mean slope of the function (Stein's lemma). Both consumers' signals are
  standardised, so the ratio of their valued parts equals rho/sqrt(P_F)
  **exactly**, whatever the clipping or the uptake curve. The factor 0.841
  the script attributes to clipping is that mean slope. The agreement
  (0.884, 0.769, 0.708, 0.708 against 0.884, 0.771, 0.709, 0.707) is an
  identity sampled with error. The brief's constraint 5 is not met for
  Result 1, and by the report's own account is not met for Result 2.
- **`check_Q1` parts A to C; `check_Q2` parts B, C, E.** Sampled or
  enumerated identities of linear Gaussian prediction and of a two-state
  chain (in part E the scaling a^(2(L-1)) holds for every window because
  the chain's forecast at lead L is a^(L-1) times its forecast at lead 1).
  They test the code. The report labels only A and D of `check_Q2` so.
- **`check_Q3` part B.** Above: the sign is algebra within the two models.
  Part C at 5 per cent is a real check of the linearisation and passes; at
  30 per cent the formula misses near the threshold (0.540 against 0.692),
  which is reported.
- **`check_Q5` parts B and C at 2 per cent.** The "theory" column for the
  lead-1 consumer is 1 - theta g cov/var1 with cov and var1 the **sample**
  moments of the same run, and the measured value is that same expression
  plus terms of second order in a 2 per cent fluctuation. With no carry-over
  the stock is exogenous and the crowd does not act on it at all. So 0.467
  against 0.467 compares a quantity with itself; the independent figure is
  the closed form 0.469, and the agreement tests a first-order expansion of
  the uptake curve at 2 per cent. The white-feed control cannot fail either:
  with a = 0 every forecast is identically zero, and the output shows values
  of exactly 0.00e+00 +- 0.0e+00. The L = 1 control compares one series with
  itself. The runs that could have told against the formulas are those at 10
  and 25 per cent, and there the formulas miss in the direction X19 warns of
  (0.110 kept where 0 is predicted; 0.520 against 0.468). Those are
  "reported, not tested".
- **`check_Q5` part A at g = 1, no carry-over.** The residue is the feed
  times a function of the feed's own lagged value: an identity of a
  first-order autoregression. The two cases with carry-over do test the
  closed-loop forecast, at 2 per cent.
- **`check_Q6` part A** passes its first row (0.8944 +- 0.0007 against
  0.8900) only through an added tolerance of 0.003: a six-standard-error
  discretisation offset. Minor.

Checks that could have failed and did not: `check_Q3` part C at 5 per cent;
`check_Q4` part D (thresholds inside a pre-stated interval; white-supply
control); `check_Q4` part E after the rewrite, with the reservation above.

"Exact information" in the theorist's runs is the Gaussian information of
the exogenous feed, which is exact. No information is estimated for a
non-Gaussian stock. Sound.

## Alternative explanations

- Result 3: the sign is produced by the loss law (above).
- Result 4c: the lowered threshold is produced as much by the lossless
  store as by the forecast (above).
- Result 5c with carry-over: the "more" is produced by the normaliser
  shrinking (above).
- Result 6a and I002: an effect of tracking under D3 may include an effect
  of the switch clock, which a lagging response cannot use and a response
  with memory could.

## Novelty

Reading levels: *tool summary* means a fetch tool's model read the page and
I read its answer; *search result* means only the title and record were
seen; *knowledge* means not checked against any source tonight. I did not
read any original in full. Sources are named, not quoted.

Verification of the three citations I was asked to check.

| Citation | Verified? | Reading level | Does it say what the report claims? |
| --- | --- | --- | --- |
| Becker, Mugler and ten Wolde 2015 | Exists (arXiv 1512.02124; the Physical Review Letters title confirmed by search) | Tool summary of the first 100,000 characters of the ar5iv page; supplement not included | **Yes, and more than the report credits.** Stationary Gaussian signals with input noise; prediction needed because the response takes time; for a Markovian signal the best kernel is one exponential that does not depend on the forecast interval, and memory of the past is needed only to average out input noise; for non-Markovian signals the best kernels depend on the interval; predictive information as minus half the log of one minus the squared correlation. That is Result 1's "tracking suffices for one timescale" **with the noise condition the report's headline omits**, and the qualitative content of Result 2's dependence on the lead. It has no uptake, competitors, building or cost |
| Kussell and Leibler 2005 | Exists (Science 309, 2075) | Tool summary of a hosted copy whose formulas were garbled in extraction | Yes: long-term growth with a sensing cost for responsive switching, a diversity cost for stochastic switching, a delay-time cost for both, and an entropy of the environment. No formula of the form delay over duration was found by the tool, as the report says |
| Astrom; Harris, on the residue under delayed feedback | The review by Harris and Seppala exists and was fetched; the originals (Astrom 1967, 1970; Box and Jenkins 1976; Harris 1989) were not read | Tool summary of the review | Yes: under minimum-variance control with a delay of b periods the closed loop is a moving average of order b - 1; the leading coefficients are unaffected by any feedback (credited to Harris 1989); the variance result credited to Astrom and to Box and Jenkins. Result 5a is this, as the report says |

Each result against the names the brief listed.

| Result | New or known under another name | Source and reading level |
| --- | --- | --- |
| 1a, 1b, 2a to 2e: loss of the reactive consumer; access curve at a lead | **Known**: multi-step prediction error of a linear process (Wiener and Kolmogorov prediction). The variance-over-components form (1.2) and the monotone share (2.2) are tidy consequences, new to the ledgers as formulas. In inventory theory the forecast error over a lead time is a finite moving average of the demand shocks over that horizon | Knowledge; Giloni, Hurvich and Seshadri 2009 manuscript (tool summary) for the inventory form |
| 1: tracking suffices for a Markovian signal | **Known**: Becker, Mugler and ten Wolde 2015 | Tool summary |
| 1c: what a lag loses, and recovering it by overdriving | **Known**: lag and lead compensation in elementary control | Knowledge |
| 3a: lead as turnover time | **Restated**: residence time, stock over flow | Knowledge |
| 3b: slowing near the threshold | **Restated**: critical slowing at a transcritical point | Knowledge |
| 3b to 3d: the sign of scale against lead | New to the ledgers **as a statement about one loss law**. The general form (R2.1) is the relaxation rate of von Bertalanffy-type growth models, where anabolism and catabolism scale differently with size. The opposite sign is the empirical rule: biological times rise and mass-specific turnover falls as about the quarter power of body mass | Knowledge for the growth model (search results only); Brown et al. 2004 (tool summary) for the scaling |
| 3d under heredity: the durable design wins | **Known**: the minimum-resource rule of resource competition | Knowledge |
| 4a: value available does not rise with lead | **Restated**: K01 with a lead; data processing | Ledger |
| 4b: the lead at which memory is worth most | New to the ledgers; a two-line maximisation | |
| 4c, 4d: threshold shift; greatest viable lead; expected against almost-sure growth | **Known in substance**: proportional betting (Kelly), where a fractional stake reaches the expected-return condition; K30's "a mode pays if still correlated after the delay" | Knowledge; ledger |
| 5a | **Restated**: minimum-variance control with dead time | Tool summary (above) |
| 5b | **Restated**: P22 at a lead | Ledger |
| 5c: a shorter lead keeps value against a slower crowd; a faster crowd takes everything | **Known under another name**: the speed advantage in markets, where the faster trader acts on what slower ones cannot yet use and competition among the fast dissipates the gain | Knowledge; the standard reference (Budish, Cramton and Shim 2015) seen as a search result only |
| 5d: coexistence of fast and slow responders | **Known open-and-shut in the linear case**: the gleaner and opportunist trade-off; coexistence needs relative nonlinearity (credited to Armstrong and McGehee) | Letten and Yamamichi 2021 (tool summary) |
| Life-history theory on generation time and environmental predictability; fast and slow strategies | Not searched by the theorist. I confirmed only the allometric half (Brown et al. 2004). The half that would bear most directly on the loop (does a longer generation time select for forecasting, and at what environmental timescales) I did not find a source for tonight and make no claim about | |

Nothing in the report claims novelty outside the ledgers, which is right.

## Does the claim match the evidence

- **Standard.** "Explanation" is the right standard and no result claims
  more. Scope lines are right.
- **Headlines stronger than what was shown.** (i) Candidate principle 2,
  "under self-financing the lead ... shortens as more is secured": shown
  under proportional loss only. (ii) "The loop ... is excluded as a
  mechanism of self-reinforcement in this setting" and "a third exclusion
  after depletion and by-products": the second of those three was withdrawn
  after review, and this one covers the class stated above, not "this
  setting" in the sense of the framework. (iii) Candidate principle 4,
  "stays private to whoever commits later": one late committer. (iv)
  Candidate principle 5: a lossless store. (v) Candidate principle 1,
  "needed only where the lead lies between timescales of the supply": plus
  exact reading and a cost on commitment.
- **Status labels.** 6a "proved" should be withdrawn. (4.4) "upper bound"
  should be "condition for the best rule under a lossless store, attained
  in the limit of small commitments"; (4.5) "exact" should be "exact for a
  consumer that commits its whole store". "Greatest viable scale" should be
  deleted or marked conjectured. 5c "from simulation" should say that at 2
  per cent the simulation cannot disagree with the formula. 3b "confirmed
  from simulation with steps up to 50 per cent" should say what was
  confirmed (the sign, within c = 1).
- **Decision D015.** Respected in substance: every return is a share,
  supply taken before decay, or persistence, and the fixed-supply control is
  run. Two wordings to tighten: the M01 tables are headed "relative gain"
  and speak of an arm that "gains"; these are gains in pulse number relative
  to an untouched run, that is persistence, and should be called that. And
  the threshold simulations of Result 4 run in a regime where uptake is
  linear in capacity and so not bounded by the supply; this is harmless for
  a threshold and should be said beside the figures.
- **Heredity.** Said where assumed, but its consequence was not followed
  (Result 3(e)).

## Bearing on the root

**When prediction, as distinct from tracking, matters.** The iteration's
best result is a clean one and I think it holds: a consumer needs more than
its best estimate of the present only when the supply, as that consumer sees
it, has more than one decaying mode and the consumer's lead lies between
them. One mode, or a lead short against all of them, and the best
commitment is proportional to one number. That number may still need memory
to estimate (noise), and the consumer may still fall short for lack of
ability to act on it (a lag, a cost). The programme should carry three
separate things forward: estimating the present, forecasting across the
lead, and being able to commit. M01's clocked drives are a reminder that a
supply can have a second mode that is only a clock.

**Whether scale and lead can form a loop.** Not settled, and less closed
than the report says. In a well-mixed stock with size-independent loss and
no heredity, no. Change the loss law to one in which larger structures last
longer, or let heredity act on durability in the theorist's own account,
and scale and lead rise together with no dial; and with a long-memory
supply the forecastable part a consumer of that scale could act on then
grows with the lead without a bound set by the supply. Whether that makes a
loop depends on what was not computed: what a larger, slower, better
buffered consumer still gains from a forecast, and what limits durability.
On the other side, Result 5 with a late crowd cuts against any layered
picture: with free entry the shortest lead takes all the forecast value, so
a long-lead forecaster must live on something other than information.

**The most important thing left undone.** A joint account of durability,
lead and forecasting under competition: designs that differ in loss rate
(or size, with a loss law), sharing a fluctuating stock, with and without a
forecast, and a stated cost of durability. It decides at once whether
selection pushes toward long leads, whether a forecast is what lets a
long-lead design survive fluctuation, and whether the grading by lead of
Result 5 can persist. In space the same question becomes whether the time
to build across an extent is what ties lead to scale, which is where M01
and P07 point.

## The reviewer's checks

| Script | What it tests | Could it have gone the theorist's way? | Outcome |
| --- | --- | --- | --- |
| `R1_tracking_conditions.py` | Result 1 under reading noise, a nonlinear one-timescale supply, M01's clocked drives, and overdrive | Yes: each part states the outcome that would have supported the report's wording | Memory worth 1.08 to 1.67 times the present reading, at every lead by the same factor; a loss of up to 0.038 of the variance for a supply that is Markov in its present value, matching (1.2) on modes; under D3 a clock-aware reader secures 1 - L/T against (1 - L/T)^2; a lag's loss in correlation fully recovered without a forecast |
| `R2_building_accounts.py` | Result 3 under other accounts of building, including a **mass-conserving nonlinear simulation with exact information** (part C), and durability under heredity (part D) | Yes: parts A and C would have supported the theorist if turnover and relaxation times had fallen with what is secured; part D if the less durable design had persisted under any feed | Sign reversed under loss through a surface; no relation under power-law uptake; theorist's sign kept under a minimum size or cooperativity; durable design wins at lambda1 - lambda2 under four feeds |
| `R3_loop_and_ceiling.py` | (4.4) against (4.5) with fractional commitment; the threshold with a leaking store; scale times forecastable part against lead | Yes: part A if the greatest viable lead had stayed at the (4.5) value; part C if the product had been bounded for long memory | (4.4) attained; threshold lowering lost at a 10 per cent leak; product grows as L^(2d) for long memory |
| `R4_two_crowds.py` | Result 5 with a late crowd; entry at both leads; an early crowd with limited memory on a stock with carry-over. **Mass-conserving nonlinear simulation; exact Gaussian information of the forecasts about the feed: 0.830 nats at lead 1, 0.282 at lead 4** | Yes: if the late consumer had kept about 0.47 beside a late crowd, or the early crowd had kept its activity under entry | Late crowd removes the privacy and drives out the early forecast; privacy survives a limited-memory early crowd (0.647 kept at lead 1, 0.273 at the same lead with full state) |
| `R4b_carryover_normalisation.py` | The "0.704 with carry-over" | Yes | 0.423 of the undisturbed value; 0.702 per unit of forecast variance |
| `R5_m01_displacement.py` | The direction of the displacement test of 6e on a ring | Yes | The gaining arm is new(x) = old(x - d); at tau = 11 the same arm loses for d of 18 or more |

Two of my own first attempts were wrong and are recorded here as the
theorist's are. R2 part C as first written used an explicit step that is
unstable when capacity is large and printed nothing usable for the three
largest feeds; it now integrates the stock exactly within each step. R4
part C as first written iterated the crowd's self-consistent coefficient
without damping, did not converge, and compared readers at unequal
modulation depth; both corrected. In `out_R1`, two cells print "nan" where a
forecast is identically zero (leads of 100 and 150 under D3); they are not
used. In `out_R3` part B the figure 1.5998 is the upper limit of the search,
and the row for a store that keeps nothing starts from an empty state and
should be disregarded. In `out_R4` part A the joint activity gL = g1 =
1/theta with carry-over is not evaluated: the linear forecasting loop is
unstable there.

Not done by me: a hierarchy or front-limited account of building (argued in
Result 3(f), not computed); long memory in any nonlinear simulation; any run
of M01; the sole owner's optimum of Result 5b.

## Objections and resolution

| Objection | Severity | Resolution |
| --- | --- | --- |
| Result 3's sign is a property of loss proportional to capacity; with loss through a surface it reverses in a mass-conserving nonlinear simulation (R2) | High | Narrow Result 3 and candidate principle 2 to the stated class. State (R2.1). Withdraw "only at fixed supply or through durability, which is set by hand" |
| Under heredity the theorist's own account selects for durability (R2 part D); "nothing in the account moves it" is wrong where heredity is assumed | High | Correct 3d, 4e and section 8 item 1: the account has a pressure and lacks a limit |
| The exclusion of the loop is stated for "this setting" but covers only the case in which scale and lead cannot co-vary; scale times the forecastable part grows without bound with lead for long memory (R3 part C) | High | Restate the exclusion in its narrow form (above). Do not count it as "a third exclusion" |
| 6a, marked proved, is false for M01's clocked drives (R1 part C) | High | Withdraw "proved"; restate as: which level comes next is not predictable beyond the present level, when it comes is. Flag for I002's assessment |
| "Stays private to whoever commits later" fails when late committers are a crowd (R4) | Medium | Add the condition (few late committers); state that under entry at both leads only the shortest lead forecasts |
| "With carry-over it keeps more (0.704)" compares values under different normalisers (R4b) | Medium | Give both figures; correct the sentence |
| (4.4) is called an upper bound and (4.5) exact; (4.4) is attained under the theorist's own store (R3 part A) | Medium | Exchange the labels; say (4.5) was derived after the failure and tested on the same cases |
| "Greatest viable scale" does not follow | Medium | Delete or mark conjectured |
| The lowered persistence threshold needs a store that hardly leaks (R3 part B); B4 changed from the pre-registration without being listed | Medium | Add the condition to principle 5; list the change under Deviations |
| The only nonlinear check of Result 1, and the headline agreement of Result 5, cannot fail | Medium | Label them identities; say constraint 5 is not met for Results 1 and 2; move the 10 and 25 per cent runs of Result 5 forward as the informative ones |
| "Tracking suffices for one timescale" omits exact reading, one mode, and a cost on commitment | Medium | Add the three conditions to Result 1 and principle 1; credit Becker et al. for the noise condition |
| The displacement test's direction is ambiguous and by one reading reversed; at d of 18 or more the amplitude pulls the other way (R5) | Medium | State the test as new(x) = old(x - d) for the leading arm; run at d of 6 to 10 |
| The M01 percentages read as predictions | Low | Mark them as conversions by analogy from figures under review, with their interval |
| The response time and the turnover time are both called "the lead" | Low | Use two words |
| The reactive consumer uses the best coefficient for its lead | Low | Say so |

## Required changes

1. Narrow Result 3, candidate principle 2 and the report's table row to: a
   builder whose loss per unit of capacity does not depend on its size, with
   uptake whose returns to scale fall with size, on a well-mixed stock,
   without heredity. Give the general form tau_r = T/(c - beta). Withdraw
   "only at fixed supply or through durability, which is set by hand".
   Separate the turnover time from the response time in every sentence.
2. Correct 3d, 4e and section 8 item 1: with heredity the account selects
   for the lower loss rate under any feed; it lacks a limit, not a pressure.
3. Restate the exclusion in the narrow form given under Result 4, say that
   part (b) is a theorem about fractions of variance at fixed scale, and
   drop "a third exclusion". Record the open case: scale and lead tied by a
   loss law or by selection, with a long-memory supply.
4. Withdraw "proved" from 6a and restate it for a clocked feed. Note the
   consequence for I002.
5. Add to Result 1 and principle 1 the three conditions (exact reading; one
   decaying mode; a cost on the commitment), and say that (1.2) applies to
   modes.
6. Add to Result 5c and principle 4 the condition that late committers are
   few; report the two-crowd outcome; correct the carry-over sentence and
   give both normalisations.
7. Relabel (4.4) and (4.5); delete or mark as conjectured the greatest
   viable scale; add the store's loss to principle 5; list the change of B4
   under Deviations.
8. Label as identities: `check_Q1` parts A to D, `check_Q2` parts B, C and
   E, `check_Q3` part B, `check_Q5` parts A to C at 2 per cent and its
   white-feed and L = 1 controls. Say that the brief's constraint 5 is not
   met for Results 1 and 2.
9. State the displacement test as an index map, restrict it to d of 6 to
   10, and mark the percentages of the M01 section as conversions by
   analogy with their interval.
10. In the Novelty table: credit Becker, Mugler and ten Wolde for the noise
    condition; name the minimum-resource rule, the gleaner and opportunist
    trade-off, proportional betting and the allometry of biological times
    beside the results they bear on, with reading levels.
