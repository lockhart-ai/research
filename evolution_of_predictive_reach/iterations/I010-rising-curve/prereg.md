---
id: I010
date: 2026-12-18
question: Q0.1, Q4.1, Q5 (order of inquiry, steps 1 and 2)
scope: possibility of holding a record, copying and variation supplied; selection not supplied as a rule; no predictor supplied
standard: existence (conditional on a supplied gate), with one registered benchmark towards explanation
models: [M02-prepared-capture (new)]
seeds: listed under "Runs"
status: proposed, revision 2 after independent review (becomes preregistered when the proposal pull request is merged)
verdict: pending
---

# Pre-registration: the rising curve

Nothing registered here is run before this file is merged. The numbers
quoted from the design calculation are exact properties of the fuel sources
and of finite tables (`design/fuel_source_tables.md`); no population was run
to obtain them.

Revision 2 answers the review of 18 December on pull request 2. What changed
is listed at the end.

## System

Model M02, "prepared capture". Names in `code font` are the names the code
and parameter files must use.

**Reactor.** `site_count` = 4,000 sites. A site is empty or holds one
structure. Time advances in epochs, `epoch_count` = 2,000,000 per run.

**Fuel.** Each epoch the inflow delivers one of two fuel forms, the same
form to every site, one quantum offered per site. The form is drawn by a
fixed stochastic source (below). Nothing in the reactor affects the source.
A quantum not captured in the epoch it arrives leaves in the outflow.

**Structure.** A structure has:

- `state_count` internal states, from 1 to `largest_state_count` = 16;
- a `transition_table`: for each internal state and each fuel form, the
  internal state it moves to;
- a `prepared_form` for each internal state: the fuel form it can capture
  while in that state;
- its present `internal_state`;
- `stored_charge`: quanta captured and not yet spent;
- a `planned_copy`: the tables its next copy will have (see step 4).

**One epoch, in order.**

1. *Arrival.* The source delivers a fuel form.
2. *Capture.* A structure whose `prepared_form` in its present internal
   state equals the arriving form adds one quantum to `stored_charge`. Any
   other structure captures nothing. The internal state used here was set
   by earlier epochs only: the lead between preparation and arrival is one
   epoch.
3. *Exposure.* Every structure moves to the internal state its
   `transition_table` gives for its present state and the arriving form.
