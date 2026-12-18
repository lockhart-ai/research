---
id: I007
date: 2026-12-18
question: Q3.2 (with Q3.1 and Q3.3)
scope: supplied predictors; heredity assumed where memory is chosen against a cost (question 1 and the part of question 6 that uses it)
standard: explanation
models: []
seeds: [20261218, 20261219]
status: run
verdict: pending
---

# Report: do exploiters with limited memory create demand for more?

Pre-registration: `prereg.md`, commit 9fa2e2d, before any script. Theory:
`theory/I007-limited-memory-chain.md`. Scripts and outputs: `checks/`.
Everything here is about **supplied predictors** (rule 7 is not met) and
about **shares of a fixed supply** (D015, KL07): a reader's "value" is what
its forecast lets it take from co-consumers or from decay, never a net gain.

Symbols. Position j counts well-mixed stocks down a chain from an external
feed; each stock is fed by the by-product of the consumers of the one above.
a is the feed's autocorrelation, e the mean fraction of a stock taken per
step, r0 the fraction of the remainder carried over, c0 = r0 (1 - e).
"Exploiters" are consumers who set their effort one step ahead from a
forecast of their own stock; k is the number of past values of that stock
they hold (a window), g their aggregate activity (g = 1 is what a sole owner
would choose, g = 1/theta, about 2, is where competing consumers stop). A
"reader" is a lone consumer of negligible size further down whose memory is
k' symbols (window) or m recursively updated numbers. n95 is the least
window that captures 95 per cent of what the reader's whole own record can
forecast. Status words: **proved**, **computed** (exact evaluation of the
linear model over the stated range), **from simulation** (the nonlinear,
mass-conserving model with non-negative stocks and efforts, value by matched
removal out of sample), **argued**.

## The plain answer

**For memories that are windows it is a sequence. For memory as such it is
at most a single step.**

- Exploiters confined to a window of k symbols of their own stock write a
  pattern one lag beyond their window (proved). Four or more positions
  below them a reader needs about k + 1 to k + 2 symbols, for every k from
  1 to 8, and the part beyond the exploiters' own k carries 15 to 45 per
  cent of the forecastable variance (computed, 36 parameter sets; from
  simulation for k = 1 to 4, six sets, three amplitudes, two kinds of
  reader). The controls with matched uptake slope and with full
  information leave a reader needing one or two symbols. So the reviewer's
  lead (P25) is real, and within this class each step in the exploiters'
  window leaves a further step below.
- The sequence belongs to the window, not to the amount remembered.
  Exploiters who keep **two numbers recursively** are full-information
  forecasters at position 1 (proved). Below exploiters who keep one or two
  numbers recursively a reader needs 1 to 3 symbols: no more than below
  one-symbol window exploiters, no more for two numbers than for one, and within
  one symbol of what the full-information control leaves in five of six
  parameter sets (from simulation; computed in the linear model where its
  iteration converged). For the reviewer's own cases, k = 1 and 2, a
  reader keeping three numbers recursively captures 95 per cent in 143 of
  144 cases. X20's lesson applies to the writers and, for short windows,
  to the readers.
- Forecasting is not what does it. Consumers who forecast nothing but
  respond to last step's stock with a hand-set coefficient leave the same
  demand as one-symbol exploiters (proved to be the same stage; computed
  and simulated). What creates the demand is a response through a finite
  window of lags applied after a delay.

Relation to the two precedents. The minority game's result (agents of
memory m leave structure at m + 1; KL13) and the archive's assigned rule
(record length k writes lag k + 1; X11) have the same form and, here, the
same cause: a population restricted to a window of a public record and
acting on it one step later. X11's rule is **reproduced exactly at the
exploiters' own position and derived, not assigned**; several positions
down it holds approximately (k + 1 to k + 2). Like X20 it does not survive
letting the population hold its memory in another form.

## Result

