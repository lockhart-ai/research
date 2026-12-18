---
id: I007
date: 2026-12-18
status: reviewed
---

# Review: do exploiters with limited memory create demand for more?

Written by a reviewer who did not build the work. Everything of mine is in
`review/`: one library written afresh (`rv.py`: a frequency-domain linear
chain and a mass-conserving nonlinear simulator; nothing imported from the
theorist's `lm.py` or `nl.py`), thirteen scripts and their outputs. Each
script states at its head what outcome would contradict the claim it tests.

Symbols. Position counts well-mixed stocks down a chain from an external
feed; each stock is fed by the by-product of the consumers of the stock
above. a is the feed's autocorrelation, e the mean fraction of a stock taken
per step, r0 the fraction of the remainder carried over, c0 = r0 (1 - e),
sigma the standard deviation of the feed's innovation, nu the conversion
noise. "Writers" are the consumers above a reader: they set effort one step
ahead from a forecast of their own stock made with k past values (a window)
or with other memory; g is their activity (1 for a sole owner, 1/theta,
about 2, where competing consumers stop). A "probe reader" is a lone
consumer whose own position takes a constant fraction. W95 is the least
window of its own stock's past that captures 95 per cent of what the whole
own record forecasts (the report's n95). The "part beyond k" is the share
of that forecast a reader holding the writers' own k symbols does not get.

## Summary of verdicts

| Answer in the report | Verdict | In one sentence |
| --- | --- | --- |
| 1. Chosen memory rises down the chain to whatever cap is allowed; no window is an equilibrium | **Stands narrowed; the reason given is wrong near the feed** | The sole owner's sequence reproduces exactly (2, 3, 6, 7, 11, 12) but is the same with the cap at 16, so it is an interior optimum set by the cost; there is no equilibrium among lone designs, but at positions 1 to 3 that is because long windows are invaded by shorter ones (a cycle), and only from position 4 by ever longer ones; under absolute valuation the sequence falls |
| 2. A window of k writes lag k + 1; several positions down a reader needs k + 1 to k + 2 and the part beyond k is 15 to 45 per cent | **Stands, with three missing conditions** | Reproduced to three decimals in the linear model and in my own nonlinear simulation with exact information; it needs the by-product to arrive as a sharp one-step-delayed copy (a pool that releases half its content per step removes it), activity of about 0.75 or more, and noise in the writers' read-out of about a tenth or less |
| 3. Recursive memory: two numbers are full information at position 1; below recursive writers the need is 1 to 3 and does not rise; so "for memory as such at most a single step" | **Stands narrowed** | The proof is right and I confirm it independently, but the statement is about recursive memory whose coefficients are fitted to the loop, at sole-owner activity; for memories with fixed time constants the need below creeps up with the number of time constants when they are closely spaced, and at competitive activity one fitted number leaves as much as a window does |
| 4. Forecasting or slope: neither; lagged responders who forecast nothing reproduce one-symbol exploiters | **Stands for one lag; the generalisation in the candidate principle does not stand** | For k = 1 it is an identity of the rule, not a finding; hand-set responses of the same length as a forecaster's window (moving averages, pure delays, the forecaster's weights halved) leave a need of 2 whatever their length |
| 5. Relative variance grows 1.3 to 2.2 per stage, slows where effort is held at zero, nothing diverges | **Stands** | Reproduced to position 10 at sigma = 0.3; the full-information control grows as fast deep in the chain, and chains of even windows end by losing their operating point, not by saturating |
| 6. Competition: no stable linear state for windows of 5 or more in up to half the sets | **Stands narrowed** | In the nonlinear model a window of 5 at competitive activity gives a bounded, clipped state with deeper memory still needed below; a window of 6 breaks the chain at position 2; recursive writers were never examined at competitive activity |

The plain answer I would give in place of the report's: **in this model
there is one robust step and no demonstrated sequence.** A graded need
below window writers is real but conditional on things the model fixes by
hand (a sharp delay between uptake and by-product, exact read-out, high
activity). The claim that memory "as such" stops after one step is true for
memory tuned to the loop and was not shown beyond that.

## Order of work

- `prereg.md` was committed at 02:43:19 (9fa2e2d). The first script was
  committed at 02:48:51 (3b8471b). `git diff 9fa2e2d 3638bb0` on the
  pre-registration is empty: it was not edited. Parameter ranges were fixed
  in it.
- Expectations that failed (E1, E2, E3, E5 in part, E6 in part) are all
  reported.
- Departures not listed under Deviations:
  1. The pre-registered mapping at g = 0.5 and 1.5 at the reference set has
     no committed output. It matters: see my R8.
  2. The pre-registration says E4 fails "if lagged responders with an
     arbitrary coefficient leave a one-symbol share inside the passive
     range". With coefficient 0.25 the theorist's own output gives a
     one-symbol share of 0.95 at position 8 (`out_02`, line 132), inside
     the passive range of 0.87 to 0.99. The report quotes coefficients 0.5,
     0.75 and 1.0 and says "E4 holds". It holds for those gains only.
  3. The pre-registration lists, as outcomes that count against a sequence,
     "a control that forecasts nothing (C1, C1' or C3) leaves the same
     demand, in kind and in size" and "a recursive reader with m <= 3
     captures at least 95 per cent". The first happened (for one lag) and
     the second happened for k = 1 and 2. The report describes both but its
     headline ("for windows it is a sequence") does not say that a
     pre-registered criterion against a sequence was met.
  4. For recursive writers in the linear model (`check_05` part B) the
     script's own convergence flag fails in almost every stage; the report
     counts a case as usable when the writers' forecast is "within 0.02 of
     the variance the whole own record forecasts". That criterion is not in
     the script and was chosen after the output was seen.
  5. The error logs `err_*.txt` were deleted in the last commit (rule 2).
     Minor.

## Reproduction

Rerun of the theorist's scripts (copies in scratch, outputs compared with
the committed ones):

