---
id: I005
date: 2026-12-18
question: Q3.1 (with Q3.2 and Q4.1)
scope: supplied predictors; physics alone for questions 1 to 3; heredity assumed for question 4
standard: explanation
models: []
seeds: []
status: preregistered
verdict: pending
---

# Pre-registration: does a chain of by-products supply a sequence of opportunities?

Committed before any script of this iteration was written or run. Honest
note on order: the setting below and the expectations were reached by algebra
done in my head while reading the brief and I003; nothing was computed. The
expectations are therefore sketches that the checks can contradict, and the
report will list each one that failed.

This is a derivation about **supplied predictors** (rule 7): the consumers'
harvest rule refers to a forecast, so nothing here bears on self-organisation.
One temperature (D015, KL07). Fuel at position 1: the external feed. Fuel at
position j > 1: the by-product of position j - 1. Load at every position:
whatever the consumers there maintain with the fraction 1 - kappa of their
uptake that is not released as by-product. Total uptake summed over the chain
is bounded by the external feed times a geometric series; nothing is a net
gain.

## System

Notation follows I003 (`theory/I003-ceiling-with-feedback.md`), with a
superscript j = 1, 2, ..., J for position in the chain.

Assumptions, numbered. Each result will name the ones it uses.

1. **A chain of well-mixed stocks in discrete steps.** Stock j before
   harvest U^j_t, harvested fraction H^j_t / U^j_t, residual carried over
   with retention r0: U^j_{t+1} = r0 (U^j_t - H^j_t) + F^j_{t+1}. Lower-case
   letters are deviations from means.
2. **An exogenous external feed** at position 1: f^1 is first-order
   autoregressive with coefficient a >= 0 and Gaussian innovations of
   variance sigma^2, mean F. Nothing acts on it.
3. **Constant-fraction consumers (the KL08 baseline).** At each position the
   consumers take a fixed fraction e of the stock they meet (mass action at
   fixed effort Ebar, e = 1 - exp(-Ebar)). They hold nothing and forecast
   nothing. Then u^j_{t+1} = c0 u^j_t + f^j_{t+1} with c0 = r0 (1 - e).
