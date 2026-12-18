---
id: I009
date: 2026-12-18
question: Q3.3 (with Q1.2, Q1.4 and Q5)
scope: heredity assumed; supplied predictors
standard: explanation
models: []
seeds: [C0: 9000, C1: 9101, C2: 9201, C3: 9301, C4: 9401 to 9414, C5: 9501, C6: 9601, C7: 9701, C8: 9801]
status: run
verdict: pending
---

# Report: durability, lead and forecasting under competition

Unreviewed. The derivation is in `theory/I009-durability-lead-forecast.md`
(assumptions 1 to 12, Results 1 to 6). Every number below is printed by a
script in `checks/` into the `out_*.txt` file of the same name; saved run
data are in `runs/`. `prereg.md` was committed (9ad86bf) before any script
was written.

**Scope.** Heredity is assumed throughout. Forecasts are supplied (rule 7
is not met). Nothing here is evidence that prediction arises.

**Wording (D015).** One temperature; the fuel is the feed; uptake never
exceeds the feed. "Value" and "advantage" are changes in a design's
long-run growth rate at the stock the community leaves: persistence, and a
share of a fixed supply.

**Symbols.** U: the stock. F: the feed, mean 1, log-amplitude sigma. A
**design** is a population of units of one size s; it holds capacity K and
a reserve S. lambda(s): specific loss rate of capacity; T = 1/lambda: the
**turnover time**, which is also the design's **lead** (how long a
commitment of capacity lasts). phi(s) = phi0 s^(-beta): uptake coefficient;
beta is the **cost of durability**. delta: leak rate of the reserve. rho:
build rate. eta: yield. m(t): how fast a design builds, its only decision.
**U***: the break-even stock, the constant stock at which a design with no
forecast neither grows nor shrinks. Rules: **N** no forecast (m = 1);
**R** reacting (m follows the present log-feed); **F** forecasting (m
follows the forecast of the log-feed over the design's own turnover
kernel, from the feed's full state); g: strength of the response.
**Matched removal**: the same rule fed an independent feed of the same law.
tau: a timescale of the feed. Supplies: S1 one timescale; S2 two (3 and
100); S3 six from 1 to 316 with power-law shares (exponent d). Loss laws:
L1 proportional to capacity; L2 through a surface (lambda0 s^(-1/3)); L3
surface plus a hazard to whole units; L4 quarter power.

## Result

### In brief

1. **Baseline.** With no forecast one design persists, the one with the
   lowest break-even stock, whatever the supply does; no two coexist.
   Durability is limited only by a part of the loss that does not fall with
   size. Restated theory, confirmed over the whole range.
2. **What a forecast changes.** A signal lowers a design's break-even stock
   by a few per cent at most, bounded by a proved ceiling that contains no
   information quantity; a design more durable than its reserve gains
   nothing from timing. A signal can make a long-lead design persist, and
   even displace a faster design, when their break-even stocks are within
   about 4 to 6 per cent; for a shorter-lead design the band is several
   times wider. What is worth forecasting is the stock the design will
   meet, not the supply.
3. **Who keeps the value.** Each design's own turnover removes the stock's
   structure on timescales longer than its response time, without any
   forecast. So most of the value is left for the faster design. Fast and
   slow coexist only when one holds a signal the other lacks.
4. **A loop.** None. With signals open to every size the population moves
   toward shorter leads, or does not move. One step toward larger, slower
   designs appears if memory costs a fixed amount per unit that the
   smallest cannot bear; it does not repeat.
5. **Class.** One well-mixed stock, uptake linear in the stock, the timing
   of building as the only decision. Nothing is excluded beyond it.

Three statements in the first draft of this report were stronger than the
grid behind them and were overturned by checks added afterwards (C7, C8);
they are listed under Deviations 11.

### Reproduction of the review's numbers (required first)

`check_C0_reproduce.py`, own code. (a) Single builder with loss through its
surface: turnover time 22.1, 36.5, 73.9, 148.1, 296.3 and slow relaxation
time 39.7, 57.1, 111.5, 222.3, 444.5 as the mean feed rises from 0.4 to 64,
identical to the review's printed figures (relaxation time obtained here
from the Jacobian, not a timed step). Simulated lag of peak correlation 23,
32, 53, 83, 115 against the review's 24, 32, 55, 86, 114 (another feed
realisation). (b) Displacement under heredity: 0.04500 with an exact step;
the review's 0.04502 is reproduced with its explicit step of 0.02. This is
an identity for uptake linear in capacity and cannot fail. (c) Lead times
forecastable fraction: peak at tau/2 for one timescale; slopes 0.400,
0.600, 0.800 for long memory. All match.

