---
id: I006
date: 2026-12-18
question: Q1.2 (with Q1.1, Q3.3 and Q5)
scope: supplied predictors for results 1, 2, 4c, 4d and 5; no forecast in result 3; heredity assumed where designs of different durability are compared
standard: explanation
models: []
seeds: [20261218, 606, 404, 55, 6, 66]
status: reviewed
verdict: pending
---

# Report: the commitment lead

Revised after the independent review (`review.md`, commit fdb0953). Its
verdicts are accepted and its ten required changes are applied here and in
`theory/I006-commitment-lead.md`. Findings marked "the reviewer's" come from
the scripts in `review/`; everything else from `checks/`. A short "Response
to review" is at the end.

The derivation is in the theory note (assumptions numbered 1 to 17 there).
Results 1, 2, 4c, 4d and 5 are about **supplied predictors**: consumers
whose rule refers to a forecast, so rule 7 is not met and none of it bears
on self-organisation. Result 3 uses no forecast.

Symbols. The **supply** is what arrives for a consumer to take; u is its
deviation from the mean. The **lead** L is the time between committing
capacity and using it. tau_c is a correlation time of the supply; where it
has several components, w_i are their shares of the variance and a_i their
one-step correlations (tau_i = -1/ln a_i). P(L) is the fraction of the
supply's variance that can be forecast at lead L (P_F from the full state,
P_inf from the whole of the supply's own record); rho(L)^2 the fraction
forecast from the present value alone (the **reactive** consumer, which uses
the best coefficient for its lead). K is capacity. lambda is the rate at
which capacity is lost per unit of capacity; 1/lambda, or in general
capacity over its loss rate, is the **turnover time**. The **response time**
tau_r is the time capacity takes to relax after a change in supply. beta is
the local returns to scale of uptake in capacity. R0 = eta phi Ubar / lambda
is the return number (K09's R; eta the yield, phi the uptake coefficient,
Ubar the mean stock). g is the strength with which a crowd modulates its
effort on a forecast, theta I003's crowding coefficient (0.4585 here), so
g = 1/theta is open access. eps is the relative amplitude of a two-state
supply. In M01, T = 100 is the switch interval, c = 0.25 the speed of the
travelling pattern, which moves toward larger x.

Wording (D015). One temperature; fuel is the feed, load is what a consumer
maintains with uptake not spent on building. Every "return" is a share of a
fixed supply, supply taken before it decayed, or persistence.

## Result