4. **Forecasting consumers (I003's assumptions 3, 4 and 6).** Effort is
   modulated in proportion to a forecast uhat of the stock made one step
   ahead; to first order the residual is (1 - e)(u - g uhat) and the uptake
   deviation is h = e u + (1 - e) g uhat, with g >= 0 the aggregate activity.
   g = 0 is assumption 3.
5. **Conversion, instantaneous.** A fraction kappa < 1 of uptake is released
   as by-product in the step it is taken and arrives in the next stock one
   step later: F^{j+1}_{t+1} = kappa H^j_t. The rest is the load.
6. **Conversion through a pool** with turnover mu in (0, 1]: uptake enters a
   pool B, B_{t+1} = (1 - mu) B_t + H_t, and F^{j+1}_{t+1} = kappa mu B_{t+1}.
   mu = 1 is assumption 5.
7. **Conversion noise (optional).** Independent Gaussian noise of relative
   size nu added to each by-product stream. nu = 0 unless stated.
8. **No return path.** Nothing flows from position j + 1 back to position j.
9. **Three classes of reader at position j.** (W_k) the last k values of its
   own stock's record and nothing else. (M_m) a linear recursive memory of m
   numbers updated from its own stock's record. (U_l) the present values of
   its own stock and of the l stocks immediately upstream, with no memory:
   this is reach, not memory.
10. **Value as in I003 Result 4.** The valued part of a reader's uptake per
    unit of its own modulation is phi(Ebar) [Var(own forecast) - theta g
    Var(crowd's forecast)], established by matched removal (the forecast
    replaced by an independent copy of equal variance, activity and cost).
    First order in fluctuations.
11. **A cost per unit of memory** c_m per step and a convex cost of
    modulation, as I003's assumption 7; a memory unit is "sustained" at
    position j if the value it adds there is at least c_m. This takes
    numbers or designs to follow return, so it is **heredity assumed**.
12. **A least viable uptake** m0 per consumer per step: a position is
    occupied only if mean uptake per consumer there is at least m0.
    Heredity assumed.
13. **Same parameters at every position** (e, r0, kappa, mu) unless stated.

Variations required by the brief (constraint 2): assumption 5 against 6;
carry-over r0 > 0 against r0 = 0; nu = 0 against nu > 0; g = 0 against g = 1
upstream.

## Observation

- Subsystem and environment: a consumer (reader) at position j; everything
  else, including the other consumers at j.
- Future to be predicted: the stock the reader will meet at the next step,
  U^j_{t+1}.
- Three quantities kept apart, as in I003: **available** A_j = I(next stock
  at j; whole chain's past); **held** by a reader of a stated class;
  **valued** as in assumption 10.
- "Memory needed" is reported three ways, for the three classes of
  assumption 9, and both as the least memory that gives everything a reader
  of that class can get and as the gain from each further unit.
- Estimators: exact covariances (Lyapunov solves) in the linear Gaussian
  model. In the nonlinear model, information by an entropy difference where
  the conditional law is known exactly, and a nearest-neighbour estimator
  tested on a Gaussian case with a known answer before use.

## What will be derived

D1. The transfer function from the external innovation to stock j, its
    order, and the memory each class of reader needs (question 1).
D2. The predictable variance at position j relative to the squared mean
    supply there, and in absolute units (question 2).
D3. The same two objects when the consumers at positions upstream forecast
    (g > 0, full information), against g = 0 (question 3).
D4. The profile over positions of the greatest memory sustained at cost
    c_m, the chain length, and their dependence on F, kappa, e and c_m
    (question 4).

## Prediction

E1 (question 1). In the baseline (assumptions 1, 2, 3, 5, 13; r0 > 0; nu =
0) stock j is an autoregression of order exactly j + 1 in the external
innovation. So a finite-window reader needs j + 1 symbols and a recursive
reader needs about j numbers: unlike I003, a recursive memory of fixed size
is **not** enough, because the hidden upstream state really has dimension
that grows with j. A reader who sees the stock one position up needs no
memory at all at any position. With r0 = 0 and instantaneous conversion the
order is 1 at every position (the control with no added state). A pool adds
one to the order per stage. With conversion noise the order of the exact
model still grows but I expect the gain from deeper symbols to tend to a
limit, so effective memory saturates (conjecture).

E2 (question 2). In the baseline, per unit of squared mean supply the
predictable variance falls along the chain slowly, as a power of j (about
j^(-1/2) once the cascade's averaging time exceeds the feed's correlation
time); in absolute units it falls geometrically, as gamma^(2j) with gamma =
kappa e / (1 - c0) < 1 the mean flux passed per stage. The value of the
deepest symbol (the (j + 1)th) falls faster than the squared supply, about
as (kappa e c0)^(2j).

E3 (question 3). Forecasting upstream changes both, in the direction
opposite to "more demand for memory". With full-information consumers at
g = 1 a stage adds no pole: it passes its supply's pattern on with a delay,
so the order downstream stops growing. The pattern is passed at gain kappa
while the mean is passed at gamma < kappa, so in the linear model relative
fluctuations grow by 1/e_eff per stage, e_eff = e/(1 - c0). I do **not**
expect that growth to continue in the mass-conserving nonlinear model (X19);
I expect relative fluctuations to level off below order one. So: against the
KL08 baseline, forecasting upstream should lower the memory needed
downstream and raise the value of a forecast there.

E4 (question 4). Greatest memory sustained anywhere, K_max, grows as the
logarithm of supply over cost, K_max ~ ln(F^2 / c_m) / (2 ln(1/(kappa e)))
plus a constant; chain length J ~ ln(F/m0)/ln(1/gamma). The greatest memory
sits at an interior position, near j = K_max - 1, at a fixed fraction of the
chain's length. The median consumer (weighting positions by flux) stays at
the memory of position 1, which is at most 2; the flux-weighted mean stays
within a fraction of a unit of it.

## Ablation and controls (each could come out the other way)

- Constant-fraction chain against forecasting chain (question 3).
- r0 = 0 with instantaneous conversion: no state added per stage. If memory
  still grew there, E1's reading (memory reconstructs hidden upstream state)
  would be wrong.
- A single stock fed by a stream with the same autocorrelation function as
  stream j. For a reader confined to its own record this control is an
  identity and cannot fail; I will say so and not count it as a check. For
  the upstream reader it can fail and should: there is nothing upstream to
  read.
- Recursive memory of size m < j at position j, optimised numerically. If a
  small fixed m recovers everything at every j, E1 fails for recursive
  memory and the chain has one step in I003's sense.
- Matched removal of the forecast in the nonlinear simulation, for value.

## What would count against, and what would exclude by-products

By-products are **excluded as a source of a sequence of opportunities** if
any of these holds:

(a) the memory a recursive reader needs does not grow with position (the
    fate of depletion, X20);
(b) the value added by the further memory at position j falls with j faster
    than the order grows for every supply, so that the greatest memory
    sustained anywhere stays bounded as external supply grows;
(c) everything that grows along the chain grows equally or more in the
    constant-fraction baseline, so that exploitation of forecasts
    contributes nothing to the sequence, or removes it. In that case the
    sequence, if any, belongs to passive filtering through a cascade and the
    claim "exploitation creates demand for prediction" does not beat KL08.

I expect (a) to be false, (b) to be false but only logarithmically, and (c)
to be largely true. If so the honest headline is narrow: a by-product chain
grades opportunities by memory through passive filtering, not through
anyone's forecasting; forecasting removes the grading.

Also against: E2's power law failing (for example geometric decline of
relative predictable variance); relative fluctuations in E3 continuing to
grow in the nonlinear model (which would be new supply of pattern, and I
would then have to find what bounds it); K_max in E4 scaling as a power of
supply.

## Check on built-in answers

- The harvest rule of assumption 4 refers to a forecast. Supplied
  predictors; rule 7 is not met.
- Chosen without regard to prediction: carry-over, mass-action uptake,
  first-order pool turnover, a fixed yield. Chosen by hand: equal parameters
  along the chain (13), the Gaussian autoregressive feed (2), one-step
  transit (5). Each result will say which of these it needs.
- Assumptions 11 and 12 put in a selection criterion by hand; question 4 is
  therefore a statement about what would be sustained if designs followed
  return, not about what arises.