| Script | Result |
| --- | --- |
| `check_07_lag_and_order.py` | Identical output |
| `check_00a_reproduce_linear.py` | Identical output |
| `check_01_chosen_memory.py` (reference set, cap 12) | Identical output |
| `check_05_recursive_exploiters.py` | Identical output; 19 of the 21 recursive-writer cases carry "NOT CONVERGED" at one stage or more |
| `check_02`, `check_04`, `sim_03`, `sim_06`, `check_00b` | Not rerun (14 to 26 minutes each on a shared machine). Their main numbers are reproduced by my own code instead, below |

Independent reproduction with my own code:

- **Linear, question 2** (`R1`): the report's reference table at position 6
  reproduces to three decimals for every row (for example 0.573, 0.897,
  0.994 and W95 = 3 for k = 1; 0.089, 0.535, 0.928 and 5 for k = 2; 0.959
  and 0.966 in one symbol for full information and fixed residual). My
  whole-record forecast comes from the spectral factorisation and agrees
  with a window of 200 to four decimals.
- **Nonlinear, question 2** (`R6 main`; my seed, 200,000 measured steps,
  weights found by slow continual adjustment in the running chain, not by
  restarts). Probe W95 by position 1 to 8 at the reference set: passive
  1 throughout (theirs the same); full information 1 throughout (the
  same); window 1: 1 2 3 3 3 3 3 2 (theirs identical); window 2:
  1 3 4 4 4 6 6 7 (theirs 1 3 4 4 4 6 6 8); window 4: 1 2 5 5 6 6 6 8
  (theirs 1 2 5 6 6 6 6 8). The weights my crowds arrive at agree with the
  linear fixed point (0.906, -0.417 against 0.908, -0.415 for k = 2 at
  position 1).
- **Exact information** (`R6 main`, histogram estimators tested on
  Gaussians, reading 0.012 nats low at 0.51): at position 6 a probe
  reader's forecast holds, with 1, 2, 4, 6, 12 symbols, 0.47, 0.99, 1.34,
  1.37, 1.38 nats below one-symbol writers and 0.26, 0.39, 0.44, 0.89, 0.98
  below four-symbol writers, against 1.42 to 1.51 in the passive chain.
  Below four-symbol writers the step from four symbols to six doubles what
  is held. Available about the next stock: 3.81 and 3.25 nats (1.89
  passive).
- **Large amplitude** (`R6 large`, sigma = 0.3, ten positions): see
  answer 5.
- **Recursive writers** (`R2`, last part): see answer 3.

## Each answer

### 1. Chosen memory

*Correct with missing conditions; one stated reason wrong.*

- `R5` (a): my sole owner at the reference set and a cost of 1e-4 per
  symbol chooses 2, 3, 6, 7, 11, 12 at positions 1 to 6 with the cap at 12,
  as reported, **and the same with the cap at 16**. With the cap at 6 it
  is 2, 3, 6, 6, 6, 6. So "rises to whatever cap is allowed" is true of
  the cap of 6 used for the 36 sets and not of the choice: at this cost
  the choice is interior and finite. What is not known is whether it keeps
  rising below position 6; nothing beyond six positions was computed by
  either of us.
- (b) Outside the reference set (cap 8; ten further sets, four of them
  outside the pre-registered grid): it rises to 7 or 8 in seven, by one
  symbol in one (a = 0, e = 0.9, r0 = 0.9), and does not exceed the
  passive chain's in two (a = 0.9, e = 0.3, r0 = 0.9: 2 at every
  position; a = 0, e = 0.1, r0 = 0.99: 0).
- (c) Amplitude. At sigma = 0.03 and the same cost the sole owner chooses 1
  at every position, like the controls; at sigma = 0.3 it is at 11 or 12
  (cap 12) from position 2. Under relative valuation the cost that matters is the
  cost divided by sigma squared. The report gives sigma = 0.1 only
  (deviation 3) and does not say this.
- (d) How value scales with supply (X23). Costing each symbol as a
  fraction of the stock's own variance at that position removes the growth
  of amplitude down the chain; the rise remains (2, 3, 4, 5, 6, 6 at 3 per
  cent; 1, 2, 3, 3, 4, 4 at 10 per cent; controls 1 to 2). So the rise is
  shape and not only size: a point in the report's favour that it did not
  establish. Under absolute valuation (value falls with the mean supply
  squared, fixed cost) the sequence **falls** down the chain: 10, 6, 6, 3,
  3, 0 and 4, 4, 1, 1, 1, 0. The direction of the result depends on the
  valuation, as X23 warned; the report fixes relative valuation and shows
  the alternative nowhere, though the pre-registration promised it "as a
  sensitivity".
- "No window is an equilibrium" (`R5b`). Confirmed: at the reference set
  no window is a best response to itself at costs 1e-4 and 1e-5. But the
  report's reason, "each window is invaded by a longer one", and the
  theory note's "against a crowd holding k a lone design holding more does
  better, up to the cap", are wrong where the cost bites. At position 1
  and cost 1e-4 the best responses to crowds holding 0, 1, 2, 3, 4, ... are
  2, 2, 3, 1, 1, ...: every crowd holding three or more is invaded by a
  one-symbol design. It is a cycle (2, 3, 1, 2, ...), and the report's
  "chosen" value there is where a twelve-step walk happened to stop
  (cap 16; positions solved below the end of that walk).
  At position 2 it is a cycle among 4, 6 and 8 (crowds holding 8 or more
  are invaded by windows of 3 or 4), at position 3 among 7, 12 and 14.
  Only from position 4 is every window up to 16 invaded by a longer one.
  At cost 1e-5 the escalation to the cap is already there at position 2.
  So the report's description fits positions 4 to 6 and not 1 to 3. With
  read-out noise of a tenth common to the crowd, equilibria appear (windows
  of 11 and 12 at position 2, cost 1e-5). The mechanism the theory note
  gives (a window never reaches what two recursive numbers hold) does not
  explain a cycle.
