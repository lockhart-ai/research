---
id: I003
date: 2026-12-18
question: Q3.3 (with Q5 and Q3.1)
scope: both, stated per result
standard: explanation
models: []
seeds: [0, 1, 3, 7, 11, 20261218]
status: reviewed
verdict: pending
---

# Report: the ceiling on prediction where a subsystem alters its environment

Revised after the independent review (`review.md`), whose verdicts are
accepted. The derivation is `theory/I003-ceiling-with-feedback.md` (sections
cited as T1 to T8). Numbers come from the scripts in `checks/` (outputs in
`out_*.txt`), or, where marked R1 to R4, from the reviewer's scripts in
`review/`.

**What kind of result this is (rule 7).** The consumers' harvest rule refers
to prediction: they are defined as computing the conditional mean of the
stock and harvesting in proportion to it. This is a derivation about
*supplied predictors*, at the explanation standard, within a stated model. It
cannot be cited as evidence that prediction arises or is selected. The payoff
does not reward prediction by rule (uptake is mass action; whether a forecast
pays is an output).

Setting in one paragraph. One well-mixed stock in discrete steps. A feed with
autocorrelation a that nothing acts on. A stock that keeps a fraction r of
what is left after each harvest; what is left is the public record of use.
Consumers who commit, one step ahead, a harvest proportional (strength g, the
aggregate activity) to their forecast of the stock. Linear and Gaussian.
Three quantities are kept apart: the information **available** about the next
stock, the part a consumer **holds**, and the part that is **valued**
(removing it, with variance, activity and cost matched, changes what the
consumer secures). One temperature throughout. What a forecast changes is one
consumer's share of a supply fixed from outside, taken from other consumers
or from decay, and the effort spent for it (D015, KL07).

## Result