### Question 1: which designs persist with no forecast

**One, the design with the lowest break-even stock, under every loss law
and supply; no two coexist.** Status: restated consumer-resource theory
(the minimum-resource rule; time-averaging for responses linear in the
resource), confirmed from simulation. `check_C1_baseline.py`: 5 loss laws
(L1, L2, L3 at two hazards, L4) x 5 costs of durability x 3 leak rules x 5
supplies x 3 amplitudes x 7 sizes, at build rate 1 (pre-registered) and 5.

| Expectation E1 | Outcome | Range and failures |
| --- | --- | --- |
| The design no other invades has the lowest U* | Held | 945 of 975 cells (rho = 1), 945 of 1,035 (rho = 5). Every disagreement is a near-tie: U* within 0.7 per cent, several designs uninvadable. No disagreement with U* more than 5 per cent apart |
| No pair of no-forecast designs coexists | Held | 0 of 1,125 cells at each build rate; 0 of 1,316 pairs in C3 |
| Fluctuation raises the mean stock needed, by under 5 per cent at sigma 0.3, less for the more durable | Held | At most 0.8 per cent at sigma 0.3 and 4.0 at 0.6 (rho = 1); 0.4 and 1.5 (rho = 5). Smaller for the more durable in 548 of 600 cells (rho = 1) and 529 of 600 (rho = 5). In the exceptions the largest viable size needs up to 1.0 per cent more than the smallest (median 0.16; rho = 1); the largest are at beta = 0.45, where the largest viable design holds little of the feed |
| L3 has an interior best size at lambda0 (1/3 - beta)/(beta lambda_h) | Held | Winner s^(1/3) = 32, 8, 8, 2 against 24.4, 6.7, 8.1, 2.2 on a grid of factors of two |

**What limits durability.** With no cost, nothing (the review). With the
cost of durability and a pure power-law loss (L2, L4) the outcome is a
corner: largest for beta below the loss exponent, smallest above. An
interior best size needs a part of the loss that does not fall with size
(L3). Under L1 size does not change turnover at all. Class: mass-action
uptake linear in the stock on one well-mixed stock. Not covered: uptake
that saturates in the stock, where no-forecast designs can coexist.

### Question 2: what a forecast changes, and for whom

**2.1 A ceiling (proved).** Whatever a rule knows, its growth rate is at
most the time average of max(eta phi U - lambda, -delta). So no signal adds
more, over building at once, than the average shortfall of capacity's
return below the reserve's: < (lambda - delta - eta phi U)^+ >. No quantity
of information appears in it. `check_C5_ceiling.py` (could have failed): 0
of 1,260 simulated growth rates exceed the ceiling; 0 designs invade where
the ceiling is not positive (240 such designs). The supplied signals attain
a median 13 per cent of the ceiling and at most 57.

**2.2 A design at least as durable as its reserve has no use for a
forecast of when to build (proved).** Tested as: no rule's advantage over
the no-forecast design exceeds lambda delta / rho. 0 violations in 2,880
entries (L2) and 960 (L3). With one leak rate for all sizes this removes
forecasts from every size above the one at which lambda(s) = delta.

**2.3 Two measures that must be kept apart (from simulation).** In those
same entries value by matched removal is positive beyond three standard
errors in 996 and 302: a rule that withholds loses less with a true signal
than with an independent one, and still loses to no forecast. Matched
removal measures what the correlation is worth to a rule; only **advantage
over no forecast** bears on persistence. Advantage has the opposite
pitfall (2.6). Both are reported.

**2.4 Size of the effect among a design's own size** (`check_C2_value.py`;
5 supplies x 7 sizes x 7 leak rules x 3 amplitudes x 2 costs; rho = 5).
Advantage over no forecast, per turnover (to first order the fraction by
which U* is lowered), leak 0.1 lambda, best of four strengths:

| Law L2, turnover time | 5 | 10 | 20 | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 tau 10, sigma 0.3 | 0.009 | 0.013 | 0.013 | 0.010 | 0.006 | 0.003 | 0.002 |
| S1 tau 10, sigma 0.6 | 0.037 | 0.036 | 0.027 | 0.018 | 0.009 | 0.005 | 0.002 |
| S1 tau 100, sigma 0.6 | 0.018 | 0.012 | 0.013 | 0.018 | 0.022 | 0.017 | 0.015 |
| S2, sigma 0.6 | 0.007 | 0.006 | 0.006 | 0.008 | 0.012 | 0.013 | 0.010 |
| S3 d 0.4, sigma 0.6 | 0.011 | 0.010 | 0.009 | 0.005 | 0.005 | 0.005 | 0.007 |

