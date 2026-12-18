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

The derivation is in `theory/I005-byproduct-chain.md` (assumptions numbered
1 to 15 there). Scripts and outputs are in `checks/`. This is a derivation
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
own record.

## Result

Against the four pre-registered expectations (E1 to E4 in `prereg.md`).

| # | Question | Finding | Status | Control it was tested against | Script |
| --- | --- | --- | --- | --- | --- |
| 1 | Memory needed at position j | **Window reader:** exactly j + 1 symbols in the baseline chain. **Recursive reader:** j + 1 numbers for exactness, but at position 4 two numbers come within 13.5 per cent of the full record's error and three within 0.05 per cent (closer at positions 2 and 3). **Upstream reader:** none at any position; the present value of the stock one position up gives the next stock exactly. | Order proved; recursive shortfall computed for one parameter set; upstream proved | No carry-over and instantaneous conversion: order 1 at every position. Pool only: j. Both: 2j. Fresh noise at each stage: information from the own record stops rising at about 1.57 nats | `check_Q1_memory.py` |
| 2 | Value along the chain | Per squared mean supply, forecast variance falls as about j^(-1/2); in absolute units by a further gamma^2 per stage. One symbol captures 94.7 to 97.8 per cent of the own record's forecast variance at every position, while information held rises from 0.72 to 5.21 nats. With a six-step lead one symbol captures about half at positions 4 and 6 | Power law proved for a white feed; shares computed | No carry-over: relative variance constant along the chain. Nonlinear simulation: value by matched removal within 0.7 per cent of the formula | `check_Q2_value.py`, `sim_chain_nonlinear.py` |
| 3 | Forecasting upstream against constant-fraction consumers | It removes the growth of order and of held information (0.657 nats at every position against 1.53 rising to 5.21), and raises relative variance by 1/e_eff^2 per stage where the baseline's falls, so the value of a forecast per unit of supply rises down the chain (fifteen times the baseline at position 6 for a one-symbol reader) | Stage recursion proved; growth confirmed in the nonlinear simulation to a coefficient of variation of 0.15; exact information from simulation | The constant-fraction chain, run with the same seeds | `check_Q3_upstream_forecasting.py`, `sim_chain_nonlinear.py` |
| 4 | Greatest memory at a cost per unit | Chain length rises by one per factor 1/gamma of supply. Greatest memory rises by one per factor 1/(kappa e c0): logarithmically. It sits at an interior position at one-step lead, within the last three at a six-step lead. The flux-weighted median stays at 2 and the mean rises from 2.00 to 2.68 and levels while the greatest goes from 2 to 8 | Lower bound proved, equality in 11 of 12 computed cases. Heredity assumed | A second parameter set; a six-step lead | `check_Q4_cost_profile.py` |

Expectations that failed or were corrected.

- **E1** said a recursive memory of fixed size is "not enough". Exactly, it
  is not; in effect it nearly is. The claim that memory needed grows with
  position is true of order and weak as a statement about error.
- **E2** did not anticipate that at one-step lead nearly all the value is in
  the first symbol at every position. The growth of memory along the chain
  is a growth of information held, not of the valued part.
- **E3** expected relative fluctuations to level off below one in the
  nonlinear model. They did not level off within six positions at g = 1, and
  at g = 2 the coefficient of variation reached 1.3, with effort at zero in
  66 per cent of steps.
- **E4** had kappa e where the derivation gives kappa e c0.

