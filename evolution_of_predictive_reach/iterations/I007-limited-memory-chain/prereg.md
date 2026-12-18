---
id: I007
date: 2026-12-18
question: Q3.2 (with Q3.1 and Q3.3)
scope: supplied predictors; heredity assumed where a cost-driven choice of memory is made (question 1, question 6)
standard: explanation
models: []
seeds: [20261218, 20261219]
status: preregistered
verdict: pending
---

# Pre-registration: do exploiters with limited memory create demand for more?

Committed before any script of this iteration was written or run. Honest
note on order: I have read the brief, the I005 review with its scripts
`R3_forecasters.py` and `R4_nonlinear.py` and their committed outputs, the
I005 theory note, the I003 theory note and assessment, and the ledger entries
the brief names. The expectations below come from that reading and from
algebra done while reading. Nothing has been computed. Each expectation that
fails will be listed in the report.

This is a derivation and a set of simulations about **supplied predictors**
(rule 7): the consumers' rule refers to a forecast. Nothing here bears on
self-organisation. One temperature (D015, KL01, KL07). Fuel at position 1 is
the external feed; fuel at position j > 1 is the by-product of position
j - 1; the load at each position is whatever its consumers maintain with the
fraction 1 - kappa of uptake they do not release. Summed uptake is bounded
by the external feed times a geometric series. Every "value" below is a
share of that fixed supply taken from co-consumers or from decay, never a
net gain.

The lead under test (P25) is treated as a claim to be broken.

## System

Notation follows the I005 theory note and review. Position j = 1, 2, ...
counts stocks down from the external feed. Capital letters are levels,
lower-case letters deviations from means, L the one-step lag.

Assumptions, numbered. Each result will name the ones it uses.

1. **A chain of well-mixed stocks in discrete steps.** Stock before harvest
   U^j_t, uptake H^j_t, retention r0:
   U^j_{t+1} = r0 (U^j_t - H^j_t) + F^j_{t+1}.
2. **An exogenous external feed.** F^1_{t+1} = 1 + a (F^1_t - 1) + eps,
   a >= 0, eps independent Gaussian with standard deviation sigma; clipped
   at zero in the nonlinear model.
3. **Mass-action uptake.** H = U (1 - exp(-E)) with total effort E >= 0.
   Mean effort Ebar = -ln(1 - e), so e is the mean fraction taken;
   c0 = r0 (1 - e); e_eff = e/(1 - c0); gamma = kappa e_eff.
4. **By-product with a one-step conversion delay.**
   F^{j+1}_{t+1} = kappa H^j_t + conversion noise of standard deviation
   nu times the mean flux (clipped at zero in the nonlinear model).
5. **No return path** from a position to any position above it.
6. **Exploiters with limited memory.** The consumers at a position hold the
   last k values of their own stock and commit effort one step ahead:
   E_t = max(0, Ebar + g p_t / Ubar), p_t = sum_{i=1..k} b_i (U_{t-i} - Ubar).
   To first order the residual is (1 - e)(u - g p) and the uptake deviation
   is h = e u + (1 - e) g p. g is the aggregate activity.
7. **Self-consistent weights.** b is the least-squares regression of the
   stock on its own last k values in the stationary running chain in which
   the crowd uses b. It is found, not assumed: see "Self-consistency" below.
8. **Activity.** Sole-owner activity g = 1 and competitive activity
   g = 1/theta(Ebar), theta = 1/Ebar - 1/(exp(Ebar) - 1) (I003 Result 4).
   g = 0.5 and 1.5 are used for mapping only.
9. **Three classes of reader of a stock's own record.** Window: the last
   k' values. Recursive: m numbers updated linearly from the own stock,
   z_t = A z_{t-1} + B u_t, forecast C z_t, parameters optimised. Reach: the
   present value of the own stock and of the stock one position up, with or
   without the upstream consumers' forecast, and with or without memory of
   the upstream stock.