- Heredity is assumed and said so. Positions are solved only to 6.

### 2. A window of k writes lag k + 1; the reader needs k + 1 to k + 2

*The proof is correct. The downstream result is correct with three missing
conditions.*

The proof (theory 1b). With effort set from the last k values and applied
one step later, u(t+1) = c0 u(t) - c0 g [b1 u(t-1) + ... + bk u(t-k)] +
f(t+1): the next stock depends on the stock k + 1 steps back. This is right,
and it is exact in the nonlinear model too as a statement of dependence
(the next stock is a function of the last k + 1 stocks and the feed). The
conditions it uses and does not all name: the last weight is not zero; the
feed is white for the order to be exactly k + 1; the coefficient -c0 g bk
is first order. It is two lines of substitution from assumptions 6 and 14,
which supply the window and the delay. See Novelty on "derived".

Downstream, my checks:

- Reproduction, linear and nonlinear, with exact information: above.
- Outside the grid (`R1` b), W95 at position 8 for k = 1, 2, 4, 8 (the
  passive chain gives 1 in every case): 3, 5, 9, 15 at a = 0.7, e = 0.2,
  r0 = 0.8; 3, 5, 6, 9 at (0.3, 0.6, 0.7); 3, 6, 10, 10 at (0.2, 0.4,
  0.3); 3, 4, 5, 9 at a = 0.98; unchanged (3, 4, 7, 10) when the fraction
  converted is 0.2 or 0.9 instead of 0.5. It fails where almost everything
  is taken each step (e = 0.9: 2, 3, 3, 3, part beyond k of 0.01 or less
  for k of 4 and 8) and for k = 8 at a = 0.95 (6, part beyond k 0.04). So
  it holds in six of eight sets outside the grid for every k.
- **Conversion through a pool** (`R4` a, `R4b` f, `R6 pool`). The report's
  by-product arrives exactly one step after the uptake. If instead it
  passes through a well-mixed pool that releases a fraction d of its
  content per step (d = 1 is the report's case), the median over six sets
  of W95 at position 8 for k = 1, 2, 4 is 3, 4, 8 at d = 1; 3, 4.5, 6 at
  0.9; 3, 3, 5.5 at 0.7; **1.5, 1, 1.5 at 0.5**; 1, 1, 1 at 0.3. The part
  beyond k is 0.47, 0.23, 0.30 at d = 1 and 0.08, 0.04, 0.01 at d = 0.5. In
  my nonlinear simulation at d = 0.5 the probe needs 2 symbols at every
  position from 2 to 8 for k = 1, 2 and 4 alike. A pool that holds the
  by-product for two steps on average erases the grading. The reader
  inside the crowd still needs k + 2 there (3, 4, 6), which is the
  writers' pattern at their own position (theory 1b) and not a demand
  created downstream.
- **Activity** (`R8`). With self-consistent weights at each activity, the
  median W95 at position 8 for k = 1, 2, 4, 8 is 1, 1, 1, 1 at g = 0.25;
  2, 2.5, 2, 2 at 0.5 (part beyond k 0.13, 0.06, 0.02, 0.00); 3, 4, 6, 9 at
  0.75; 3, 4, 8, 10 at 1; 3, 4.5, 8, 15 at 1.25. The result needs activity
  of about three quarters of the sole owner's or more. At half of it
  nothing tracks the window.
- **Noise in the writers' read-out** (`R4b` e, `R2b` B). Noise that
  differs between consumers averages out of the crowd and only shrinks the
  weights: no effect at a relative standard deviation of 0.1, need 3, 5, 5
  at 0.3, and 2, 2, 2.5 at 1.0. Noise common to the crowd: no effect at
  0.03 and 0.1; at 0.3 the need is 2, 3, 3 and the part beyond k for k = 4
  is 0.02.
- **Reader's own reading noise** (`R4` b): robust. With noise of 0.3 on
  every stored symbol the least window for 95 per cent of what 24 noisy
  symbols give is 3, 3, 7 (medians, k = 1, 2, 4) against 1 in the passive
  and full-information chains.
- **Lead** (`R4` c): robust and stronger. At a three-step lead the median
  W95 is 6.5, 4.5, 9.5 for k = 1, 2, 4 (1 passive, 2 full information),
  though what is forecastable at all falls (0.57 of the variance for k = 1
  at the reference set against 0.99 at one step).
- **Conversion noise** (`R4` d): the need falls slowly (3, 3, 5 at
  position 8 for nu = 0.3).
- **A feed driven by a hidden two-state variable** (`R6 hidden`,
  nonlinear, feed 1 +- 0.3 plus noise): probe W95 at positions 2 to 6 is
  2 2 3 3 3, 2 3 3 5 5 and 1 4 5 5 5 for k = 1, 2, 4; 1 throughout for
  passive and full information. Unchanged.

So the result is not an artefact of the estimator, the feed, the lead or
the reader's precision. It does depend on the by-product being a sharp
delayed copy of the uptake and on the writers acting at nearly full
activity on an exact reading.

### 3. Memory or a window

*The proof at position 1 is correct with conditions. The headline is
narrower than worded.*

**What a "recursive number" is in the report.** Theory assumption 15: the
writers' forecast is "the best such filter for the closed loop they
create". In `check_05` both numerator and denominator are optimised; in
`sim_06` the pole or poles are fitted by least squares in the running chain
at every position. These are optimal filters that know the chain's law at
their own position. Nothing in the report uses a memory with a time
constant of its own.

**The proof (theory 1f).** I checked the algebra of (1.2), the poles and
the stability condition c0 g (1 + a) < 1: all correct. Independent
confirmation (`R2c`): my self-consistent writers with two free real poles,
found by iterating on the poles from a passive start, land on poles -0.500
and 0.250 at a = 0.5, e = 0.5, r0 = 0.5, which are the roots of the
theorist's quadratic, and their forecast covers 1.0000 of the available
variance. Conditions the statement needs:

1. *A feed with one mode.* With n modes the same construction needs n + 1
   numbers. I tested a four-mode feed (autocorrelations 0.5, 0.9, 0.98,
   0.995). Two fitted numbers then cover 0.9699 of the available variance
   against 0.9713 for the whole own record (three: 0.9712), and the probe
   below needs 1 symbol at every position. So the condition is missing
   from the statement but costs almost nothing here: this is not a gap.
2. *Exact reading.* The filter inverts the stock to recover the feed, with
   a pole at -0.959 at the reference set. Not tested with noise by either
   of us.
3. *Sole-owner activity.* The condition has g in it. At g = 1/theta it
   fails at the reference set (2.0) and in most sets. See below.

**The linear computation for recursive writers (`check_05` part B) does
not support what it is cited for.** By the script's own flag the iteration
converged at all five stages in 2 of 21 cases. Where it did not, the
kernel in use is a running mixture of the iterates, which is not an
m-number filter. The report keeps 13 cases on a looser criterion added
afterwards. Those 13 are near-optimal forecasters of unknown order.

**What does support it.** (i) The theorist's simulation (`sim_06`: one
seed, one amplitude, g = 1). (ii) My independent linear computation of
writers with one fitted number (`R2`, last part; the pole iteration
converged at every position in all six sets; the pole was confined to
(-0.98, 0.98) and sits on the lower bound at some positions): probe W95 at positions 2 to
8 is 1 throughout at the reference set; 2 2 2 1 1 1 1; 1 1 3 3 3 3 3;
3 throughout; 1 1 3 3 3 3 3; 3 2 2 3 3 3 3 in the other five. That agrees
with `sim_06` in five of six sets and gives 1 to 3, not rising with
position. For one and two fitted numbers at g = 1, the report's statement
stands.

