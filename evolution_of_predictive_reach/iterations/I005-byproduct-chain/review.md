---
id: I005
date: 2026-12-18
status: reviewed
---

# Review: does a chain of by-products supply a sequence of opportunities?

Written by a reviewer who did not build the work. Everything I computed is in
`review/` beside this file: a small library (`rlib.py`), seven scripts (`R0`
to `R6`) and their outputs (`out_R*.txt`). Numbers quoted below as mine come
from those outputs.

Symbols, as in the theory note. Position j counts stocks down the chain from
the external feed. The stock before harvest is u (deviation from its mean),
the feed has autocorrelation a, mean F and innovation variance sigma^2. e is
the fraction of a stock its consumers take per step, r0 the fraction of the
remainder carried over, c0 = r0 (1 - e). kappa is the fraction of uptake
released as by-product, e_eff = e/(1 - c0) the fraction of a stock's supply
eventually taken, gamma = kappa e_eff the mean flux passed per stage. g is
the strength with which consumers modulate harvest on a forecast (g = 0: a
constant fraction; g = 1: the residual is held fixed). mu is the turnover of
a conversion pool, nu the size of conversion noise. k is the number of past
values of its own stock a "window" reader holds; m the number of values a
"recursive" reader keeps; n the least m that gives the exact own-record
forecast. "Share" means share of the forecast variance obtainable from the
whole own record, which is the theorist's valued quantity (assumption 10).
"Lead" is how many steps ahead a consumer must commit.

## Summary of verdicts

| # | Result | Verdict | One-line reason |
| --- | --- | --- | --- |
| 1a | A window reader at position j needs exactly j + 1 symbols; 1 with no carry-over | **Stands**, restated linear-systems theory | Algebra right; my independent implementation reproduces every figure. Conditions: a > 0, carry-over at every stage, no noise, exact reading |
| 1b | A recursive reader needs j + 1 numbers exactly, but "two or three are nearly enough" | Exact part **stands**; "nearly enough" **does not stand as a statement about error**, and stands as a statement about value | At the theorist's own parameters, position 6, two numbers leave 4.3 times the full record's error; at higher carry-over or feed autocorrelation up to 12,588 times. In forecast variance two numbers capture at least 99.98 per cent in all 18 cases |
| 1c | A reader of the stock one position up needs no memory and beats unlimited memory | **Stands narrowed** | True by the model's own recursion (cannot fail). Below forecasters it needs sight of the forecasters' forecast, not only of stocks. In value at one-step lead the advantage in the baseline is 5 per cent at position 2 and 0.003 per cent at position 6 |
| 1d | With fresh noise at each stage the own record's information stops rising | **Stands** | Reproduced; plateau at 2.67, 1.57 and about 0.7 nats for noise of 0.5, 2 and 10 per cent |
| 2a | Relative variance falls as about j^(-1/2) | **Stands with three missing conditions** | Right for uptake exactly proportional to the stock, a feed with finite non-zero spectral density at zero frequency, and carry-over that does not shrink down the chain. With saturating uptake the fall is geometric (about 0.6 per stage in my case), the outcome the pre-registration lists against E2 |
| 2b | One symbol captures 95 to 98 per cent of the value at every position while information held rises | **Stands narrowed** | 95 to 98 is one parameter set; over 800 cases the range is 86 to 100 per cent, two symbols at least 97.8. The rise of information needs exact reading and no conversion noise. It fails for a feed with negative autocorrelation, and it fails below forecasters with limited memory |
| 2c | Value of the deepest symbol | **Stands** | Recomputed to six figures |
| 2d | Deeper memory matters at longer commitment leads | **Stands**; I extended it | At a twelve-step lead one symbol captures 19 to 20 per cent at positions 6 to 8 |
| 3a, 3b | A stage whose consumers forecast with g = 1 is a pure delay; order stops growing; relative variance grows by 1/e_eff^2 per stage | Algebra **stands**; the reading "forecasting removes the growth of order" **does not stand as worded** | It needs activity exactly g = 1, forecasters who know the whole chain's state, instantaneous conversion and no noise. Remove any one and the stage adds state again. Below position 1 the "forecast" equals the stock, so nothing in this result depends on forecasting: consumers with no forecast and no memory who take everything above a fixed residual reproduce it exactly |
| 3c, 3e | Growth confirmed in the nonlinear simulation; a one-symbol forecast worth fifteen times the baseline's at position 6 | **Stands** for that parameter set, with the same alternative explanation | 332 against 21.6 reproduced. The factor is the decay the fluctuation escapes; it is 1 when nothing decays (r0 = 1) |
| 3d | Below forecasters the stream may be non-invertible and no memory of the own record resolves it | **Stands**; known | This is the invertibility condition of the supply-chain literature on information sharing |
| 4a | Chain length | **Stands** as arithmetic of assumption 12; restated | |
| 4b | Greatest memory logarithmic in supply | **Stands narrowed** to an arithmetic consequence of two assumptions | It follows from valuing absolute variance (value proportional to F^2) against a fixed cost per symbol. One stock with no chain gives the same logarithm. If value tracks relative variance the greatest memory does not depend on supply |
| 4c | Greatest memory at an interior position | **Stands only at nu = 0** with the F^2 valuation | With conversion noise of 2 per cent the profile is a broad plateau and window lengths reach 30 |
| 4d | Flux-weighted median stays at 2 | **Cannot fail** for gamma < 1/2; false for gamma = 0.64 (it is 3), which the theory note says and the report's table does not | |
| Exclusion | "As a mechanism by which exploitation creates demand for finer forecasts, by-products are excluded" | **Does not stand** beyond one knife-edge case | With forecasters confined to k symbols of their own stock, a reader below them needs more symbols than they hold, and that memory carries value: by matched removal a four-symbol reader secures 3.4 times (k = 1) to 17 to 25 times (k = 2) what a one-symbol reader does at position 6, against 1.00 to 1.05 in the constant-fraction chain |

No algebraic error was found. Every number in the report that I traced
matches the committed outputs and my own implementation. The problems are
(i) the headline exclusion, which is produced by assumption 4; (ii) an
alternative explanation of Result 3 that the comparison with the baseline
does not rule out; (iii) conditions missing from Results 2 and 4; (iv)
several checks that cannot fail; and (v) the brief's constraint 5, which is
not met for the baseline results because the "nonlinear" baseline simulation
is the linear model.

## Reproduction