Against the pre-registered expectations E0 to E6. Reference set: a = 0.5,
e = 0.3, r0 = 0.9 (the reviewer's). "36 sets" is the full pre-registered
grid a in {0, 0.5, 0.9} x e in {0.1, 0.3, 0.5, 0.7} x r0 in {0.5, 0.9, 0.99}.

### E0. Reproduction of the reviewer's two tables: holds

- Linear (`check_00a`, own frequency-domain code): 14 typed-in rows of R3
  part (c) and all 12 rows of part (e) agree to 0.0005 in every share and
  1e-4 in relative variance. Two differences, neither in a share. The
  information held at deep positions is not reproducible to better than
  0.3 nats (6.40 against the reviewer's 6.10 at position 8): it is the
  logarithm of a residual of order 1e-6 of the variance. And the reviewer's
  printed "pole modulus" is that of the first complex pair, not the
  largest (0.827, not 0.688, for k = 2 at position 6).
- Nonlinear (`check_00b`, own vectorised simulator, different random
  numbers, weights fitted on one half and evaluated on the other): shares
  within 0.002; values by matched removal within 1 to 4 per cent, 7 per
  cent where the one-symbol value is near zero. Ratio of a four-symbol to
  a one-symbol reader's value at position 6: 3.43 (reviewer 3.40) below
  one-symbol exploiters, 16.6 and 24.3 (17.4 and 25.1) below two-symbol
  exploiters, 1.00 to 1.04 in the passive chain. A second seed moves the
  large ratios by up to 7 per cent.
- A caution on those ratios: the 17 and 25 are large because the
  one-symbol reader's value passes through zero there (the lag-one
  correlation changes sign down the chain). Shares and least windows are
  used below instead of that ratio.

### Self-consistency of the exploiters' weights (constraint 2)

Computed for 6,679 stages (`check_02`). The weights are a fixed point of
"regress the stock on its window in the chain where the crowd uses these
weights". One fixed point was found from every start in every stage.
**Plain adjustment does not always converge**: at g = 1 the adjustment
map's spectral radius is below 1 in 87 per cent of stages (all of k = 1;
77 to 98 per cent for k = 2 to 8) and at g = 1/theta in 49 per cent. Where
it is above 1 the fixed point exists and is reached only with damping. At
g = 1/theta, 49 chains with k >= 5 have no stable self-consistent state at
some position. In the simulation, ten undamped rounds diverge for k = 2
from position 3 (`check_00b`). The exploiters' reference mean needs more
damping still (theory section 5): with half-damping, effort ended at zero
throughout in 13 of 150 chains, all but one with even k; with damping of
0.15 in 16 of 342, and in 105 of 342 the last round still moved the weights
or the mean by more than 5 per cent at some position (mostly deep in the
chain and at g = 1/theta). Rows from such a position down are excluded
from every summary. The reviewer used damping without saying it was needed.

### Question 2. Reader at a fixed position, exploiters' window raised step by step: E2 fails

I expected a hump. **Computed** (`check_02`): the reader's need keeps
rising. Reference set with conversion noise of 2 per cent, reader at
position 6, own position constant-fraction; share of the own record's
forecast variance captured by k' symbols:

| Exploiters' k | k' = 1 | 2 | 4 | 6 | 8 | 12 | n95 | Part beyond k |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (passive) | 0.990 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 | 1 | |
| 1 | 0.573 | 0.897 | 0.994 | 0.998 | 0.999 | 1.000 | 3 | 0.43 |
| 2 | 0.089 | 0.535 | 0.928 | 0.995 | 0.995 | 1.000 | 5 | 0.47 |
| 3 | 0.686 | 0.710 | 0.928 | 0.972 | 0.992 | 0.998 | 5 | 0.27 |
| 4 | 0.437 | 0.605 | 0.637 | 0.950 | 0.954 | 0.991 | 6 | 0.36 |
| 6 | 0.580 | 0.656 | 0.709 | 0.721 | 0.962 | 0.964 | 8 | 0.28 |
| 8 | 0.653 | 0.705 | 0.727 | 0.764 | 0.773 | 0.968 | 10 | 0.23 |
| Full information | 0.959 | 0.999 | 1.000 | | | | 1 | |
| Fixed residual, no forecast | 0.966 | 1.000 | 1.000 | | | | 1 | |

(The last two rows are without noise.) The share jumps at k' = k + 2: a
reader holding what the exploiters hold gets 0.54 to 0.77 and one holding
two symbols more gets 0.93 or more.