| # | Statement | Status, assumptions, scope | Check |
| --- | --- | --- | --- |
| 1 | For a consumer state S, the rest of the world E and any later part Y of it: I(S_t; Y_{t+1}) <= min{I(S_t; E_t), I(E_t; Y_{t+1})} + T, with T = I(S_t; Y_{t+1} given E_t), a transfer entropy conditional on the full environment state. T = 0 returns K01. Read: K01 with the closed-loop predictability in place of the environment's own, plus what the consumer's private state injects. Feedback strength enters through the second ceiling, not through T. | Proved. Restated mathematics (the chain rule); no system can violate it. Physics alone | `check_T1_bound.py` confirms the code: 4,000 random chains with feedback, never violated; K01's form exceeded in 2,797 |
| 1b | T has no value by itself: private randomness in the harvest raises T and costs effort. | Derived under assumptions 3, 6, 7. An illustration, not checked | none |
| 2 | Information available about the next stock, A(g), in closed form. It falls as g rises from 0 to 1 and is at most A(0) for g up to 2. Above g = 1 the harvest overcompensates and A rises. The linear model's divergence at g = 1 + 1/r is an artefact of linearity. | Derived under assumptions 1 to 5 with the feed observed; inequalities proved for a >= 0. Physics alone | `check_T2_available.py`: formula to 3e-15; 625 (a, r) pairs. At a = 0.5, r = 0.9: 1.459, 0.709, 0.556, 0.582, 1.109 nats at g = 0, 0.5, 1, 1.5, 2 |
| 3 | At g = 1 the residual is independent of what its maker held. Makers confined to a window of k symbols of the record leave structure at lag k + 1 with coefficient a^(k+1). Each stage carries no more predictable variance than the untouched stock. | Proved under assumptions 1 to 4, 12 (memory is a finite window), 13 (the feed's conditional mean is linear), at g = 1 exactly. Holds for any independent noise. Physics alone | `check_T3_whitening.py`: simulated slope of residual on forecast +0.702, -0.001, -0.700, +0.196 against 0.7, 0, -0.7, 0.2; formula exact to 1e-15 for twelve (a, r, k). R1 for non-Gaussian noise |
| 4 | For information the crowd shares, the valued part of a consumer's uptake is proportional to (1 - theta g), with theta = 1/Ebar - 1/(e^Ebar - 1) from mass-action uptake (1/2 at small mean effort Ebar). A consumer whose forecast refines the crowd's keeps value for the part the crowd lacks. | Derived to first order under assumptions 3, 6, 7, 14 (stock fluctuations below about a tenth of the mean), 15 (shared information). Physics alone | `check_T4_value.py`: exact quadrature, agreement to 5e-4 and 1.4e-3. `sim_K14_nonlinear.py`: simulated share against the formula for g <= 2, within 0.01. R2, R4 part c for the limits |
| 5 | K09's law with its return coefficient and ceiling replaced by the functions of activity from 2 and 4. Threshold unchanged. Within the linear regime and with mass-action crowding, a finite fixed point q* = Q(g*)(1 - 1/R(g*)), below K09's value for g* <= 2. With N identical readers the fixed point moves to K09's threshold. | Derived under assumptions 1 to 9, 14, 15; the law and "activity proportional to trait" are assumed. 5a, and 5b at fixed N: physics alone. 5c, 5d and free entry: heredity assumed | `check_T5_law.py`, `check_T5b_range.py`; R4 parts a, b, e |
| 6 | Mean uptake = feed x h/(1 - r0(1 - h)), h the stock-weighted mean harvested fraction. It cannot exceed the feed; a forecast changes it only through the covariance of harvested fraction with stock. | Proved. An identity of mass balance, not new. Physics alone | none needed; the simulation's split of uptake uses it |

**The bound that replaces K01** is row 1.

**Saturation, and what crowding does.** The first version of this report
said mass-action crowding is the assumption responsible for saturation. That
is withdrawn. Both branches saturate. Crowding decides which cap binds. With
it, the loop stays in the linear regime at a fixed point below K09's.
Without it (an instantaneous split of the stock, which mass action does not
allow), the nonlinear model settles at a finite state set by the
non-negativity of the stock and the noise in the supply: exact information
about the next stock rises from 1.01 nats to 2.57 at the peak (g = 3) and is
1.09 for every g from 6 to 200 (R3); with a feed fluctuation of 20 per cent
in place of 5 the peak is 1.19. The law closed on the measured functions has
a finite stable fixed point in every case tried.

**The reinvestment law with a consumer-produced ceiling.** One class on its
own stock: a = 0.5, r = 0.9, return number 20, the trait settles at 0.637,
0.309, 0.084 nats for activity per nat chi = 0.5, 2, 10, against K09's 1.386.
These values belong to the logistic form; with the model's own concave
return the classification is the same and the values similar (R4 part a).
"On its own stock" means a class that shares with no other class; its members
still take each other's activity as given, and a sole owner would behave
differently. Public record, N identical readers: per-reader trait 0.637,
0.155, 0.018, 0.0018 for N = 1, 10, 100, 1,000, total activity tending to
0.911. With unequal readers this is competitive exclusion: only the type
with the highest return number keeps a positive trait (R4 part b). K10's
best reinvested fraction at return number 4 moves from 0.500 to 0.485
(heredity assumed).

**Constraint 4.** True only at one level of activity and for a restricted
class. At g = 1, with a feed whose conditional mean is linear, what is left
is independent of what its maker held. g = 1 is the sole owner's optimum: the
part of total uptake due to forecasts is proportional to g(1 - g/2) (R4 part
f). Competing mass-action consumers each still secure a larger share up to
g = 1/theta, about twice that, where the record carries the pattern reversed.
Structure for a greater capability:

- counted as window length, at the next lag and shrinking geometrically
  (a = 0.9: 0.534, 0.379, 0.281 nats left after k = 1, 2, 3);
- counted as memory capacity, the depletion-made sequence has **one step**: a
  reader of one more symbol, or one keeping three numbers recursively,
  recovers everything (R4 part d);
- counted as function class, a nonlinear reader of the same symbols predicts
  2 to 9 per cent of the residual when the feed's conditional mean is not
  linear (R1 part b).

The relay's assigned rule (K22, X11) is reproduced for window readers only.
It is a property of an invertible linear filter read through a finite
window, not a ladder.

## Ablation

- **No feedback (g = 0).** A(0) equals the undisturbed value to 4e-16.
- **Crowding removed, supply fixed.** Above. In the same run at g = 3 one
  consumer's share per unit of modulation is about 27 times its undisturbed
  value. That is a redistribution of a fixed supply: total uptake is 0.909
  of the feed against 0.816, of which 0.017 is due to forecasts and the rest
  to a higher mean harvest that needs none.
- **Crowding kept.** At the same g the share per unit of modulation is
  negative (-0.9 of its undisturbed value).
- **Public record.** Row 5 and the numbers above.
- **Matched removal.** Replacing a consumer's forecast by an independent copy
  of equal variance removes exactly the valued part of row 4.

## Deviations

- **Three checks that could not fail were removed or replaced after
  review.** (i) `check_T3_whitening.py` part (a) compared a quantity with
  itself; it now simulates the primitive recursions and compares the
  regression slope with 1 - g. (ii) `check_T5_law.py` part (5), a "K14
  control in the law", computed (1 - eta) times a constant; it is deleted,
  and the statement is now described as true by construction. (iii) "Uptake
  never exceeded the feed" is guaranteed by a simulator that conserves mass;
  it is no longer a pass criterion. `sim_K14_nonlinear.py` now passes or
  fails on the simulated share against the first-order formula.
- **The simulation's information measure was replaced.** The first version
  reported a Gaussian-equivalent figure (2.61 nats at g = 3, 2.40 beyond). It
  overstates the information once the stock is bimodal. The script now
  computes the exact entropy difference, by the reviewer's method. It gives
  2.54 at g = 3 where R3 gives 2.57; the boom-and-bust state is sensitive to
  rounding and the two scripts multiply in a different order. Both give 1.09
  beyond g = 6.
- **Pre-registered C3 changed meaning.** It spoke of a total over all later
  stages. What is proved is a bound on each stage. One natural total, the
  gains to successive entrants with one more symbol, exceeds the feed's
  predictable variance (6.11 against 4.26 sigma^2 at a = 0.9; R4 part d).
- **Pre-registered C5 fails in two details.** A(g) <= A(0) is proved only for
  g <= 2; between 2 and 1/theta, when mean effort is not small, A(g) exceeds
  A(0) in 40 of 175 parameter sets by at most 0.20 nats. And the fixed point
  is not always unique (two stable ones at return number 10^6).
- The pointer to information ratchets arrived before the pre-registration
  was committed and is recorded there. See "Relation to what was already
  known" for what the paper supports.
- A server restart interrupted the session after the first two checks.
  Nothing was lost.
- The first matched control in the simulation was an identity and was
  replaced before the first report.
- The spatial version was not attempted.

## Candidate principle

As candidates in one derived setting with supplied forecasters:

1. Where a subsystem alters part of its environment, what it can hold about
   that part's future exceeds the no-feedback ceilings by at most the
   information its own private state transfers to that part. That excess is
   about its own imprint and has no value by itself.
2. In a well-mixed stock under a fixed supply, harvesting in proportion to a
   forecast shortens the stock's correlation time while activity is below
   twice the level that removes the forecast pattern. That level leaves a
   residue independent of what its makers held, if the makers use the true
   conditional mean. It is what a sole owner would choose; competitors
   sharing the stock by mass action go on to about twice that and write the
   pattern back reversed. Counted as memory capacity, what depletion leaves
   for a greater capability is one step.
3. Information that a crowd of consumers shares loses its value as they use
   it; information the crowd lacks keeps its value. With the crowding
   removed, what there is to know rises to a bounded level and returns to
   about its undisturbed value, while what is jointly secured because of
   forecasts stays a few per cent of a supply that was there all along.

## Attempted derivation

`theory/I003-ceiling-with-feedback.md`. Where it stops (T8): no spatial
version; the reinvestment law and the link from trait to activity are
assumed, and the model's own incentives contradict that link at large trait;
beyond the linear regime there are simulations and no analysis; whether
consumers would learn the equilibrium of row 3 is not shown; nothing in the
setting lets a forecast open access to supply the undisturbed environment
did not offer.

## Relation to what was already known

- **K01, K02, I001 item 6.** Row 1 reduces to K01 at T = 0 and restates that
  K01 holds for the feed.
- **K09, K10.** Taken as given. chi = 0 reproduces K09's fixed point and
  K10's 0.500. Row 5 extends them within the linear regime.
- **K14.** With the return held constant, zero reinvestment is best by
  construction; no check is claimed. Row 6 is the same fact as an identity.
- **K15.** Row 5 is a seeded deterministic limit; in the public case the
  loop sits at the threshold, where K15 says a finite machine is mostly
  empty. Not computed.
- **K06, K34(c).** Row 6 is the same kind of bound.
- **K22, X10, X11.** Row 3 reproduces the relay's rule for window readers
  and K22's findings (each stage bounded; a community frozen at a shorter
  window meets a more predictable stock). It does not derive a ladder.