All five scripts in `checks/` were rerun (Python 3.13.18, one process).

| Script | Time | Outcome |
| --- | --- | --- |
| `check_Q1_memory.py` | 20 s | Output identical to `out_Q1_memory.txt` |
| `check_Q2_value.py` | 1 s | Identical |
| `check_Q3_upstream_forecasting.py` | under 1 s | Identical |
| `check_Q4_cost_profile.py` | 1 s | Identical |
| `sim_chain_nonlinear.py` | 17 s | Identical |

Independent recomputation (R0). I rebuilt the linear chain in the frequency
domain, sharing no code with `chain.py`, and recomputed: the order and last
partial autocorrelation at positions 1 to 6 (formula matched to six
figures); information held 0.723 rising to 5.210 nats; one-symbol shares
0.9470 to 0.9783; the closed form (2.1) to 1.4e-14 and the slope -0.514;
(2.2) to seven figures; the six-step-lead shares 0.862, 0.654, 0.494, 0.514;
the forecasting chain's 332.0 against 21.57 and 0.657 against 5.210 nats;
the growth factor 1.5211; and the memory profiles at F = 1e2 and 1e4. All
agree with the report.

Order (rule 1). `prereg.md` has exactly one commit, 6a40672 at 01:54:44,
seven minutes after the brief (01:47:39). The first check scripts were
committed at 01:59:42 (e94feac); the theory at 02:06:54 and the report at
02:08:13. The pre-registration was not edited afterwards. It says honestly
that the expectations came from algebra done before writing.

Expectations that failed. The report lists four (E1 on recursive memory, E2
on where the value sits, E3 on levelling off, E4's kappa e in place of
kappa e c0). Two more are not listed:

- E4 said the flux-weighted median "stays at the memory of position 1, which
  is at most 2". At gamma = 0.64 it is 3 and the mean reaches 3.5. The
  theory note records the numbers (4d); the report's list of failed
  expectations and its Result table do not.
- The pre-registration's "what would count against" names a geometric
  decline of relative variance as counting against E2. The theorist's checks
  could not show one, because every baseline case, including the "nonlinear"
  simulation, has uptake proportional to the stock. With saturating uptake
  the decline is geometric (R4 part A, R6).

Changes between pre-registration and theory not listed under Deviations:
assumption 12 was "mean uptake per consumer at least m0" and became "mean
supply at least m0" (this matters for Result 4, below); assumptions 14 and
15 were added.

Small record errors. Theory 1d quotes partial autocorrelations "below 0.11"
from a run with noise variance 1e-3 next to information figures from a run
with noise of 2 per cent, as if they were one case. Theory 3d calls the
simulated own-record information "exact"; it is a histogram estimate that the
theorist's own test shows reads low (1.552 against 1.614 nats at correlation
0.98). Only the available information is exact. In `check_Q3` part (b) the
order at g = 0.5 prints as 14 at every position, which is the cap of the
routine, so that script cannot say whether order grows at g = 0.5.

## Line-by-line check of the derivations

**(1.1), Result 1a. Correct.** Each constant-fraction stage multiplies its
supply by kappa e L / (1 - c0 L), with L the one-step lag, so (1 - c0 L)^j
(1 - a L) u^j is a delayed multiple of the feed's innovation. The
coefficient of L^(j+1) gives the last partial autocorrelation (-1)^j a c0^j.
The innovation is independent of the stock's past for any innovation law.
With unequal parameters the product of the (1 - c0_i L) replaces the power
and the order is still j + 1 (R1 part f: five random chains, orders 2 to 9
at positions 1 to 8). The same counting should hold for any passive stage
whose uptake is an invertible function of the stock (the reader can still
solve for the upstream stock from two successive values); I did not test
that beyond R4 part A.

**Result 1b. The exact statement is correct; the summary of the shortfall is
not general.** I reran the theorist's optimiser on a grid (R2). His figures
are reproduced (1.1350 and 1.0005 at position 4). At position 6 of the same
chain two numbers leave 4.33 times the full record's error and three leave
1.09 times. With carry-over c0 = 0.855 the ratios at position 6 are 1,353
and 17.8; with a = 0.9 as well, 12,588 and 361. So in terms of error, and
therefore of information held, a recursive memory of fixed size falls
behind without limit as position and carry-over grow. That supports the
pre-registered E1 more than the report concedes: unlike I003 (X20), the
grading here is real for recursive readers. What is true is that it carries
almost no value at one-step lead: two numbers capture at least 99.98 per
cent of the forecast variance in all 18 cases. The theory's sentence under
exclusion (a), "close to true in effect", should say "in value" and not
quote the 13.5 per cent as if it were typical.

**Result 1c. Correct, and it is the model's own recursion.** u^j_{t+1} = c0
u^j_t + kappa e u^(j-1)_t, so the check that finds zero residual tests the
code. Two things are missing. First, below forecasters the reader the
theorist used in `check_Q3` part (c) was also given the forecasters' own
forecast p^1, which is a state of the consumers and not a stock. Without it
(R3 part d) a reader of its own stock, stock 1 and the feed is left with
2.78, 0.07 and 0.00 times the innovation at e = 0.1, 0.3, 0.7; a reader of
the two stocks only with 51.3, 2.94 and 0.04 times. "The upstream reader's
error is zero in every case" holds only for a reader who can see what the
consumers above are doing. From position 3 down it does not matter, because
there the forecast equals the stock. Second, "worth more than unlimited
memory" is a statement about error. In the valued quantity, at one-step lead
in the baseline, the upstream reader's forecast variance exceeds the whole
own record's by 5 per cent at position 2 and 0.003 per cent at position 6
(theorist's own table, `out_Q2_value.txt` part d). Reach is worth much more
below forecasters (473 against 346) and at long leads.

**Result 2a, (2.1). Correct.** The identity sum_k C(k+j-1, j-1)^2 x^k =
(1 - x)^(-(2j-1)) sum_k C(j-1, k)^2 x^k and the central-term asymptote both
check. Three conditions are missing.

1. *Uptake proportional to the stock.* Linearising a passive stage about
   its means, slow relative fluctuations of its supply are passed to the
   next supply with gain G0 = [H' / (1 - r0 (1 - H'))] (mean supply / mean
   uptake), where H' is the slope of uptake against stock (my algebra). For
   proportional uptake G0 = 1 exactly, which is why only the averaging
   lowers relative variance and a power law results. For saturating uptake
   G0 < 1 and the fall is geometric: in a mass-conserving simulation with
   uptake Vm U/(Kh + U) the ratio between successive positions settles at
   0.58 to 0.59 against G0^2 = 0.62 (R6), and with a hidden two-state feed
   at coefficient of variation 0.6 it sits at 0.65 to 0.72 (R4 part A). For
   uptake that steepens with the stock G0 > 1 and relative variance grows
   down a chain of consumers that forecast nothing (1.24 per stage, R6).