**Answers to the brief's two direct questions.** A by-product is a share of
the old supply, not new supply: mean supply at position j is F gamma^(j-1)
whatever is forecast; forecasting at g = 1 raised the fraction taken from
0.8108 to at most 0.8146. It is new only in kind. Forecasting a by-product
below forecasters is predicting a predictor in content (the stream is the
upstream consumers' forecast plus a fraction e of their surprise) but not in
consequence: nothing flows back, and the memory needed downstream does not
grow. It is not KL10's escalation.

**What is excluded.** Of the three exclusion outcomes pre-registered, (c)
holds: everything that grows in order along the chain grows in the
constant-fraction baseline and is removed by forecasting. As a mechanism by
which exploitation creates demand for finer forecasts, by-products are
excluded in this setting. What remains is narrower: passive filtering grades
positions by memory without anyone placing the grading, with much
information and little value at short lead; and exploitation upstream makes
a forecast worth more downstream without making it harder.

## Ablation

- **Carry-over removed, conversion instantaneous.** Order 1 at every
  position and relative variance constant. The growth of order needs stages
  that hold state.
- **Constant-fraction chain against forecasting chain**, same seeds: above.
- **Single stock with a feed of the same autocorrelation function.** For a
  reader of its own record this is an identity and was not run: it cannot
  fail. For the upstream reader the comparison is not empty and comes out as
  expected by construction (nothing upstream to read), so it is not counted
  as a check either.
- **Matched removal of the forecast** in the nonlinear simulation: the
  valued part agrees with I003's formula within 0.7 per cent in the baseline
  and 3 per cent at g = 1; at g = 2 the formula is low by a factor of 3 to
  7, because effort is clipped at zero (I003's review found the same).
- **Conversion noise** of 2 per cent per stage: the own record's information
  saturates along the chain and relative variance reaches a floor.

## Deviations

- The pre-registration promised a nearest-neighbour estimator of
  information. A two-dimensional histogram estimator was used instead, tested
  on Gaussian pairs first (0.143 against 0.144 nats, 0.820 against 0.830,
  1.552 against 1.614 at correlations 0.5, 0.9, 0.98: it reads low at high
  correlation). Information from windows longer than one symbol was not
  estimated in the nonlinear model.
- Upstream forecasters were given full information only (class F of I003).
- The pool was varied for order only.
- Result 4 is tabulated to F = 1e5 m0; above that, rounding error times F^2
  exceeds the cost.
- The simulated partial autocorrelation at position 4, lag 5 is 2.9 nominal
  standard errors from theory (0.0834 against 0.0788); the nominal error
  ignores the series' strong autocorrelation.
- Time spent was a little over the budget.

## Candidate principle

Stated without the model, in three parts, all for supplied predictors.

1. A supply that has passed through n stages which each hold state needs n
   more remembered values to forecast from its own record than the original
   supply did, and none if the reader can see one stage up. Memory along a
   cascade reconstructs hidden upstream state; reach replaces it.
2. Along such a cascade information held grows with position and the valued
   part does not: passive stages smooth the supply, a smooth supply is
   forecast almost as well by its last value, and the remainder is many nats
   and little variance. The value of deeper memory returns only when
   commitment has to be made several steps ahead.
3. Consumers who exploit a forecast pass their supply's pattern on whole
   while passing on only a fraction of its mean. Below them a forecast is
   worth more per unit of supply and needs no more memory. Exploitation
   enlarges the next opportunity; it does not refine it.

## Attempted derivation

Given in the theory note. Part 1 is linear systems theory and is exact. Part
2's power law is exact for a white feed; the statement about value is
computed, not derived in closed form. Part 3 is exact in the linear model
for full-information forecasters and holds in the nonlinear simulation as
far as it was run. It breaks where upstream consumers hold less than the
whole chain's state (not derived) and at large amplitude (no bound on the
growth of relative fluctuations other than the chain's length).

## Relation to what was already known

How each entry named in the brief constrained the work.

- **I003, P20 to P23, X19, X20.** Same stock, harvest rule and value factor.
  X20's lesson is why Result 1 is stated three ways; here, unlike I003, the
  hidden state really grows, but a small recursive memory is still nearly
  enough. X19 is why the growth of relative fluctuations was taken to the
  nonlinear model before being reported; it survived there, so it is stated
  as growth through six positions and not as growth without limit. P22
  (private information keeps its value) is why reach matters: position in
  the chain is a source of information the crowd below lacks.
- **P09.** Every earlier case of exploitation raising the value of
  prediction lowered what simpler predictors could get. Here upstream
  forecasting raises the value of a forecast downstream without lowering the
  mean supply of anyone below (it raises it by under half a per cent). The
  community's capture still does not exceed what the feed offered. This is a
  different sign for the effect on others, inside the same fixed budget.
- **KL08, alert C17.** The baseline. It already contains the whole growth of
  order. The claim "exploitation creates demand for prediction" does not beat
  it in memory; it beats it in value per unit of supply.
- **KL10, alert A9.** No escalation without a return path.
- **K01, K02.** The by-product stream is not plain Markov for a reader of its
  own record, which is why memory pays at all; the chain's joint state is
  plain Markov, which is why a reader with reach needs none.
- **KL01, KL07, D015.** Fuel and load named at each position; nothing is a
  net gain; uptake summed over the chain is bounded by the feed.
- **K06, K34(c), K09, K10, K14.** Chain length is K34(c)'s cap in this
  setting. The reinvestment law was not used; Result 4's criterion (value at
  least cost) is its static form. K14's warning applies throughout: the
  supply is fixed from outside, so nothing here is evidence of prediction
  paying for itself.
- **I004.** Result 4e says how the prediction differs from a neutral null,
  from the brief alone.

## Novelty

Reading levels. *Tool summary*: a fetch tool's model read the page and
answered questions; the text itself was not seen. *Knowledge*: from the
author's knowledge, not checked against a source. *Ledger*: as recorded in
this repository.

| Part | New? | Known as | Reading level |
| --- | --- | --- | --- |
| 1a, order grows by one per stage with state | **Restated.** A cascade of first-order linear stages has a transfer function of that order. In hydrology n linear reservoirs in series give a gamma-shaped response (Nash 1957) | Tool summary of a secondary page on linear reservoirs (V. M. Ponce's site), which gives the formula and the attribution; Nash not read |
| 1b, 1c | Elementary once 1a is written: minimal state dimension, and a Markov joint state. The comparison "one position of reach against unlimited memory" is new to the ledgers | Knowledge |
| 2a, fluctuations damp and redden with position | **Known in substance.** A simulated food web shows variability dampening and becoming more positively autocorrelated with trophic level (Kuparinen, Perälä, Martinez and Valdovinos 2019, Oikos). Signalling cascades attenuate input noise and keep output noise bounded as stages are added (Thattai and van Oudenaarden 2002) | Tool summaries of an institutional abstract page and of an abstract on PubMed Central; the latter page gave no bibliographic details, which are from knowledge. Neither reports an analytic law |
| 2a, the closed form and the j^(-1/2) law | Probably new as a formula in this setting; it is the variance of noise smoothed by a gamma kernel | Knowledge |
| 2b, information grows while the valued part does not | **New to the ledgers.** Not found in the searches made | Four searches; no claim beyond them |
| 3a, a residual held fixed passes the whole fluctuation into the harvest | **Known in substance** in fisheries: under constant escapement the harvest tracks the stock's volatility | Tool summary of a preprint on escapement rules (arXiv:1812.11184), which says so of one example; Reed 1979 not read |
| 3b, relative fluctuations amplified stage by stage when stages act on forecasts | Resembles the amplification of order variability along supply chains (the "bullwhip effect") | Knowledge; not searched |
| 3d, a non-invertible stream that no memory of its own record resolves | Known in time-series econometrics as a non-fundamental moving average | Knowledge |
| 3, the comparison with the KL08 baseline and its reading for leaves 3.1 and 3.2 | **New to the ledgers** | |
| 4a, chain length from supply and efficiency | **Restated**: the energetic hypothesis for food-chain length. A study of lakes found chain length related to ecosystem size and not to productivity (Post, Pace and Hairston 2000, Nature) | Tool summary of the abstract through a bibliographic index. This is evidence against 4a's dependence on supply as a description of real food chains |
| 4b to 4d, greatest memory logarithmic in supply, interior position | **New to the ledgers**; rests on assumptions 10 to 12 | |
| Cross-feeding chain models | A recent preprint includes a linear chain in which each resource's consumption releases the next (Goyal and Tikhonov, arXiv:2403.18614); it runs to a steady state and does not treat fluctuations or prediction | Tool summary |

Plainly: Results 1a, 2a (qualitatively), 3a (qualitatively) and 4a restate
known results. What is new to the programme is the separation of held from
valued along a cascade, the finding that forecasting removes the grading
that filtering creates, and the scaling of the greatest memory. None is
claimed new outside the ledgers; the items marked "knowledge" need a
literature request before any such claim.

## What it does not show

- Nothing about self-organisation: predictors are supplied.
- Upstream forecasters hold the whole chain's state. A crowd with limited
  memory was not derived.
- Linear and Gaussian except for one nonlinear simulation at one parameter
  set, two feed amplitudes, six positions.
- Result 4 assumes heredity, a lone reader whose information is private, a
  value that scales with absolute variance, and equal parameters along the
  chain. With stocks pinned at a break-even level by numbers the profile
  would differ.
- No cost of reach, so memory and reach are not compared at matched cost.
- A linear chain with no return path. Recycling, branching and competition
  between positions for one stock are outside it.
- Free energy is not computed; uptake stands in for it.
- The recursive-reader figures are from numerical optimisation and are upper
  bounds on the least error.

## Suggested next question

Two follow directly, and the second is the one the root needs.

1. With upstream consumers confined to a finite window or a fixed recursive
   memory, how much of the pattern do they pass on, and does the part they
   miss rebuild the grading for those below?
2. Reach against memory at matched cost. In a chain, one position of reach
   is worth more than any memory, and position supplies information the
   crowd lacks (P22). This is the well-mixed counterpart of gap 2b
   (private information from transport) and could be derived with it.