10. **Value by matched removal for a lone reader.** A reader of negligible
    size modulates its own effort in proportion to its forecast q. Its
    valued part is the mean of (modulation x stock x catch factor
    phi(E) = (1 - exp(-E))/E) minus the same with the forecast replaced by a
    copy shifted by half the run (equal variance, activity and cost, no
    information). To first order this is
    phi(Ebar) [Cov(q, u) - theta g Cov(q, p)]. Reported per unit of mean
    stock at that position.
11. **A cost per unit of memory per step, c, charged in the same relative
    units** (relative valuation: a consumer's forecast gain and its memory
    cost both scale with its own uptake; the alternative of a fixed absolute
    cost against supply squared is X23's artefact and is reported only as a
    sensitivity). With a quadratic cost of modulation the net return of a
    design with memory k' in a crowd holding k is
    v(k'|k) - c k',  v = [Cov(q,u) - theta g Cov(q,p)]^2 / (Var(q) Ubar^2).
    **Heredity is assumed** wherever this is used (designs follow return).
12. **Chosen memory at a position.** A memory k such that, with the crowd
    holding k, no lone design with another memory does better. Positions
    are solved in order from the feed down (assumption 5). The sole-owner
    version: the k that maximises g (1 - g/2) Var(p)/Ubar^2 - c k at g = 1.
13. **The same e, r0, kappa at every position.**
14. **Commitment one step ahead.**

Three quantities kept apart: **available** (what the chain's whole state
holds about the next stock), **held** (by a reader of a stated class) and
**valued** (assumption 10).

## Controls, run beside every case

- **C0, passive chain.** Constant-fraction consumers (g = 0). The KL08
  baseline.
- **C1, slope-matched consumers who forecast nothing.** Consumers who
  respond to the stock they meet, with the same mean uptake and the same
  regression slope of uptake on the stock met as the exploiters
  (s = e + (1 - e) g Var(p)/Var(u)), and no memory. C1' is its extreme:
  everything above a fixed residual is taken (slope 1).
- **C2, exploiters with full information** at the same activity.
- **C3, lagged responders who forecast nothing (my addition, within
  question 4).** Consumers whose effort responds to the stock of one step
  earlier with a coefficient beta that is scanned and not derived from any
  forecast, and consumers whose effort is proportional to a pool that
  integrates their own uptake with turnover delta (a numerical response).
  For k = 1 an exploiter is physically a lagged responder whose coefficient
  happens to equal g times the lag-one autocorrelation. If the downstream
  demand for memory is the same in kind and size across beta, the lead is
  about delayed response, not about forecasting.

## The six questions, with what is measured

1. **Chosen memory along the chain** (assumptions 11, 12): the sequence of
   chosen memories for positions 1 to 8, against C0 and C1', for each cost.
2. **Reader at a fixed position, exploiters' memory raised one unit at a
   time**, k = 0 (passive), 1, ..., 8, and full information, at every
   position above the reader; the reader's own position constant-fraction
   (as in R3) and, for a subset, occupied by the same crowd (as in R4 B).
   Measured: the share of the own record's forecast variance captured by
   k' = 1..12 symbols; the least k' capturing 95 and 99 per cent; the value
   (relative forecast variance) of each further symbol; the least number of
   numbers an exact recursive reader needs.
3. **Window, recursive, reach.** The same for recursive readers with
   m = 1, 2, 3, 4 and for the reach readers of assumption 9.
4. **Forecasting or slope.** Every table carries C0, C1 (or C1'), C2, and
   the reference tables carry C3.
5. **What bounds it.** The chain followed to position 12 in the linear model
   and to position 10 in the nonlinear simulation at three feed amplitudes:
   relative variance, fraction of steps with effort at zero, shares and
   value by position.
6. **Sole owner and competition.** Everything at g = 1 and at g = 1/theta.

## Parameter ranges, fixed now

Linear model (frequency domain, exact for the linear model):
a in {0, 0.5, 0.9}; e in {0.1, 0.3, 0.5, 0.7}; r0 in {0.5, 0.9, 0.99};
kappa = 0.5 (it sets only the mean supply and the size of conversion noise
relative to the signal); nu in {0, 0.02}; g in {1, 1/theta(e)} (and 0.5,
1.5 for mapping at the reference set); exploiters' k in {0, 1, ..., 8} and
full information; reader positions J in {2, 3, 4, 6, 8}; chain to 12 for
question 5; reader windows 1 to 12, the "whole own record" being a window
of 200; recursive m in {1, 2, 3, 4}; cost c in {1e-6, 1e-5, 1e-4, 1e-3} at
sigma in {0.03, 0.1}. That is 36 base sets. The reference set is the
reviewer's: a = 0.5, e = 0.3, r0 = 0.9.

Nonlinear simulation (mass-conserving, stocks and efforts non-negative, no
linearisation): the reviewer's six base sets (a, e, r0) = (0.5, 0.3, 0.9),
(0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95),
(0.5, 0.5, 0.5); sigma in {0.03, 0.1, 0.3}; exploiters' k in {0, 1, 2, 3,
4}; g in {1, 1/theta}; nu = 0.02; 10 positions; 300,000 steps, the first
5,000 dropped; seeds 20261218 and 20261219. Controls C1, C1', C2, C3 at all
six base sets for sigma in {0.03, 0.1}.

A claim is reported with the fraction of these cases in which it holds, and
the cases where it fails are shown.

## Self-consistency (constraint 2)

For each case: the fixed point of b -> regression weights found from
several starting points (zero, the passive stock's weights, random); the
spectral radius of the Jacobian of that map at the fixed point, which says
whether plain adjustment (b replaced by the new regression each round)
converges or must be damped; whether the closed loop at the fixed point is
stable; whether more than one stable fixed point is found. In the nonlinear
simulation the weights are found by regression in the running chain, with
and without damping, and compared with the linear fixed point.

## Information in the nonlinear simulation (constraint 5)

Available information about the next stock is exact: the next stock is a
known function of the chain's state plus the conversion noise (or the feed's
innovation at position 1), so A = h(next stock) - h(noise), with h(next
stock) from a histogram tested on a Gaussian. Information held by a reader
is the mutual information between the reader's scalar forecast and the next
stock, from a two-dimensional histogram with a bias correction, tested on a
bivariate Gaussian of known correlation. No Gaussian-equivalent figure is
reported as information for the nonlinear model.

## Reproduction first

Before any new computation, my own code (frequency-domain linear model and
vectorised nonlinear simulation, written afresh; `rlib.py` is used only as
the thing to compare against) must reproduce the reviewer's table R3 part
(c) (shares, held information, relative variance, weights, for k = 1, 2, 3
at g = 1 and 2) and R4 part B (shares and value by matched removal at
sigma = 0.03 and 0.1). Differences are reported before anything is built on
them.

## Prediction

- **E0 (reproduction).** Both tables reproduce: linear to three decimals;
  simulation to within run-to-run scatter (a few per cent on value).
- **E1 (question 1).** Under relative valuation the chosen memory is 0 to 2
  at position 1, rises over the first few positions below exploiters with
  limited memory, and then stops rising: a plateau at no more than about
  six symbols for window designs. In the passive chain it is at most 2 at
  every position. Much of the rise is the growth of relative variance down
  the chain, which C1' also shows; the part special to limited memory is
  the shape of the structure, not its size.
- **E2 (question 2).** Non-monotone, a hump. The memory a window reader
  needs for 95 per cent is 1 below a passive chain, 3 or 4 below one-symbol
  exploiters, greatest for exploiters holding about 2 to 4 symbols, and
  falls back towards 1 or 2 as the exploiters' memory grows, because their
  forecast approaches the full-information one and the stage approaches a
  pure delay. The value of the reader's symbols beyond the exploiters' own
  k shrinks roughly geometrically in k (as a^(2k) at position 1, by I003
  3b). No rule "k writes k + 1" with undiminished value.
- **E3 (question 3).** A recursive reader with two or three numbers
  captures at least 95 per cent of the own record's forecast variance at
  every position and for every exploiters' memory in the range, in at
  least 90 per cent of cases. With reach and no noise, a reader who sees
  the stock one position up needs exactly the present value and the k
  earlier values the exploiters above used, at every position: the
  exploiters' memory, not more (this one is algebra and will be marked as
  such).
