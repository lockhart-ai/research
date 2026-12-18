---
id: I009
date: 2026-12-18
question: Q3.3 (with Q1.2, Q1.4 and Q5)
scope: heredity assumed; supplied predictors
standard: explanation
models: []
seeds: [C0: 9000, C1: 9101, C2: 9201, C3: 9301, C4: 9401 to 9414, C5: 9501, C6: 9601, C7: 9701, C8: 9801]
status: reviewed
verdict: pending
---

# Report: durability, lead and forecasting under competition

Revised after the independent review (`review.md`, commit cf577e8), whose
verdicts are accepted. Its thirteen required changes are applied; the last
section says where. Results marked **(review)** are the reviewer's, from
`review/R1` to `R4`, and were not computed by me. The derivation is in
`theory/I009-durability-lead-forecast.md`. Every other number is printed by
a script in `checks/` into the `out_*.txt` file of the same name; saved run
data are in `runs/`. `prereg.md` was committed (9ad86bf) before any script
was written.

**Scope.** Heredity is assumed throughout. Forecasts are supplied (rule 7
is not met). Nothing here is evidence that prediction arises.

**Wording (D015).** One temperature; the fuel is the feed; uptake never
exceeds the feed. Every "value" is a change in a design's long-run growth
rate at the stock the community leaves: persistence, and a share of a
fixed supply.

**Symbols.** U: the stock. F: the feed, mean 1, log-amplitude sigma; tau: a
timescale of the feed. A **design** is a population of units of one size
s; it holds capacity K and a reserve S. lambda(s): specific loss rate of
capacity; T = 1/lambda: the **turnover time**, which is also the design's
**lead** (how long a commitment of capacity lasts). phi(s) = phi0
s^(-beta): uptake coefficient; beta is the **cost of durability**. delta:
leak rate of the reserve; epsilon = delta/lambda where the leak scales with
loss. rho: build rate. eta: yield. m(t): how fast a design builds, its only
decision. **U\***: the break-even stock, the constant stock at which a
design with no forecast neither grows nor shrinks; **gap**: a design's U\*
over a competitor's, minus 1. **Resident**: the design that holds the
stock; **rare design**: one that sees the stock and does not change it.
Rules: **N** no forecast (m = 1); **R** reacting (m follows the present
log-feed); **F** forecasting (m follows the forecast of the log-feed over
the design's own turnover kernel, from the feed's full state); g: strength
of the response. **Oracle**: the true future stock averaged over a
design's own turnover kernel. Supplies: S1 one timescale; S2 two (3 and
100); S3 six from 1 to 316 with power-law shares (exponent d). Loss laws:
L1 proportional to capacity; L2 through a surface (lambda0 s^(-1/3)); L3
surface plus a hazard to whole units; L4 quarter power. H: the
half-saturation stock in the reviewer's extension, where uptake per unit
of capacity is phi U / (1 + U/H); H infinite is this report's class.

**The measure (adopted from the review).** Three quantities appear, and
the first is the headline.

- **Value of information**: the best growth rate over the rules that use a
  signal, minus the best growth rate over the information-free rules run
  (no forecast; every rule fed a signal with the same law and no relation
  to the stock; in C7 also two constant build rates). The set is stated
  with each figure. A design is **rescued** if no information-free rule
  invades and a rule that uses the signal does.
- **Matched removal**: one rule with its signal, minus the same rule fed
  the unrelated signal. Kept as a diagnostic of whether a rule's gain comes
  from the signal's relation to the world.
- **Advantage over no forecast**: one rule with its signal, minus rule N.

The value of information is at most either of the other two for the best
informed rule. What that implies for figures first given on the other
measures is stated in 2.3.

## Result

### In brief

1. **Baseline.** *With uptake linear in the stock*, and no forecast, one
   design persists, the one with the lowest break-even stock, whatever the
   supply does; no two coexist. Durability is limited only by a part of
   the loss that does not fall with size. Restated theory, confirmed over
   the whole range. With saturating uptake both statements fail (review).
2. **What a forecast changes.** A signal lowers a design's break-even
   stock by a few per cent at most. A proved ceiling, which contains no
   information quantity, bounds what a rare design can gain over building
   at once. Where the reserve's leak does not scale with size, a design
   more durable than its reserve gains nothing from timing. A signal can
   make a long-lead design persist, and even displace a faster design,
   within a band of break-even stocks: to about 4 per cent with the rules
   I ran at sigma 0.6 and epsilon 0.1, and from zero to 21 per cent as the
   reserve's leak and the amplitude vary (review). The band for a
   shorter-lead design is wider in every setting tried, by a factor of
   about 2 at the optimum in the headline setting (review). What is worth
   having is a reading of the stock, not a forecast of the supply, and
   three fifths to nine tenths of what a reading of the stock rescues is
   **tracking of the present stock**, not anticipation.
3. **Who keeps the value.** *With uptake linear in the stock*, each
   design's own turnover removes the stock's structure on timescales
   longer than its response time, without any forecast, so most of the
   value is left for the faster design; and fast and slow coexist only
   when one holds a signal the other lacks. With saturating uptake fast
   and slow coexist with no signal at all (review). The asymmetry between
   fast and slow was absent under the hazard law (L3).
4. **A loop.** None, *in the class where the timing of building is the
   only decision*. With signals open to every size the population moves
   toward shorter leads, or does not move. One step toward larger, slower
   designs appears if a cost is charged per unit for reading a signal that
   the smallest cannot bear; it does not repeat. The negative is largely
   entailed by the one decision allowed (review): no timing rule gains
   more per unit time than a quantity that falls with size, and choosing
   which kind of capacity to build beats timing alone in 18 of 18 cells
   under perfect foresight (review).
5. **Class.** One well-mixed stock, uptake linear in the stock, each
   design one kind of capacity, the timing of building the only decision.
   Nothing is excluded beyond it.
6. **Shares.** A forecasting monoculture secures on average less of the
   feed than one without (2.4). Nothing here is more than loss avoidance
   over a fixed supply.

Three statements in the first draft were stronger than the grid behind
them and were overturned by checks I added (C7, C8); the review then
showed that four more headline sentences held only for linear uptake or
only for the one decision allowed. Both sets are listed under Deviations.

### Reproduction of the review of I006 (required first)