| # | Question | Finding, with its conditions | Status after review | Control or check that could have failed | Script |
| --- | --- | --- | --- | --- | --- |
| 1 | Reacting against committing | **Conditions: the supply is read exactly; "one timescale" means one decaying mode of the supply as the consumer sees it; the commitment has a cost on its size.** Under them the reactive consumer secures rho(L)^2 and a full-state reader P_F(L); the loss is the variance of a_i^L over the modes' shares: zero at zero lead and for one mode at every lead, about L^2 Var(1/tau_i) at short lead, up to 0.18 of the variance in the cases computed. A consumer with response time tau_r tracks tau_c/(tau_c + tau_r) of a one-mode supply | Stands narrowed. Proved; known in substance (Becker, Mugler and ten Wolde 2015) | My checks are sampled identities. The nonlinear check of the first version is an identity (Stein's lemma) and is withdrawn. The reviewer's R1: with reading noise memory is worth 1.39 to 1.67 times the present reading at every lead; a cubed Markov supply loses 0.036, as the formula gives on modes; without a cost a lagging consumer recovers its lag by overdriving | `check_Q1`; `review/R1` |
| 2 | Access curve at lead L | Same conditions. Value against information held keeps I003's form; the cap is K01 at the lead. One mode: one symbol at every lead. Separated timescales: the one-symbol share falls monotonically toward the slow component's share (0.50; 0.66 against the own record); the window needed rises with the lead and saturates. Long memory: the share falls as L^(2d-1) without limit and the window needed is proportional to the lead. I005's one-symbol sufficiency is the short-lead end | Stands, as restated linear prediction | Identities, except the comparison with I005's figures (agrees to three places). No nonlinear case | `check_Q2` |
| 3 | Where the lead comes from | The turnover time of what is built is the natural unit of the lead. **For a builder whose loss per unit of capacity does not depend on its size, with uptake whose returns to scale fall with size, on a well-mixed stock, without heredity**: the turnover time is a parameter that nothing secured can move, and the response time 1/(lambda (1 - beta)) falls toward it as more is secured (563, 119, 44, 19, 12, 11 at R0 = 1.02 to 10 with 1/lambda = 11). General form (the reviewer's): tau_r = T/(c - beta), T the turnover time and c the exponent of loss against capacity. **The reviewer's two findings**: with loss through a surface (c = 2/3) the turnover time and, away from the threshold, the response time **rise** as more is secured, in a mass-conserving nonlinear simulation (turnover time 22 to 296 as the feed rises 160 times); and under heredity the size-independent account itself selects the more durable design under every feed tried, so durability has a pressure with a definite sign and lacks only a limit | Does not stand as first worded; stands for the stated class. "Only at fixed supply or through a hand-set parameter" is **withdrawn** | Within the class the sign is algebra, so my check of it could not have supported the conjecture. The check that could fail is the correlation of capacity with a fluctuating supply (within 0.007 at 5 per cent fluctuation; off near the threshold at 30 per cent). The reviewer's R2 is the test of the conjecture | `check_Q3`; `review/R2` |
| 4 | Loop and ceiling | The forecastable fraction is non-increasing in the lead (a theorem, at fixed scale). The part needing memory peaks at L* = tau_f ln(tau_s/tau_f)/(1 - tau_f/tau_s). Building only when the supply is high lowers the persistence threshold from R0 = 1 to 1/(1 + eps rhobar), **for a store that loses nothing** (at a loss of 10 per cent per step the lowering is gone; the reviewer's). Greatest viable lead, **defined only for 1/(1 + eps) < R0 < 1**: L_max = tau_c ln(eps R0/(1 - R0)), the condition for the best rule, **attained by committing a small fraction of the store** (the reviewer's); committing the whole store gives a^L > (1 - R0)/eps + eps/2. **No loop is claimed either way** (below) | Stands narrowed | Periodic supply; white supply (threshold 1.007); always-building consumer. The lead check failed as first written and after the rewrite is a fit confirmed on its own cases | `check_Q4`; `review/R3` |
| 5 | Competitors | For consumers sharing a lead the factor 1 - theta g is unchanged; the sole owner's optimum and the factor of two are argued, not rechecked. A crowd at lead L cannot remove the stock's structure at lags below L (restated control theory). **A lone late committer** keeps value against an early crowd: at open access, 0.469 of its undisturbed value without carry-over and **0.418 with carry-over** (0.704 per unit of its forecast variance; "keeps more with carry-over" was wrong). A crowd that only tracks leaves a full-state reader at the same lead the loss of Result 1. **A late crowd takes the forecast value** (the reviewer's): with entry at both leads only the shortest lead forecasts and the early forecast becomes a loss | Stands narrowed | The agreement 0.467 against 0.467 of the first version **could not fail** and is downgraded. Runs against closed forms: 0.005 and 0.476 at 10 per cent fluctuation against 0 and 0.469; 0.110 and 0.529 at 25 per cent (formulas miss, as X19 warns). Closed-loop residue with carry-over within 0.004 | `check_Q5`; `review/R4`, `R4b` |
| 6 | M01 | See its own section | Stands in part; 6a corrected | | `check_Q6`; `review/R1`, `R5` |

### The loop: what is and is not shown

The first version said the loop through scale and lead "is excluded as a
mechanism of self-reinforcement in this setting" and counted it as a third
exclusion. Both are withdrawn. The narrowest accurate statement, in the
review's words:

> For a builder whose loss per unit of capacity does not depend on its size,
> taking up by mass action from a well-mixed stock, without heredity, the
> response time of capacity does not rise with what is secured. For any
> supply, a reader that keeps everything it had cannot forecast a larger
> fraction of the supply's variance at a longer lead. Under those conditions
> together there is no loop from more secured, to a longer lead, to more
> valued information.

The gap. The second half is a theorem about a **fraction of variance at
fixed scale**. What a loop would feed on is scale times the forecastable
part. If scale and lead move together (by a loss law, or by selection on
durability), that product is bounded by the supply's correlation time for a
one-timescale supply and **rises without bound, as L^(2d), for a long-memory
supply** (the reviewer's R3 part C). That meets the pre-registration's own
criterion for a loop being supported, for one supply family, on a condition
my simplest account does not satisfy and the reviewer's accounts do.

**No loop is claimed either way.** It is not excluded outside the stated
class. It is not shown: nobody computed what a larger, slower, better
buffered consumer still gains from a forecast, or what limits durability.
And Result 5 with a late crowd cuts against a layered picture: with entry
the shortest lead takes the forecast value, so a long-lead forecaster would
have to live on something other than information.

### Against the pre-registered expectations

- **E1** held, under conditions the pre-registration and the first version
  did not state.
- **E2** held in direction; not anticipated: the higher limit against the
  own record, and that a hidden state with a single mode gives memory a
  value the lead does not change.
- **E3** held only inside the class it was computed in. The expectation that
  the sign is "opposite to the brief's conjecture in the simplest account"
  is true of that account and is not a finding about self-financed building.
- **E4**: the pre-registered formula for the greatest viable lead was right
  for the best rule; my rewrite mislabelled it an upper bound. The
  expectation "no runaway loop" is not established outside the class.
- **E5** held for one late committer. The reactive crowd on a two-timescale
  feed was added after the first draft and not pre-registered.
- **E6**: the first sentence ("under D1 and D3 advance information can
  change nothing ... the feed is Markov at a point") **did not hold**; the
  first version reported it as having held. The numbers for D2 differ from
  the expectation.

## Ablation

- **Zero lead.** Every formula reduces to I003 at one step.
- **A maturation delay that does not depend on scale**: adds to both times
  by construction.
- **A white supply**: nothing can be secured by commitment; the threshold of
  Result 4 stays at one (1.007 simulated). In `check_Q5` the white-feed
  control cannot fail (every forecast is identically zero).
- **One mode**: memory adds nothing at any lead, given exact reading.
- **Fixed supply (K14).** Uptake over feed is reported for every run with
  saturating uptake; forecasts add at most 0.0004 of the feed jointly at
  small fluctuations and 0.033 at 25 per cent. The threshold runs of Result
  4 are in the regime where uptake is linear in capacity and are not a
  fixed-supply run.
- **Matched removal** in every nonlinear valuation.

## Deviations

- **Account B4 changed from the pre-registration** and was not listed in the
  first version: pre-registered as an allocation of uptake between building
  and load, derived as a lossless store built at will. The lossless store is
  what carries Result 4c.
- Three checks failed or were powerless as first written and were amended;
  first outputs are kept as `out_*_first_run.txt`. (i) `check_Q3`: a 1 per
  cent step is not small near the threshold. (ii) `check_Q4`: a timing error
  of one step; and the whole-store rule tested against the best-rule
  formula. The condition for the whole-store rule was derived after the
  failure and tested on the same four cases. (iii) `check_Q5`: an estimator
  with a standard error of 0.3 to 0.5, replaced with a control variate; and
  an error that zeroed a test consumer's uptake when the crowd's effort was
  clipped.
- **Checks that cannot fail** (the review's list, accepted; script headers
  amended): `check_Q1` parts A to D; `check_Q2` parts A to E; `check_Q3`
  part B (the sign is algebra within the class); `check_Q4` parts B and C;
  `check_Q5` part A without carry-over, parts B, C and D at 2 per cent
  fluctuation, and its white-feed and L = 1 controls. `check_Q6` part A
  passes its first row only through an added tolerance of 0.003.
- **The brief's constraint 5 is not met for Results 1 and 2** by my checks.
  It is met for Result 3 (part C, and the reviewer's R2 part C), Result 4
  (part F) and Result 5.
- The pre-registration listed recursive readers; none was computed.
- Long memory was not put through any nonlinear simulation.
- Assumptions 16 and 17 (the mapping to M01) were added after the
  pre-registration.
- After the review: script headers and labels amended; `check_Q5` now prints
  each value as a fraction of the undisturbed value; `check_Q6` part F is
  stated as an index map and includes the amplitude. All six scripts rerun.

## Candidate principle

Stated without the model; none is a principle (rule 6). Each carries the
conditions the review asked for.

1. **A forecast, as distinct from the best estimate of the present, is
   needed only where the supply as the consumer sees it has more than one
   decaying mode and the lead lies between them**, given exact reading and
   a cost on the size of the commitment. Three things should be carried
   forward separately (the review's formulation): estimating the present,
   forecasting across the lead, and being able to commit.
2. **For a self-financed builder whose loss per unit of capacity does not
   depend on its size, with saturating uptake, well mixed, without heredity,
   the turnover time is fixed and the response time falls toward it as more
   is secured.** With loss through a surface both rise; under heredity the
   more durable design is selected (both the reviewer's).
3. **The forecastable fraction of a supply falls with the lead; the demand
   for memory peaks at a lead set by the supply.** Whether scale times that
   fraction can rise with the lead is open.
4. **A crowd bound to a lead cannot erase structure shorter than it, and a
   lone consumer that commits later keeps value for it.** A crowd of late
   committers takes that value and the early crowd's.
5. **Building only when the supply is high lowers the threshold of
   persistence by the supply's forecastable relative amplitude at the
   commitment, for a consumer with a store that hardly leaks, and matters
   only near that threshold.**

## Attempted derivation

In the theory note. Results 1, 2, 4a, 4b and 5a are exact linear results.
Result 3b is a linearisation inside one class. Result 4c is exact for
expected repayment. It stops where the theory note's section 8 says; the
most important item is a joint account of durability, lead and forecasting
under competition, with a stated cost of durability.

## Relation to what was already known

- **I003 (P20 to P23, X19, X20).** Same stock, uptake and value factor. X19
  is why the 25 per cent runs are reported (the factors miss there: 0.110
  kept where the formula gives 0). P21 becomes: a crowd at lead L whitens
  what is predictable at lead L and nothing shorter. P22 applies unchanged
  to every lead, including the shortest (the reviewer's two-crowd result).
- **I005 (assessed inconclusive; X22, X23, P25).** Result 2 reproduces its
  lead-6 figures and its review's lead-12 figure. X22's lesson, that an
  exclusion drawn from the best-informed case does not cover the limited
  case, has its counterpart here: my exclusion was drawn from the case in
  which scale and lead cannot co-vary. X23's lesson applies to the loop:
  value that scales with size against a cost that does not is an assumption.
- **I002 (under review).** Its numbers are used in the M01 section. Result
  6a bears on it: a tracking effect measured inside an interval under D3 may
  include an effect of the switch clock.
- **K01, K02.** Result 1's zero and Result 4a are these with a lead; for a
  clocked drive they hold at the switch times only.
- **P07.** The transport horizon is the only lead M01 offers.
- **K30, K33.** (4.4) is the same kind of statement as K30's "a mode pays if
  still correlated after the delay".
- **K29.** The same dependence on the lead as the one-mode case of (2.1).
- **K09, K10.** (4.3) shifts K09's threshold for a consumer with a lossless
  store.
- **K14.** Run where uptake saturates.
- **KL01, KL07, D015.** No net gain; fuel and load named.
- **P09.** Unchanged by a lead.
- **P24.** The quantities derived depend on the supply's correlation
  structure and the return number, not on variation rate, numbers or time.
- **Rule 7.** Supplied predictors, stated in each headline.

## Novelty

Marks and reading levels as in the review, whose table is carried here.
*Tool summary*: a fetch tool's model read the page. *Search result*: only
the title and record were seen. *Knowledge*: not checked against a source
tonight. Nobody read any original in full. No novelty is claimed outside the
ledgers.

Citations verified (by me and again by the reviewer).

| Citation | Reading level | Does it say what is claimed? |
| --- | --- | --- |
| Becker, Mugler and ten Wolde 2015 (arXiv:1512.02124; PRL title confirmed by search) | Tool summary of the first 100,000 characters of the ar5iv page | Yes, and more than my first version credited: for a Markovian signal the best kernel is one exponential that does not depend on the forecast interval, and memory is needed only to average out input noise; for non-Markovian signals the best kernels depend on the interval. That is Result 1 **with the noise condition** and the qualitative content of Result 2. No uptake, competitors, building or cost |
| Kussell and Leibler 2005 (Science 309, 2075) | Tool summary of a hosted copy with garbled formulas | Yes: growth with a sensing cost, a diversity cost, a delay-time cost and an entropy of the environment. No formula of the form delay over duration found |
| Rivoire and Leibler 2011 (J. Stat. Phys. 142, 1124) | Tool summary of the abstract | Value of information for populations; nothing on delays in the abstract |
| Mitchell et al. 2009; Tagkopoulos, Liu and Tavazoie 2008 | Tool summary of the abstract page; tool summary of the full text | Anticipation observed; the second states qualitatively that a reflex is costly because expressing the response takes time |
| Astrom 1967, 1970; Box and Jenkins 1976; Harris 1989, through Harris and Seppala's review | Tool summary of the review; originals not read | Yes: with a delay of b periods the closed loop under minimum-variance control is a moving average of order b - 1 and its leading weights are unaffected by any feedback |
| Botero, Weissing, Wright and Rubenstein 2015 (PNAS 112, 184) | Tool summary of the full text | Simulated evolution of plasticity, bet-hedging and tracking against predictability and timescale |
| Prak, Teunter and Syntetos 2017; Giloni, Hurvich and Seshadri 2009 (the reviewer's) | Tool summaries | Forecast error over a lead time; for a linear demand process it is a finite moving average of the shocks over the horizon |
| Padilla and Adolph 1996; the Smith predictor; Budish, Cramton and Shim 2015 (the reviewer's) | Search results only | Not read; nothing relies on them |
| Brown et al. 2004; Letten and Yamamichi 2021 (the reviewer's) | Tool summaries | Biological times rise and mass-specific turnover falls as about the quarter power of body mass; coexistence of fast and slow consumers needs relative nonlinearity |

Each result.

| Result | New or known under another name | Source and reading level |
| --- | --- | --- |
| 1a, 1b, 2a to 2e: loss of the reactive consumer; access curve at a lead | **Known**: multi-step prediction error of a linear process (Wiener and Kolmogorov). The variance-over-modes form (1.2) and the monotone share (2.2) are tidy consequences, new to the ledgers as formulas | Knowledge; Giloni et al. (tool summary) for the inventory form |
| 1: tracking suffices for a Markovian signal read without noise | **Known**: Becker, Mugler and ten Wolde 2015, which states the noise condition | Tool summary |
| 1c: what a lag loses, and recovering it by overdriving | **Known**: lag and lead compensation in elementary control | Knowledge |
| 3a: turnover time | **Restated**: residence time, stock over flow | Knowledge |
| 3b: slowing near the threshold | **Restated**: critical slowing at a transcritical point | Knowledge |
| 3b to 3d: the sign of scale against response time | New to the ledgers **as a statement about one loss law**. The general form tau_r = T/(c - beta) is the relaxation rate of von Bertalanffy-type growth models. The opposite sign is the empirical rule: **the allometry of biological times** | Knowledge and search results for the growth model; Brown et al. 2004 (tool summary) |
| 3e: under heredity the durable design wins | **Known**: **the minimum-resource rule** of resource competition | Knowledge |
| 4a: the forecastable fraction does not rise with lead | **Restated**: K01 with a lead; data processing | Ledger |
| 4b: the lead at which memory is worth most | New to the ledgers; a two-line maximisation | |
| 4c, 4d: threshold shift; greatest viable lead; expected against almost-sure growth | **Known in substance**: **proportional betting** (Kelly), where a fractional stake reaches the expected-return condition; K30 | Knowledge; ledger |
| 5a | **Restated**: minimum-variance control with dead time | Tool summary |
| 5b | **Restated**: P22 at a lead | Ledger |
| 5c, 5d: a shorter lead keeps value against a slower crowd; a faster crowd takes everything | **Known under another name**: the speed advantage in markets, where competition among the fast dissipates the gain | Knowledge; Budish, Cramton and Shim 2015 as a search result only |
| 5e: coexistence of fast and slow responders | **Known**: **the gleaner and opportunist trade-off**; coexistence needs relative nonlinearity (credited to Armstrong and McGehee) | Letten and Yamamichi 2021 (tool summary) |
| Life-history theory on generation time and environmental predictability | Not searched by me; the reviewer confirmed only the allometric half. Whether a longer generation time selects for forecasting, and at what environmental timescales, has no source here | |

## The prediction for M01

M01's units: autocatalyst decay time 11, switch interval T = 100, region
length 25, pattern speed c = 0.25 toward larger x, substrate diffusion
length 4.5 to 10. Two kinds of statement are separated below: those a
simulation of M01 can test, and those that are orders of magnitude **by
analogy** (assumption 16: amplitude and pulse number follow the local feed
as first-order lags with response times 11 and 300; assumption 17: effects
on pulse number are proportional to the change in the covariance of capacity
with feed, converted with I002's figures, which are under review).

1. **Under D1 and D3 (corrected).** The first version said advance
   information can change nothing and marked it proved. That is false for
   M01 as specified: the drives switch on a fixed clock. Which level comes
   next is not predictable beyond the present level (proved, at the switch
   times). **When** it may change is fully predictable from the feed's own
   record. A reader that holds the level and the time since the last switch
   secures at a pure lead L under D3 the fraction 1 - L/T of the feed's
   variance against (1 - L/T)^2 for the reactive consumer: a loss of
   (L/T)(1 - L/T), 0.098 at L = 11 and 0.250 at L = 50 (the reviewer's R1
   part C, confirmed by simulation). For a lagging capacity the clock is
   worth 4.9 per cent in value at a response time of 11 and 29 per cent at
   300 under D3, and 0.2 to 0.4 per cent under D1 (the reviewer's figures).
   This needs memory in the consumer, not a carrier in the medium. **For
   I002's assessment**: an effect of tracking measured inside an interval
   under D3 may include an effect of the switch clock.
2. **Under D2 as built: no effect of the upstream relation is predicted.**
   Argued, not calculated: the substrate carries symmetrically and a pulse
   responds only to its present supply. The argument ignores pulses drifting
   up a substrate gradient and the substrate's refill lag of 20 to 100.
   Testable; I002's comb is that test and was inconclusive.
3. **A test that needs no change to the model, stated as an index map.** At
   a fork under D2 write both fields displaced by d and continue under the
   unchanged drive:
   - leading arm: new(x) = old(x - d). Each point receives the fields that
     stood d toward smaller x; the fields are carried with the pattern.
   - lagging arm: new(x) = old(x + d).

   Run at **d of 6 to 10 length units** (beyond about 10 the amplitude,
   which is displaced too, pulls the other way: in the lag model its leading
   arm goes from +0.10 of its independent arm's loss at d = 5.8 to -0.38 at
   17.5). **Firm prediction, a sign and an asymmetry**: over the 200 time
   units after the fork the leading arm has more pulses than the untouched
   run and the lagging arm fewer, and at d = 10 the two differ by at least
   the size of the loss in I002's independent arm. In the lag model the
   changes in tracked covariance are +0.76 and -0.52 of that loss at d =
   5.8, and +1.43 and -0.74 at d = 10. If the leading arm is not above the
   untouched run, lead has no value for pulse number in M01 beyond avoiding
   a mismatch, and the lag account of pulse number is wrong. These are
   statements about persistence relative to an untouched run. The first
   version called the leading arm "upstream displacement", which by the
   natural reading is the lagging arm (the reviewer's R5).
4. **By analogy only; not testable in M01 as built.** The lagging arm would
   lose 2.7 to 3.9 per cent of the pulse number, with an interval of roughly
   0.8 to 6.8 from I002's interval alone. A directed preview, which M01 does
   not have, would raise what the amplitude tracks by 3.8 per cent (0.2 per
   cent of consumption; 0.06 to 0.35) and what the pulse number tracks by 36
   to 61 per cent (1.9 to 3.2 per cent of the pulse number; 0.5 to 5.6).
   These say how large an effect a model with a directed carrier might show.
5. **What the model lacks**: a carrier of information that leads the supply
   and is not the supply; a response of the pulse to it; or a memory of the
   switch clock.

Script: `check_Q6_m01_numbers.py` (part A tests the lag formula against a
direct simulation; the rest are consequences); `review/R1`, `review/R5`.

## What it does not show

- Scope: supplied predictors, one well-mixed stock, exogenous feed, exact
  reading, linear and Gaussian except where stated. Nothing about how a
  forecaster arises.
- Standard: explanation. No model was built; M01 was not run.
- **Whether scale and lead can form a loop is not settled.** Not in a
  well-mixed stock with size-independent loss and no heredity. Outside that,
  open.
- Result 5: one late committer of negligible size; mean effort 0.5 (theta
  not varied by anyone).
- Result 4c, 4d: a lossless store.
- Set by hand: the loss law; the uptake law; the supply families; the cost
  of modulation; the store; the response time of 300 for pulse number.
- Unsure: whether pulse number can be treated as one first-order lag when
  gains and losses run at different speeds; the symmetric-carrier argument
  for D2.

## Suggested next question

1. The joint account the review names as the most important thing left
   undone: designs that differ in loss rate, or in size under a loss law,
   sharing a fluctuating stock, with and without a forecast, with a stated
   cost of durability; long-memory supply included.
2. The displacement test in M01 as stated above. Cheap, and it decides
   whether lead has value for pulse number.
3. In space: whether the time to build across an extent ties lead to scale
   (where M01 and P07 point), and whether a pulse can hold the switch clock.

## Response to review

I found no error in the review. Every objection is accepted and applied.
Three confirmations from my own scripts, rerun after the changes: the late
consumer's fraction of undisturbed value with carry-over is 0.418 (the
reviewer's 0.423); the amplitude's leading arm in the displacement test is
+0.10, -0.03, -0.38, -0.76 at d = 5.8, 10, 17.5, 25 (the reviewer's +0.13,
0, -0.37, -0.74); and with the uptake error corrected the 10 per cent run of
Result 5 agrees with the closed forms (0.005 and 0.476 against 0 and 0.469)
while the 25 per cent run does not (0.110 and 0.529; the reviewer's 0.106
and 0.529).

One qualification, not a dispute. The reviewer's finding that the durable
design wins under every feed (R2 part D) is for designs with equal yield and
uptake per unit of capacity, so that durability is free; the review says as
much ("it lacks a limit"). Any statement built on it should carry that
condition.

Not redone by me: the reviewer's computations R1 to R4 are quoted as theirs
and were not independently reproduced.