- **P09, K21.** Every change here is a share of a fixed supply, as P09
  expects.
- **P12, P17.** Row 3 derives the sufficiency of the record's balance and
  agrees with P17's one further step.
- **KL01, KL07, D015.** No net gain. Fuel: the feed. Load: what the consumer
  maintains.
- **KL03, C19.** T7. Does not reduce to it. Their feedback has a chosen
  sign; here mass balance gives competing consumers the destabilising sign
  for activity below 2. Their private ratchet has no counterpart among
  competing consumers; a sole owner has no reason to stabilise either, for a
  different reason. Public returns end with no surplus in both, for opposite
  reasons.
- **C12.** Row 1's T is the term that makes memory minus prediction unsigned
  with feedback.
- **Boyd, Mandal and Crutchfield 2017** (reading levels as in the review:
  the reviewer read the abstract, introduction, sections III B, III C and
  the opening of IV A directly; the conclusion and Appendix A through a
  tool's summary; Appendix B, with the proof, read by nobody). The paper
  supports the work bound (at most kT ln 2 times the rise in entropy rate,
  for finite ratchets) and that a memoryless ratchet uses only single-symbol
  statistics. It says a memoryless ratchet cannot increase temporal
  correlations, so "a lower-memory stage leaves higher-order structure
  intact" is not supported. A chain is proposed there and not analysed. The
  bound that a chain's total work is at most the tape's redundancy is my
  inference from the work bound, for stages that are finite ratchets with
  stationary inputs.

## Novelty

Each result marked **restated**, **known in substance**, or **new** (new to
the programme's ledgers; no literature request has confirmed anything as new
outside them). Prior art and reading levels are the reviewer's. *Knowledge*:
from the reviewer's knowledge, not checked against the source. *Tool
summary*: a fetch tool's model read the page.

| Result | Mark | Known under what name | Reading level |
| --- | --- | --- | --- |
| 1, the bound | Restated | Chain rule and data processing; co-information is at most each pairwise information (McGill 1954). T is a transfer entropy (Schreiber 2000) conditioned on the full environment; its bound by action is related to empowerment (Klyubin, Polani and Nehaniv 2005); directed information (Massey 1990) is the multi-step sum | Knowledge |
| 1, the reading | New to the ledgers | Still 2009 (interactive learning) treats a learner whose actions feed back; its abstract has no such decomposition | Tool summary of the abstract only |
| 2, A(g) | New as a formula, known as a fact | That proportional negative feedback shortens closed-loop correlation is textbook control | Knowledge |
| 3, whitening at g = 1 | Known in substance | Orthogonality principle and whiteness of innovations (Wold; Kailath). Minimum-variance control: the controlled output is the one-step prediction error (attributed to Astrom 1970). Properly anticipated prices fluctuate randomly (Samuelson 1965); efficiency relative to an information set (Fama 1970); the cobweb model with rational expectations (Muth 1961), of which the stock model is formally a version with storage. Constant-escapement harvesting (Reed 1979), of which g = 1 is the linearisation | Knowledge. Two pages fetched on minimum-variance control did not state the result; for Reed 1979 only the bibliographic record was reached |
| 3, nothing left at the maker's memory, structure at memory + 1 | Known in substance | Savit, Manuca and Riolo, minority game (arXiv:adap-org/9712006): in the crowded phase the outcome conditioned on the last m outcomes carries no information for the memory-m agents who generate it, while conditioning on m + 1 does | Tool summary of the whole preprint |
| 3, the coefficient a^(k+1) and weights a^j | Probably new as a worked example | Economics calls such fixed points restricted-perceptions or consistent-expectations equilibria | Knowledge |
| 3, each stage bounded; ratchet telescoping | Restated (K22); the telescoped work bound is an inference from Boyd et al. | | As above |
| 4, theta | Known building blocks; new to the ledgers as applied to the value of a forecast | The catch equation of fisheries (Baranov); theta is the elasticity of catch per unit effort with respect to total effort; (1 - theta g) is a price-impact or Cournot term | Knowledge |
| 4, value falls to zero as others use the same information | Known in substance | Grossman and Stiglitz 1980; the ideal free distribution | Tool summaries of two Wikipedia pages; originals not read |
| 5a, the classification | New to the programme, as narrowed | | |
| 5b, N readers | Known in substance | Open-access dissipation of rent (Gordon 1954); the tragedy of the commons (Hardin 1968); open-access effort at twice the rent-maximising effort in the linear fishery; with unequal readers, competitive exclusion by the lowest sustainable resource level (Tilman) | Knowledge |
| 6 | Restated | Mass balance; same kind as K06 | |

By result: 1 restated (its reading new to the ledgers); 2 new as a formula;
3 known in substance, with the explicit linear solution probably new as a
worked example; 4 known building blocks, new in application; 5 new as a
classification, with 5b known in substance; 6 restated. A literature request
should confirm the items marked "knowledge" before any of rows 2 to 5 is
called new outside the ledgers.

## What it does not show

- That prediction arises or is selected: forecasters and their linear
  response are supplied (rule 7).
- Anything about space, transport or a record that is not a single balance.
- Any growth of reach: one scalar stock.
- Any route by which a forecast opens access to supply the undisturbed
  environment did not offer. This is a no-go for a fixed, well-mixed supply,
  not for self-reinforcement in general.
- Result 5 inherits everything assumed in K09 and adds assumption 9.
- Free energy is not computed. Uptake of substrate stands in for it.

## Suggested next question

Two things to carry into a spatial stock. Whether crowding weakens when it
is local (how many consumers acting on one forecast share a transport length
within one commitment time). And, from row 4, whether transport keeps
supplying information that is private to where a consumer is, since
information the crowd lacks is the kind that keeps its value. This sharpens
gap 5 of `knowledge/gaps.md`.

## Response to review

The verdicts are accepted and applied above. One number in the review is
disputed; its conclusion is not.

- The review says that without crowding the law has "a second, higher"
  fixed point at "q* about 2.4 nats at g about 4.8". In
  `review/R3_no_crowding_nonlinear_cap.py` the ceiling used to close the law
  is the Gaussian-equivalent information (the array `Q` is filled from the
  second returned value, the Gaussian-equivalent figure, not the exact one),
  which the same review shows is wrong beyond g = 3. Closed on the exact
  information (`sim_K14_nonlinear.py`, last block), the second fixed point is
  at about 2.0 nats and g about 4.0 to 4.1 for return numbers 1.5, 4 and 20
  at chi = 2. The finding that every case ends at a finite stable fixed point
  is unchanged.