Over the 36 sets at g = 1 with noise, reader at position 8, the median n95
is 1, 3, 4, 5, 6, 7, 8, 8, 9 for k = 0 to 8 (range at k = 4: 5 to 9; at
k = 8: 3 to 13), and the part beyond k has median 0.41, 0.34, 0.24, 0.26,
0.18, 0.21, 0.15, 0.16 for k = 1 to 8. Without noise, n95 exceeds k for
every k from 1 to 8 in 32 of 36 sets at position 8, 30 at position 6, 23
at position 4, 9 at position 3 and **0 at position 2**; n99 exceeds k for
every k in 36, 35, 34, 27 and 6. The value of the symbols beyond k does
not decline geometrically: at k = 8 it is still above a tenth of its
greatest in 23 of 36 sets at position 8. Where it fails: next to the feed.
At position 2 the part beyond k is 0.11, 0.04, 0.02, 0.01 (medians, k = 1
to 4) and one or two symbols suffice at the median. The effect builds over
several stages.

Why E2 failed (proved, theory 1f): I assumed a window forecaster
approaches a full-information one once k passes the feed's correlation
time. It approaches as |lambda|^k with lambda the larger root of
lambda^2 + c0 g lambda - a c0 g = 0, which is -0.959 at the reference set.
A window of the own stock is a poor container for what two recursive
numbers hold exactly.

At the competitive activity g = 1/theta the same holds with larger effect
where a stable state exists (median n95 at position 4: 4, 5.5, 8, 9, 11,
13 for k = 1 to 6), and from k = 5 an increasing number of chains have
none (9 of 36 at k = 5, 18 at k = 8, by position 8).