**Fixed time constants** (`R2`, `R2b`, `R6 main` part B). Writers and
readers hold exponential averages of their own stock whose time constants
come from one fixed bank (1, 2, 4, ..., 128 steps; 1 is the last value
itself), the same at every position; only the read-out weights are fitted,
as window weights are. Slow continual adjustment of those weights
converges in every case (largest real part of the adjustment map's
eigenvalues is negative) though batch replacement does not (modulus up to
1,600).

- *One slow pool.* Time constant 2: W95 of 2; 4: 2; 8 and 16: 1. Agrees
  with the theorist's numerical-response control.
- *Several, not including the last value* ({2, 8}, {4, 32}, {2, 8, 32}):
  W95 of 2 at every position, in the linear model and in simulation. A
  reader holding exactly the writers' filters captures 0.39 to 0.61 of the
  forecast; with the best one further filter from the bank, 0.92 to 0.97.
  One step, of a faster kind, and no more.
- *The m fastest of the bank, last value included.* With time constants a
  factor 2 apart, W95 at position 8 is 3, 4, 4, 4, 4, 4, 4, 4 for m = 1 to
  8 at the reference set (the 99 per cent window: 4, 5, 6, 6, 6, 8, 8, 8),
  and does not rise with position after position 4. In simulation: 3 for
  m = 2, 4 for m = 4 at positions 4 to 6 (6 to 7 at positions 7 and 8,
  where the simulated chain's variance has stopped growing smoothly). With time constants a factor
  1.41 apart it creeps: 3, 4, 4, 4, 5, 5 for m = 1 to 6 at the reference
  set and 3, 5, 6, 6, 7, 7 at a = 0.5, e = 0.5, r0 = 0.5 (99 per cent
  window: 4, 5, 7, 9, 11, 13 and 4, 6, 8, 9, 10, 12). For m of 7 or more
  the dense bank has no stable self-consistent state.
- *Readers of the same kind.* Below fast-bank writers a reader holding all
  eight filters of the bank captures 0.88, 0.88, 0.76, 0.63 of the
  forecast at position 8 for writers' m = 1, 2, 3, 4, and five filters
  never reach 0.95. A reader confined to the same fixed time constants is
  left further behind the more of them the writers hold. A window of 4
  closes it.
- *With read-out noise of 0.3 common to the crowd*: W95 of 3 for the
  four-filter bank, 2 for {2, 8}.

So for memories with fixed time constants the need below is 2 to 4
symbols, against 5 to 8 below a window of four, and it does not track the
number of filters one for one. It is not zero growth either: with closely
spaced time constants the need rises by about one symbol for every two
filters over the range that has a stable state, and for readers confined
to the same fixed bank the shortfall grows with the writers' memory. The
report's sentence "the sequence belongs to the window, not to the amount
remembered" is too sharp. More accurately: what is written tracks how far
the writers fall short of full information and how many free coefficients
their response has. A window is the extreme case; a small memory tuned to
the loop is the other extreme; fixed time constants sit between and nearer
the second.

**Competitive activity** (`R2c`, `R2d`). Recursive writers were examined
by the theorist at g = 1 only, although question 6 asks for everything at
both activities, and the theorist's own condition c0 g (1 + a) < 1 fails
there in most sets. My linear computation of writers with one fitted
number, in four sets, probe W95 at positions 2 to 6:

| Set (a, e, r0) | g = 1 | g = 1/theta | One-symbol windows at 1/theta | Full information at 1/theta |
| --- | --- | --- | --- | --- |
| 0.5, 0.3, 0.9 | 1 1 1 1 1 | 4 5 5, then no convergence | 3 3 3 3 2 | 2 2 1 1 1 |
| 0.0, 0.3, 0.9 | 2 2 2 1 1 | 3 3 5, then no convergence | 3 3 3 3 2 | 2 2 1 1 1 |
| 0.5, 0.5, 0.5 | 3 2 2 3 3 | 1 1 3 2 6 | 3 4 4 4 4 | 1 2 2 2 1 |
| 0.5, 0.7, 0.9 | 3 3 3 3 3 | 3 4 5 6 6 | 3 3 3 4 4 | 1 2 3 1 1 |

At competitive activity the need below one fitted number rises with
position to 5 or 6 in all four sets, above what one-symbol windows leave,
and the writers' own forecast covers a falling share of what their whole
record could forecast (0.97 falling to 0.78 in the last set; 0.73 falling
to 0.42 at the reference set). Caution: I confined the pole to (-0.98,
0.98) and in three of the four sets it sits on the lower bound, so these
writers are the best one-number filters within that bound, and the
iteration stopped converging at position 4 in two sets. This is an
indication, not a result. It is enough to say that the headline was not
shown at competitive activity and may not hold there.

**Recursive readers** (`check_04` A): not recomputed. The numerical
optimum is a bound, as the report says.

**Is "at most a single step for memory as such" a statement about optimal
recursive filters only?** Yes, and about sole-owner activity only. For
those it stands. This is the same kind of gap as X20, X22 and X26 (an
exclusion drawn from the best case), but smaller in effect than in those
three at sole-owner activity: untuned memory moves the need below from 1
to 3 symbols to 2 to 5 (7 in one set with a dense bank); it does not
restore the window's ladder. At competitive activity it may be a gap of
the same size as theirs.

### 4. Forecasting or slope

*"Not the slope" stands. The equivalence is an identity for one lag. The
general statement in the candidate principle does not stand.*

- Theory 1d says only the kernel matters downstream. True, and trivially:
  a one-symbol exploiter with weight b *is* a consumer who responds to
  last step's stock with gain g b. The effort rule is the same expression,
  in the nonlinear model too. In my simulation a lagged responder with
  hand-set gain 0.67 gives probe W95 of 1 2 3 3 3 3 3 2, identical to
  one-symbol exploiters, whose own weight settles at 0.62 to 0.67. Calling
  this "proved" is fair; calling it a control that could have failed is
  not. What could fail is the dependence on gain and lag, and it does.
- Gain (`R3` a). Lag 1, median W95 at position 8 over six sets: 1 for
  gains of -0.5, -0.25, 0.1 and 0.25; 2 for 0.5; 3 for 0.75; 2 for 1.0 and
  1.5. The theorist's "n95 = 3 at the median for 0.5, 0.75, 1.0" sits on
  the threshold: at 0.5 two symbols capture 0.948 without conversion noise
  (his run) and 0.957 with it (mine).
- Lag (`R3` a). With positive gain up to 0.75 a pure delay of 2, 3 or 4
  steps leaves W95 of 1 to 2, not lag plus one. Only near the edge of
  stability (gain 1 or more at lag 3 or 4, stable in two sets of six) does
  the need rise with the lag (5 to 8).
- Hand-set kernels as long as a forecaster's window (`R3b`), median W95 at
  position 8 for lengths 2, 4, 8: a uniform moving-average response, 2, 2,
  2; a pure delay with gain 0.5, 2, 2, 2; the self-consistent forecaster's
  weights at position 1 halved, 1, 1.5, 2; the forecaster's weights
  themselves, held fixed, 3, 2.5, 4 (4, 8, 16 at the reference set); a
  kernel with alternating signs and total gain 1, 2.5, 8, 9; the
  self-consistent forecasters, 4, 8, 10. In simulation a four-lag
  moving-average response leaves 2 to 4.
- A response through an exponential average with a time constant of 2
  steps or more (`R3` b): 1 to 2 for every gain that is stable.
- Not the slope (`R3` c): W95 of 1 to 2 for uptake slopes 0.1 to 1.0 on
  the stock met; 2 to 3 at 1.3.

So a consumer with a response lag writes structure into its by-product
with no forecasting, and a reader below needs one symbol more than in the
passive chain to use it. That part is general and bears on what can arise
without design. But the graded need, k + 1 to k + 2 for a k-lag response,
appears only for kernels with alternating signs and a total gain near
one, which is what regression weights at activity near one happen to be.
The candidate principle's "the need is created by the writers' window
length whether or not their correction is a forecast" is contradicted by
every hand-set kernel I tried except the one built to imitate a
forecaster's signs. Forecasting is not needed for the first step; it is,
so far, the only thing shown to produce the later ones.

### 5. Bounds

*Correct.* `R6 large` (sigma = 0.3, reference set, ten positions).
One-symbol writers: growth of relative variance per stage 1.92, 2.26,
2.18, 1.93, 1.65, 1.45, 1.33, 1.26, 1.20; coefficient of variation of the
stock at position 10 of 1.71 (theirs 1.7); effort at zero on 50 per cent
of steps there (theirs 44); a twelve-symbol reader's value (x 1e-4) 92,
314, 689, 1,278, 1,927, 2,349, 2,523, 2,539, 2,508, 2,432, peaking at
position 8 as reported (theirs 91, 312, 690, 1,290, 1,980, 2,460, 2,670,
2,690, 2,610, 2,480). Nothing diverges. Two additions:

- The full-information control's relative variance grows by 1.6 to 2.1
  per stage from position 3 at this amplitude, as fast as below
  exploiters. Growth of relative variance is not a mark of limited memory.
- Chains of even windows do not saturate, they lose their operating point.
  In `R6 main` the two-symbol chain at g = 1 has effort at zero on 99.9
  per cent of steps at position 8 in two of three base sets; with
  adjustment never frozen it swings slowly instead, and the stock's
  relative variance rises from 0.04 at position 6 to 0.29 and 0.61. The
  theorist reports the same and gives the reason (the reference mean).
  That is an instability of the supplied rule (a forecast measured from a
  reference mean, with weights that sum to a negative number), and the
  report is right to stop there.

### 6. Competition

*Correct as far as it goes.* `R6 main` part F, reference set, g = 1/theta
= 2.13. Window 5, for which there is no stable linear state from some
position: bounded, with relative variance of the stock 0.01 to 0.73,
effort at zero on 20 to 36 per cent of steps from position 2, probe W95 of
5 4 6 6 8 7 6 at positions 2 to 8. Window 6: effort at zero on 96 per cent
of steps at position 2, then a supply made of bursts (relative variance 6
to 20) and a probe that needs 1 symbol. So where the linear state is
absent the nonlinear chain either clips into a bounded state in which
deeper memory is still needed, or stops harvesting; which one depends on
the window. `R7`: at g = 1/theta batch adjustment of the weights diverges
in 74, 43, 76, 73, 71 per cent of stages for k = 2, 3, 4, 6, 8, and no
state exists by position 8 in 1, 4 and 6 of 12 sets for k = 4, 6, 8.

The medians the report gives "over valid chains" at g = 1/theta rest on 1
valid base set of six for k = 2 and k = 4 and 3 for k = 3
(`out_03_summary.txt`). "Larger effects where a state exists" is a
statement about one to three parameter sets.

## Self-consistency (brief, constraint 2)

- *Weights.* "Plain adjustment" in the report is batch replacement. `R7`
  (twelve of the 36 sets, four at each r0): at g = 1 it diverges in 0, 24,
  7, 25, 22, 21 per cent of stages for k = 1, 2, 3, 4, 6, 8, matching the
  report. But the largest real part of the adjustment map's eigenvalues is
  below 1 in every one of 576 stages, so a consumer that adjusts slowly
  and continually reaches the same weights. At g = 1/theta slow adjustment
  fails in 0 to 10 per cent of stages. My simulated crowds adjust that way
  and arrive at the linear fixed point. For weights, conditioning on
  convergence does not bias the results **for slow adjusters**.
- *Batch adjusters* (`R6 main` part D, adjustment never frozen). With
  batch replacement the two-symbol crowd's weights at position 6 jump
  between blocks (0.26, -0.83; 0.98, -0.01; 0.55, -0.85; 1.08, -0.17), the
  stock's relative variance at position 4 is 0.18 against 0.02, and the
  probe below needs 3 symbols at positions 6 to 8 where it needs 6 to 7
  below settled weights. So in the 13 per cent of stages (51 at
  competitive activity) where batch adjustment does not settle, the
  reader's need is smaller than reported, not larger. The reported
  results describe the settled state only.
- *Reference mean.* A real loss of the operating point, not a bias:
  see answer 5. It removes even windows deep in the chain and most chains
  at competitive activity, which is why those medians rest on few sets.

## Built-in answers

- Supplied predictors, a prescribed line of positions, no return path:
  stated in the report.
- Not stated: the model fixes a **sharp one-step delay** twice, in the
  writers' commitment (assumption 14) and in the conversion (assumption
  4). The lag k + 1 is the window plus the first; the survival of the
  pattern down the chain needs the second. Both are choices of the
  discretisation as much as of the physics.