- **E4 (question 4).** C1 and C2 leave one symbol with at least 86 per cent
  (the passive range). C3 reproduces the lead: for k = 1 identically at the
  matching coefficient, and over a broad range of beta the ratio of a
  four-symbol to a one-symbol reader's value is of the same size as below
  forecasters. So what creates the demand is the delay in the response, not
  the forecast.
- **E5 (question 5).** Relative variance grows geometrically per stage
  below exploiters at g = 1 (a factor between 1/e_eff^2 and about 2.5) and
  stops growing in the nonlinear simulation where effort begins to be held
  at zero on a few per cent of steps (stock coefficient of variation of
  order 0.3 to 1). The chain does not go unstable: mass conservation bounds
  it. Value per unit of mean stock peaks near that position. Absolute
  value falls from position 1 or 2 because mean supply falls as gamma^j.
- **E6 (question 6).** At the competitive activity the linear loop has no
  stable self-consistent state from some position on for k >= 2 at the
  reference set (the reviewer's finding), and the nonlinear chain there is
  bounded by clipping. Where the linear state exists the answer to question
  1 has the same shape at both activities, with more memory chosen under
  competition because only the part the crowd lacks is valued.

## Ablation

Matched removal of the reader's forecast (assumption 10). Removal of the
exploiters' forecast at matched slope (C1). Removal of the limit on their
information (C2). Removal of the forecast with the delay kept (C3).

## What would count against

Against the lead as a **sequence** (each step in the exploiters' memory
leaves a further step of valued memory below), any one of:

1. At a fixed reader position the memory needed and its value do not keep
   rising with the exploiters' memory: a plateau, a hump or a geometric
   decline of the marginal value.
2. A recursive reader with a fixed small state (m <= 3) captures at least
   95 per cent everywhere, so that what is demanded is a different kind of
   memory and not more of it.
3. A control that forecasts nothing (C1, C1' or C3) leaves the same
   demand, in kind and in size.
4. In the nonlinear simulation, by matched removal, deeper memory is worth
   no more than in the passive chain (ratio of four symbols to one below
   about 1.1) once fluctuations are not small.

Against the lead even as a **single step**: outcome 3 with C1 (immediate
response), or outcome 4, or failure to reproduce the reviewer's tables.

For a sequence: for every exploiters' memory k from 1 to 8 the reader needs
more than k (in window symbols and in recursive numbers), the value of the
marginal symbol does not shrink geometrically, this holds in more than half
of the range, and none of C1, C2, C3 reproduces it.

Against my own expectations: E2 fails if needed memory rises monotonically
with k up to 8; E3 fails if m = 3 captures less than 95 per cent in more
than a tenth of cases; E4 fails if lagged responders with an arbitrary
coefficient leave a one-symbol share inside the passive range; E5 fails if
the nonlinear chain's relative variance keeps growing to position 10 at all
three amplitudes.

## Check on built-in answers

- The chain is a prescribed line with no branching and no return (as KL08's
  matrices are prescribed). The sequence of positions is put in; what is
  not put in is which lags carry structure at each position.
- The exploiters are supplied with a forecasting rule and a window; their
  weights are not supplied.
- e, r0, kappa, the feed's a and sigma, nu and the cost c are set by hand
  and scanned over the ranges above. g is set to two values derived in I003.
- The valuation (assumption 11) decides how chosen memory scales with
  supply (X23). It is fixed here as relative and the alternative is shown.
- Each script will state at its head what outcome would contradict the
  claim it tests. Identities (for example the reach result at nu = 0) will
  be marked as algebra and not counted as checks.