**From simulation**, two readers. (i) *Inside the crowd* (`sim_03`: every
position occupied by the crowd, the reader one of them; the reviewer's R4
setting). (ii) *Probe* (`sim_06`: the reader's own position
constant-fraction, fed by the by-product of the crowds above; the
reviewer's R3 setting, and the one the linear tables use). Least window,
among 1, 2, 3, 4, 5, 6, 8, 10, 12, giving 95 per cent of a twelve-symbol
reader's value by matched removal; median over the valid base sets of six,
sigma = 0.1:

| Chain | Inside, position 3 / 6 / 10 | Probe, position 3 / 6 / 8 | One-symbol share inside at 6 |
| --- | --- | --- | --- |
| Passive (C0) | 1 / 1 / 1 | 1 / 1 / 1 | 0.99 |
| Window exploiters k = 1, g = 1 | 3 / 4 / 4 | 3 / 3 / 2.5 | 0.49 |
| k = 2 | 5 / 5 / 5 | 3 / 4.5 / 4.5 | 0.24 |
| k = 3 | 7 / 8 / 8 | not run | 0.35 |
| k = 4 | 8 / 8 / 6 | 5 / 5 / 6 | 0.46 |
| C1, slope-matched, no forecast | 1 / 1 / 1 | not run | 0.96 |
| C1x, fixed residual | 1 / 1 / 1 | not run | 1.00 |
| C2, full information | 1.5 / 2 / 2.5 | 1.5 / 1.5 / 1.5 | 0.90 |
| C3, lagged responder 0.5 | 3 / 3 / 4 | not run | 0.77 |
| C3, lagged responder 1.0 | 3 / 4 / 4.5 | not run | 0.49 |

At sigma = 0.03 the inside reader's least window at positions 3 and 6 is
3, 3 (k = 1), 4, 5 (k = 2), 4.5, 5.5 (k = 3), 5.5, 8 (k = 4); at sigma =
0.3 it is 4, 4 / 4, 4 / 7, 7 / 8, 5. At the reference set below
four-symbol exploiters, position 6, sigma = 0.1, the value (assumption 11,
x 1e-4) of inside readers with 1, 2, 4, 8, 12 symbols is 22, 37, 55, 197,
213: the eight-symbol reader secures 3.6 times what the four-symbol reader
does. A second seed (sigma = 0.1) changes the twelve-symbol value by 1.8
per cent at the median (9 per cent at the 90th percentile) and leaves the
least window unchanged in 94 per cent of 931 chain-positions. Linear and
nonlinear shares agree to 0.01 where effort is never at zero.

### Question 3. Memory, or a window? E3 fails for readers; holds, decisively, for the exploiters

**Recursive readers, computed** (`check_04` part A; numerical optimum from
several starts, an upper bound on the least error; the optimiser returns
1.000000 on a case whose exact answer is one number). Reference set,
g = 1, reader at position 8, share captured by m numbers [by a window of m
symbols]:

| Exploiters' k | m = 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| 0 | 0.996 [0.984] | 1.000 | 1.000 | 1.000 |
| 1 | 0.845 [0.495] | 0.992 [0.908] | 0.996 | 0.999 |
| 2 | 0.511 [0.002] | 0.982 [0.888] | 0.982 | 0.999 |
| 3 | 0.850 [0.680] | 0.921 [0.726] | 0.982 | 0.993 |
| 4 | 0.678 [0.275] | 0.842 [0.605] | 0.916 | 0.982 [0.664] |
| 6 | 0.723 | 0.798 | 0.876 | 0.898 [0.651] |
| 8 | 0.741 | 0.744 | 0.841 | 0.886 [0.655] |

A recursive reader is far better than a window of the same size, and for
k = 1 to 3 three numbers capture 98 per cent: there the demand is for a
different kind of memory, as X20 warned. For k = 4 to 8 it is not closed:
four numbers capture 0.98, 0.90, 0.89. The pre-registered kill (m <= 3
captures 95 per cent everywhere) does not happen. Over the 36 sets (k = 1,
2, 4, 8; positions 4 and 8; 288 cases) three numbers capture at least 95
per cent in 73 per cent of cases: 72 of 72 for k = 1, 71 of 72 for k = 2,
78 and 11 per cent (positions 4 and 8) for k = 4, 72 and 28 per cent for
k = 8. Two numbers do so in 52 per cent; a window of three symbols in 23.
The cases that fail are listed in `out_04_recursive_reach.txt`.

**Reach, proved** (theory 1e; `check_04` part B is a test of the code): a
reader who sees the stock one position up needs its present value and the
k earlier values the exploiters used. With reach the memory needed equals
the exploiters' and never exceeds it. Computed (324 cases): a reach reader
with no memory leaves a median 3.9 per cent of the available forecast
variance uncaptured (up to 74) and does worse than a reader of the whole
own record in 51 per cent of cases; with one value fewer than the
exploiters hold it leaves 0.1 per cent at the median and up to 57. Reach
is worth having only together with the writers' memory.

**Recursive exploiters** (assumption 15, added after the pre-registration;
theory 1f and section 4; `check_05`, `sim_06`).

*Proved.* At position 1 the full-information forecast is a two-number
recursive filter of the own record, stable when c0 g (1 + a) < 1. The
stage it gives equals the full-information stage to 1e-15 in the five of
seven sets where the condition holds; in the other two no reader of the
own record recovers the feed with any memory.

*From simulation* (`sim_06`; sigma = 0.1; exploiters' filters fitted by
least squares in the running chain, as window weights are; probe reader).
Least window for 95 per cent, positions 1 to 8, median over six base sets:

| Above the probe | Least window by position | Range over sets at positions 4 to 8 |
| --- | --- | --- |
| Passive | 1 1 1 1 1 1 1 1 | 1 to 2 |
| Full information | 1 1.5 1.5 1.5 1.5 1.5 1.5 1.5 | 1 to 3 |
| Window, 1 symbol | 1 2 3 3 3 3 3 2.5 | 2 to 3 |
| Window, 2 symbols | 1 3 3 3.5 4 4.5 4.5 4.5 | 3 to 8 |
| Window, 4 symbols | 1 2 5 5 5.5 5 5.5 6 | 5 to 8 |
| Recursive, 1 number | 1 1.5 1.5 2 2.5 2 2 2 | 1 to 3 |
| Recursive, 2 poles | 1 1.5 1 1 2.5 2 2 2 | 1 to 3 |

Below recursive exploiters the probe needs 1 or 2 at the reference set
(1 below full information) and 3 in the set with a = 0.9, where
c0 (1 + a) >= 1 and full information leaves 1, and in the set with
e = 0.7; in both, one-symbol window exploiters also leave 3. It is within
one symbol of the full-information control in five of the six sets, never
exceeds what one-symbol window exploiters leave, and does not rise from
one number to two. At the 99 per cent level it is 2 to 5 at most
chain-positions and 6 or 8 at three.

*Computed* (`check_05` part B, linear, m = 1, 2, 3, seven sets). The
iteration for the self-consistent filter reached a state whose forecast is
within 0.02 of the variance the whole own record forecasts in 13 of 21
cases. In those the reader needs n95 = 1 or 2 in eleven and 3 to 4 in two
(the set where full information itself leaves 4). The other eight cases
did not converge and are not used. Where both exist the simulation and
the linear computation agree.

*A reader inside a recursive crowd* (`out_06a`): a lone window reader
among exploiters who keep one number needs 6 to 10 symbols to secure what a
twelve-symbol reader does. That measures how poorly a window holds what
the crowd holds; it is not a demand created downstream.

### Question 4. Forecasting, or uptake slope? Neither

- **Not the slope** (computed, 36 sets; from simulation, 6 sets):
  consumers with the exploiters' mean uptake and regression slope who
  respond to the stock they meet leave one symbol with 0.87 to 0.99 of
  the forecastable variance and n95 of 1 or 2 at every position, like the
  passive chain. Fixed-residual consumers: 0.97 to 1.00, n95 = 1.
- **Not forecasting as such.** Full-information forecasters leave n95 = 1
  at the median (computed; a few sets with large r0 or a reach 7).
  Recursive forecasters leave 1 (above). Lagged responders who forecast
  nothing, with coefficient 0.5, 0.75, 1.0, leave n95 = 3 at the median
  and one-symbol shares of 0.77, 0.46, 0.23 at position 8, against 3 and
  0.56 below one-symbol exploiters whose self-consistent coefficient is
  0.63 to 0.70 at the reference set (computed; from simulation the same).
  For k = 1 the two are the same stage (proved, theory 1d). E4 holds.
- A numerical response (effort proportional to a pool integrating uptake)
  leaves n95 = 1 or 2: a delay alone is not enough either. It has to be a
  response with a sharp cut-off in lag.

What limited-memory forecasting adds to the two controls the brief names
(C1, C2) is therefore real and large when the memory is a window, and it
is the window that adds it.

### Question 1. Memory chosen against a cost, positions solved in order

**Computed** (`check_01`; assumptions 11 and 12; heredity assumed;
relative valuation; window designs 0 to 6, positions 1 to 6, costs 1e-6 to
1e-3 per symbol, sigma = 0.1, nu = 0.02; 36 sets; cap raised to 12 at the
reference set). E1 fails: there is no plateau below the cap.

| Way of choosing, reference set, cost 1e-4 | Chosen window at positions 1 to 6 (cap 12) |
| --- | --- |
| Sole owner, g = 1 | 2, 3, 6, 7, 11, 12 |
| Lone designs in a crowd at g = 1 | 1, 6, 12, 12, 12, 12 (no equilibrium: each window is invaded by a longer one) |
| Passive chain | 2, 2, 1, 1, 1, 1 |
| Fixed-residual chain | 1, 1, 1, 1, 1, 1 |

At a cost of 1e-3, which is of the order of the whole forecastable
relative variance at position 1, the sole owner chooses 1 at every
position and lone designs 0. Over the 36 sets (cap 6) the mean chosen
window of a sole owner at positions 1 to 6 is 1.7, 3.1, 4.1, 4.4, 4.6, 4.4
at cost 1e-4 against 1.5 falling to 1.4 in the passive chain and 0.6 to
0.7 in the fixed-residual chain; it exceeds the passive chain's at
position 6 in 28 of 36 sets and the fixed-residual chain's in 33 (18 and
23 at cost 1e-3; 27 to 29 and 33 to 35 at the lower costs), and is at the
cap somewhere in 24 to 30 of 36 sets for costs up to 1e-4. Among lone
designs there is no equilibrium window in 33 to 36 of 36 sets at every
cost. So, for window designs, the memory worth holding does rise along the
chain and beats both controls, and nothing in the class stops it. That is
theory 1f again: no finite window is a best response to itself, because
two recursive numbers hold what no window does. With recursive designs
allowed the escalation has nowhere to go at position 1; below it this was
not computed.