4. *Copying.*
   - A structure's `planned_copy` is drawn when the structure is made, and
     again immediately after each copy it makes: the structure's own tables,
     with variation (below). It is never redrawn for any other reason.
   - The charge a copy needs is `base_charge_to_copy` × (1 +
     `cost_per_state` × the planned copy's `state_count`), with
     `base_charge_to_copy` = 20 quanta.
   - A structure copies in the first epoch in which its `stored_charge` is
     at least the charge its planned copy needs. A structure whose planned
     copy has more states waits longer. Nothing is redrawn until
     affordable, so a variant with an added state is not filtered out by
     the order of events; it costs what it costs.
   - The parent keeps its stored charge less the charge spent.
   - Structures able to copy in an epoch do so one at a time, in an order
     drawn uniformly at random. Each copy is placed on a site drawn
     uniformly from all sites other than its parent's and replaces any
     occupant. An occupant replaced before its own turn does not copy. A
     copy made in this epoch does not copy in this epoch.
   - The copy takes the parent's present internal state, renumbered if the
     variation removed a state, or state 0 if that state was the one
     removed. It starts with no stored charge and draws its own planned
     copy.
5. *Decay.* Each structure is removed with probability
   `decay_probability_per_epoch` = 1/400. Stored charge of a structure that
   decays or is replaced is destroyed.

**Variation.** With probability `variation_probability_per_copy` = 0.02 a
planned copy differs from its parent by one change, chosen with these
weights:

| Change | Weight | Rule |
| --- | --- | --- |
| Redirect a transition | 0.6 | One entry of the transition table, chosen uniformly, is set to a state chosen uniformly. |
| Flip a prepared form | 0.2 | The prepared form of one state, chosen uniformly, is switched. |
| Add a state | 0.1 | A new state is added with the highest number, as a duplicate of an existing state chosen uniformly (same prepared form, same outgoing transitions), and one entry of the transition table chosen uniformly is redirected to it. Not applied at 16 states. |
| Remove a state | 0.1 | One state chosen uniformly is removed; states numbered above it move down by one; every transition into it is redirected to a remaining state chosen uniformly. Not applied at one state. |

**Start.** Every site holds a structure with one internal state, no stored
charge, and a prepared form chosen as 0 or 1 with equal probability. No
structure holds any information.

**The neutral shadow.** Every structure also carries a *shadow*: a second
set of tables with its own internal state, which never affects any event.

- At the start every shadow has one state.
- At each copy, the parent's shadow is copied to the same destination as
  the real copy, with variation drawn independently by the same rule and at
  the same probability. The shadow copy takes the parent shadow's present
  internal state.
- Every shadow is exposed to the same fuel and moves by its own transition
  table.
- A shadow is removed when its structure is.

The shadow population therefore has exactly the births, deaths,
replacements and fuel history of the real one, and the same variation, and
its record affects nothing. It is the matched neutral population of leaf
4.1, in the same run.

**Fuel sources.**

| `source_name` | Law |
| --- | --- |
| `no_structure` | Each form independently 0 or 1 with probability one half. |
| `one_step` | The form equals the previous form with probability 0.62. |
| `two_step_delay` | The form equals the form of two epochs earlier with probability 0.8. |
| `hidden_regime` | A regime (0 or 1) switches with probability 0.02 per epoch. The form equals the regime with probability 0.75. |

**What is assumed.** The possibility of internal states, copying and
variation are supplied. No rule mentions information and no selection step
exists. Capture requires preparation before arrival. That is a reward for a
correct guess of the next form, in excess of the one half a constant guess
earns, and it is supplied. The result is conditional on it. See `brief.md`,
"What is supplied and what is not".

## Observation

**Unit.** A *type* is a transition table together with its prepared forms.
A live structure is scored as its type *in the closed class it occupies*.

**Closed class.** For a type under a source, consider the pairs (hidden
state of the source, internal state of the structure). A closed class is a
set of such pairs that is never left once entered and within which every
pair is reached from every other. One table can have several. A copy
inherits its parent's internal state, so a lineage can live in a class that
internal state 0 never reaches; scoring every table from state 0 would then
give the wrong value, in either direction. At a census each structure's
class is the one containing its actual pair. A structure whose pair is not
yet in any closed class is *unsettled* and is left out of that census's
statistics; the fraction unsettled is reported. If it exceeds 1% of living
structures over the final window in any run, the measurement is reviewed
before any claim is drawn from that run.

**Future to be predicted and lead.** The fuel form that arrives in the next
epoch. Lead: one epoch.

**Three quantities, kept apart.**

| Name | Definition | Role |
| --- | --- | --- |
| Held predictive information | For a structure: the mutual information, in bits, between internal state before an arrival and the form that arrives, in the long run within the closed class the structure occupies. Computed exactly from the joint chain of source and table restricted to that class. It is the limit of replaying the type on held-out histories started from the structure's observed state. | Primary. All claims. |
| Information beyond the last form | The same, conditional on the previous fuel form: what the state says about the next form once the last form is known. Exactly zero for every table under `one_step`. | Primary diagnostic for accumulation beyond tracking. |
| Table capability | The value for the table started in internal state 0. | Reported. No claim rests on it. |

**Realised frequencies: the check that the exact score describes live
structures.** Through the final window the run counts, for every living
structure at every epoch, its (type, class, previous form, internal state
before arrival, arriving form), in 20 consecutive blocks of 10,000 epochs.

- *Support.* A (type, class) is supported if it has at least 50,000
  structure-epochs in the final window, present in at least 10 blocks.
- *Estimate.* For a supported (type, class): mutual information from the
  pooled counts with `lib/mi.py`, and its standard error from a jackknife
  over blocks.
- *Agreement.* The realised estimate must lie within the larger of 0.003
  bits and three standard errors of the exact class-specific value, for
  supported pairs carrying at least 95% of supported structure-epochs. The
  same for information beyond the last form, and for captured fraction
  against the exact prepared fraction computed with the evolved prepared
  forms (within the larger of 0.005 and three standard errors).
- *Coverage.* The fraction of all structure-epochs in the final window that
  lie in supported pairs is reported per run. Unsupported (rare) types are
  scored by the exact class-specific value alone and are flagged.
- If agreement fails, the iteration stops as a measurement failure.

Shadows are counted and checked in the same way, except captured fraction,
which does not apply to them.

**Estimator calibration where the answer is known.** Fixed readers (below),
and under `one_step` every table's information beyond the last form, which
must be zero to rounding.

**Census.** Every 2,000 epochs: for every living structure and its shadow,
the type, class, state count, held predictive information and information
beyond the last form.

**Typical unit.** At a census, the median over living structures.

**Frontier.** At a census, the 99th percentile over living structures: the
largest value held by at least 1% of them. The *sustained* frontier over a
window is the smallest census value in the window, so a value counts only
if it was held throughout. A record high is not used.

**Final window.** The last 200,000 epochs (100 censuses). A run's final
typical value is the median of its census medians over that window. Its
final frontier is the sustained frontier over that window. Each is computed
for the real population and for the shadow population of the same run.

**Paired gain.** For a run and a statistic: the real population's final
value minus its shadow population's final value.

**Native and common-task curves.** The source's law never changes within a
run and nothing feeds back on it, so the native curve needs no correction
for a changing environment. As the common task, every type from every arm
is also scored under the `hidden_regime` law.

**Timescale of ordinary equilibration.** A structure's turnover is about 40
epochs and a regime of `hidden_regime` lasts about 50. A rise is judged
over the last tenth of a run about 50,000 turnovers long.

**Fuel and charge ledger, counted in the run and independent of any
information score.** Per census interval: stored charge at opening and at
closing; quanta offered, captured and left unused; charge spent on copies;
charge destroyed at replacement and at decay. The identity opening +
captured = closing + spent + destroyed must hold exactly and is a test. Per
type: occupied structure-epochs, captures, copies made, charge destroyed.

**Environment's side.** None. Structures leave no record in the fuel.
Declared as a limit (N002 is not addressed).

## Runs

Twenty replicates per arm unless stated. A replicate's seed fixes both the
source's sequence and the reactor's random choices.

| Arm | `source_name` | Capture | `cost_per_state` | Variation | Seeds |
| --- | --- | --- | --- | --- | --- |
| A1 | `hidden_regime` | by preparation | 0.01 | on | 1010101 to 1010120 |
| A2 | `two_step_delay` | by preparation | 0.01 | on | 1010201 to 1010220 |
| A3 | `one_step` | by preparation | 0.01 | on | 1010301 to 1010320 |
| A4 | `no_structure` | by preparation | 0.01 | on | 1010401 to 1010420 |
| A5 | `hidden_regime` | by preparation | 0.08 | on | 1010501 to 1010520 |
| N1 | `hidden_regime` | with probability 0.50, whatever the structure and the form | none | on | 1010601 to 1010620 |
| N2 | `hidden_regime` | with probability 0.80, whatever the structure and the form | none | on | 1010701 to 1010720 |
| F1 to F4 | each source | by preparation | 0.01 | off; every site starts with the one-form reader | 1010801 to 1010820, five per source, 200,000 epochs |
| V1 to V4 | `hidden_regime` | by preparation | 0.01 and 0.08 | off | 1010901 to 1010980, twenty per arm, 100,000 epochs |

Every arm A1 to A5 carries shadows. Held-out sequences, where used for
spot checks of the exact calculation, use seeds 1019001 onwards.

**Separate neutral populations (N1, N2): a sensitivity check only.**
Capture with a fixed probability that depends on nothing, and no cost of
states. They do not share the birth and death history of the selected
arms, and a shared fuel stream can synchronise births in a way independent
capture does not, so they are not the matched comparison. They are kept to
show how far the comparison depends on that matching. The check of
captured fraction against prepared fraction does not apply to them.

**The fixed reader (F1 to F4).** A two-state structure that moves to the
state named by the arriving form and is prepared for that form. No
variation. Its held predictive information is known exactly (0.0420 bits
in `hidden_regime` and `one_step`, 0 in the other two), its information
beyond the last form is zero under every source because its state is the
last form, and neither can change.

**Invasion tests without variation (V1 to V4).** These test the copy-rate
benchmark directly, apart from whether variation finds a better table.
Two types: the one-form reader (two states) and the four-state saturating
counter with the better prepared form in each state. The resident starts
on 3,800 sites and the invader on 200, all in internal state 0.

| Arm | `cost_per_state` | Resident | Invader | Benchmark copy-rate ratio, invader over resident | Predicted |
| --- | --- | --- | --- | --- | --- |
| V1 | 0.01 | two-state | four-state | 1.073 | invades |
| V2 | 0.01 | four-state | two-state | 0.932 | repelled |
| V3 | 0.08 | two-state | four-state | 0.962 | repelled |
| V4 | 0.08 | four-state | two-state | 1.040 | invades |

In a replicate the invader *invades* if it holds at least half the occupied
sites at the end and is *repelled* if it holds at most 0.5%. An arm agrees
with the benchmark if the predicted outcome occurs in at least 16 of 20
replicates.

**Before the registered runs.** Tests with known answers; the exhaustive
table extended to five states (six if feasible), committed as an addendum.
Trial runs with variation on a structured source are not allowed before the
registered runs: tests use `no_structure`, fixed readers, or reactors of at
most 200 sites with seeds outside the registered ranges, and their
information curves are not examined.

## Predictions

Levels used below, in bits, from `design/fuel_source_tables.md`:

| Source and quantity | Ceiling | Held by the one-form reader | Best 3-state table | Best 4-state table |
| --- | --- | --- | --- | --- |
| `hidden_regime`, held predictive information | 0.1202 (upper bound; lower bound 0.1199) | 0.0420 | 0.0792 | 0.1029 |
| `hidden_regime`, beyond the last form | 0.0782 | 0 | 0.0436 | 0.0644 |
| `two_step_delay`, held predictive information | 0.2781 | 0 | 0.1625 | 0.2781 |
| `one_step`, held predictive information | 0.0420 | 0.0420 | 0.0420 | 0.0420 |
| `one_step`, beyond the last form | 0 | 0 | 0 | 0 |

The **tolerance** for a source and quantity is one tenth of its ceiling:
0.0120 and 0.0078 bits for the two quantities in `hidden_regime`, 0.0278
for `two_step_delay`.

### Claim 1: accumulation beyond the controls

Tested for three source-and-quantity combinations: A1 held predictive
information; A1 information beyond the last form; A2 held predictive
information. For each, separately for the typical value and the frontier:

- A replicate *shows a rise* if (a) its paired gain exceeds the tolerance
  and (b) the real population's final value exceeds the one-form reader's
  value by more than the tolerance. Condition (b) applies to the typical
  value and to the frontier alike.
- A replicate is *unresolvable* if its shadow's final value plus the
  tolerance exceeds the ceiling, so that no real population could have
  shown a rise.
- **Insufficient resolution** for that statistic: 5 or more of the 20
  replicates are unresolvable. This is a statement about the test and is
  not evidence against accumulation.
- Otherwise **supported**: at least 16 of 20 show a rise. **Not
  supported**: at most 4 do. Otherwise **inconclusive**.

Reported with each: the median paired gain over the 20 runs with a 95%
interval from resampling runs, the shadow values themselves, and the
same statistics against N1 and N2 as a sensitivity check.

**The decisive comparison.** A1 and A3 have the same probability, 0.62,
that a form repeats the last. Information beyond the last form is zero for
every table in A3 by necessity and is zero for the one-form reader in A1.
A supported rise of that quantity in A1 means structures came to hold a
record of history beyond the last form, beyond what a matched neutral
population holds. If held predictive information rises in A1 and
information beyond the last form does not, the result is narrowed to
tracking the last form.

A rise in the typical value is accumulation. A rise in the sustained
frontier beyond the shadow frontier is the stronger claim, directionality
(leaf 4.1). The two are reported side by side with the median and mean.

Expected: supported for the typical value in all three combinations. For
the frontier the outcome is open. Among tables drawn at random with eight
or sixteen states, the 99th percentile holds about 0.082 bits in
`hidden_regime` (0.045 beyond the last form) against 0.103 to 0.119 (0.064
to 0.077) for the predicted types, which leaves room; but a shadow
population is not a set of random tables and its frontier is not known in
advance.

### Claim 2: where it stops, against a benchmark

**The benchmark.** Copies per epoch proportional to (prepared fraction) /
(1 + `cost_per_state` × `state_count`). It is lossless: it ignores charge
destroyed when a structure is replaced or decays, and the timing of
captures. For a type at a fixed price, charge spent on copies equals
charge captured, less charge destroyed, less the change in stored charge,
so equal capture can give unequal births. The benchmark is a prediction to
be tested, not a derived optimum.

**Endpoint predictions.** "Median state count" is the median over living
structures at the censuses of the final window.

| Arm | Predicted by the benchmark | Met in a replicate when | Exceeded in a replicate when |
| --- | --- | --- | --- |
| A1 `hidden_regime`, cost 0.01 | At least the four-state level. Four, five and six states are within 0.1% of each other on the benchmark (four and six within 0.04%), which is a tie; seven is 1.2% lower. | final typical held predictive information ≥ 0.0926 (nine tenths of 0.1029) and median state count ≤ 7 | median state count ≥ 8 |
| A5 `hidden_regime`, cost 0.08 | Two states; 0.0420 bits | final typical between 0.0378 and 0.0462, and median state count 2 | final typical ≥ 0.0713 (nine tenths of 0.0792) |
| A2 `two_step_delay`, cost 0.01 | Four states; 0.2781 bits, all there is | final typical ≥ 0.2503 and median state count ≤ 5 | median state count ≥ 6 |
| A3 `one_step`, cost 0.01 | Two states | median state count 2 | median state count ≥ 4 |
| A4 `no_structure`, cost 0.01 | One state | median state count 1 | median state count ≥ 3 |

For each arm: the endpoint is *met* if met in at least 16 of 20 replicates,
*exceeded* if exceeded in at least 16 of 20, otherwise *mixed*. A replicate
in A1 or A2 that neither meets nor exceeds has *stalled* and is reported
with the level it reached.

The information values in A3 and A4 cannot exceed their ceilings (K01), so
nothing is claimed from them; those arms are about state count.

**How the outcomes are read.** The invasion tests and the type-level
ledger separate two ways the endpoint predictions can fail.

| Invasion tests V1 to V4 | Endpoints | Reading |
| --- | --- | --- |
| Agree with the benchmark | Met | The benchmark describes where accumulation stops in this reactor, for these sources and costs. |
| Agree | Stalled below | What the benchmark favours was not found by variation in the time available. A statement about what develops, not about what pays (leaf 0.2 keeps these apart). |
| Agree | Exceeded | Something is retained that the benchmark says does not pay. The type-level ledger (births per occupied epoch, charge destroyed) is examined for what the benchmark omits. |
| Disagree | Any | The lossless rate approximation fails. The endpoint table is void as a test of the condition, and births per occupied epoch against capture over price, by type, shows where. |

No conclusion about the cause of a rise is drawn from this claim. In
particular, state counts in A3 and A4 say what is retained when further
states return nothing; they cannot rule out or establish that returns drive
the rise in A1. That is the business of the next proposal (step 4 of the
order of inquiry).

The contrast between A1 and A5 remains the sharpest endpoint: the same
source and variation, predicted to end above 0.0926 bits and at 0.0420.

When the addendum extends the exhaustive table, the levels in this section
are recomputed from it: "best n-state table" values are replaced by the
exhaustive ones. No other change.

### Checks that belong with the curve

- **Realised frequencies agree with the exact class-specific score**
  (Observation). Applies to every arm.
- **Captured fraction agrees with the exact prepared fraction**, with the
  evolved prepared forms. Arms with capture by preparation only.
- **The charge ledger balances exactly.**
- **Relaxation is not mistaken for accumulation.** `one_step` shows what an
  immediate ceiling looks like. In A1 the diagnostic for going beyond it is
  information beyond the last form.
- **The cap is not binding.** If the 99th percentile of state count reaches
  16 in any arm with capture by preparation, that arm is inconclusive.

### Described, with no claim attached

- The history of each run: when the typical value passes each level, how
  long it stays between levels, and whether the frontier moves in steps.
  The levels are properties of the sources, so steps in value are expected
  by construction and only their timing is informative.
- The fraction of offered fuel captured over time, beside the curve. Per
  type: captured fraction and births per occupied epoch against held
  predictive information.
- Memory held that is not predictive: the entropy of the internal state
  within a class minus the held predictive information.
- Table capability beside held predictive information, and how often they
  differ.

## Ablation

None in this iteration. Scrambling the relationship between structures and
source (step 3 of the order of inquiry) and removing the advantage of
preparation while keeping cost and variation (step 4) are left for the next
proposal, where the comparison of gains, its uncertainty and its tolerance
will be registered as the programme requires (leaves 6.3 and 6.4).

## What would count against

- Claim 1 not supported for held predictive information in A1 and A2:
  given the gate, copying with variation does not accumulate predictive
  information beyond a matched neutral population in this class.
- Claim 1 supported for held predictive information in A1 and not for
  information beyond the last form: accumulation that does not go beyond
  tracking.
- Claim 1 supported for the typical value and not for the frontier:
  accumulation without evidence of direction beyond the matched neutral
  range.
- Invasion tests disagreeing with the benchmark: the stated condition for
  where the rise stops is wrong for this reactor.
- Endpoints exceeded while the invasion tests agree: more is retained than
  the benchmark accounts for.

Insufficient resolution, stalling and measurement failure are reported as
what they are and count neither for nor against.

## Check on built-in answers

Would these rules have been chosen without any interest in prediction?

- **Capture only when prepared in advance** is the gate under which the
  test is conditional, put in deliberately. It rewards a correct guess of
  the next form. It is physically ordinary (a binding site has to be in the
  right configuration before the substrate arrives, and reconfiguring takes
  time). Nothing here shows why such a gate would arise or recur.
- **A finite table as the form of a record** is a choice of architecture.
- **A copy inherits the parent's present internal state.** Kept after
  review. It means a lineage's state follows the fuel continuously. It is
  also why scoring is by closed class.
- **The planned copy is fixed before it can be afforded.** Chosen so that
  the order of events does not select against added states.
- **Fuel in excess.** Removes competition for fuel and with it the erosion
  of shared information (P21 to P23). Declared as a restriction.
- **The sources** were chosen by us to differ in how much there is to
  know. The levels are computed and not assigned, but the sources are
  ours, as in X11 at one remove.

Quantities set by hand, and why:

| Quantity | Value | Why |
| --- | --- | --- |
| `site_count` | 4,000 | Large enough that a 1% advantage is visible against drift, small enough to run 140 times. |
| `epoch_count` | 2,000,000 | About 50,000 turnovers. |
| `base_charge_to_copy` | 20 | Sets turnover near the regime length; with decay at 1/400 a one-state structure makes about ten copies in a lifetime, so sites stay occupied. |
| `cost_per_state` | 0.01 and 0.08 | Chosen from the design tables so that the benchmark gives different endpoints in `hidden_regime`. |
| `variation_probability_per_copy` and weights | 0.02; 0.6, 0.2, 0.1, 0.1 | About 80 varied copies per turnover of the reactor. Adding and removing a state are equally likely, so variation has no built-in direction in state count. |
| `largest_state_count` | 16 | Well above every predicted state count; checked not to bind. |
| Source parameters | as listed | `hidden_regime` chosen from four candidates in the design calculation for the longest ladder with usable differences; `one_step` matched to it; `two_step_delay` at 0.8 for a ladder with large steps. |
| Tolerance | one tenth of the ceiling | Set here, before any run. |
| Support for a realised estimate | 50,000 structure-epochs in at least 10 of 20 blocks | A floor only. Structures of one type share the fuel, so the uncertainty depends on how many distinct epochs are covered; the jackknife over blocks measures it. |
| 16 of 20 | | If each replicate showed an outcome with probability one half, 16 or more of 20 would do so with probability 0.006. |
| Invasion: 200 of 4,000 sites, 100,000 epochs | | About 2,500 turnovers, enough for a 4% difference in copy rate to carry an invader from 5% to a majority many times over. |

No value will be changed after a registered run has been seen. Any change
before that is an addendum with its reason.

## Changes in revision 2, after independent review

| Review point | Change |
| --- | --- |
| A table's score from state 0 can give zero to an active predictor, or credit one the lineage never uses | Scoring is by the closed class a live structure occupies. Realised frequencies are recorded and must agree with it, with stated support and uncertainty. The state-0 score is renamed table capability and carries no claim. The design script says the same of itself and separates the largest prepared fraction from capture with evolved prepared forms. |
| Two neutral capture rates do not match population history | A neutral shadow table at every site, copied at each real birth with independent variation, exposed to the same fuel, removed at each real death. Claims use paired gains by run. N1 and N2 are kept as a sensitivity check. The capture check is limited to arms with capture by preparation. |
| The bar can be unreachable; 18 forms give a lower bound | Ceilings use the upper bound (0.120178 bits; lower bound 0.119884). Unresolvable replicates and insufficient resolution are defined, separately for typical value and frontier. The one-form reader's floor applies to both. Uncertainty across runs is reported for the paired gain. |
| Order of copying | The planned copy is drawn at birth and after each copy and never redrawn; the structure waits until it can afford it. Order of simultaneous copies, destination, leftover charge and inheritance of state under renumbering are specified. The ledger includes opening and closing stored charge and a balance identity. |
| Capture over price is a lossless benchmark | Called a benchmark. Type-level births per occupied epoch and charge destroyed are recorded. Mutation-free reciprocal invasion tests (V1 to V4) test it directly. Causal conclusions are removed from "What would count against", including any inference from A4 to A1. |
| The simplest decisive comparison is A1 against A3 on information beyond the last form | Adopted as a primary diagnostic, with its own ceiling, tolerance and claim. |
| Marzen and Crutchfield give context, not this reactor's optimum | `brief.md` reworded. |
| The premise: stands narrowed | `brief.md` and "What is assumed" now say the gate rewards a correct guess in excess of one half and that the test is conditional on it. |
