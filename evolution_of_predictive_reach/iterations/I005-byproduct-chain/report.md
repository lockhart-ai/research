---
id: I005
date: 2026-12-18
question: Q3.1 (with Q3.2 and Q4.1)
scope: supplied predictors; physics alone for results 1 to 3; heredity assumed for result 4
standard: explanation
models: []
seeds: [0, 1, 5, 20261218, 20261219, "10j+m for the recursive-reader optimisation"]
status: run
verdict: pending
---

# Report: does a chain of by-products supply a sequence of opportunities?

**Revised after the independent review** (`review.md`, commit 0bf6691, with
the reviewer's scripts `review/R0` to `R6`). The review's verdicts are
accepted and its eleven required changes are applied. The headline of the
first version, that by-products are excluded as a way for exploitation to
create demand for finer forecasts, is **withdrawn**. Figures marked
"reviewer" are from the reviewer's scripts; four of them were rerun in my
own code and are marked so.

The derivation is in `theory/I005-byproduct-chain.md` (assumptions numbered
1 to 17 there). Scripts and outputs are in `checks/`. This is a derivation
about **supplied predictors**: the consumers' rule refers to a forecast, so
rule 7 is not met and nothing here bears on self-organisation.

Symbols. Position j counts stocks down the chain from the external feed. a
is the feed's autocorrelation, F its mean. e is the fraction of a stock its
consumers take per step, r0 the fraction of the remainder carried over, c0 =
r0 (1 - e). kappa is the fraction of uptake released as by-product. e_eff =
e/(1 - c0) is the fraction of a stock's supply eventually taken and gamma =
kappa e_eff the mean flux passed per stage. g is the strength with which
consumers modulate their harvest on a forecast (g = 0: a constant fraction,
the KL08 baseline; g = 1: the residual is held fixed). "Order" is the number
of past values of a stock beyond which nothing more can be learned from its
own record. "Share" is the share of the forecast variance obtainable from
the whole own record; forecast variance is the valued quantity.

## Result

| # | Question | Finding as it stands after review | Status | What it needs |
| --- | --- | --- | --- | --- |
| 1 | Memory needed at position j | **Window reader:** exactly j + 1 symbols in the constant-fraction chain. **Recursive reader:** j + 1 numbers for exactness; a fixed small memory is nearly sufficient **in value** (two numbers at least 99.98 per cent of forecast variance in 18 cases) and **not in error** (two numbers leave 4.3 times the full record's error at position 6, and of order a thousand times at higher carry-over). **Upstream reader:** no memory in the baseline; its advantage in value at one-step lead is 5 per cent at position 2 and 0.003 per cent at position 6 | Order proved, and restated linear-systems theory. Recursive figures computed (upper bounds). Upstream reader follows from the model's recursion | Feed autocorrelation a > 0, carry-over at every stage, no noise, exact reading |
| 2 | Value along the chain | Relative variance falls as about j^(-1/2). Over 800 cases one symbol captures 86 to 100 per cent of the own record's forecast variance (median 97.6) and two at least 97.8, while information held rises (0.72 to 5.21 nats at the default parameters). Deeper symbols carry value when commitment is several steps ahead | Power law proved for a white feed; shares computed | Power law: uptake exactly proportional to the stock, a feed with finite non-zero power at zero frequency, carry-over that does not shrink. With saturating uptake the fall is geometric (reviewer). Rise of information: exact reading and no conversion noise |
| 3 | Forecasting upstream against constant-fraction consumers | Consumers who know the whole chain's state and hold their residual exactly fixed pass fluctuations on as a pure delay: order stops growing and relative variance grows by 1/e_eff^2 per stage. **Consumers with the same uptake slope and no forecast do the same**, so this is not a result about forecasting | Algebra follows from the update rule; growth confirmed in the nonlinear simulation, including for the no-forecast control | Exactly g = 1, full information, instantaneous conversion by consumers that hold no state, no noise. Remove any one and the stage adds state again |
| 4 | Greatest memory at a cost per unit | Under the valuation assumed, greatest memory rises by one per factor 1/(kappa e c0) of supply and chain length by one per factor 1/gamma | Lower bound proved from the assumptions; heredity assumed | Value proportional to F^2 against a constant cost per symbol. The same logarithm appears for one stock with no chain and disappears if value tracks relative variance (reviewer). Interior position: no noise only. Median: arithmetic |

**What is excluded, and what is not.** The first version said: "As a
mechanism by which exploitation creates demand for finer forecasts,
by-products are excluded in this setting." That does not stand. It was
produced by giving the forecasters the whole chain's state, at exactly g =
1, with consumers that hold no state. What is earned is the review's narrow
version:

> In a linear chain of well-mixed stocks with instantaneous, noise-free
> conversion, consumers who know the whole chain's state and hold their
> residual exactly fixed pass their supply's fluctuations on as a pure
> delay. Below such consumers the own record's order does not grow with
> position, and the pattern passed on is the external feed's. In the
> constant-fraction chain order grows by one per stage, and at one-step
> lead that growth carries almost no value (one symbol at least 86 per
> cent, two at least 98, of the own record's forecast variance over the
> range scanned).

Of the pre-registered exclusion outcomes: (a) is false in information and
true in value at one-step lead; (b) is false under the F^2 valuation and
true if value tracks relative variance; (c) is true only in the class just
quoted. This iteration leaves leaf 3.2 with neither an exclusion nor a
mechanism.

**Open: forecasters with limited memory.** Not derived here; a separate
iteration (I007) takes it up. Attached, as **one reviewer's computation**
(linear model, six parameter sets; nonlinear simulation, one parameter set;
window readers only): with the consumers above the reader confined to k
symbols of their own stock at g = 1, a reader below them needs more symbols
than they hold, and that memory carries value. By matched removal in the
nonlinear simulation a four-symbol reader secures 3.4 times (k = 1) and 17
to 25 times (k = 2) what a one-symbol reader does at position 6, against
1.00 to 1.05 in the constant-fraction chain. The reviewer's own limits: no
recursive readers (X20 applies); four symbols capture 98 to 99 per cent
below one-symbol forecasters, so the demand does not obviously deepen; the
dependence on k is not monotone. It shows the exclusion is not earned; it
does not show a ladder.

**The brief's two direct questions.** A by-product is a share of the old
supply in amount, and that is an assumption (kappa < 1 with mass balance),
not a finding. It holds at a fixed mean harvested fraction, not "whatever is
forecast": at g = 2 the supply at position 6 was 53 per cent higher, through
substrate taken before it decayed. It is new in kind, and the kind is what
value responds to: the same mean arriving more concentrated in time is worth
more to a forecaster per unit of supply. Forecasting a by-product below
forecasters is predicting a predictor in content at position 2; without a
return path it is not KL10's escalation; whether the memory needed
downstream grows depends on the open case.

## Expectations that failed or were corrected

- **E1** said a recursive memory of fixed size is "not enough". The review
  shows this was closer to right than my first report conceded: in error the
  shortfall grows with position and carry-over. It is in value that a fixed
  memory is nearly sufficient.
- **E2** did not anticipate that at one-step lead most of the value is in
  the first one or two symbols.
- **E2, second failure (unlisted in the first version).** The
  pre-registration named a geometric decline of relative variance as
  counting against E2. For saturating uptake the decline is geometric, about
  0.6 per stage (reviewer, R6 and R4 part A). My checks could not have shown
  it, because every baseline case had uptake proportional to the stock.
- **E3** expected relative fluctuations to level off below one. They did not
  within six positions at g = 1, and at g = 2 the coefficient of variation
  reached 1.3.
- **E4** had kappa e where the derivation gives kappa e c0.
- **E4, second failure (unlisted in the first version).** It said the
  flux-weighted median stays at the memory of position 1, at most 2. At
  gamma = 0.64 the median is 3 and the mean reaches 3.5. Where the median
  did stay at 2 (gamma = 0.41) it could not have done otherwise.

## Ablation and controls

- **Same uptake slope, no forecast (added after review).** Consumers with no
  forecast and no memory who take whatever is above a fixed residual:
  relative variance grows by 1.53 to 1.55 per stage in my simulation with 2
  per cent conversion noise, and by 1.521 = 1/e_eff^2 without noise
  (reviewer, R6). Result 3 is reproduced with nobody predicting.
- **Constant-fraction chain against the g = 1 chain**, same seeds: order
  grows in the first and not the second; relative variance falls in the
  first and grows in the second. Given the control above this compares
  proportional uptake with steep uptake.
- **Conversion noise** of 2 per cent per stage: the own record's information
  stops rising along the chain at about 1.57 nats.
- **Commitment lead** of six steps: one symbol captures about half at
  positions 4 and 6.
- **Scan** of 800 parameter cases for the one- and two-symbol shares (added
  after review; reproduces the reviewer's range).
- **Recursive reader** at positions 5 and 6 and at higher carry-over (added
  after review).

Not controls. The rows with no carry-over (order 1, relative variance
constant) are identities and are no longer cited as showing that growth of
order needs state. The single stock with a feed of the same autocorrelation
function is an identity for a reader of its own record and was not run.

## Checks that could not fail, and constraint 5

Following the review, these are not cited as evidence: the upstream reader's
zero residual (`check_Q1` part c); the no-carry-over rows (`check_Q1` part d,
`check_Q2` part b); the stage recursion (`check_Q3` part a); value by matched
removal in the baseline of the simulation, which equals the formula by
definition; the flux-weighted median at gamma < 1/2; summed uptake over the
chain. Consequences for status: Result 1c and Result 3a are labelled as
following from the model's own recursion; the first version's sentence that
the simulation confirms the value formula along the baseline chain is
removed, and that formula now rests on I003's derivation for one stock,
untested here; the median is labelled arithmetic.

**Constraint 5 of the brief was not met for the baseline results.** Mass
action at fixed effort is a constant fraction, which is linear, so my
"nonlinear" baseline was the linear model with other noise. Results 1, 2 and
4 have no nonlinear case in my work. The reviewer's R4 part A (saturating
uptake, a hidden two-state feed at coefficient of variation 0.6, exact
available information, a cubic reader) supplies one for Results 1 and 2;
Result 4 has none. The constraint was met for Result 3.

## Deviations

- Assumptions 14 (one-step commitment) and 15 (the reader's own position is
  constant-fraction) were added after the pre-registration. Assumptions 16
  (exact reading) and 17 (a fixed number of consumers per position) were
  in use unnumbered and are now numbered.
- Assumption 12 was pre-registered as "mean uptake per consumer at least
  m0" and written in the first theory note as "mean supply at least m0".
  The per-consumer wording is restored; with assumption 17 the two coincide.
- A two-dimensional histogram replaced the promised nearest-neighbour
  estimator of information. It reads low at high correlation (1.552 against
  1.614 nats at 0.98) and is not exact; only the available information, by
  an entropy difference, is exact.
- Upstream forecasters were given full information only. This is the
  assumption that produced the withdrawn headline.
- The pool was varied for order in the baseline only.
- Result 4 is tabulated to F = 1e5 m0.
- In `check_Q3` part (b) the order at g = 0.5 printed as the cap of the
  routine; the output now says so. That script cannot say whether order
  grows at g = 0.5; the pole c0 (1 - g) says it does.
- Time spent was a little over the budget.

## Candidate principle

Stated without the model, for supplied predictors. Two remain; the third of
the first version is withdrawn.

1. A supply that has passed through n passive stages which each hold state
   needs n more remembered values to forecast exactly from its own record,
   and none if the reader can see one stage up. Memory along a cascade
   reconstructs hidden upstream state. (Restated linear-systems theory.)
2. Along a passive cascade with uptake proportional to the stock,
   information held grows with position and the valued part does not follow
   it at short lead: one or two remembered values capture nearly all the
   forecast variance. Conditions: commitment one step ahead, a feed without
   negative autocorrelation; the growth of information also needs exact
   reading and no conversion noise.
3. **Withdrawn:** "Exploitation enlarges the next opportunity; it does not
   refine it." The enlargement is a property of steep uptake with decay of
   the residual and needs no forecast; the absence of refinement holds only
   when the exploiters know everything.

## Attempted derivation

In the theory note. Part 1 is exact. Part 2's power law is exact for a white
feed and proportional uptake; the statement about value is computed. It
breaks for saturating uptake (geometric decline), for feeds with other
low-frequency spectra, and below forecasters with limited memory.

## Relation to what was already known

- **I003, P20 to P23, X19, X20.** Same stock, harvest rule and value
  factor. X20 is why Result 1 is stated three ways; here the hidden state
  really grows, and a fixed recursive memory falls behind in error though
  not in value. X19 is why the growth of relative fluctuations was taken to
  the nonlinear model. P22 (private information keeps its value) is why
  reach matters.
- **P09.** Not an exception. Below a stage of steep uptake the mean supply
  is unchanged to first order, so nobody simple is made worse off in mean.
  But a lone reader's valued part at any position is still a share taken
  from its co-consumers or from decay, the community's capture does not
  exceed what the feed offered, and the effect needs no forecaster upstream.
  The first version's phrase "a different sign for the effect on others" is
  withdrawn.
- **KL08, alert C17.** The baseline already contains the whole growth of
  order. Whether exploitation of forecasts adds valued structure beyond it
  is open (I007).
- **KL10, alert A9.** No escalation without a return path.
- **K01, K02.** The by-product stream is not plain Markov for a reader of
  its own record; the chain's joint state is.
- **KL01, KL07, D015.** Fuel and load named at each position; nothing is a
  net gain. "Worth fifteen times" means forecast variance per unit of
  supply, at a fixed mean supply.
- **K06, K34(c), K09, K10, K14.** Chain length is K34(c)'s cap in this
  setting. K14's warning applies throughout: the supply is fixed from
  outside.
- **I004.** The difference from a neutral null in Result 4 belongs to the
  valuation assumed, not to the chain.

## Novelty

Reading levels. *Tool summary*: a fetch tool's model read the page and
answered questions; the text itself was not seen. *Knowledge*: from the
author's knowledge, not checked against a source. *Reviewer's reading*: as
reported in `review.md`, with the level given there; not reopened by me.

| Part | New? | Known as | Reading level |
| --- | --- | --- | --- |
| 1a, order grows by one per stage with state | **Restated.** A cascade of first-order linear stages; n linear reservoirs in series in hydrology (Nash 1957) | Tool summary of a secondary page on linear reservoirs; Nash not read |
| 1b, minimal state dimension | **Restated**: realisation theory | Reviewer's knowledge |
| 1c and 3e: an upstream reader needs no memory; a non-invertible stream that no memory of the own record resolves | **Known**, worked out in the supply-chain literature on information sharing. Giloni, Hurvich and Seshadri (working paper, 2009): a stage's orders keep the autoregressive polynomial of the demand it faces; whether a stage can recover the shocks from its own history is invertibility; if not, sharing by the neighbouring stage has value; carried stage by stage up a chain. Gaur, Giloni and Seshadri (2005, Management Science): three situations, inferring from orders suffices, sharing is needed, or neither helps | Reviewer's reading: tool summary of the whole 2009 working paper; tool summary of the 2005 abstract |
| 2a, fluctuations damp and redden with position | **Known in substance.** Kuparinen, Perälä, Martinez and Valdovinos (2019, Oikos): in a simulated food web variability dampens and becomes more positively autocorrelated with trophic level. Thattai and van Oudenaarden (2002): cascades near saturation attenuate input noise and keep output noise bounded | Tool summaries of abstracts (mine and the reviewer's agree); bibliographic details of the second from knowledge |
| 2a, the law depends on uptake kinetics | Reviewer's R6; consistent with attenuation being tied to operation near saturation in the signalling result | Reviewer's reading |
| 2a, the closed form and the j^(-1/2) law | Probably new as a formula in this setting | Knowledge |
| 2b, information grows while the valued part does not | **New to the ledgers.** Nothing found that states it | Four searches of mine; the reviewer found nothing either |
| 3a, a fixed residual sends the whole fluctuation into the harvest | Known in fisheries as constant escapement | Tool summary of a preprint (arXiv:1812.11184) that says so of one example; Reed 1979 reached as a bibliographic record only (reviewer) |
| 3b, relative fluctuations amplified stage by stage | **Correction.** The first version said this "resembles" the bullwhip effect. It is not the same thing. In the bullwhip literature each stage forecasts from its own demand history and absolute variance is amplified (Chen, Drezner, Ryan and Simchi-Levi 2000; Dejonckheere, Disney, Lambrecht and Towill 2003; Sterman's beer game). The full-information stage here passes absolute fluctuations at gain exactly kappa and amplifies nothing; only the mean is taxed. The bullwhip literature is the prior art for what happens when assumption 4 is relaxed, that is, for the open case | Reviewer's reading: tool summaries of two abstracts and of an author's page |
| 3, the comparison with the KL08 baseline | New to the ledgers, with the alternative explanation (uptake slope) now attached | |
| 4a, chain length from supply and efficiency | **Restated**: the energetic hypothesis. Post, Pace and Hairston (2000, Nature): in lakes, chain length related to ecosystem size and not to productivity. Takimoto and Post (2013, Ecological Research), a meta-analysis: positive mean effects of both resource availability and ecosystem size, of similar strength. So the lakes study counts against 4a for those lakes, and "evidence against 4a" was too strong across studies | Post et al.: tool summary of the abstract (mine and the reviewer's). Takimoto and Post: reviewer's reading, tool summary of the abstract |
| 4b to 4d | New to the ledgers as arithmetic; a consequence of the valuation, not of the chain | |
| Cross-feeding models | KL08's description holds (Marsland et al. 2019: steady-state results, temporal dynamics left to future work). A preprint with a linear cross-feeding chain (Goyal and Tikhonov, arXiv:2403.18614) does not treat fluctuations or prediction | Reviewer's reading for Marsland et al.; tool summary for the preprint |
| The reviewer's finding on forecasters with limited memory | Known in kind: the cobweb model, the beer game, bullwhip under forecasting. Its reading for leaf 3.2 not seen stated | Reviewer's knowledge and readings |

Plainly: 1a, 1b, 2a in substance, 3a, 3e and 4a restate known results, and
1c and 3e have close prior art in operations research that my searches
missed. What is new to the programme is the separation of held from valued
along a passive cascade (2b, 2d), with its conditions. Nothing is claimed
new outside the ledgers.

## What it does not show

- Nothing about self-organisation: predictors are supplied.
- Nothing about whether exploitation of forecasts creates or removes demand
  for memory downstream. The case that decides it (forecasters with limited,
  costly memory) was assumed away and is open.
- Results 1 and 2 are for uptake proportional to the stock, exact reading
  and no noise unless stated; they have no nonlinear case of mine.
- Result 3 holds at g = 1 exactly, with full information and consumers that
  hold no state, and equally for consumers who forecast nothing.
- Result 4 is arithmetic from a valuation in F^2, a constant cost per
  symbol, a fixed number of consumers per position and a lone reader, with
  heredity assumed. It is not specific to chains.
- No cost of reach. A strict line with no return path and no branching.
- Free energy is not computed; uptake stands in for it.
- The recursive-reader figures are upper bounds on the least error.

## Suggested next question

The review's, adopted: limited and costly memory at every position,
recursive as well as window readers, the exploiters' memory raised step by
step to see whether each step leaves a further one below, with the
no-forecast control (same uptake slope) run beside it. This is I007.

## Response to review

I dispute none of the review's verdicts. Two caveats, with evidence, on how
its figures should be quoted; neither changes a verdict.

1. **The recursive-reader error ratios at high carry-over are not stable
   between runs.** They come from my optimiser, which finds local optima.
   At a = 0.5, c0 = 0.855, position 6 the review gives 1,353 (two numbers)
   and 17.8 (three); my rerun with other starting seeds gives 1,184 and 35.8
   (`checks/out_Q1_memory.txt`, part b2). At the default parameters both
   runs give 4.3290 and 1.0856. I quote ranges accordingly.
2. **All of these are upper bounds on the least error**, so "falls behind
   without limit" is supported by the trend of the best error found, not by
   a lower bound on what a fixed recursive memory can achieve. No such lower
   bound was computed by either of us. The exact statement (fewer than j + 1
   numbers cannot reproduce the full-record forecast) is proved and does not
   depend on this.