### Question 5. What bounds it

- **Computed.** Relative variance grows per stage below exploiters: at
  the reference set by about 2.2 (k = 1), 2.2 falling to 1.4 down the
  chain (k = 2), about 1.7 (k = 3), against 1.52 for fixed-residual
  consumers and full information, and it falls in the passive chain.
- **From simulation** (six base sets, valid chains). Growth per stage
  between positions 4 and 5 has median 2.2, 1.7, 1.6, 1.8 for k = 1 to 4
  at sigma = 0.1 and 1.9, 1.3, 1.6, 1.5 at sigma = 0.3; between 9 and 10
  it is 1.4, 1.1, 1.6, 1.2 and 1.2, 1.1, 1.3, 1.2. What slows it is effort
  held at zero: at position 10 below one-symbol exploiters effort is at
  zero on 28 per cent of steps and the stock's coefficient of variation is
  1.1 (44 per cent and 1.7 at sigma = 0.3). Nothing diverges; mass
  conservation bounds the stock. E5 is half right: growth slows where
  effort starts to be held at zero and had not stopped by position 10.
  What does fail is the adjustment of the exploiters' own reference mean
  (theory section 5), and that is where the chain stops being followed.
- **Where the value peaks.** Per unit of mean stock a twelve-symbol
  reader's value below one-symbol exploiters at the reference set is 9.7,
  33, 84, 196, 436, 885, 1,550, 2,250, 2,740, 2,990 (x 1e-4) at positions
  1 to 10 for sigma = 0.1, still rising, and 91, 312, 690, 1,290, 1,980,
  2,460, 2,670, 2,690, 2,610, 2,480 for sigma = 0.3: it peaks at position
  8, where effort is at zero on 45 per cent of steps. Over the six sets at
  sigma = 0.3 the peak is at position 8, 9, 9.5, 10 (medians, k = 1 to 4); under
  competition it comes earlier in the chains that remain valid. The fraction of the stock's variance
  the own record forecasts peaks earlier (0.94 at position 4, 0.60 at
  position 10, k = 1, sigma = 0.1). In absolute terms the value falls from
  position 1, because mean supply falls by gamma = 0.41 per stage.