2. *The feed's spectrum at zero frequency.* j identical stages pass a band
   of width proportional to j^(-1/2), so for a feed whose spectrum goes as
   frequency^alpha near zero the exponent is -(1 + alpha)/2 (my algebra). R1
   part (e), by exact lag-domain convolution: long-memory feeds with d =
   0.30 and 0.45 give -0.20 and -0.05 against a predicted -0.20 and -0.05; a
   differenced white feed gives -1.54 against -1.50; a hidden two-state
   signal plus noise is still at -0.41 between positions 40 and 80.
3. *Carry-over that does not shrink down the chain.* With c0_j = 0.8 x
   0.6^(j-1) relative variance levels off at 0.71 of its value at position 1
   (R1 part f).

**Result 2b. Correct for the case computed; the numbers are particular.**
Scan of a in {0, 0.2, 0.5, 0.8, 0.95}, e in {0.1 to 0.9}, r0 in {0.3 to
0.99}, positions 1 to 8 (R1 part a, 800 cases): the one-symbol share has
minimum 0.864, fifth percentile 0.889, median 0.976; 30 per cent of cases
are below 0.95 and 9 per cent below 0.90. The lowest values are at small
carry-over (c0 near 0.2), far down the chain. Two symbols capture at least
0.978 everywhere. So the general statement at one-step lead is "one symbol
at least 86 per cent, two at least 98". A pool raises the share (0.98 to
1.00 at mu = 0.1); conversion noise raises it (0.99 at 2 per cent); a
saturating nonlinear chain at large amplitude gives 0.987 to 0.996, and a
cubic reader gains at most 0.005 of the variance over a linear one (R4 part
A). It fails for a feed with negative autocorrelation: for differenced white
noise one symbol captures 0.21 at position 1, 0.59 at position 2 and 0.88
at position 4.