`check_C0_reproduce.py`, own code. (a) Single builder with loss through its
surface: turnover time 22.1, 36.5, 73.9, 148.1, 296.3 and slow relaxation
time 39.7, 57.1, 111.5, 222.3, 444.5 as the mean feed rises from 0.4 to 64,
identical to that review's printed figures (relaxation time obtained here
from the Jacobian, not a timed step). Simulated lag of peak correlation 23,
32, 53, 83, 115 against 24, 32, 55, 86, 114 (another feed realisation).
(b) Displacement under heredity: 0.04500 with an exact step; 0.04502 is
reproduced with the explicit step of 0.02. An identity for uptake linear in
capacity; it cannot fail. (c) Lead times forecastable fraction: peak at
tau/2 for one timescale; slopes 0.400, 0.600, 0.800 for long memory.

### Question 1: which designs persist with no forecast

**With uptake linear in the stock: one, the design with the lowest
break-even stock, under every loss law and supply; no two coexist.**
Status: restated consumer-resource theory (the minimum-resource rule;
time-averaging for responses linear in the resource), confirmed from
simulation. `check_C1_baseline.py`: 5 loss laws (L1, L2, L3 at two
hazards, L4) x 5 costs of durability x 3 leak rules x 5 supplies x 3
amplitudes x 7 sizes, at build rate 1 (pre-registered) and 5.

| Expectation E1 | Outcome | Range and failures |
| --- | --- | --- |
| The design no other invades has the lowest U\* | Held | 945 of 975 cells (rho = 1), 945 of 1,035 (rho = 5). Every disagreement is a near-tie: U\* within 0.7 per cent, several designs uninvadable |
| No pair of no-forecast designs coexists | Held, where theory says it must | 0 of 1,125 cells at each build rate; 0 of 1,316 pairs in C3. A theorem for linear uptake in the limit of fast building; it was not tried where theory says it fails |
| Fluctuation raises the mean stock needed, by under 5 per cent at sigma 0.3, less for the more durable | Held in size; held in 88 to 91 per cent of cells in direction | At most 0.8 per cent at sigma 0.3 and 4.0 at 0.6 (rho = 1); 0.4 and 1.5 (rho = 5). Smaller for the more durable in 548 of 600 cells (rho = 1) and 529 of 600 (rho = 5), not in all. In the exceptions the largest viable size needs up to 1.0 per cent more than the smallest (median 0.16; rho = 1) |
| L3 has an interior best size at lambda0 (1/3 - beta)/(beta lambda_h) | Held | Winner s^(1/3) = 32, 8, 8, 2 against 24.4, 6.7, 8.1, 2.2 on a grid of factors of two |

**What limits durability.** With no cost, nothing. With the cost of
durability and a pure power-law loss (L2, L4) the outcome is a corner. An
interior best size needs a part of the loss that does not fall with size
(L3). Under L1 size does not change turnover at all.

**How much rests on linear uptake: all of the exclusion (review, R2).**
With uptake per unit of capacity phi U / (1 + U/H) and no signal held by
anyone, in 448 cells (H = 20, 8, 4, 2; a slow design of T = 80 against a
fast one of T = 5; gaps 2 to 80 per cent; four supplies; two amplitudes):
37 no-signal pairs are mutually invasible, at gaps up to 20 per cent of
U\*, and six of six joint runs of 200,000 time units keep both designs; in
54 cells the design with the **higher** break-even stock is the only
invader. With mass action the reviewer's independent code gives 0 of 112
mutually invasible and the lower U\* the only invader in all 112. This is
known ecology (Armstrong and McGehee 1980; relative nonlinearity). It is
one parameter away from the class treated here, and it is the condition
under which "one persists" and "the lowest break-even stock wins" both
fail.

### Question 2: what a forecast changes, and for whom

**2.1 A ceiling (proved).** For a **rare design** (the stock taken as
given), whatever its rule knows, its growth rate is at most the time
average of max(eta phi U - lambda, -delta). So no signal adds more, over
**building at once**, than the average shortfall of capacity's return
below the reserve's: < (lambda - delta - eta phi U)^+ >. No quantity of
information appears in it. Conditions (review, accepted):

1. It bounds a rare design. A resident's growth rate is zero whatever it
   knows.
2. The corollary bounds the gain over building at once (rho infinite). The
   no-forecast design builds at the finite rate rho, so a rule can beat
   rule N with no information, by building faster or by withholding. In C7
   an information-free rule beats N by up to 0.087 of a turnover (a
   constant build rate alone by up to 0.019).
3. It holds for any uptake that is a function of the stock, not only mass
   action. It is specific to one kind of capacity and a reserve that earns
   nothing.
4. It is nearly attainable: the exact perfect-foresight optimum takes a
   median 0.73 of the room between the no-forecast growth rate and the
   ceiling, and up to 0.99 (review, R1). The figures below for my rules
   (median 13 to 41 per cent) are properties of the rules tried.

Checks, now with **no tolerance** and paired block by block
(`check_C5_ceiling.py`, `check_C7_oracle.py`): growth rate minus ceiling
is positive in 0 of 1,260 and 0 of 10,773 entries (smallest margin 5.1
standard errors below the ceiling in C5); 0 designs invade where the
ceiling is not positive (240 such designs). The first versions allowed 2
per cent of the loss rate, which the review showed is the size of the one
way a step built as two half builds can exceed the bound; they could not
have caught it. These are tests of the code against a theorem.

**2.2 Where the reserve's leak does not scale with size, a design at
least as durable as its reserve has no use for a forecast of when to
build (proved; the case lambda <= delta of 2.1).** Tested as: no rule's
advantage over the no-forecast design exceeds lambda delta / rho. 0
violations in 2,880 entries (L2) and 960 (L3). **It is narrower than it
reads** (review, accepted): under the leak rule used in nearly every
forecast run (delta = epsilon lambda, epsilon = 0.1) the premise is false
for every size and the result never applies. It is a statement about the
assumption that the leak is the same for all sizes, in the way the cost
of memory is (X23). Under that assumption its force is confirmed by the
review: longer-lead designs are rescued at gaps no larger than 1.4 per
cent even at the optimum, against 27.5 for shorter-lead designs (R1,
configuration E).

**2.3 The three measures on the same runs, and what follows for figures
first given on matched removal.** `check_C2_value.py`, rerun fresh (the
committed outputs are now what a fresh run prints). Over all viable
(supply, size, cell) entries, signal F, information-free set = rule N and
the eight rules fed an independent feed:

| | L2 (1,470 entries) | L3 (1,260) |
| --- | --- | --- |
| Value of information positive (three standard errors) | 430 | 496 |
| Some strength has positive matched removal | 902 | 896 |
| ... of which the value of information is not positive | 472 | 400 |
| Some strength has positive advantage over no forecast | 460 | 546 |
| ... of which the value of information is not positive | 30 | 50 |
| Value of information positive with no matched removal positive | 0 | 0 |