- **Exact information** (entropy differences; no Gaussian equivalent).
  Available about the next stock at the reference set, sigma = 0.1, below
  one-symbol exploiters: 0.48, 2.41, 2.81, 3.21, 3.60, 3.94, 4.19, 4.32,
  4.37, 4.39 nats at positions 1 to 10 (1.8 to 2.2 in the passive chain
  from position 2). Held by a reader's forecast (histogram mutual
  information, reads low by 0.03 nats at 1.2 nats): with 1, 4, 12 symbols
  at position 6, 0.29, 1.09, 1.17 nats below one-symbol exploiters and
  0.12, 0.31, 0.95 below four-symbol exploiters, against 1.42, 1.51, 1.52
  in the passive chain. Most of what is available is not held by any own-
  record reader; a reader with reach would hold it.

### Question 6. Sole owner and competition

Everything above is given at g = 1; at g = 1/theta: larger effects where a
state exists, no stable linear state for many chains with k >= 5, plain
adjustment converging in half of stages, and in simulation effort at zero
on 18 to 36 per cent of steps by positions 3 and 4 (reference set, k = 1,
sigma = 0.1) with deeper memory still valued (least window 3, 6, 8, 10 at
position 3 for k = 1 to 4, medians over valid chains). For chosen memory: at g = 1/theta shared information is worth
nothing (P22), so no window held by all is an equilibrium at positive
cost; the least window that no longer window invades is at the cap in 35
of 36 sets at costs up to 1e-4 and in 18 at 1e-3. The answer to question
1 survives competition in the same sense as at g = 1: within windows,
rising and unbounded.

## Ablation

Matched removal of the reader's forecast gives every value above. Removing
the exploiters' forecast at matched slope (C1) removes the effect. Removing
the limit on their information (C2) removes it. Removing the forecast and
keeping a one-lag response (C3) keeps it. Replacing the window by a
recursive memory of one or two numbers reduces it to 1 to 3 symbols and
stops it growing with the writers' memory.

## Deviations

1. Assumption 15, `check_05` and `sim_06` (recursive exploiters) were
   added after the pre-registration, when question 3's result for readers
   made the same question for writers unavoidable. C3 was pre-registered as
   my addition.
2. The second seed was run for sigma = 0.1 only (and in the reproduction).
3. Chosen memory (`check_01`) was computed for window candidates 0 to 6,
   positions 1 to 6, sigma = 0.1 and nu = 0.02 only; cap 12 at the
   reference set. No recursive designs.
4. The recursive-reader scan covers k in {1, 2, 4, 8}, positions 4 and 8,
   m in {2, 3} over the 36 sets, and the full grid only at the reference
   set. No recursive reader was run in the nonlinear simulation.
5. The nonlinear runs were made twice. The first (kept in
   `checks/v1_adjust_half/`) adjusted the reference mean with damping one
   half and failed in 13 of 150 chains; the second uses 14 rounds and
   damping 0.15, and reader windows 1, 2, 3, 4, 5, 6, 8, 10, 12. Weights
   are warm-started from the position above.
6. The linear scans use 8,192 or 4,096 frequencies. At position 8 without
   noise the "whole own record" forecast is at round-off in a few sets with
   r0 = 0.99 (shares printed as -0.00 or 1.04); figures at position 8 are
   quoted from the runs with noise, where this does not occur.