At sigma 0.1 it is below 0.001 or negative. Under L3 (hazard 0.03, turnover
4 to 24 among viable sizes) it reaches 0.069 at the largest viable size
under S1 tau 100. So a forecast is worth a few per cent of a turnover.

- **Per unit of capacity** the value falls with size: under S1 it is below
  a tenth at T >= 16 tau of what it is at T near tau/2 in 18 of 18 cells
  (expectation E2c, held); it rises across the whole size range in 0 cells
  under either law.
- **Per turnover** it is greatest where the turnover time is near the
  feed's timescale: shorter, and the design's own kind has already removed
  the structure from the stock (3.1 below); longer, and nothing is
  forecastable.
- **In absolute terms** (share of the feed a monoculture secures): with
  the forecast at strength 1 against none, -2.6 to +2.1 per cent of the
  feed over 302 viable monocultures (mean -0.5); at strength 4, -9.9 to
  +5.6 (mean -3.4). Where the no-forecast monoculture already secures over
  0.9 of the feed (36 cases) the change is -1.2 to +0.01 per cent. E2g
  (under 1 per cent) held in all but the cells at -1.2.
- **Net of a cost of memory** kappa = c_m s^(xi - 1): to first order the
  signal pays while kappa is below what it adds, so the largest bearable
  c_m is that amount times s^(1 - xi). Computed from the value by matched
  removal (an upper estimate; the advantage is smaller) at sigma 0.3: at
  xi = 0 it rises with size by factors of 140 to 26,000 across the range;
  at xi = 1 it falls by 10 to 1,800; at xi = 2/3 it changes by under a
  factor of 30 either way. Which design can afford memory is the
  assumption xi (X23), not a finding. In the loop runs a cost per unit
  (scenario E) leaves the forecasting population larger than a cost per
  capacity does (size class 3.5 against 2.6), and still smaller than the
  population denied forecasts.
- **Buffering.** The fluctuation penalty a forecast could relieve is
  itself smaller for the durable (Question 1), and by 2.2 they cannot use
  timing at all once more durable than their reserve.

**2.5 Forecasting against reacting (expectation E2d: failed).** Under S2
with the turnover time between the two timescales I expected F to be
worth over 1.2 times R. By matched removal that holds in 9 of 37 sizes (L2)
and 15 of 49 (L3) and the ratio is below 1.05 in 24 and 30. On advantage R
is the larger in 28 of 29 and 34 of 42. Reason (derived, 3.1): among its
own size the resident has removed from the stock the slow component that
the feed forecast weights most. **A forecast of the supply at a design's
own lead is not a forecast of what the design will meet.** Under S1 the
two rules are the same rule (an identity, not evidence).

**2.6 Does a forecast decide whether a long-lead design persists?
(expectation E2f: held on the first grid, which could not have failed on
this point; contradicted in part once the grid was completed.)** A case
counts only if the design fails with no forecast, invades with a signal,
and the same rule fed an independent feed does not invade (without the
last condition an inferior design that merely withholds looks rescued).

*First grid* (`check_C3_competition.py`, `check_C3b_who_keeps.py`): every
size as a rare design under N, R and F at two strengths with matched
removals, in no-forecast monocultures of every size; 4 costs of
durability, 2 leak rules, 2 amplitudes, 3 supplies; feed signals only.

| Law L2: rare design's lead against the resident's | S1 tau 100 | S2 | S3 d 0.4 |
| --- | --- | --- | --- |
| Shorter: information lets it invade by reacting | 49 of 284 (17.3%) | 34 of 276 (12.3%) | 39 of 276 (14.1%) |
| Shorter: only by forecasting, reacting fails | 0 | 17 (6.2%) | 15 (5.4%) |
| Longer: by reacting or forecasting | 7 of 328 | 7 of 324 | 4 of 324 |

All 18 longer-lead cases are at beta = 1/3 with the invader's break-even
stock 0.2 to 0.7 per cent **below** the resident's: near-ties, not inferior
designs. Under L3 flips of any kind are 0 to 3 per supply. But in this grid
a longer-lead design is either level with the resident (beta = 1/3) or
inferior by 27 per cent and more per size step (beta = 0.45): **it
contained no longer-lead design inferior by a small margin, so it could
not have shown one rescued.**