- The valuation (relative, with a cost in the same units) fixes the
  direction of answer 1.

## Tuning

Set by hand and moved by me: conversion (pool), activity, noise in
writers' and readers' memory, lead, conversion noise, feed (four modes;
hidden two-state), amplitude, cost and valuation, the form of the writers'
memory, adjustment rule. What happens is under each answer.

## Measurement

- W95 is a threshold measure and several statements sit on the threshold
  (lagged responders at gain 0.5; "five fixed filters do not reach 0.95"
  where two reach 0.91). I give shares beside it where it matters.
- Value by matched removal out of sample is sound at this sample size: my
  twelve-symbol values at sigma = 0.3 agree with the theorist's to 1 to 6
  per cent with a different seed and adjustment.
- The inside reader and the probe measure different things, as the report
  says. Only the probe measures demand created downstream.

## Checks that cannot fail

| Check | Why |
| --- | --- |
| `check_07`, 1b (partial autocorrelation at lag k + 1 equals -c0 g bk "to 1e-15") | The stock is built as that autoregression. A test of the code |
| `check_07`, 1c (Hankel rank against the count) | The stated contradiction is a rank above the count, which the construction forbids |
| `check_05` part A, `check_04` part B | Algebra; marked as such by the theorist |
| The lagged responder as a control for k = 1 | The same effort rule with the coefficient typed in instead of fitted |
| `check_05` part B as used in the report | It could have failed, but which cases count was decided after the output |