7. The probe reader of `sim_06` was added after its first run, which had
   only the reader inside the crowd (kept as `out_06a`).
8. Value in the tables is assumption 11's v and least windows; the
   reviewer's ratio of four symbols to one is given only in the
   reproduction, because it diverges where the one-symbol value crosses
   zero.

## Expectations that failed

- **E1** (chosen memory rises, then a plateau at no more than six): failed.
  It rises to whatever cap the window class is given.
- **E2** (a hump in the reader's need as the exploiters' window grows):
  failed. The need rises with k throughout 1 to 8.
- **E3** (two or three recursive numbers suffice for the reader
  everywhere): failed for k >= 4 (held for k = 1 and 2).
- **E5**: growth of relative variance slows but had not stopped by
  position 10.
- **E6**: the part about more memory under competition holds only as "the
  cap is reached more often"; there is no equilibrium to compare.
- E0 and E4 held.

## Candidate principle

A consumer that corrects its uptake from a finite window of a record, one
step after reading it, writes structure into that record one lag beyond
its window, and passes it down any chain fed by its by-product. Readers of
the by-product then need a window about as long as the writers' plus one or
two, and the need is created by the writers' window length whether or not
their correction is a forecast. Writers whose memory is a small recursive
state leave at most the first step, and no more for two numbers than for
one. So in this setting exploitation creates demand for longer windows,
and does not create a rising demand for memory.

## Attempted derivation

Theory note, section 1. Proved: the stage's transfer; the lag k + 1 at
the writers' own position (and checked to 1e-15, `check_07`); the exact count of hidden state below,
(k + 1)(J - 1) + 2; that only the response kernel matters downstream; that
reach needs exactly the writers' memory; that two recursive numbers are
full information at position 1 when c0 g (1 + a) < 1. Where it breaks:
there is no derivation of the size of the valued part several positions
down (the 15 to 45 per cent) or of why the reader's need is k + 2 and not
k + 1 there; those are computed. Nothing is derived for recursive
exploiters below position 1.

## Relation to what was already known

How each entry constrained the work, and what is restated.

- **I005 review, P25**: the starting point. Reproduced; extended from six
  parameter sets and k <= 3 to 36 sets and k <= 8, with recursive readers,
  reach, three controls and matched removal over six sets. Its caveat (not
  shown to be a sequence; not monotone) is resolved: the one-symbol share
  is not monotone in k, the least window is close to monotone.
- **X20, I003 3b, P21**: the grading from depletion existed only for window
  readers. Here it survives recursive readers for k >= 4 and fails for
  recursive writers. I003 3b's "k writes k + 1 in the residual" is the
  same algebra as theory 1b.
- **X11, K22**: reproduced as a derived rule at the writers' position; it
  was assigned there. The difference from X11: nothing places the lag, and
  the downstream need is k + 1 to k + 2 rather than exactly k + 1.
- **KL13, minority game.** Same form. Read for this iteration (tool
  summaries of preprints, not the originals): Manuca, Li, Riolo and Savit,
  "The structure of adaptive competition in minority games"
  (arXiv adap-org/9811005): below the critical memory the outcome carries
  no information for strategies of memory m and does when conditioned on
  m + 1; every agent has the same m; evolution of memory is left open.
  Challet and Zhang, "On the minority game: analytical and numerical
  studies" (arXiv cond-mat/9805084), section V: adding players of memory
  M + 1 to a population of memory M, the newcomers gain above one half
  while few and fall below it once they number about half the population.
  Johnson, Hui, Zheng and Hart (arXiv cond-mat/9903164; J. Phys. A 32,
  1999, from the DOI): in a mixed population the larger-memory agents can
  win more than half the time, which they cannot in a pure population, and
  the effect vanishes with a random history. So "a population of window
  memory m leaves something for m + 1" is known for that game; none of
  these, as summarised, follows it up a ladder, prices memory, or asks
  whether recursive memory removes it.
- **Bullwhip and supply chains.** Zhang, "Evolution of ARMA demand in
  supply chains" (Manufacturing and Service Operations Management 6(2),
  2004; tool summary of the note): with the best forecast from the whole
  demand history, an order-up-to stage turns ARMA demand into ARMA orders
  with the same autoregressive order, and the moving-average order does not
  grow from stage to stage. That is the full-information control (C2) in
  another setting, and it agrees with it. The I005 review's entries on Chen
  et al. 2000 (moving-average forecasts amplify variance) and on Giloni,
  Hurvich and Seshadri (invertibility and the value of sharing) cover the
  amplification and the value of reach. That a stage forecasting from a
  window of p observations puts structure at lag p in its orders is, I
  believe, implicit in that literature; I did not find it stated and did
  not read any of these in the original.