The review finds the same on its own runs (matched removal positive while
the rule does worse than no forecast in 8 per cent of 9,702 entries;
advantage positive while matched removal is not in 4 per cent).

- **Sign.** A positive matched removal says nothing about whether the
  signal is worth having: in about half the entries where it is positive
  the value of information is not. A zero or negative matched removal for
  every strength does mean no value (0 exceptions). So statements here and
  in the ledger that value vanishes are safe; positive values by matched
  removal are upper bounds.
- **Size.** Where the no-forecast rule is the best information-free rule
  (a design near its break-even among its own size) the value of
  information equals the advantage over no forecast, and is typically a
  third to a half of the matched-removal value (for example 0.009 against
  0.028 of a turnover at T = 5, S1 tau 10, sigma 0.3; less where both are
  small). Where a design stands well
  below break-even, advantage over no forecast credits withholding as
  such: 0.20 of a turnover for the fastest design under the slowest
  resident, of which the value of information is 0.02 (3.2).
- **Which figures changed.** 2.4's table is unchanged (there the two
  coincide). The cost-of-memory table is recomputed. E2d, E2f and E3b are
  given on the value of information with the older counts beside them.
  3.3 (a crowd) is a matched-removal statement and is labelled so.
- **For the programme** (review): in I003 and I005 the action is an effort
  that multiplies the stock with a zero-mean modulation, so matched
  removal there equals the gain from the correlation, gross of the cost of
  modulating. No ledger entry changes sign. Any later iteration in which a
  rule can withhold, saturate or change the mean action should use the
  value of information.

**2.4 Size of the effect among a design's own size** (C2; 5 supplies x 7
sizes x 7 leak rules x 3 amplitudes x 2 costs; rho = 5). Value of
information of the feed forecast F, per turnover (to first order the
fraction by which U\* is lowered), leak 0.1 lambda, best of four
strengths:

| Law L2, turnover time | 5 | 10 | 20 | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 tau 10, sigma 0.3 | 0.009 | 0.013 | 0.013 | 0.010 | 0.006 | 0.003 | 0.002 |
| S1 tau 10, sigma 0.6 | 0.037 | 0.036 | 0.027 | 0.018 | 0.009 | 0.005 | 0.002 |
| S1 tau 100, sigma 0.6 | 0.018 | 0.012 | 0.013 | 0.018 | 0.022 | 0.017 | 0.015 |
| S2, sigma 0.6 | 0.007 | 0.006 | 0.006 | 0.008 | 0.012 | 0.013 | 0.010 |
| S3 d 0.4, sigma 0.6 | 0.011 | 0.010 | 0.009 | 0.005 | 0.005 | 0.005 | 0.007 |

At sigma 0.1 it is at most 0.008 anywhere. Over all cells the largest is
0.056 (L2) and 0.087 (L3). Under L3 (hazard 0.03, turnover 4 to 24 among
viable sizes) it reaches 0.069 at the largest viable size under S1 tau
100. So a feed forecast is worth a few per cent of a turnover.

- **Per unit of capacity.** Per unit time no timing rule gains more than
  lambda - delta (2.1), and lambda falls with size under L2, L3 and L4.
  So that value per unit of capacity falls with size **follows from the
  ceiling wherever loss falls with size** (review, accepted), and is empty
  under L1. Expectation E2c (value at T >= 16 tau under a tenth of value
  at T near tau/2: 18 of 18 cells) compares designs whose loss rates
  differ by a factor of 32 and is a **near-corollary**, not a finding.
  What the simulation adds is the exception: on the value of information
  it is greatest at the largest size in 0 of 109 cells under L2, and in 10
  of 115 under L3, where loss rates differ by only a factor of 5 to 7
  across viable sizes.
- **Per turnover** it is greatest where the turnover time is near the
  feed's timescale: shorter, and the design's own kind has already removed
  the structure from the stock (3.1); longer, and nothing is forecastable.
- **In absolute terms** (share of the feed a monoculture secures): with
  the forecast at strength 1 against none, -2.6 to +2.1 per cent of the
  feed over 302 viable monocultures (mean -0.5); at strength 4, -9.9 to
  +5.6 (mean -3.4). **A forecasting monoculture secures on average less of
  the feed.** Where the no-forecast monoculture already secures over 0.9
  of the feed (36 cases) the change is -1.2 to +0.01 per cent.
- **Net of a cost of memory** kappa = c_m s^(xi - 1): to first order the
  signal pays while kappa is below its value of information, so the
  largest bearable c_m is that value times s^(1 - xi). At sigma 0.3: with
  xi = 0 it rises with size by factors of 250 to 44,000 across the range;
  with xi = 1 it changes by between a rise of 1.4 and a fall of 1,100;
  with xi = 2/3 by under a factor of 45 either way. (The first version
  used matched removal: 140 to 26,000; 10 to 1,800; under 30.) Which
  design can afford memory is the assumption xi (X23), not a finding.
- **Buffering.** The fluctuation penalty a forecast could relieve is
  itself smaller for the durable (Question 1).

**2.5 Forecasting against reacting (expectation E2d: failed on every
measure).** Under S2 with the turnover time between the two timescales I
expected F to be worth over 1.2 times R. Among sizes with turnover between
3 and 100 where either has value:

| Measure | L2 | L3 |
| --- | --- | --- |
| Value of information | 49 sizes; F above 1.2 x R in 4; R the larger in 45 | 54; 9; 43 |
| Advantage over no forecast, paired standard errors (fresh run) | 36; 4; 32 | 46; 8; 36 |
| Matched removal | 37; 9; ratio below 1.05 in 24 | 49; 15; 30 |

(The first version's "28 of 29" and "34 of 42" were printed with unpaired
standard errors from a saved file; the review found this. The outputs are
regenerated.) Reason (3.1): among its own size the resident has removed
from the stock the slow component that the feed forecast weights most. **A
forecast of the supply at a design's own lead is not a forecast of what
the design will meet.** Under S1 the two rules are the same rule (an
identity, not evidence).

**2.6 Does a forecast decide whether a long-lead design persists?
(expectation E2f: held on the first grid, which could not have failed on
this point; contradicted in part once the grid was completed.)**

*First grid* (`check_C3_competition.py`, `check_C3b_who_keeps.py`): every
size as a rare design under N, R and F at two strengths with matched
removals, in no-forecast monocultures of every size; 4 costs of
durability, 2 leak rules, 2 amplitudes, 3 supplies; feed signals only.
Rescued on the value of information (no information-free rule of the five
run invades; a rule using the feed does; raw standard errors):