## My checks

| Script | Question | Result |
| --- | --- | --- |
| `R1_reader_need.py` | Does the reference table reproduce, and does the need hold outside the grid? | To three decimals; holds in six of eight sets outside the grid, fails at e = 0.9 |
| `R2_fixed_timescales.py` | Writers and readers with fixed, log-spaced time constants; one fitted number recomputed | Need 1 to 2 below slow pools, 3 to 4 below banks that include the last value; one fitted number: 1 to 3, converged in all six sets |
| `R2b_fixed_timescales_more.py` | Does the need creep with the number of fixed filters? Noise, competition | Levels at 4 with spacing 2; creeps to 5 to 7 (95 per cent) and 12 to 14 (99 per cent) with spacing 1.41; slow adjustment always converges |
| `R2c_feed_and_tuned_writers.py` | Two fitted numbers at position 1, one-mode and four-mode feed, both activities | Theorist's poles recovered; four modes cost 0.1 per cent; my pole iteration failed to converge in most multi-pole cases, which I do not use |
| `R2d_tuned_one_pole_competition.py` | One fitted number at competitive activity | Need rises to 5 or 6 by positions 4 to 6 in four sets of four (pole on the bound of my search in three) |
| `R3_lagged_responders.py` | Other lags and gains; distributed lag; slope | Need 2 for positive gains to 0.75 at any lag; 3 only at lag 1, gain 0.75 |
| `R3b_handset_kernels.py` | Hand-set kernels as long as a window | Need 2 for moving averages and delays of length 2 to 8 |
| `R4_hidden_assumptions.py` | Pool, reader's noise, lead, conversion noise | Pool with half released per step: need 1 to 2. Others: robust |
| `R4b_noise_and_pool.py` | Writers' noise; finer pool map | Robust to 0.1; gone between release 0.7 and 0.5 |
| `R5_chosen_memory.py` | Cap, other sets, amplitude, valuation | Same sequence at cap 16; falls under absolute valuation |
| `R5b_lone_designs.py` | Is "no equilibrium" escalation? | No equilibrium at any of five positions; cycles at positions 1 to 3, escalation to the cap from position 4 |
| `R6_nonlinear.py` (main, large, hidden, pool) | Everything above in a mass-conserving simulation with exact information | Reproduces the theorist's probe table; pool and fixed-timescale results confirmed |
| `R7_adjustment.py` | Is non-convergence a property of the procedure? | Yes for weights: slow adjustment converges wherever batch fails at g = 1 |
| `R8_activity.py` | Activity | Nothing below g = 0.5 |