The other half, "information held rises from 0.72 to 5.21 nats", is the
logarithm of variance over innovation in a noise-free stock read exactly.
With the reader's own record read to 1 per cent of the stock's standard
deviation it is 3.49 nats at position 6 and 3.73 at position 8 in place of
5.21 and 7.12 (R1 part d); with conversion noise of 2 per cent it stops at
1.57 (the theorist's 1d). The direction survives finite reading precision;
the size does not.

**Result 2d. Correct.** I confirm 0.862, 0.654, 0.494, 0.514 at a six-step
lead and extend it (R1 part b). At a twelve-step lead, a = 0.5, c0 = 0.63:
one, two and four symbols capture 0.20, 0.48, 0.91 at position 6 and 0.19,
0.45, 0.83 at position 8. What was shown is this and no more: in the
constant-fraction chain, when commitment must be made L steps ahead, the
share one symbol captures falls with L, and at a given L the number of
symbols needed rises with position, at those positions deep enough that the
stock is still forecastable at all (the own record forecasts 0.02 of the
variance at position 1 and 0.91 at position 6 at L = 6). It was shown for
window readers of the own record at five parameter sets. It was not shown
that such memory is created by exploitation: it is the baseline's.

**Result 3a, (3.1). Correct given p = u.** For a stock whose supply is a
by-product and nu = 0, the chain's state gives the next stock exactly, so
the forecast is the stock and x = (1 - e)(1 - g) u. The recursion follows.
It is the model's own update; the check that finds a residual of 3e-11
tests the code.

**Result 3b. Correct, and its condition is g = 1 exactly.** The stage pole
is c0 (1 - g). It is zero only at g = 1. For 0 < g < 1 it is positive and
smaller than the baseline's; for 1 < g < 2 it is negative; at g = 2 it is
-c0, the baseline's size with the sign reversed. So the least number of
values a recursive reader needs is j + 1 for every g other than 1, exactly
as in the baseline (R3 part a: n = 3, 4, 5 at reader positions 2, 3, 4 for
g = 0, 0.5, 1.5 and 2, against 2, 2, 2 at g = 1; n is a numerical rank and
undercounts where a pole is near zero). I003 found that g = 1 is where a
sole owner stops and that competing consumers go to about g = 2. Between 1
and 2 the one-symbol share at the reader is not high: 0.13 at position 4
for g = 1.5, 0.65 and 0.48 at positions 2 and 3 for g = 2, in the linear
model. The theory states the pole for 0 < g < 1 and then answers question 3
with "it removes the growth of order" with no condition on g.

**Result 3d. Correct.** I reproduce 0.657 nats and the error ratios. The
content is the invertibility condition; see Novelty.

**Result 3e. Correct arithmetic.** 332.0 against 21.57. The growth factor
1/e_eff^2 is the ratio of two gains: the fluctuation is passed at kappa
because a fixed residual sends the whole fluctuation into the harvest before
any of it can decay, and the mean is passed at kappa e_eff because part of
the residual decays. With no decay (r0 = 1) e_eff = 1 and the factor is 1.

**Result 4b, (4.1). Correct algebra.** (2.2) times B F^2 at least c_m,
solved for j, gives (4.1).

## Built-in answers

Rule 7. The consumers' rule refers to a forecast; the report and the theory
say so at the top, and that this is a derivation about supplied predictors.
That is the right disclosure.

Is anything placed by hand that produces the result (X11)? Three things.

1. **Assumption 4 produces the exclusion.** Forecasters are given the whole
   chain's state. Below position 1 and without noise their forecast is then
   the stock itself, and with g = 1 the stage has no state left. "Forecasting
   erases the grading" is this assumption restated. The pre-registration did
   announce full information for D3, and the report lists "a crowd with
   limited memory was not derived" under what it does not show. But the
   headline exclusion rests on it, and Result 4 of the same report charges
   for every symbol of memory and finds that most consumers hold two. The
   two halves of the report make opposite assumptions about what knowing
   costs.
2. **The chain.** Position j has j stages above it because the by-product
   matrix is a strict line with no branching and no return. The lag
   structure follows from the dynamics, but the sequence of positions is
   prescribed, as KL08 says of the cross-feeding models.
3. **Assumptions 11 and 12 produce Result 4**, as the pre-registration
   says. See "Does the logarithm depend on the cost" below.

The payoff does not reward prediction by rule. Uptake is mass action and
whether a forecast pays is an output.

## Hidden assumptions

1. **Exact reading of the own record.** Not numbered. The 5.21 nats and the
   whole of Result 4's profile need it.
2. **Uptake proportional to the stock in the baseline.** Inside assumption
   3. The power law of 2a depends on it (above).
3. **A feed with positive autocorrelation and finite power at zero
   frequency.** Inside assumption 2.
4. **Forecasters know the whole chain's state** (assumption 4). How much
   rests on it: all of exclusion (c). How much rests on "whole chain" as
   against "one position up": nothing from position 3 down, since one
   position of reach already gives the next stock exactly; at position 2 the
   reader also needs the forecast of the consumers at position 1.
5. **Activity exactly g = 1.** Not stated as a condition of the answer to
   question 3.
6. **The consumers themselves hold no state** (assumption 5 as used in
   Result 3). The brief asked for a supply that has passed "through the
   first consumer's own dynamics". With instantaneous conversion the only
   state in a stage is the stock's carry-over, which is the one state that
   holding the residual fixed cancels. With a pool of turnover 0.4, g = 1
   and full information, order grows by one per stage again (n = 3, 4, 5, 6
   at reader positions 2, 3, 4, 6) and the own record's information rises
   from 1.39 to 4.76 nats, against 0.66 at every position without the pool
   (R3 part b). The theorist varied the pool for order in the baseline only.
7. **A fixed number of consumers at each position, whatever the supply.**
   The fraction taken, e, does not depend on F, and a lone reader's value
   grows as F^2. Under the heredity that Result 4 assumes, numbers would
   follow return until uptake per consumer fell to the viable level, and the
   stock would be pinned. The pre-registration's assumption 12 was written
   per consumer; the theory's is not.
8. **A lone reader** (assumption 15), stated. Its valued part is a share
   taken from co-consumers or from decay.

## Is "forecasting erases the grading" an artefact of giving forecasters the full state?

Yes. Three independent departures from the theorist's case each restore the
growth of state along the chain, and one of them reverses the conclusion
about value.

**Activity other than g = 1** (R3 part a): above.

**A conversion pool** (R3 part b): above.

**Forecasters with limited memory** (R3 part c, R4 part B). I gave the
consumers at every position above the reader a window of k symbols of their
own stock, with weights that are the regression of the stock on those
symbols in the running chain (I003's self-consistent equilibrium), and g =
1. A stage then has transfer [e + (1 - e) g L B(L)] / [1 - c0 L + c0 g L^2
B(L)], with B the weights' polynomial: a delayed negative feedback. Its
poles are complex (for k = 1 and 2, modulus 0.63 to 0.73 and period 3.5 to
6 steps at the theorist's parameters). In the linear model, at the theorist's parameters,
with the reader's own position constant-fraction as in his `check_Q3` part
(d):

| Above the reader | Reader at position | n | Share in 1 / 2 / 4 symbols | Held (nats) | Relative variance x 1e4 |
| --- | --- | --- | --- | --- | --- |
| Constant fraction (baseline) | 2, 4, 6 | 3, 5, 7 | 0.95 to 0.98 / 1.00 / 1.00 | 1.53, 3.33, 5.21 | 39.8, 27.3, 22.0 |
| Full information, g = 1 (theorist) | 2, 4, 6 | 2, 2, 2 | 0.96 / 1.00 / 1.00 | 0.66 | 88, 205, 473 |
| Window k = 1, g = 1 | 2, 4, 6, 8 | 4, 8, 10+, 10+ | 0.82, 0.67, 0.56, 0.50 / 0.94, 0.88, 0.89, 0.91 / 0.99, 0.98, 0.99, 0.99 | 1.51, 3.16, 4.96, 6.10 | 95, 320, 1255, 5436 |
| Window k = 2, g = 1 | 2, 4, 6, 8 | 5, 10, 12+, 12+ | 0.81, 0.40, 0.08, 0.00 / 0.90, 0.54, 0.51, 0.89 / 1.00, 0.91, 0.87, 0.93 | 0.99, 1.56, 2.36, 3.45 | 85, 158, 228, 338 |

(n for the baseline is the exact count from (1.1). For the other rows it is
a numerical rank, capped at 12 and undercounting deep in the chain.) For five other parameter sets
with k = 1 the one-symbol share at position 6 is 0.48 to 0.69 against 0.89
to 1.00 in the baseline. At a six-step lead, position 6, shares in 1 / 2 / 4
symbols are 0.05 / 0.21 / 0.63 below one-symbol forecasters against 0.51 /
0.80 / 0.98 in the baseline.

The mass-conserving nonlinear simulation agrees (R4 part B: the theorist's
effort rule with clipping at zero, conversion noise 2 per cent, forecasters
at every position including the reader's). The linear calculation and the
simulation give the same shares to three decimals (0.728 / 0.971 against
0.729 / 0.972 at position 1; 0.080 / 0.488 / 0.947 against 0.080 / 0.486 /
0.948 at position 6 for k = 2; R3 part e). Value by matched removal, the
theorist's own method, per unit of mean stock, at feed coefficient of
variation 0.035:

| Chain | Position | Reader with 1 symbol | 2 symbols | 4 symbols | Ratio 4 : 1 |
| --- | --- | --- | --- | --- | --- |
| Constant fraction | 1, 6 | 3.21e-4, 2.88e-4 | 3.32e-4, 2.88e-4 | 3.32e-4, 2.89e-4 | 1.04, 1.00 |
| Window k = 1, g = 1 | 1, 3, 6 | 6.4e-5, 3.0e-4, 3.1e-3 | 1.0e-4, 7.3e-4, 1.0e-2 | 1.1e-4, 7.9e-4, 1.1e-2 | 1.70, 2.62, 3.40 |
| Window k = 2, g = 1 | 1, 3, 6 | 5.6e-5, 1.3e-4, 1.3e-4 | 7.0e-5, 2.5e-4, 8.3e-4 | 9.3e-5, 5.6e-4, 2.3e-3 | 1.64, 4.40, 17.4 |

At feed coefficient of variation 0.115 the last ratio is 25.1, with effort
at zero on 1.3 per cent of steps. At g = 2 with k = 1 the ratio is 10 to
37, but there effort is at zero on up to 48 per cent of steps and the
first-order reading of value no longer applies.

So with forecasters of limited memory, the reverse of the report's headline
holds in this model: exploitation upstream creates, in the stream below,
structure that a reader with as much memory as the exploiters cannot use and
a reader with more can, and that structure carries value, where the
constant-fraction chain has none at one-step lead. Relative variance also
grows faster than under full information (about 2.2 per stage against 1.52
for k = 1).

Limits of my result, so that it is not over-read. One parameter set in the
simulation and six in the linear model. Window readers only: I did not
optimise recursive readers below limited forecasters, and X20's lesson
applies (a quasi-cycle is two numbers). The demand does not obviously
deepen without limit: below one-symbol forecasters four symbols capture 98
to 99 per cent at every position, and the dependence on the forecasters'
own k is not monotone (one-symbol share at position 6: 0.56, 0.08, 0.67 for
k = 1, 2, 3). With k = 2 and g = 2 the linear loop is unstable from the
third stage. Whether readers with deeper memory, once they are the crowd,
leave a further step for those below is not tested. This shows that the
exclusion is not earned; it does not show a ladder.

## Alternative explanations

1. **Result 3 is about how steeply uptake responds to the stock, not about
   forecasting.** Below position 1 the forecast is the stock, so a
   forecasting stage with activity g is the same linear stage as consumers
   who respond to the stock they meet with uptake slope e + (1 - e) g. I
   simulated consumers with no forecast and no memory who take everything
   above a fixed residual (a refuge), in a mass-conserving chain (R6):
   relative variance grows by 1.521 per stage at positions 1 to 4 (1/e_eff^2
   = 1.521) and the lag-1 correlation of the stock is 0.501 at positions 1
   to 5, the feed's own (it drifts up further down, where the residual
   starts to be emptied). That is Results 3a to 3c with nobody
   predicting anything. A forecast is needed only if consumers must commit
   before meeting the stock (assumption 14); the downstream consequences
   are those of the uptake slope. The comparison with KL08's baseline
   therefore does not isolate "exploitation of forecasts": it compares
   proportional uptake with steep uptake.
2. **The grading of Result 1 is a property of any cascade of stages that
   hold state**, as the theory says. Nothing in it is specific to
   by-products.
3. **The logarithm of Result 4** belongs to the valuation (below).

## Does the logarithm depend on the cost being per unit of memory and constant, and on assumptions 11 and 12?

It depends on them entirely (R5).

- With the theorist's valuation I reproduce his profiles exactly.
- If value tracks relative variance (the alternative the theory note names
  and does not derive), the deepest symbol's value at position j is
  proportional to (sigma/F)^2 a^2 [c0 (1 - c0)]^(2j), geometric in j and
  free of F (my algebra). The greatest memory is then 8, or 9 for a larger
  value coefficient, at every supply from 1e3 to 1e5: bounded. Under that
  valuation the pre-registered exclusion (b) holds.
- One stock with no chain, fed by an autoregressive signal plus white noise
  (the second-order description of a hidden two-state signal), under the
  theorist's valuation: memory sustained is 4, 5, 7, 9, 11, 12, 14 at F =
  1e0 to 1e6, one more symbol per factor 3.73 of supply. The logarithm
  needs no chain. It is what a value that grows as F^2 does against a fixed
  cost when successive symbols add geometrically less.
- With a cost per symbol proportional to the position's mean supply the
  greatest memory is 5, 5, 6, 6 at F = 1e2 to 1e5.
- With conversion noise of 2 per cent the window lengths are 2, 11, 18, 25,
  27, 30, 28, 30, 25, 25, 18, 10, 9 at F = 1e5: a plateau over positions 3
  to 10, not a tent, and (as the theory warns) window length no longer
  measures memory.

The tent of 4c rests on very small increments in a noise-free stock read
exactly. At F = 1e4 the seventh symbol "sustained" at position 6 adds about
three hundred-millionths of that reader's forecast variance (from (2.2)
and the theorist's table). No noise of any physical size leaves such
increments.

## Is "a by-product is a share of the old supply, not new supply" right?

In amount, yes, and it could not have come out otherwise: kappa < 1 with
mass balance bounds summed uptake by F e_eff / (1 - gamma). It is an
assumption, not a finding, and the simulation's "summed uptake over the
chain" is mass balance. Two qualifications.

- "Whatever is forecast" is not true of the theorist's own simulation: at
  g = 2 the supply at position 6 is 53 per cent higher and the fraction
  taken 0.98. The theory note says this and attributes it to a higher mean
  harvested fraction, that is, substrate taken before it decayed, which
  D015 allows. The report's sentence should carry the same qualification.
- Does it survive a conversion that upgrades or concentrates the resource?
  In free energy it must: KL07 bounds what a stage passes on by what it
  draws. But the model's value is not free energy. A lone reader's value
  goes as the square of the absolute stock, and Result 3 shows what a
  conversion that concentrates the supply in time does: the same mean
  arrives with a relative variance twenty times larger, and the forecast is
  worth fifteen times more. So "not new in amount, new in kind" is right,
  and the kind is what the value responds to. A conversion that
  concentrated the by-product in a smaller volume would raise absolute
  stock and act as a larger F in Result 4. None of this is a net gain; all
  of it changes shares.

## Measurement

The exact covariance calculations are sound and agree with my independent
implementation. Checks that cannot fail and should not be cited as evidence:

- `check_Q1` part (c): the upstream reader's zero residual is the model's
  recursion; with noise the residual equals the noise put in.
- `check_Q1` part (d) and `check_Q2` part (b), the control with no
  carry-over: the stage is then a pure gain, so order 1 and a variance ratio
  of exactly 1 are identities. They show the code is right, not that "the
  growth of order needs stages that hold state" could have failed.
- `check_Q3` part (a): (3.1) is the update rule with p = u.
- `sim_chain_nonlinear.py`, value by matched removal in the baseline
  ("within 0.7 per cent at all six positions"): with g = 0 the catch factor
  is constant and the forecast is the exact conditional mean, so the
  measured gain is Cov(forecast, stock) = Var(forecast) by definition. Only
  sampling error separates the two columns. At g = 1 the comparison is a
  first-order test of I003's formula, already tested there; it says nothing
  new about the chain. No lone reader is simulated in either case: the
  value is a covariance computed on the crowd's run.
- The flux-weighted median in `check_Q4` at gamma = 0.41: position 1 holds
  59 per cent of the flux, so the median is position 1's memory whatever
  the supply. The script's header says so; the report presents it as a
  finding. In general the median is the memory at position ceil(ln 2 / ln
  (1/gamma)).
- "Summed uptake over the chain / external feed": mass balance.

Constraint 5 of the brief (a mass-conserving nonlinear simulation for at
least one case of each main result). Mass action at fixed effort is a
constant fraction, which is linear; in the baseline rows of the simulation
effort is never clipped. So the baseline "nonlinear" simulation and
`check_Q1` part (e) are the linear model with other noise, and Results 1, 2
and 4 have no nonlinear case in the committed work. R4 part A and R6 supply
one for Results 1 and 2; Result 4 still has none.

The histogram estimator of own-record information reads low at high
correlation, as the report says. The exact available information (entropy
difference) is sound.

## Tuning

Set by hand: linearity, Gaussian noise, a first-order autoregressive feed,
one-step commitment, a strict chain, equal parameters, proportional uptake,
full-information forecasters, g = 1, instantaneous conversion in Result 3,
value as F^2 against a fixed unit cost. Moving them:

| Moved | Effect | Check |
| --- | --- | --- |
| Feed autocorrelation and carry-over | One-symbol share 0.86 to 1.00 | R1a |
| Commitment lead | Share falls with lead; deeper symbols carry value | R1b |
| Pool, conversion noise, reading error | Share rises; information held saturates | R1c, R1d |
| Feed not autoregressive | Exponent of 2a becomes -(1 + alpha)/2; negative autocorrelation breaks 2b at the top of the chain | R1e |
| Unequal parameters | Order unchanged; 2a levels off if carry-over shrinks | R1f |
| Uptake kinetics | 2a geometric for saturating uptake | R4A, R6 |
| Nonlinear reader | No gain worth the name in the passive chain | R4A |
| Activity g | Order grows again for every g other than 1 | R3a |
| Pool with forecasters | Order and held information grow again | R3b |
| Forecasters' memory | Exclusion reverses | R3c, R4B |
| Valuation and cost | Logarithm disappears or appears without a chain | R5 |

## Novelty

Reading levels. *Tool summary*: a fetch tool's model read the page and
answered my questions; I did not see the text. *Bibliographic record*: the
page gave only the citation. *Knowledge*: from the reviewer's knowledge, not
checked against the source. *Ledger*: as recorded in this repository.

| Result | Is it new? | Known under what name | Reading level |
| --- | --- | --- | --- |
| 1a, order grows by one per stage with state | **Restated**, as the report says | A cascade of first-order stages; linear reservoirs in series in hydrology; in time series, a product of first-order autoregressive filters | Knowledge. The theorist's source (a secondary page on linear reservoirs) was not reopened |
| 1b, minimal state dimension | **Restated**: realisation theory | Knowledge |
| 1c and 3d: a reader upstream needs no memory; a non-invertible stream that no memory of the own record resolves | **Known**, and worked out in detail, in the supply-chain literature on information sharing. Giloni, Hurvich and Seshadri (working paper, July 2009, "Forecasting and information sharing in supply chains under quasi-ARMA demand"): a stage's orders keep the autoregressive polynomial of the demand it faces, so the autoregressive order does not grow up the chain; whether a stage can recover the shocks from its own history is exactly invertibility; if not, sharing by the neighbouring stage has value, in some cases without bound; the results are carried stage by stage up a chain. Gaur, Giloni and Seshadri (2005, Management Science 51(6), 961-969) characterise three situations by the demand's parameters: inferring from orders suffices, sharing is needed, or neither helps | 2009 paper: tool summary of the whole working paper, with section and equation references (sections 2 to 6, Theorem 1, Proposition 2, eq. 34). 2005 paper: tool summary of the abstract on a bibliographic index; the abstract does not use the word invertibility |
| 2a, fluctuations damp and redden with position | **Known in substance**, as the report says. Kuparinen, Perälä, Martinez and Valdovinos (2019, Oikos 128(4), 608-620): in an allometric trophic network model of Lake Constance, noise added to the basal species' carrying capacity becomes smaller and more positively autocorrelated up the food web, whatever its colour. Thattai and van Oudenaarden: a cascade operating near saturation attenuates input noise, output fluctuations stay bounded as noisy stages are added, and there is an optimal length | Kuparinen: tool summary of the abstract on an institutional page; no analytic law in the abstract. Thattai and van Oudenaarden: tool summary of the abstract on PubMed Central; the page gave no bibliographic details and no body text (2002, Biophysical Journal, from knowledge) |
| 2a, that the law depends on the kinetics (geometric attenuation near saturation) | My R6. Consistent with the signalling result above, where attenuation is tied to operating near saturation | Same abstract; the link is my reading |
| 2a, the closed form and the j^(-1/2) law | Probably new as a formula in this setting, as the report says; it is the variance of noise through a negative-binomial kernel | Knowledge |
| 2b, information grows while the valued part does not | **New to the ledgers.** I found nothing that states it | Not searched beyond the sources in this table |
| 3a, a fixed residual sends the whole fluctuation into the harvest | Known in fisheries as constant escapement | Reed 1979 (Journal of Environmental Economics and Management 6(4), 350-363): bibliographic record only, no abstract on the page. The statement about harvest variability is from knowledge |
| 3b, relative fluctuations amplified stage by stage | The report says it "resembles" the bullwhip effect and did not search. It is **not the same thing**, and the difference matters. Chen, Drezner, Ryan and Simchi-Levi (2000, Management Science 46(3), 436-443): demand variability increases as one moves up a supply chain, with demand forecasting and lead times as causes; centralising demand information reduces the effect and does not remove it. Dejonckheere, Disney, Lambrecht and Towill (2003, European Journal of Operational Research 147(3), 567-590): by control engineering, variance amplification is guaranteed under order-up-to policies whatever the forecasting method. Sterman's beer game: orders oscillate with a period near 20 weeks, their amplitude grows from retailer to factory (more than doubling) and peaks lag at each step, attributed to delays and to ignoring the supply line. In all of these each stage forecasts from its own demand history and absolute variance is amplified. The theorist's full-information stage passes absolute fluctuations at gain exactly kappa and amplifies nothing; only the mean is taxed. The bullwhip literature is the prior art for what happens when assumption 4 is relaxed: my limited-memory forecasters (delayed feedback, complex poles, amplification beyond 1/e_eff^2, oscillation) are that literature's result in the programme's model | Chen et al.: tool summary of the abstract on a bibliographic index. Dejonckheere et al.: tool summary of the abstract on a university repository. Beer game: tool summary of the author's own page. None read in the original |
| 3, the comparison with KL08's baseline | New to the ledgers, with the alternative explanation above | |
| 4a, chain length from supply and efficiency | **Restated**: the energetic hypothesis. The report's account of Post, Pace and Hairston (2000, Nature 405, 1047-1049) is right: the abstract says food-chain length increases with ecosystem size, is not related to productivity, and that ecosystem size "and not resource availability" determines it; three hypotheses were compared (productivity, ecosystem size, productive space); a news release from the first author's university describes lakes from ponds to Lakes Erie and Ontario and nitrogen isotope ratios in fish. One addition: a later meta-analysis (Takimoto and Post 2013, Ecological Research 28, 675-681) found significant positive mean effects of both resource availability and ecosystem size, of similar strength, and none of disturbance. So "evidence against 4a as a description of real food chains" holds for those lakes and is too strong across studies | Post et al.: tool summary of the abstract on a bibliographic index, and of the news release. Takimoto and Post: tool summary of the abstract on the publisher's page |
| 4b to 4d | New to the ledgers; a consequence of the valuation, see above | |
| Cross-feeding models | KL08's description holds. Marsland, Cui, Goldford, Sanchez, Korolev and Mehta (2019, PLoS Computational Biology 15(2), e1006793): a fraction of imported energy leaks as by-products through a prescribed metabolic matrix; one resource supplied at constant flux; results are steady-state properties; the discussion leaves temporal dynamics to future work; consumers have fixed preferences and no memory | Tool summary of the full text through the discussion. Goldford et al. 2018 and the chain preprint the report cites were not reopened |
| My finding: forecasting from a lagged record gives each stage complex poles, and a chain of such stages gives a supply that needs more memory than the forecasters hold | **Known in kind**: the cobweb model, the beer game, bullwhip under forecasting. Its reading for leaf 3.2 (exploitation creating valued demand for deeper memory downstream) I have not seen stated | Knowledge, plus the sources in the row for 3b |

Plainly: 1a, 1b, 2a in substance, 3a, 3d, 4a restate known results. 1c and
3d have closer prior art than the report found, in operations research.
What is new to the programme is the separation of held from valued along a
passive cascade (2b, 2d) and the comparison with KL08. The report's own
Novelty section is candid; it should add the information-sharing
literature, correct "resembles the bullwhip effect", and add the
meta-analysis beside Post et al.

## Does the claim match the evidence

Standard claimed: explanation, within a stated model. Met for Results 1 and
2 as algebra with the conditions above. Met for Result 3 as algebra; not met
for its reading. Met for Result 4 as arithmetic from its assumptions.

Scope and status labels. "Supplied predictors" is stated throughout, and
heredity for Result 4. "Physics alone for results 1 to 3" is acceptable in
the sense that no heredity is assumed. The status words in the theory note
(proved, computed, from simulation, argued) are used accurately, with the
exception of "exactly" in 3d.

Headline statements stronger than what was shown.

1. "As a mechanism by which exploitation creates demand for finer
   forecasts, by-products are excluded in this setting." The setting is
   forecasters who know everything, at exactly g = 1, with consumers that
   hold no state. In the same model with forecasters of limited memory the
   opposite holds.
2. "Consumers who exploit a forecast remove it for everyone below them"
   (theory, section 5) and "forecasting erases the grading". Same
   conditions; and the same stage is produced by consumers who forecast
   nothing.
3. Candidate principle 3, "Exploitation enlarges the next opportunity; it
   does not refine it." The enlargement is a property of steep uptake with
   decay of the residual; the refinement is absent only under assumption 4.
4. Candidate principle 2, "information held grows with position and the
   valued part does not". Needs: one-step lead (stated), a feed with
   positive autocorrelation, exact reading and no conversion noise for the
   growth of information.
5. "One symbol captures 94.7 to 97.8 per cent ... at every position." One
   parameter set.
6. "Relative forecast variance falls as about j^(-1/2)." Proportional
   uptake, ordinary feed.
7. "One position of reach is worth more than unlimited memory." In error.
   In value at one-step lead in the baseline, by 5 per cent or less.
8. "Mean supply at position j is F gamma^(j-1) whatever is forecast." Not
   at g = 2 in the theorist's own simulation.
9. "The flux-weighted median stays at 2." For gamma below one half, by
   arithmetic.
10. The paragraph on P09 ("a different sign for the effect on others").
    Mean supply below is unchanged to first order, so nobody simple is made
    worse off in mean; that much is shown. But the lone reader's valued part
    at any position is still a share taken from its co-consumers or from
    decay, and the effect needs no forecaster upstream (alternative
    explanation 1). It should not be entered as an exception to P09.

D015 and KL07. Nothing is claimed as net gain. Fuel and load are named at
each position and the bound on summed uptake is stated. "Worth fifteen
times" and "enlarges the next opportunity" are statements about the
variance a forecast can cover with, at fixed mean supply; the report says
"per unit of supply" in most places and should in all.

## The exclusion: the narrowest accurate version

Earned:

> In a linear chain of well-mixed stocks with instantaneous, noise-free
> conversion, consumers who know the whole chain's state and hold their
> residual exactly fixed pass their supply's fluctuations on as a pure
> delay. Below such consumers the own record's order does not grow with
> position, and the pattern passed on is the external feed's. In the
> constant-fraction chain order grows by one per stage, and at one-step
> lead that growth carries almost no value (one symbol at least 86 per
> cent, two at least 98, of the own record's forecast variance over the
> range scanned).

Not earned: that exploitation of forecasts erases the grading (it is the
uptake slope, and only at g = 1 with stateless consumers); that by-products
are excluded as a way for exploitation to create demand for finer forecasts
(false for forecasters with one or two symbols of memory in both the linear
and the nonlinear model). Of the three pre-registered exclusion outcomes:
(a) is false in information and true in value at one-step lead; (b) is
false under the theorist's valuation and true under the alternative he
names; (c) is true only in the class above.

## Bearing on the root question

Taken with I003: a pattern in a supply is not destroyed by being exploited.
In a single stock it leaves the stock and enters the harvest (I003); a
by-product puts it back in front of the next consumer. What the next
consumer finds depends on what the exploiters knew. If they knew everything,
it finds the original pattern, larger relative to a smaller supply and no
harder to read. If they forecast from a short record of their own stock,
their delayed correction writes a new pattern into the stream, which their
own memory cannot read and a deeper one can, with a value the passive chain
does not offer. Passive filtering, by contrast, grades positions by hidden
state but leaves almost nothing of value beyond the last symbol or two
unless commitment is many steps ahead. So a sequence of opportunities
cannot come from depletion of one stock, and does not come from passive
filtering at short lead; it may come from by-products of consumers whose
memory is limited, which is the case the derivation assumed away. The most
important thing left undone is that case, done properly: limited and costly
memory at every position, recursive as well as window readers, the
exploiters' memory raised step by step to see whether each step leaves a
further one below, and the control of alternative explanation 1 (consumers
with the same uptake slope and no forecast) run beside it. Until then
leaf 3.2 has neither an exclusion nor a mechanism from this iteration. All
of it remains about supplied predictors and shares of a fixed supply.

## Reviewer's checks

All in `review/`; each script states at its head what could have come out
against the report or against my own claims.

| Script | Aim | Main output |
| --- | --- | --- |
| `R0_recompute.py` | Recompute the report's numbers by another method | All agree |
| `R1_baseline_scans.py` | Results 1d, 2a, 2b, 2d away from one parameter set: 800-case scan, lead, pool, noise, reading error, five other feeds, unequal parameters | One-symbol share 0.864 to 1.000; exponent -(1 + alpha)/2; information held depends on reading precision |
| `R2_recursive_scan.py` | Is "two or three numbers nearly suffice" general? (theorist's optimiser, 18 cases) | Error ratio up to 12,588 (m = 2) and 361 (m = 3); value share at least 0.9998 |
| `R3_forecasters.py` | Forecasters with other activity, a pool, limited memory; the upstream reader without the forecast; cross-check against R4 | State grows again in every case but the theorist's; table above |
| `R4_nonlinear.py` | Part A: passive chain, saturating uptake, hidden two-state feed, coefficient of variation 0.6, exact available information, cubic reader. Part B: the theorist's nonlinear chain with k-symbol forecasters, value by matched removal | A: one-symbol share 0.987 to 0.996, relative variance falls geometrically, available information 3.72 falling to 3.00 nats. B: table above |
| `R5_cost_scaling.py` | What Result 4 rests on | Bounded under relative valuation; logarithmic with no chain |
| `R6_uptake_kinetics.py` | Uptake kinetics and Result 2a; consumers with a refuge and no forecast and Result 3 | Proportional: slope -0.51. Saturating: ratio 0.59 per stage. Refuge: 1.521 per stage |

Checks of mine that could not fail, for the record: none of the above is an
identity, but R0 tests only that two implementations agree, and R5 part (f)
is arithmetic. R3 part (a) uses a numerical rank that undercounts near g =
1; the count for g other than 1 rests on the pole c0 (1 - g), not on the
rank.

## Required changes

1. Withdraw the exclusion as worded, in the report's "What is excluded",
   theory section 5 and candidate principle 3. Replace it with the narrow
   version above, and state the three conditions (g = 1, full information,
   stateless consumers) wherever "forecasting removes the growth of order"
   appears.
2. Add the control that separates forecasting from uptake slope: consumers
   with the same slope and no forecast. State that below position 1 the
   forecast is the stock.
3. Either derive the case of forecasters with limited memory or record it
   as open with the reviewer's result attached, marked as one reviewer's
   computation.
4. Result 2a: add the three conditions. Record under "expectations that
   failed" that the decline is geometric for saturating uptake.
5. Result 2b: give the scanned range in place of 95 to 98; say that the
   rise of information held needs exact reading and no conversion noise.
6. Result 1b: give the error ratios at position 6 and at higher carry-over;
   say "nearly sufficient in value", not in error.
7. Result 1c: say what the upstream reader must see below forecasters, and
   give its advantage in value.
8. Result 4: state that the logarithm is a consequence of the F^2 valuation
   against a fixed unit cost, that it appears with no chain and disappears
   if value tracks relative variance, and that 4c holds at nu = 0 only.
   Restore the per-consumer wording of assumption 12 or list the change as
   a deviation. Move the median to "arithmetic".
9. Stop citing the checks that cannot fail as evidence, and say that
   constraint 5 was not met for the baseline results.
10. Novelty: add the supply-chain literature on information sharing for 1c
    and 3d; correct the bullwhip entry; add Takimoto and Post 2013 beside
    Post et al. 2000.
11. Small corrections: the two unlisted failed expectations; "exactly" in
    3d; the mixed noise levels in 1d; "whatever is forecast"; the P09
    paragraph.

## Objections and resolution

| Objection | Severity | Resolution |
| --- | --- | --- |
| The headline exclusion is produced by assumption 4 and reverses for forecasters with limited memory (R3c, R4B) | Major | Open. Required changes 1 and 3 |
| Result 3 below position 1 does not depend on forecasting; consumers with a refuge and no forecast reproduce it (R6) | Major | Open. Required change 2 |
| "Forecasting removes the growth of order" needs g = 1 exactly and consumers without state (R3a, R3b) | Major | Open. Required change 1 |
| The j^(-1/2) law needs proportional uptake, an ordinary feed and carry-over that does not shrink (R1e, R1f, R4A, R6) | Moderate | Open. Required change 4 |
| The logarithm of Result 4 is a consequence of the valuation; interior position needs nu = 0; median is arithmetic (R5) | Moderate | Open. Required change 8 |
| "Two or three numbers nearly suffice" is one parameter set; in error the shortfall grows without limit (R2) | Moderate | Open. Required change 6 |
| "95 to 98 per cent" is one parameter set; information held needs exact reading (R1a, R1d) | Moderate | Open. Required change 5 |
| Several checks cannot fail; constraint 5 unmet for the baseline | Moderate | Open. Required change 9 |
| The upstream reader below forecasters was given the forecasters' forecast (R3d) | Minor | Open. Required change 7 |
| Prior art for 1c and 3d missed; bullwhip mischaracterised; Post et al. needs the meta-analysis beside it | Minor | Open. Required change 10 |
| Two failed expectations unlisted; assumption 12 reworded without a note; small record errors | Minor | Open. Required change 11 |