| Law L2: rare design's lead against the resident's | S1 tau 100 | S2 | S3 d 0.4 |
| --- | --- | --- | --- |
| Shorter: rescued by reacting to the feed | 49 of 284 (17.3%) | 34 of 276 (12.3%) | 39 of 276 (14.1%) |
| Shorter: only by forecasting it | 0 | 17 (6.2%) | 15 (5.4%) |
| Longer: by either | 7 of 328 | 7 of 324 | 4 of 324 |

All 18 longer-lead cases are at beta = 1/3 with the invader's break-even
stock 0.2 to 0.7 per cent **below** the resident's: near-ties. Under L3
rescues of any kind are 0 to 3 per supply. In this grid a longer-lead
design is either level with the resident or inferior by 27 per cent and
more per size step: **it contained no longer-lead design inferior by a
small margin, so it could not have shown one rescued.**

*Completed grid* (`check_C7_oracle.py`; not pre-registered): nine costs of
durability from 0.30 to 0.36, so that inferior designs with shorter and
with longer leads are tried at the same gaps. **Setting: law L2, sigma
0.6, epsilon 0.1, rho 5, three supplies, residents of turnover 10, 40 and
160, the rule m = max(0, 1 + g z) at g = 1 and 4.** Four signals: the
present feed, the feed forecast at the design's own lead, the present
stock, and the oracle. Information-free set: rule N, the eight rules fed a
lagged signal, two constant build rates. Share of inferior rare designs
rescued, **with standard errors from which the resident's own wobble has
been removed** (a rare no-forecast copy of the resident as a control, so
that slow and fast designs are judged with equal power):

| Gap in break-even stock | Shorter lead than resident: present feed / feed forecast / present stock / oracle | Longer lead than resident: the same |
| --- | --- | --- |
| up to 2% | 9 cases: 0.22 / 0.22 / 0.89 / 1.00 | 9 cases: 0.44 / 0.22 / 0.67 / 0.78 |
| 2 to 4% | 15: 0.27 / 0.27 / 0.73 / 1.00 | 24: 0 / 0 / 0.46 / 0.58 |
| 4 to 6% | 21: 0.05 / 0.05 / 0.57 / 0.86 | 24: 0 / 0 / 0 / 0 |
| 6 to 10% | 21: 0.05 / 0.05 / 0.29 / 0.43 | 15: 0 / 0 / 0 / 0 |
| 10 to 20% | 24: 0 / 0 / 0.04 / 0.12 | 30: 0 / 0 / 0 / 0 |
| over 20% | 18: none | 6: none |
| all, equal power | 108: 8 / 8 / 38 / 54 rescued | 108: 4 / 2 / 17 / 21 rescued |
| all, raw standard errors (first version) | 108: 6 / 6 / 32 / 52 | 108: 3 / 1 / 13 / 17 |

The raw criterion was harder on the slow side, the side the conclusion is
about (review). Correcting it raises the longer-lead count by a quarter
(17 to 21 with the oracle) and the shorter-lead count hardly at all; the
asymmetry survives. Largest gap at which a design is rescued, shorter /
longer lead: 0.117 / 0.035 with either stock signal, 0.072 / 0.014 with
either feed signal.

**The bands are not constants of the class (review, R1; the reviewer's
code, eight configurations, rules optimised up to the exact
perfect-foresight optimum).** Largest gap in U\* at which an inferior rare
design is rescued, shorter lead / longer lead:

| Configuration | My rule, present stock | Threshold rule, oracle | Perfect foresight | Ratio at the optimum |
| --- | --- | --- | --- | --- |
| A: the setting above | 0.153 / 0.034 | 0.158 / 0.035 | 0.216 / 0.102 | 2.1 |
| B: as A, rho = 1 (pre-registered) | 0.171 / 0.034 | 0.171 / 0.056 | 0.226 / 0.102 | 2.2 |
| C: as A, sigma 0.3 | 0.018 / none | 0.036 / none | 0.054 / 0.014 | 3.9 |
| D: as A, epsilon 0.3 | 0.012 / none | 0.012 / none | 0.036 / none | none rescued |
| E: as A, one leak rate 0.01 | 0.157 / none | 0.275 / none | 0.275 / 0.014 | 20 |
| F: L3 (hazard 0.01) | 0.063 / 0.023 | 0.117 / 0.037 | 0.130 / 0.037 | 3.5 |
| G: as A, sigma 1.0 (beyond my range) | 0.279 / 0.101 | 0.420 / 0.149 | 0.420 / 0.214 | 2.0 |
| H: as B, sigma 0.3 | 0.037 / 0.009 | 0.037 / 0.009 | 0.058 / 0.014 | 4.1 |

So:

- **A signal can be what lets a long-lead design persist** against a
  faster resident. At sigma 0.6 and epsilon 0.1 the band reaches about 4
  per cent with causal or oracle rules (0 of 75 cases above 4 per cent in
  C7) and 6 per cent, with one case at 10, at the exact optimum (review).
  It is **zero** with a leakier reserve (epsilon 0.3) or at sigma 0.3 with
  causal rules, 1.4 per cent with one leak rate for all sizes, and 10 to
  21 per cent at sigma 1.0. "4 per cent" means nothing without sigma 0.6
  and epsilon 0.1 beside it.
- **The band for a shorter-lead design is wider in every configuration.**
  The ratio of the two largest gaps is 3 to 4.5 for the rules I ran, and
  at the optimum 2.0 to 2.2 in the headline setting (A, B, G), 3.5 to 4.1
  in C, F and H, and 20 with one leak rate. My "several times wider" was
  right for the rules tried and is **2 at the optimum**.
- **What must be read is the stock, not the supply.** The feed signals
  rescue 8 and 8 of 108 shorter-lead designs and 4 and 2 of 108
  longer-lead ones; the stock signals 38 and 54, and 17 and 21. Value of
  information per turnover over all 567 design cells of C7: median 0.014
  (present feed), 0.015 (feed forecast), 0.033 (present stock), 0.042
  (oracle); the oracle takes a median 41 per cent and at most 82 of the
  room under the ceiling.
- **Most of this is tracking, not anticipation.** The present stock is the
  state variable in the design's own growth equation; reading it is
  reaction. Of the 54 shorter-lead designs the oracle rescues, the present
  stock already rescues 38 (0.70); of 21 longer-lead, 17 (0.81). With raw
  standard errors: 32 of 52 and 13 of 17. In the reviewer's runs with
  threshold rules: 94 of 102 and 16 of 20. **Between three fifths and nine
  tenths of rescue by a signal from the stock is tracking of the present
  stock; anticipation proper adds the rest** (16 and 4 cases in C7). With
  feed signals on the first grid, forecasting succeeded where reacting
  failed in 5 to 6 per cent of shorter-lead cases under S2 and S3 and in
  none under S1.