A mistake of my own, corrected: the first run of `R7` sampled every third
of the 36 sets, which are all at r0 = 0.5, and found no divergence at
g = 1. The committed script and output use four sets at each r0.

## Alternative explanations

- For the graded need below windows: a sharp delay in conversion carrying
  a high-gain, sign-alternating kernel down the chain intact. The pool
  result says the first half of that is necessary; the hand-set kernels
  say the second half is.
- For "recursive writers leave nothing": they are close to full
  information, and full-information writers leave nothing (I005). The
  recursion itself is incidental: fixed recursive memory that is not close
  to full information does leave something.

## The I005 reviewer's ratio

The theorist is right that 17 and 25 were inflated. They are the ratio of
a four-symbol to a one-symbol inside reader's value below two-symbol
writers, where one symbol captures 0.06 to 0.08 of the forecast because
the lag-one correlation passes through zero. Like for like, a reader with
more than the crowd's memory against a reader with the crowd's own: from
the I005 reviewer's own table, four symbols to two below two-symbol
writers is 2.80 at sigma = 0.03 and 2.48 at sigma = 0.1; four to one below
one-symbol writers is 3.40 and 3.08. In my run, per unit of forecast
amplitude, twice the crowd's memory against the crowd's memory at position
6 gives 2.07, 1.91 and 1.89 for crowds holding 1, 2 and 4 symbols; four to
one below two-symbol writers is 5.8. The right figure is **2 to 3.4**,
against 1.00 in the passive chain.

## Novelty

| Claim | Status | Source and reading level |
| --- | --- | --- |
| Memory m leaves structure at m + 1 in the minority game | **Known, and narrower than the report's use of it.** For m = 4, below the critical memory, the distribution of the conditional probability of the outcome given the last m outcomes is flat at one half, and given 5 it is not. At or above the critical memory information is available to memory m itself. All agents have the same m; nothing evolves | Savit, Manuca and Riolo, arXiv adap-org/9712006: a fetch tool's summary of the whole preprint |
| "The same cause" as the minority game | **Asserted, not shown.** The minority game has no commitment delay and no by-product; its effect belongs to the crowded phase and to the strategy space being covered. The report's cause is a window plus a one-step delay. Same form, different mechanism as far as either of us has read | As above |
| Does the minority game show escalation of memory? | **No; the reverse, and the report missed it.** Where agents' memory can evolve, wealth per agent is high for small memory and low for large, nearly a step near the critical memory minus one. In a mixed population large-memory agents can win more than half the time if agents are adaptive enough, and not with a random history | Li, Riolo and Savit, "Evolution in minority games II: games with variable strategy spaces", arXiv adap-org/9906001 (Physica A 276, 265-283, 2000 from an index listing): tool summary of the abstract. Johnson, Hui, Zheng and Hart, arXiv cond-mat/9903164: tool summary of the abstract |
| A window of n observations acting one period later puts the observation n + 1 periods back into the output with a negative sign | **Known in the bullwhip literature in substance.** With an order-up-to rule and an n-period moving-average forecast the order is the change in the forecast plus last period's demand; for a fixed lead time the variance ratio is 1 + (2L/n + 2L^2/n^2)(1 - rho^n), which the authors say coincides with Chen et al. 2000. The lag n + 1 term is my reading of their equations 6 and 9, not a sentence of theirs | Michna, Disney and Nielsen, arXiv 1701.07638: tool summary of the first half of an archive rendering |
| Stages that respond with a delay and forecast nothing write oscillation downstream | **Known** (system dynamics: the beer game; Forrester). An order-up-to stage with exponential smoothing amplifies at every frequency; with a moving average of length Tm there are frequencies of zero overshoot; one echelon only; with known demand the response is flat | Dejonckheere, Disney, Lambrecht and Towill, European Journal of Operational Research 147(3), 567-590, 2003: tool summary of the authors' postprint. Beer game: the I005 review's entry, not reread |
| The order process under moving-average, exponential and best forecasts has an exact time-series form | Exists; the forms were not on the page I could read | Alwan, Liu and Yao, IIE Transactions 35(3), 207-219, 2003: tool summary of the abstract only |
| X11's rule "derived here, not assigned" | **Overstated.** The archive assigned "record length k writes lag k + 1". Here the consumers are assigned a window of k and a commitment one step ahead, and the lag is their sum by substitution. What is not assigned is the weights; what is new is the size of the need several positions down, and that is computed, not derived (theory 2b says so). "Reproduced from a supplied window and a supplied delay" is accurate | Theory 1b; X11; K22 |
| Two recursive numbers are full information; recursive writers leave little | New to the ledgers; a short step from I005 (full-information writers leave nothing) and X20 | My R2, R2c |
| Dependence on a sharp conversion delay, on activity and on the sign pattern of the kernel | New to the ledgers; mine. Not searched for in the literature beyond the above | R3b, R4, R4b, R8 |