- **Memory and oscillation** (Burridge, Gao and Mao, "Does good memory help
  you win games?", arXiv 1505.02592, tool summary): in a two-urn sharing
  game longer payoff memory helps until it destabilises the population,
  after which shorter memory gains; coexistence, no escalation. Bears on
  question 5 (failure of adjustment for even windows) more than on the
  ladder.
- **P22, I003 Result 4**: used for the value formula and for the
  observation that at g = 1/theta no memory held by all is an equilibrium
  at positive cost.
- **KL08**: the passive baseline (C0). **K14, KL01, KL07, D015**: wording;
  no interior optimum of reinvestment is claimed. **X22**: the exclusion
  stays withdrawn. **X23**: valuation fixed as relative. **X19**: the
  linear growth of relative variance is not read as unbounded; the
  nonlinear runs bound it. **P24**: nothing here is a frontier in a
  population; no claim.
- **KL10, A9**: escalation of memory between predictors under heredity in
  a prescribed game. This iteration has no game between positions (no
  return path), so the writers gain nothing from what they write.

## Novelty

Restated: the stage algebra and its orders (linear systems); k writes
k + 1 (I003 3b, the minority game); full-information stages keep the
pattern (Zhang 2004 in kind; I005); reach (I005, Giloni et al.). New to
the ledgers, as far as the searches above went: (i) the reader's need
several positions down tracks the writers' window, k + 1 to k + 2, with a
valued part that does not shrink geometrically, over a scanned range and
in a nonlinear simulation with matched removal; (ii) the reason a window
never approaches full information within reach (the root lambda); (iii)
that two recursive numbers are full information and that recursive
writers leave no demand; (iv) that lagged responders who forecast nothing
are the same stage. Reading levels: all literature above is tool summaries
of preprints or publisher pages; nothing was read in the original.

## What it does not show

- Nothing about self-organisation: forecasters are supplied. Nothing about
  net gain: shares of a fixed supply.
- No return path, no space, one chain with identical positions.
- The writers do not benefit from what they write. Why a population would
  hold a window and not two recursive numbers is not addressed; if it
  would not, there is no mechanism here.
- Recursive writers: one number and two poles only; simulated at one
  amplitude and one seed; in the linear model the iteration converged in
  13 of 21 cases; nothing proved below position 1.
- Recursive readers: numerical optima (bounds), linear model only.
- Nonlinear results: six base sets, writers' windows up to 4, readers' up
  to 12 on a coarse set of candidates, two seeds at one amplitude only;
  between a quarter and two fifths of chains are cut short where the
  adjustment had not settled.
- Chosen memory rests on assumption 11 (relative valuation, quadratic cost
  of modulation, a cost per symbol) and on heredity.

## Where it stops

1. In simulation, at the first position where the adjustment of the
   exploiters' reference mean and weights has not settled: effort at zero
   throughout in 16 of 342 chains, and by the stricter test (last round
   still moving by more than 5 per cent) 105 of 342, mostly even windows,
   deep positions and g = 1/theta. The reason is derived (theory section
   5): for windows whose weights sum to a negative number the realised
   mean responds to the reference mean with slope below -1, and at
   s = -1 the linear state itself is lost. Rows below are excluded.
2. In the linear model at g = 1/theta with k >= 5: no stable
   self-consistent state in up to half the sets by position 8.
3. Recursive writers below position 1: simulated and partly computed, not
   derived.
4. Chosen memory: at the cap of the window class.
5. At the question that now matters: what form of memory a consumer would
   hold. The answer to leaf 3.2 in this setting turns on it.

## Suggested next question

Let the form of the writers' memory be chosen, not supplied: at equal
storage, does a window or a recursive state secure more for its holder?
If the recursive state wins, as two numbers reaching full information
suggests, by-products offer one step and no sequence, for the same reason
as depletion (X20). Two things would then be worth carrying into the
spatial model. A record laid down in the environment is a window by
construction (a trail has a length), where an internal state need not be;
and where c0 g (1 + a) >= 1 no memory of the own record recovers the
supply, so what limits a consumer there is what it can see, which is
reach. Both are pointers, not results.