Joint runs (`check_C8_joint_slow_reader.py`, could have failed): with both
designs acting on the stock for 160,000 time units, a slower design that
reads the **present stock** displaces a faster no-signal design that is
superior at the mean by 2.5 per cent in three of four cases (its share of
uptake capacity goes to 1.0000) and is excluded in the fourth; with the
signal lagged by 5,000 time units, or with none, it is excluded in all
four. At a gap of 5.8 per cent it persists as a minority in one case of
two (5 to 24 per cent of capacity over the last six periods of 20,000).
These are tracking rules. The review reran C8 at rho = 1 with the same
outcome.

### Question 3: who keeps the value

**3.1 A resident removes the stock's slow structure with no forecast.**
Status: **derived by linearisation; correct as a linearisation (rederived
by the review); checked at sigma 0.3 and tau = 100, where it holds; off by
a factor of 2 at sigma 0.6 for the fastest resident.** The stock keeps the
fraction T'/(T' + tau) of a feed component's log-variance, T' = T/(share
secured). A rare design of lead T_i then finds, at its own lead, the
fraction kappa lambda_i / ((kappa + a)(a + lambda_i)) of what the feed
offered (a: the resident's response rate; kappa = 1/tau).

In the nonlinear model it needs three conditions that the first version
did not give. Log-variance left in the stock over the formula:

| Resident T | 5 | 20 | 80 | 320 | Source |
| --- | --- | --- | --- | --- | --- |
| Mass action, tau 100, sigma 0.1 | 1.08 | 1.05 | 1.08 | 1.05 | review, R2 |
| sigma 0.3 | 1.17 | 1.10 | 1.09 | 1.05 | review |
| sigma 0.3 | 1.25 | 1.05 | 0.99 | 1.01 | `check_C3b` D1, L2 (from the stock's sd over its mean) |
| sigma 0.6 | **2.11** | 1.33 | 1.14 | 1.07 | review |
| sigma 0.6 | **2.26** | 1.19 | 0.97 | 0.97 | D1, L2 |
| sigma 1.0 | **4.54** | 1.81 | 1.24 | 1.10 | review |
| Mass action, tau 10, any sigma | 0.88 | 0.76 | 0.73 | 0.72 | review |
| Saturating resident (H = 4), tau 100, sigma 0.3 | 3.08 | 2.75 | 2.40 | 2.12 | review |

1. **Small amplitude.** The formula holds within 17 to 25 per cent up to
   sigma 0.3. **It fails at sigma 0.6**, the amplitude at which the bands
   of 2.6 were measured: the fastest resident leaves about twice what the
   formula says, and four and a half times at 1.0. D1 rerun at sigma 0.6:
   the stock's sd differs from the prediction by more than 20 per cent in
   16 of 52 viable residents under L2 and 26 of 40 under L3 (0 of 50 and 2
   of 38 at sigma 0.3).
2. **A feed slower than the stock's own relaxation.** At tau = 10 the
   formula overstates what is left by 12 to 28 per cent (review).
3. **Linear uptake.** A saturating resident leaves 1.4 to 6 times the
   formula, and a slow saturating resident amplifies the feed's variation
   (review).

The first version ran D1 only where the formula holds, with a tolerance of
20 per cent on the standard deviation (44 on the variance). The
**direction** survives all of this within mass action: in every row the
fraction left rises steeply with the resident's turnover time, so a faster
resident leaves a slower challenger less than the reverse. This gives
I006's privacy by timing without a crowd of forecasters.

**3.2 Direction (from simulation, feed signals, first grid; E3b).**

| Law L2 | On the value of information | On advantage over no forecast | By matched removal (as first measured) |
| --- | --- | --- | --- |
| Faster rare design under a slower resident keeps over three quarters of its own-size value | 395 of 538 (73%) | 306 of 352 (87%) | 70% |
| Slower rare design under a faster resident keeps under a quarter | 118 of 192 (61%); zero or negative in 93 | 59 of 120 (49%) | 26% |

**E3b failed as first measured (matched removal) and holds under L2 on
the value of information. Under L3 the asymmetry is absent on every
measure** (value of information: 47 per cent and 38 per cent). The value
of a feed signal to the fastest design is 0.014 of a turnover among its
own size and 0.021 to 0.028 under slower residents (S1, sigma 0.6); the
"0.20" of the first version was advantage over no forecast and was
mostly withholding. Over the grid, under L2, the value of information is
positive for 39 per cent of rare designs faster than the resident (median
0.015 of a turnover) and 7 per cent of slower ones (median negative).

**3.3 A crowd (E3a: held; a matched-removal statement).** Where every
member forecasts at strength 4, a member's matched-removal value is below
a lone forecaster's in 206 of 211 cells (L2) and 202 of 202 (L3), and the
no-forecast design of the same size invades that crowd in 247 of 302 and
162 of 222: there the value of information of the crowd's rule is
negative.

**3.4 Does grading by lead persist? With uptake linear in the stock:
only when one design holds a signal the other lacks (E3c: first clause
held; the last clause contradicted).** No two no-forecast designs coexist
(above). With feed signals on the first grid, mutual invasibility in which
no member's rule is worse than none occurs only as a faster forecasting
design with a slower design: 26 pairs under L2, 1 under L3. Joint runs
(`check_C6_joint.py`): the faster forecaster settles at 21, 83, 63 and 56
per cent of uptake capacity beside the slower design; with no forecast or
with the matched removal it falls to zero; with a 16 per cent gap it is
excluded. C8 supplies the reverse arrangement (a slower reader of the
stock with the higher break-even beside a faster design with none), which
persisted in one case and took the whole stock at a smaller gap. Within
mass action, then, what decides is who holds a signal the other lacks,
inside a band that is wider when the holder is the faster design. With
both holding the signal the faster wins (Question 4, scenarios G, J, M).

**Outside linear uptake the statement is wrong (review, R2).** Under
saturating uptake fast and slow coexist with no signal held by anyone (37
of 448 cells; six of six joint runs). One probe of what a signal then does
(one pair, one run per arm, no standard errors): a slow saturating and a
fast linear design coexist with no signal, the slow holding 0.64 of uptake
capacity; 0.80 if only the slow reads the present stock, 0.45 if only the
fast reads, 0.58 if both. Under open use the faster design is still the
one that gains, but the baseline it moves is coexistence, not exclusion.

### Question 4: is there a loop

**No loop, in the class where the timing of building is the only
decision; one step in the conjectured direction under one assumption
about cost (E4 not contradicted).** `check_C4_loop.py`: 200 lineages,
heritable size class and forecast strength, 12 runs of 300 generations per
arm, shadow traits from `lib/frontier_null.py`, ablation on the same feed.
**Fourteen scenarios**: eleven with a cost of memory per unit of capacity
(xi = 1) and three with a cost per unit (xi = 0: E, L, N). The measure
here is the comparison of whole populations with and without the signal,
which is not affected by 2.3.

| Scenario | Size class by wealth, with signal minus ablation (se) | Share of wealth that uses the signal, with / ablation | Nats held at own lead | Strength above its shadows, p |
| --- | --- | --- | --- | --- |
| A: L2, largest wins at the mean, S2 | -0.007 (0.004) | 0.55 / 0.51 | 0.08 / 0.08 | 1.00 |
| B: L2, sizes neutral at the mean, S2 | -1.31 (0.08) | 0.65 / 0.30 | 0.39 / 0.12 | 1.00 |
| C: as B, S3 d 0.4 | -1.43 (0.04) | 0.61 / 0.33 | 0.29 / 0.12 | 1.00 |
| D: L3, interior best size, S2 | -0.028 (0.003) | 0.54 / 0.21 | 0.33 / 0.13 | 1.00 |
| E: as B, memory cost per unit (xi = 0) | -1.27 (0.12) | 0.80 / 0.52 | 0.37 / 0.14 | 0.34 |
| F: as B, S1 tau 100 | -1.55 (0.11) | 0.89 / 0.28 | 0.78 / 0.13 | 0.0002 |
| G: as B, signal is the present stock | -2.61 (0.06) | 1.00 / 0.31 | not defined | < 0.0001 |
| H: as F, present stock | -1.71 (0.09) | 0.99 / 0.23 | not defined | < 0.0001 |
| I: as A, present stock | -0.002 (0.003) | 0.54 / 0.52 | not defined | 1.00 |
| J: slower designs inferior by 3.5% per size step, present stock | -0.02 (0.003) | 1.00 / 0.06 | not defined | < 0.0001 |
| K: as J, feed forecast | -0.014 (0.002) | 0.71 / 0.08 | 0.55 / 0.06 | 1.00 |
| L: slower inferior by 2.5% per step, present stock, cost **per unit** (xi = 0) that the smallest cannot bear, S1 | **+0.73 (0.15)** | 0.68 / 0.02 | not defined | 0.002 |
| M: as L, cost per capacity (xi = 1) | -0.09 (0.01) | 1.00 / 0.14 | not defined | < 0.0001 |
| N: as L, sizes neutral at the mean | -1.55 (0.13) | 0.99 / 0.37 | not defined | < 0.0001 |

- Where a larger size wins at the mean (A, I) it is reached with and
  without the signal. That is the baseline pressure of Question 1.
- Where sizes are neutral at the mean (B, C, E, F) the population denied
  forecasts drifts larger and the population with forecasts moves
  **smaller and faster**, by 1.3 to 1.6 size classes, and holds 2.5 to 6
  times the predictive information.
- With the present stock as the signal (G to K, added after C7) the signal
  is taken up by nearly the whole population and the movement toward the
  short-lead end is larger. Where a longer-lead design could be rescued as
  a rare invader (J), the population in which every size may read still
  ends at the smallest size.
- **Scenario L**: if a fixed cost per unit is charged for reading, so that
  the smallest size cannot bear it, and the next size up is inferior by
  only 2.5 per cent, the population with the signal ends larger and slower
  than the one denied it (size class 0.99 against 0.26; signal above its
  shadows, p = 0.002; outcome varies between runs, sd 0.53). It is **one
  step**, to the smallest size that can afford to read. **The cost is
  charged for reading the present stock, which a design can read from its
  own intake with no memory** (its reserve over its capacity follows phi
  U / (rho + delta); review, accepted). So the cost that produces the step
  has no physical motivation in this model; L is the assumption xi = 0 at
  work (X23) and one parameter set.
- The pre-registered loop criterion (larger with forecasts under xi = 1,
  and strength above its shadows) is met in no scenario. Under xi = 1 the
  population with signals is never larger or slower than the one denied
  them (**eleven** scenarios); under xi = 0 it is in one of three (L).
- The shadow test on strength is uninformative in A to D (strength starts
  at its floor, so neutral shadows drift upward and a selected interior
  optimum reads as "below its shadows"); the ablation is the informative
  comparison. The review confirms the test is applied as the library
  specifies, and that the results are unchanged in sign at the
  pre-registered build rate (B, G, J, L rerun: -1.55, -3.2, -0.029,
  +0.86).

**Why there is no loop here: largely because of the one decision allowed
(review, accepted).** By 2.1 no rule gains more than lambda - delta per
unit time from timing; with delta = epsilon lambda that is (1 - epsilon)
lambda, which falls with size as fast as turnover does. Per turnover the
gain is bounded by a constant, and by 3.1 less of it is left for the
slower design. A loop needs the valued information to grow with size; in
this class it is bounded above by a quantity that shrinks with size. The
simulations add the direction under open use. **The absence of a loop is
close to a consequence of allowing only the timing of building, and says
little about classes with another decision.**

That the nearest such class is not empty (review, R3; an existence probe
with supplied signals, not a result): a rare design with one reserve that
may build either a fast kind (T = 5 or 10) or a durable kind (T = 80 or
160) of equal U\*. With perfect foresight, choosing the kind as well as
the timing beats the better single kind with optimal timing in **18 of 18
cells** (by 2 to 40 per cent of the fast kind's timing-only optimum), and
the optimum puts 5 to 51 per cent of its builds into the durable kind,
which has no use for timing alone. With simple causal rules the gain is
not robust (beats the best timing-only rule in 4 cells, loses in 8).

What stops the process in the class tested, in the order the results
give: (i) the bound on timing falling with size; (ii) the fast taking the
value when they too can read (3.1, 2.6); (iii) a design that wins by
durability not taking the signal up (A, I); (iv) the supply's
predictability at the lead (exact nats at own lead fall from 0.78 to 0.13
across sizes under S2); (v) the fixed supply (2.4).

### Question 5: the class

Covered: one well-mixed stock; **mass-action uptake linear in the
stock**; designs differing in unit size with loss a function of size (L1
to L4; forecasts under L2 and L3); a cost of durability on uptake; each
design one kind of capacity and **one decision, the timing of
irreversible building from a leaking reserve**; supplied exact forecasts
of the feed and, for rare designs and for the loop, readings of the stock
(for rare designs an oracle); a signal open to every size at a cost per
unit of capacity, or per unit; heredity on size and strength in steps of
one class; log-amplitudes to 0.6; three supplies.

Not covered, nearest first (the first two shown by the review not to be
empty): (i) **saturating uptake**, where fast and slow coexist without
signals, the U\* ranking can reverse, and residents leave or amplify the
stock's variation; (ii) **a design that chooses what to build**; (iii) a
signal private for a reason other than an assumed cost (a place, or a
slow design's own state as a record the fast cannot hold); (iv) space;
(v) size as the dynamic variable of one builder with a collapse
threshold. **No exclusion is claimed beyond the class.**

## Ablation

For value: the value of information, with matched removal beside it. For
persistence: the rescue criterion of 2.6. For question 4: the population
denied forecasts on the same feed.

| Check | Could it fail? |
| --- | --- |
| C0 (b); F against R under S1 | No: identities; labelled so |
| E2c (value per capacity at T = 16 tau under a tenth of that at tau/2) | Nearly not: a near-corollary of the ceiling (2.4) |
| C5 (1), C7 (1), C2 (b) | Tests of the code against a theorem. As first run, with a tolerance of 2 per cent of the loss rate, they could not have caught the one way the scheme can exceed the bound; now run without tolerance |
| C3b D1 | As first run, only where the linearisation holds; now also at sigma 0.6, where it fails for fast residents |
| E2f and the last clause of E3c on the first grid | Could not have failed (no small gaps); repaired by C7 and C8, where they did fail |
| "No two no-forecast designs coexist" | A theorem for linear uptake; not tried where theory says it fails. The review tried it there and it failed |
| C6, C8, C7 (3) | Yes |

## Deviations

1. **Build rate 5, not 1, in every forecast run.** The baseline is
   reported at both. The review reran C7, C8, C6 and four loop scenarios
   at rho = 1: counts slightly higher on both sides, the same direction,
   three longer-lead rescues in the 4 to 6 per cent bin. The scan at 0.3
   and 3 was not run by anyone.
2. **E2b's test was mis-specified** (matched removal) and replaced before
   the main runs by the bound on advantage (2.2).
3. **The measure changed twice**: from matched removal to matched removal
   with advantage over no forecast (before the first draft), and to the
   value of information with both sides optimised (after the review).
4. **Printing error.** The first C3 output for L2 printed two tables for
   the wrong parameter cell. The first output is kept
   (`*_first_run.txt`); the tables are reprinted by C3b.
5. **Viability mask** added to C2 after the L3 run: 210 of 1,470 cells
   have a resident that cannot hold the stock.
6. Strengths: 0.5, 1, 2, 4 in C2 and 1, 4 in C3 (pre-registered: six
   values). C3 has no sigma 0.1, no S1 tau 10 and two leak rules.
7. S3 spans 1 to 316 (pre-registered 1 to 1,000).
8. **Question 4's replacement scheme** differs from the pre-registration:
   every 10 time units the 10 least wealthy lineages are replaced by
   halves of parents drawn by wealth, and the successor takes over the
   replaced lineage's wealth as its own kind. In scenarios A and I the
   wealth so passed is 65 per cent of uptake, so the speed of change there
   is not interpretable; both arms share the scheme.
9. L4 and the cost on yield in place of uptake: baseline only, or not run.
10. One process at a time was not kept for about two minutes early on.
11. **C7, C8 and scenarios G to N of C4 were not pre-registered.** They
    overturned three statements of the first draft: that an inferior
    long-lead design is never rescued; that the durable member of a
    coexisting pair never needs the signal; that the population with
    signals is never larger than the one denied them.
12. **Changed after the review** (all first outputs kept as
    `*_first_run.txt` where a script's criterion changed): C2 rerun fresh
    with the value of information added and the cost-of-memory table
    moved onto it; C3b prints the value of information and runs D1 at
    sigma 0.6; C5 and C7 test the ceiling without tolerance; C7 uses the
    value-of-information rescue criterion with two constant rules added
    to the information-free set, equal-power standard errors beside the
    raw ones, and counts the overlap of oracle and present stock.
13. **Headline sentences that held only inside an unstated class** (found
    by the review; corrected): "one design persists" and "fast and slow
    coexist only when one holds a signal the other lacks" (linear uptake
    only); "a design more durable than its reserve gains nothing" (only
    where the leak does not scale with size); "no loop" (only where
    timing is the only decision); and the loop scenarios were miscounted
    (fourteen, eleven with a cost per capacity; not seventeen and twelve).

## Candidate principles

1. **Where a reserve's leak does not fall with size, durability replaces
   anticipation**: a consumer whose working structure outlasts its reserve
   gains nothing from knowing when to build. Where the reserve leaks in
   proportion to the loss of capacity this never applies.
2. **A ceiling on what timing can add, set by the stock and not by
   information.** A rare consumer gains no more, over building at once,
   than the average shortfall of capacity's return below the reserve's on
   the stock as the community leaves it; it can be rescued only if the
   stock averaged over its own turnover time sometimes exceeds its
   break-even. Per unit time the gain is at most the loss rate minus the
   leak, which falls with size wherever loss does.
3. **With uptake linear in the stock, most of the value moves to the
   shorter lead, by turnover alone.** A consumer's numerical response
   removes the supply's structure on timescales longer than its response
   time. A signal can make a design persist against a resident on either
   side, in a band that is wider for the faster design by a factor of
   about 2 at the optimum (sigma 0.6, epsilon 0.1) and more for simple
   rules; the bands themselves run from zero to tens of per cent with the
   amplitude and the reserve's leak.
4. **What is worth reading is the stock the design will meet, not the
   supply**, and most of what the stock offers is had by tracking its
   present value.
5. **With uptake linear in the stock, who holds a signal the other lacks
   decides, inside the band; under open use the faster wins.** With
   saturating uptake fast and slow coexist without any signal.
6. **A method.** Report the value of information with both sides
   optimised and the information-free set stated. Matched removal can be
   positive for a rule worse than none; advantage over no forecast can be
   positive from withholding or fast building alone.

## Attempted derivation

Principles 1 and 2 are proved, with the conditions now stated. The
mechanism of principle 3 is derived by linearisation and holds to sigma
0.3 at tau 100; the bands are measured, not derived, and the review's
optimum gives their ratio. Principles 4 and 5 are from simulation. The
argument that there is no loop in this class (Question 4) is the review's
and is stronger than mine was.

## Relation to what was already known

How each entry constrained the work.

- **I006 and its review; P28, X26.** The loss laws and the displacement
  rule are that review's; reproduced first. X26: no exclusion is stated
  beyond the class, after two rounds of correction.
- **P27** (prediction beyond tracking needs more than one mode and a lead
  between them): F and R are identical under S1. Most of what a signal
  does here is tracking, which is P27's point; the modes that matter are
  the stock's, as residents leave it, not the feed's.
- **P29** (privacy by timing): Result 3 gives it without a forecasting
  crowd, for linear uptake. **P22**: 3.3.
- **P09, P23, K14** (loss avoidance over a fixed supply): nothing here is
  more than that.
- **P24, X21**: shadow traits and the ablation were used.
- **X19, X20, X22**: the linearisation is now quoted with the amplitude at
  which it fails.
- **X23**: the cost of memory's scaling, and now the reserve's leak
  scaling, are reported as assumptions that carry results.
- **K09, K10; K30, K33; KL01, KL07, D015**: as before.

Known ecology. Reading levels: *tool summary*: a fetch tool read the page
and I, or the reviewer where said, read its answer; *search result*: title
only; *not verified*: not checked against a source.

| Result here | Known as | Source and level |
| --- | --- | --- |
| Lowest break-even stock wins under any fluctuation; no coexistence with linear responses | Minimum-resource rule; time-averaging | Armstrong and McGehee 1980, appendix B (tool summary, mine and the reviewer's); Tilman 1982 (not verified) |
| Coexistence and reversal under saturating uptake (review) | Relative nonlinearity | Armstrong and McGehee 1980 (reviewer's tool summary) |
| Fluctuation penalty smaller for slower turnover | Variance cost of the stochastic growth rate scales as 1/generation time squared | Tuljapurkar, Gaillard and Coulson 2009 (tool summary, both); Paniw et al. 2018 (tool summary, mine) |
| Loss falling with size | Mortality as about the -1/4 power of mass | McCoy and Gillooly 2008 (tool summary, mine) |
| Fast and slow coexist through a signal one lacks | Probably known as plasticity against a non-plastic competitor; gleaner and opportunist | Litchman and Klausmeier 2001 (tool summary of abstract); not verified for this form |
| The reserve as a buffered stage | **An unverified analogy** to Chesson's storage effect. I drew it from an encyclopedia summary; the review found a title suggesting the storage effect is not about stage structure. Not to be relied on until the source is read | Not verified |
| A reserve and a decision when to build, with a cue | Germination from a seed bank with a predictive cue | Cohen 1967, Ellner 1985 (search results) |
| The value of information, both sides optimised | The definition of the fitness value of a cue; at most the mutual information | Donaldson-Matasci, Bergstrom and Lachmann 2010 (tool summary, both): no density dependence, competing users, lead or size |
| Which response to variation evolves against its timescale | Plasticity, bet hedging, tracking | Botero et al. 2015 (tool summary, mine) |
| A consumer removes resource variation slower than its response | Consumer regulation as a high-pass filter | Not verified (knowledge) |

## Novelty

Claimed as new to the ledgers only. (a) The ceiling and its corollaries as
statements about forecasts in a consumer-resource setting; in substance
the elementary bound that information is worth at most what the decision
can change. (b) The closed form for what a resident leaves a challenger at
the challenger's own lead, with its range of validity. (c) The bands of
break-even stock within which a signal rescues a design, wider for the
shorter lead; the frame (fitness value of information) is known without
competition, and whether the competitive version exists was not
established by me or the reviewer. (d) The negative for a stated class in
Question 4; its direction matches the fast-slow continuum of life-history
theory. Everything in Question 1 is restated, and the measure of
principle 6 is the standard definition.

## What it does not show

- Nothing about prediction arising; nothing physics-alone.
- Nothing for uptake that saturates, where answers 1 and 3 reverse; nor
  for a consumer that chooses what to build; nor for space.
- That anticipation, as distinct from tracking the present stock, is what
  rescues a long-lead design: it adds 4 cases of 21.
- The bands are one law, residents of three sizes, and my two strengths;
  their range over amplitude, leak and rule is the review's.
- Scenario L is one parameter set, and rests on a cost with no physical
  motivation here.
- One build rate for forecasts in my runs (the review adds rho = 1).
- The loop simulation's replacement scheme (deviation 8).
- Time step: at half the step no advantage moved by more than 10 per cent
  and three standard errors (252 entries, median change 5.5 per cent among
  the 65 well-resolved ones); no-forecast invasion rates differ between
  steps and feed realisations by a median 0.3 and at most 2.6 per cent of
  a turnover. The review notes the scheme admits rules that exceed the
  ceiling by building in the first half step only; mine do not.
- In C7 the gap is computed without the factor (rho + delta)/rho (at most
  0.4 per cent of U\*; review).
- Mass budgets close to 5e-12 of the feed or better in every run.

## Suggested next question

The review's: the loop test in the saturating class with a second
decision (which kind of capacity to build). There the baseline is
coexistence, the durable design has a use for a signal that timing does
not give it, and neither of the two arguments that close the loop here
applies as it stands. After it, space.

## Response to review

All thirteen required changes are applied: (1) In brief 1 and 3,
principles 3 and 5, Question 3; (2) 2.1, 2.2, principle 1; (3) 2.6, with
the review's table; (4) 2.6, both criteria; (5) 2.6; (6), (10) 2.4 and the
table under Ablation; (7) 3.1, D1 rerun at sigma 0.6; (8) "The measure",
2.3, and throughout; (9) C5 and C7 rerun without tolerance; (11) Question
4; (12) the table of known ecology; (13) C2 rerun fresh.

I dispute nothing in the review. Two things differ in detail and are
reported, not argued. First, my control-variate standard errors in C7 fall
less than the reviewer's (per turnover 0.0066 to 0.0046 at T = 320 and
0.0033 to 0.0026 at T = 5, against the reviewer's 0.0057 to 0.0013 and
0.0050 to 0.0028); I scaled the control by the ratio of uptake
coefficients and did not fit it, and the implementations are independent.
The conclusion is the same: the correction raises the long-lead count and
does not reverse the asymmetry. Second, my reading of the stock in C8 and
in the loop runs is taken relative to a running mean over 1,000 time
units, which is a memory of a kind; the reviewer's point that the present
stock can be read from intake without memory stands, since a fixed
threshold would serve.