*Completed grid* (`check_C7_oracle.py`, added for this reason; not
pre-registered): nine costs of durability from 0.30 to 0.36, so that
inferior designs with shorter and with longer leads are tried at the same
gaps (0 to 20 per cent and beyond); law L2, sigma 0.6, three supplies,
residents of turnover 10, 40 and 160. Four signals: the present feed, the
feed forecast at the design's own lead, the **present stock**, and an
**oracle** (the true future stock averaged over the design's own turnover
kernel, which no forecast of the stock at that lead can better). Share of
inferior rare designs rescued:

| Gap in break-even stock | Shorter lead than resident: present feed / feed forecast / present stock / oracle | Longer lead than resident: the same |
| --- | --- | --- |
| up to 2% | 9 cases: 0.11 / 0.11 / 0.78 / 1.00 | 9 cases: 0.33 / 0.11 / 0.44 / 0.67 |
| 2 to 4% | 15: 0.20 / 0.20 / 0.73 / 1.00 | 24: 0 / 0 / 0.38 / 0.46 |
| 4 to 6% | 21: 0.05 / 0.05 / 0.38 / 0.86 | 24: 0 / 0 / 0 / 0 |
| 6 to 10% | 21: 0.05 / 0.05 / 0.24 / 0.38 | 15: 0 / 0 / 0 / 0 |
| 10 to 20% | 24: 0 / 0 / 0.04 / 0.08 | 30: 0 / 0 / 0 / 0 |
| over 20% | 18: none | 6: none |
| all | 108: 6 / 6 / 32 / 52 rescued | 108: 3 / 1 / 13 / 17 rescued |

So:

- **A forecast can be what lets a long-lead design persist**, against a
  faster resident, when its break-even stock is within about 4 per cent of
  the resident's (0 of 75 cases above 4 per cent, by any signal at the two
  strengths tried; the joint runs below, with a more strongly modulated
  rule, have one persisting at 5.8). The conjecture is supported in that
  band.
- **The band for a shorter-lead design is several times wider** (rescues
  out to between 10 and 20 per cent with the oracle), and at every gap a
  larger share is rescued. Result 3 gives the reason: a faster resident leaves little of
  the stock's variation at a slower design's lead; a slower resident leaves
  a faster design nearly all of it.
- **What must be forecast is the stock, not the supply.** The feed signals
  rescue 6 and 6 of 108 shorter-lead designs and 3 and 1 of 108 longer-lead
  ones; the stock signals 32 and 52, and 13 and 17. The oracle attains a
  median 41 per cent of the ceiling of 2.1 and at most 82; no growth rate
  exceeds the ceiling (0 of 9,639).
- **Anticipation as distinct from reaction.** The oracle rescues 52
  shorter-lead designs where the present stock rescues 32, and 17
  longer-lead designs against 13. In the first grid, forecasting the feed
  succeeded where reacting to it failed in 5 to 6 per cent of shorter-lead
  cases under S2 and S3 and in none under S1.

The table is for a rare design entering a resident that uses no signal.
Joint runs (`check_C8_joint_slow_reader.py`, added, could have failed):
with both designs acting on the stock for 160,000 time units, a slower
design that reads the present stock **displaces** a faster no-signal
design that is superior at the mean by 2.5 per cent in three of four cases
(its share of uptake capacity goes to 1.0000) and is excluded in the
fourth; with the signal lagged by 5,000 time units, or with none, it is
excluded in all four. At a gap of 5.8 per cent it persists as a minority
beside the faster design in one case of two (5 to 24 per cent of capacity
over the last six periods of 20,000) and is excluded in the other. Where
the residents use the signal too, see Question 4.

### Question 3: who keeps the value