Nothing was read in the original by me. I ran six searches and seven
fetches; one fetch (an IJCAI page on the evolution of memory size in the
minority game, Araujo and Lamb 2005) returned no abstract.

## Does the claim match the evidence

- **Headline.** "For memories that are windows it is a sequence" is
  stronger than what was shown. Shown: for supplied window forecasters at
  activity near one, with exact reading and a sharp one-step conversion, a
  lone reader several positions down needs a window that tracks theirs.
  Not shown: a sequence in the root question's sense. The writers gain
  nothing from what they write; the positions are placed by hand; what
  rises is a reader's need, and nothing makes anyone hold the longer
  window except an assumed cost and heredity in answer 1, where the choice
  turns out interior or cyclic.
- "For memory as such it is at most a single step": shown for one and two
  numbers fitted to the loop, at g = 1, six sets, one amplitude, one seed
  in simulation, and (by me) in the linear model for one number. Should
  say "for recursive memory fitted to the loop".
- **Status labels.** "Proved" for 1b, 1e, 1f: right, with the conditions
  above added. "Proved" for 1d: right, but it is an identity. "Computed"
  for recursive writers in the linear model: should be "not established in
  the linear model by the theorist; iteration converged in 2 of 21 cases".
  "From simulation" for the competitive medians: should carry the number of
  valid sets.
- **Scope.** Supplied predictors: said. Heredity for chosen memory: said.
  Shares of a fixed supply, not gain: said, consistently. Standard claimed
  is "explanation"; met for answer 2 at the writers' own position, not for
  the downstream need, which has no derivation.
- The candidate principle should lose "whether or not their correction is
  a forecast" and gain the conditions on conversion and activity.

## Objections and resolution

| Objection | Severity | Resolution |
| --- | --- | --- |
| The graded need disappears when the by-product passes through a pool that releases half per step | High | State the sharp conversion delay as a condition of answer 2 and of the headline. Show the pool result |
| Hand-set kernels of the same length leave a need of 2; the candidate principle says the window length creates the need whether or not it is a forecast | High | Withdraw that clause. State: a lagged response gives one step; the graded need was found only for sign-alternating kernels of gain near one |
| "At most a single step for memory as such" rests on memory fitted to the loop at g = 1; fixed time constants creep; competitive activity untested by the theorist | High | Reword as above; report the fixed-timescale and competitive results or mark both open |
| The linear computation for recursive writers converged in 2 of 21 cases and is cited as "computed" | Medium | Replace it by a computation that converges (iterate on the pole, as in my R2) or drop it |
| "Rises to whatever cap is allowed"; "each window is invaded by a longer one" | Medium | Sole owner: interior at cap 16. Lone designs: cycles at positions 1 to 3, escalation from position 4. Correct both and the reason in theory section 6 |
| The direction of answer 1 reverses under absolute valuation; nothing at other amplitudes | Medium | Show the sensitivity the pre-registration promised; state the dependence on cost over sigma squared |
| The result needs activity of about 0.75 or more; the pre-registered mapping at g = 0.5 and 1.5 is absent | Medium | Add it (my R8) and list the omission |
| E4 reported as holding; fails by its own wording at gain 0.25 | Low | Say for which gains it holds |
| Competitive medians rest on 1 to 3 valid sets | Low | Give the counts beside the medians |
| "Derived, not assigned" for X11's rule | Low | "Reproduced from a supplied window and a supplied one-step delay" |
| Minority-game evolution with variable memory (Li, Riolo and Savit) not cited; it finds small memory winning | Low | Add to "Relation to what was already known" |
| Deleted error logs | Low | Restore or note |

## Required changes

1. Headline and candidate principle reworded: one robust step; a graded
   need below window writers under stated conditions (sharp conversion
   delay, activity of about 0.75 or more, read-out noise of a tenth or
   less); "memory as such" replaced by "recursive memory fitted to the
   loop, at sole-owner activity".
2. The clause about forecasting withdrawn and replaced by what the
   hand-set kernels show.
3. The pool result, the activity scan and the writers' noise reported as
   conditions of answer 2.
4. Answer 1 corrected: interior choice at cap 16; cycles, not escalation,
   among lone designs at positions 1 to 3; sensitivity to valuation and
   amplitude shown.
5. Recursive writers in the linear model redone or dropped; the
   after-the-fact criterion named as such.
6. Recursive writers at competitive activity: computed, or listed under
   "what it does not show".
7. Valid-set counts beside every median taken over "valid chains".
8. Novelty: Li, Riolo and Savit; the bullwhip order rule; "derived"
   withdrawn for X11.
9. Deviations: the missing mapping at g = 0.5 and 1.5; E4's wording.

## Bearing on the root question

There is a single robust step: any consumer that responds to its own stock
with a lag writes structure into its by-product that a reader below needs
one more symbol to use, and this needs no forecast. Whether there is more
than that depends on two things the iteration did not settle and that the
model fixes by hand: **whether the by-product reaches the next consumer as
a sharp delayed copy or through mixing**, and whether the writers act at
high activity on a response with alternating signs, which here only
forecasting from a window produces. With mixing on the scale of two steps
nothing is left, for any window. So in a well-mixed chain by-products look
no better than depletion (X20): one step, and the rest an artefact of
exact delays. The most important next step is therefore not the form of
memory (the report's suggestion) but transport: test the first step where
the delay between uptake and by-product is physical, in a model with
space, where advection gives a sharp delay and diffusion or a pool gives
mixing, and measure how much mixing the pattern survives. The second is
recursive writers at competitive activity, where the one indication I
have points against the report's headline.