**3.1 A resident removes the stock's slow structure with no forecast
(derived by linearisation; checked).** The stock keeps the fraction
T'/(T' + tau) of a feed component's log-variance, T' = T/(share secured).
`check_C3b` D1 (could have failed): simulated against predicted sd within
20 per cent in 50 of 50 viable residents (L2) and 36 of 38 (L3), for
example 0.093 against 0.083 at T = 5 and 0.272 against 0.266 at T = 320. A
rare design of lead T_i then finds, at its own lead, the fraction
kappa lambda_i / ((kappa + a)(a + lambda_i)) of what the feed offered (a:
the resident's response rate; kappa = 1/tau): nearly nothing under a much
faster resident, everything under a much slower one. This generalises
I006's privacy by timing: no crowd of forecasters is needed.

**3.2 Direction (from simulation).** Under L2 a faster rare design under a
slower resident keeps over three quarters of its own-size advantage in 306
of 352 cases (87%); its advantage per turnover rises from 0.014 among its
own size to 0.20 under the slowest resident (S1, sigma 0.6; this figure
includes the gain from withholding in a stock that is below its break-even
on average; its matched-removal value stays at 0.02 to 0.04). A slower
rare design under a faster resident has zero or negative advantage in 49 of
120 cases and under a quarter in 59. **Expectation E3b failed as first
measured** (by matched removal at strength 4 the slower design keeps under
a quarter in only 26% of cases under L2 and 31% under L3), and under L3 the
asymmetry is absent on either measure (there the slower designs are below
break-even and gain from withholding as such). The second half (the faster
keeps its value) held: 70 to 92% by matched removal.

**3.3 A crowd (E3a: held).** Where every member forecasts at strength 4, a
member's value by matched removal is below a lone forecaster's in 206 of
211 cells (L2) and 202 of 202 (L3), and the no-forecast design of the same
size invades that crowd in 247 of 302 and 162 of 222: strong shared use is
worse than none.

**3.4 Does grading by lead persist? (E3c: first clause held; the last
clause contradicted once small gaps and a signal from the stock were
tried.)** No two no-forecast designs coexist (0 of 1,316 pairs; 0 of 1,125
cells twice). With feed signals on the first grid, mutual invasibility in
which no member's rule is worse than none occurs only as a faster
forecasting design with a slower design: 26 pairs under L2 (19 with a
slower no-forecast design), 1 under L3; in every one the slower member has
the lower mean stock, and in none is the slower member the one that needs
its signal. A further 277 pairs (L2) are mutually invasible only because
one member's forecasting rule handicaps it; they are not counted. Joint
runs (`check_C6_joint.py`, could have failed): in four cases the faster
forecaster settles at 21, 83, 63 and 56 per cent of uptake capacity beside
the slower design over 80,000 time units; with no forecast or with the
matched removal it falls to zero; with a 16 per cent gap in break-even
stock it is excluded with the forecast too.

That grid had no slower member inferior by a small margin. C8 (above)
supplies it: the reverse arrangement, a **slower reader with the higher
break-even stock beside a faster design with no signal**, persisted in one
case (gap 5.8 per cent), and at 2.5 per cent the slower reader took the
whole stock. So grading by lead can persist either way round. What decides
it is **who holds a signal the other lacks**, within a band of break-even
stocks that is several times wider when the holder is the faster design.
It depends on: break-even stocks within what the signal adds; a stock
that fluctuates on timescales the holder can act on and the other has not
removed; a reserve that outlasts the lean times. With both holding the
signal the faster wins (Question 4, scenarios G, J, M).

### Question 4: is there a loop

**No loop in this class; one step in the conjectured direction appears
under one assumption about the cost of memory (E4 not contradicted).**
`check_C4_loop.py`: 200 lineages, heritable size class and forecast
strength, 12 runs of 300 generations per arm, shadow traits from
`lib/frontier_null.py`, ablation on the same feed.

| Scenario | Size class by wealth, forecast minus ablation (se) | Share of wealth that forecasts, forecast / ablation | Nats held at own lead | Strength above its shadows, p |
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
| L: slower inferior by 2.5% per step, present stock, memory cost **per unit** (xi = 0) that the smallest cannot bear, S1 | **+0.73 (0.15)** | 0.68 / 0.02 | not defined | 0.002 |
| M: as L, memory cost per capacity (xi = 1) | -0.09 (0.01) | 1.00 / 0.14 | not defined | < 0.0001 |
| N: as L, sizes neutral at the mean | -1.55 (0.13) | 0.99 / 0.37 | not defined | < 0.0001 |

- Where a larger size wins at the mean (A) it is reached with and without
  forecasts; size ranks above its shadows in both arms (p < 0.0001). That
  is the baseline pressure of Question 1, not a loop.
- Where sizes are neutral at the mean (B, C, E, F) the population denied
  forecasts drifts larger (size above shadows, p < 0.0001) and the
  population with forecasts moves **smaller and faster**, by 1.3 to 1.6
  size classes (turnover 36 against 93 in B), and holds 2.5 to 6 times the
  predictive information. The movement is toward shorter leads.
- Scenarios G to K were added after C7 (not pre-registered). With the
  better signal (the present stock, the same for every size) the signal is
  taken up by nearly the whole population and ranks above its shadows in
  every run, and the movement toward the short-lead end is larger (2.6
  size classes in G). Where a longer-lead design could in principle be
  rescued as a rare invader (J: a gap of 3.5 per cent per size step, inside
  the band of 2.6), the population in which every size may use the signal
  still ends at the smallest size, with and without the signal.
- **Scenario L** (added after C8): if memory costs a fixed amount per
  unit, so that the smallest size cannot bear it, and the next size up is
  inferior at the mean by only 2.5 per cent, the population with the
  signal ends larger and slower than the one denied it (size class 0.99
  against 0.26; turnover 11.7 against 6.7; the signal ranks above its
  shadows, p = 0.002; the outcome varies between runs, sd 0.53). This is
  2.6 at the level of the population: a reader displaces a faster
  non-reader inside the band. It is **one step**, to the smallest size
  that can afford to read: beyond it both neighbours read and the faster
  wins. With the same cost per capacity (M) the direction is reversed, and
  with sizes neutral at the mean (N) the readers again sit below the
  population denied signals.
- The pre-registered loop criterion (larger with forecasts under xi = 1,
  and strength above its shadows) is met in no scenario. Under xi = 1 the
  population with signals is never larger or slower than the one denied
  them (12 scenarios); under xi = 0 it is in one of three (L).
- The shadow test on strength is uninformative in A to D: strength sits
  **below** its shadows in both arms (P(sum <= observed) < 0.0001), because
  shared use has an interior equilibrium at low strength (3.3) while
  neutral drift spreads over all four classes. The ablation is the
  informative comparison there. My expectation that strength would rank
  above its shadows among short-lead designs was not tested by class.

What stops it, in the order the results give: (i) the fast taking the
value: each design's numerical response removes from the stock the
structure longer than its own response time, so most of what is
forecastable is left for the shorter lead (3.1, 2.6), and with the signal
open to all sizes the shorter lead wins; (ii) durability replacing
anticipation (2.2): a design that wins by durability does not need the
signal and does not take it up (A, I); (iii) the supply's predictability
at the lead (exact nats at own lead fall from 0.78 to 0.13 across sizes
under S2); (iv) the fixed supply (2.4, absolute terms). The cost of
durability decides which size wins at the mean and so whether (i) or (ii)
applies. The cost of memory moves the outcome by about one size class: a
cost per unit keeps readers from being the very smallest (E against B),
and in L it is what hands the signal to the larger design alone. That
step is the assumption xi = 0 at work (X23); nothing in these runs repeats
it.

### Question 5: the class

Covered: one well-mixed stock; mass-action uptake linear in the stock;
designs differing in unit size with loss a function of size (L1 to L4;
forecasts run under L2 and L3; under L1 size does not change the lead, so
questions 2 to 4 reduce to one column of the L2 tables); a cost of
durability on uptake; one decision, the timing of irreversible building
from a leaking reserve; supplied exact forecasts of the feed; heredity;
log-amplitudes to 0.6; and, for rare designs and for the loop, signals
taken from the stock itself (present value; for rare designs an oracle).
Not covered, nearest first: another decision (how hard to work capacity,
which kind to build, when to reproduce); a forecast of the stock at a lead
held by residents that act on it (an oracle is not causal there);
forecasts of competitors; uptake that saturates; size as the dynamic
variable of one builder with a collapse threshold; a store that outlasts
turnover increasingly with size; space. **No exclusion is claimed beyond
the class.** In particular the ceiling of 2.1 is a ceiling on timing of
building, and the direction of 3.1 depends on the fast being able to
equalise the whole stock.

## Ablation

Matched removal for every value; for persistence, the three-part criterion
of 2.6; for question 4, the population denied forecasts on the same feed.
Controls that could have failed and did not: C5 (1) and (2); C3b D1; C6;
C2 (b); C7 (1). Checks that could have failed and did: C7 (3) and C8,
against the first draft's statements that an inferior longer-lead design
is never rescued and never the member of a pair that needs the signal. Checks that cannot fail, labelled so: C0 (b); F against R under S1.

## Deviations

1. **Build rate 5, not 1, in every forecast run.** The first short run
   showed that at rho = 1 the no-forecast design is not the best design
   without a signal, so that matched removal credited forecasts with
   relieving a delay the rule imposed. The baseline is reported at both.
   The robustness scan at 0.3 and 3 was not run.
2. **E2b's test was mis-specified** (matched removal) and replaced before
   the main runs by the bound on advantage (2.2). The proof did not change.
3. **Two measures of value** throughout; the "who keeps" analysis on
   advantage (C3b) and the three-part flip criterion were added after the
   first C3 output showed matched removal giving a misleading answer.
4. **Printing error.** The first C3 output for L2 printed two tables for
   the wrong parameter cell (a loop variable reused). The simulation was
   unaffected; the first output is kept (`*_first_run.txt`) and the tables
   are reprinted by C3b from the saved run.
5. **Viability mask** added to C2 after the L3 run: 210 of 1,470 cells have
   a resident that cannot hold the stock. First outputs kept.
6. Strengths: 0.5, 1, 2, 4 in C2 and 1, 4 in C3 (pre-registered: six
   values). C3 has no sigma 0.1, no S1 tau 10 and two leak rules.
7. S3 spans 1 to 316 (pre-registered 1 to 1,000).
8. **Question 4's replacement scheme.** Pre-registered: replace a lineage
   that falls below a fraction of the mean. Run: every 10 time units the 10
   least wealthy lineages are replaced by halves of parents drawn by
   wealth, and the successor takes over the replaced lineage's wealth as
   its own kind. In scenario A the wealth so passed is 65 per cent of
   uptake (the same in I; 2 to 16 elsewhere), so the speed of change
   there is not interpretable; both arms share the scheme.
9. L4 and the cost on yield in place of uptake: baseline only, or not run.
10. One process at a time was not kept for about two minutes early on (a
    short test beside the first baseline run).
11. **C7, C8 and scenarios G to N of C4 were not pre-registered.** They
    were added after the first draft of this report, on seeing that C3's
    grid could not have contradicted E2f or the last clause of E3c for
    small gaps, and that C2 had found the feed forecast to be the wrong
    signal. They changed the answers to questions 2 and 3 (a long-lead
    design can be rescued and can displace a faster one, in a narrow
    band) and qualified question 4 (scenario L). The first draft's
    statements that an inferior long-lead design is never rescued, that
    the durable member of a coexisting pair never needs the signal, and
    that the population with signals is never larger than the one denied
    them, were wrong beyond the first grid and are withdrawn.

## Candidate principles

1. **Durability replaces anticipation.** A consumer whose working
   structure outlasts its reserve gains nothing from knowing when to build.
2. **A ceiling on forecast value set by the stock, not by information.**
   No signal adds more than the average shortfall of capacity's return
   below the reserve's, on the stock as the community leaves it; a design
   can be rescued by a forecast only if the stock averaged over its own
   turnover time sometimes exceeds its break-even.
3. **Most of the value moves to the shorter lead, by turnover alone.** A
   consumer's numerical response removes the supply's structure on
   timescales longer than its response time and leaves the shorter. A
   forecast can make a design persist against a resident on either side,
   but the band of break-even stocks in which it can is several times
   wider for the faster design (to 10 to 20 per cent against 4 to 6
   here, with the rules tried).
4. **What is worth forecasting is the stock the design will meet, not the
   supply**, and the two differ by exactly what the residents have
   removed.
5. **Who holds a signal the other lacks decides, inside the band; under
   open use the faster wins.** A reader can displace or live beside a
   non-reader on either side of it in lead. With signals open to every
   size the population moves toward the shorter lead. A cost of memory per
   unit closes the signal to the smallest and gives the larger one step.
6. **A method.** Value by matched removal can be positive for a rule worse
   than none, and advantage over no forecast can be positive from
   withholding alone. Persistence needs: fails without, succeeds with,
   fails with the matched removal.

## Attempted derivation

Principles 1 and 2 are proved (theory note 2a, 2b, 2d). The mechanism of
principle 3 is derived by linearisation (3a, 3b) and checked at sigma 0.3
for one timescale; the widths of the two bands are measured at sigma 0.6,
not derived. Principles 4 and 5 are from simulation, with 3a as the
reason. All of it breaks where the fast cannot equalise the stock (space).

## Relation to what was already known

How each entry constrained the work.

- **I006 and its review; P28, X26.** The loss laws and the displacement
  rule are the review's; reproduced first. P28's open issue (no cost of
  durability; is a forecast what lets a long-lead design persist) is the
  question asked. X26: no exclusion is stated beyond the class.
- **P27** (prediction beyond tracking needs more than one mode and a lead
  between them): F and R are identical under S1; the cases where only
  forecasting rescues a design occur under S2 and S3 only. Consistent, with
  one addition: the modes that matter are the stock's, as residents leave
  it, not the feed's.
- **P29** (privacy by timing): Result 3 gives it without a forecasting
  crowd. **P22** (shared information loses value): 3.3.
- **P09, P23, K14** (loss avoidance over a fixed supply): nothing here is
  more than that. A forecasting monoculture secures on average less of the
  feed than one without.
- **P24, X21**: shadow traits and the ablation were used; no rising mean
  is offered as evidence.
- **X19, X20, X22**: results are from nonlinear runs over ranges; the
  linearisation is used only where checked.
- **X23**: the cost of memory's scaling is reported as an assumption.
- **K09, K10**: the break-even stock is K09's threshold in this setting;
  returns stay with the lineage (private), as K10 needs.
- **K30, K33**: a mode pays only if still correlated after the delay; here
  additionally only if a faster consumer has not removed it.
- **KL01, KL07, D015**: wording.

Known ecology (reading levels: *tool summary*: a fetch tool read the page
and I read its answer; *search result*: title only; *knowledge*: not
checked tonight).

| Result here | Known as | Source and level |
| --- | --- | --- |
| Lowest break-even stock wins under any fluctuation; no coexistence with linear responses | Minimum-resource rule; time-averaging | Armstrong and McGehee 1980, appendix B (tool summary); Tilman 1982 (knowledge) |
| Fluctuation penalty smaller for slower turnover | Variance cost of the stochastic growth rate scales as 1/generation time squared; fast life histories more sensitive to autocorrelation | Tuljapurkar, Gaillard and Coulson 2009; Paniw, Ozgul and Salguero-Gomez 2018 (tool summaries). Neither has competition or cues |
| Loss falling with size | Mortality as about the -1/4 power of mass | McCoy and Gillooly 2008 (tool summary) |
| Fast and slow coexist through a buffered stage and timing | Gleaner and opportunist; storage effect; relative nonlinearity | Litchman and Klausmeier 2001 (tool summary of abstract); Chesson's storage effect (tool summary of an encyclopedia page); Cohen 1967 and Ellner 1985 (search results) |
| A reserve and a decision when to build, with a cue | Germination from a seed bank with a predictive cue | Cohen 1967 (search result) |
| Value of a cue bounded by information | Fitness value of information at most the mutual information | Donaldson-Matasci, Bergstrom and Lachmann 2010 (tool summary): no density dependence, no competing users, no lead, no size |
| Which response to variation evolves against its timescale | Plasticity, bet hedging, tracking by predictability and timescale over generation time | Botero et al. 2015 (tool summary): no shared resource, no size |

## Novelty

Claimed as new to the ledgers only; none checked against the full
literature. (a) The ceiling 2.1 and its corollaries, as statements about
forecasts in a consumer-resource setting (the inequality itself is two
lines). (b) The closed form for what a resident leaves a challenger at the
challenger's own lead. (c) The answer to what the brief said the ecology
may not have asked: what a forecast is worth to each design and who keeps
it. Among sources read at tool-summary level none combines a cue's value
with competition for a shared stock, a lead tied to size, and competing
users; I did not find, and cannot exclude, such a treatment in the seed
bank literature. (d) The method of principle 6. Everything in Question 1 is
restated.

## What it does not show

- Nothing about prediction arising; nothing physics-alone.
- Not that long-lead designs never need forecasts. One can be rescued by
  a forecast of the stock within about 4 per cent of break-even (as a rare
  design entering residents that use no signal); other decisions than the
  timing of building were not tried.
- The widths of the rescue bands depend on the rule and its strength,
  which were not optimised; only their ratio is offered as a finding.
- The rescue bands are from one law (L2), one amplitude (0.6), one leak
  rule and three resident sizes; the joint runs of the reverse arrangement
  are six cases with one strength.
- Scenario L is one parameter set (12 runs); the size of the step and the
  range of costs over which it appears were not mapped.
- The ceiling is attained to at most 57 per cent by the rules run; better
  rules were not sought.
- One build rate for forecasts; amplitudes to 0.6; turnover 5 to 320
  against feed timescales 1 to 316.
- The loop simulation's replacement scheme (deviation 8).
- Time step: at half the step no advantage moved by more than 10 per cent
  and three standard errors (252 entries, median change 5.5 per cent among
  the 65 well-resolved ones); no-forecast invasion rates differ between
  steps and feed realisations by a median 0.3 and at most 2.6 per cent of
  a turnover.
- Mass budgets close to 5e-12 of the feed or better in every run.

## Suggested next question

Space. Result 3 rests on a fast consumer equalising the whole stock. Where
supply arrives by transport, a consumer removes structure only where it
is, and a larger one spans more of the medium. Does the fraction left to a
long-lead design at its own lead then grow with its extent, and is that
enough to reverse the direction found here? A second, cheaper step: what
could give the slower design a signal the faster lacks, other than an
assumed cost of memory per unit (2.6 and scenario L show that this, and
not scale as such, is what a step toward larger designs needs here); and a
decision other than timing (two kinds of capacity).
