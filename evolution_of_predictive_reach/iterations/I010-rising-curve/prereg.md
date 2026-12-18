---
id: I010
date: 2026-12-18
question: Q0.1, Q4.1, Q5 (order of inquiry, steps 1 and 2)
scope: possibility of holding a record, copying and variation supplied; selection not supplied as a rule; no predictor supplied
standard: existence, with one registered prediction towards explanation
models: [M02-prepared-capture (new)]
seeds: listed under "Runs"
status: proposed (becomes preregistered when the proposal pull request is merged)
verdict: pending
---

# Pre-registration: the rising curve

Nothing registered here is run before this file is merged. The numbers
quoted from the design calculation are exact properties of the fuel sources
and of finite tables (`design/fuel_source_tables.md`); no population was run
to obtain them.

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
- `stored_charge`: quanta captured and not yet spent.

**One epoch, in order.**

1. *Arrival.* The source delivers a fuel form.
2. *Capture.* A structure whose `prepared_form` in its present internal
   state equals the arriving form adds one quantum to `stored_charge`. Any
   other structure captures nothing. The internal state used here was set
   by earlier epochs only: the lead between preparation and arrival is one
   epoch.
3. *Exposure.* Every structure moves to the internal state its
   `transition_table` gives for its present state and the arriving form.
4. *Copying.* A structure whose `stored_charge` is at least the charge
   needed for its copy spends that charge and makes a copy. The charge
   needed is `base_charge_to_copy` × (1 + `cost_per_state` × the copy's
   `state_count`), with `base_charge_to_copy` = 20 quanta. The copy is
   placed on a site chosen uniformly at random and replaces any occupant.
   It inherits the parent's tables, with variation (below), and the
   parent's present internal state (state 0 if that state no longer
   exists). It starts with no stored charge.
5. *Decay.* Each structure is removed with probability
   `decay_probability_per_epoch` = 1/400.

**Variation.** With probability `variation_probability_per_copy` = 0.02 a
copy differs from its parent by one change, chosen with these weights:

| Change | Weight | Rule |
| --- | --- | --- |
| Redirect a transition | 0.6 | One entry of the transition table, chosen uniformly, is set to a state chosen uniformly. |
| Flip a prepared form | 0.2 | The prepared form of one state, chosen uniformly, is switched. |
| Add a state | 0.1 | A new state is added as a duplicate of an existing state chosen uniformly (same prepared form, same outgoing transitions), and one entry of the transition table chosen uniformly is redirected to it. Not applied at 16 states. |
| Remove a state | 0.1 | One state chosen uniformly is removed; every transition into it is redirected to a remaining state chosen uniformly. Not applied at one state. |

**Start.** Every site holds a structure with one internal state, no stored
charge, and a prepared form chosen as 0 or 1 with equal probability. No
structure holds any information.

**Fuel sources.**

| `source_name` | Law |
| --- | --- |
| `no_structure` | Each form independently 0 or 1 with probability one half. |
| `one_step` | The form equals the previous form with probability 0.62. |
| `two_step_delay` | The form equals the form of two epochs earlier with probability 0.8. |
| `hidden_regime` | A regime (0 or 1) switches with probability 0.02 per epoch. The form equals the regime with probability 0.75. |

**What is assumed.** The possibility of internal states, copying and
variation are supplied. No rule mentions prediction and no selection step
exists. Capture requires preparation before arrival: this is the premise of
the central hypothesis, posed by construction. See `brief.md`, "What is
supplied and what is not".

## Observation

- **Unit.** A *type*: a transition table together with its prepared forms.
  Fixed in advance; reproducible; testable over any number of histories.
- **Rule for structure and environment.** The structure is one occupant of
  a site, with the state it carries. The environment is the sequence of fuel
  forms.
- **Future to be predicted and lead.** The fuel form that arrives in the
  next epoch. Lead: one epoch.
- **Quantity.** The predictive information of a type: the mutual
  information, in bits, between the internal state of a structure of that
  type before an arrival and the form that arrives, in the long run, for a
  structure started in state 0 and exposed to the source. Computed exactly
  from the joint Markov chain of source and table
  (`lib/finite_table_information.py`). This is the limit of scoring the
  type on held-out histories of unbounded length.
- **Held-out check of the estimator.** At ten censuses per run the twenty
  commonest types are each driven by a held-out sequence of 1,000,000 forms
  (seeds below, used nowhere else; first 1,000 forms discarded), and the
  estimate from `lib/mi.py` is compared with the exact value. They must
  agree within 0.003 bits for at least 95% of the types checked. Fixed
  readers, whose answer is known in closed form, are checked the same way.
  If this fails the iteration stops as a measurement failure.
- **Census.** Every 2,000 epochs: every living structure's type, state
  count, and the exact predictive information of its type.
- **Typical unit.** At a census, the median over living structures of the
  predictive information of their types.
- **Frontier.** At a census, the 99th percentile over living structures:
  the largest value held by at least 1% of them. The *sustained* frontier
  over a window is the smallest census value in the window, so a value
  counts only if it was held throughout. A record high is not used.
- **Final window.** The last 200,000 epochs (100 censuses). A run's final
  typical value is the median of its census medians over that window. Its
  final frontier is the sustained frontier over that window.
- **Native and common-task curves.** The source's law never changes within
  a run and nothing feeds back on it, so the native curve needs no
  correction for a changing environment. As the common task, every type
  from every arm is also scored under the `hidden_regime` law.
- **Timescale of ordinary equilibration.** A structure's turnover is about
  40 epochs (20 quanta at about one half quantum per epoch) and a regime of
  `hidden_regime` lasts about 50 epochs. Any rise that matters here is
  judged over the last tenth of a run 50,000 turnovers long.
- **Fuel ledger, counted in the run and independent of the information
  score.** Per census interval: quanta offered, captured and left unused;
  quanta spent on copies; quanta lost at decay and displacement. Per type:
  the fraction of arrivals captured.
- **Environment's side.** None. Structures leave no record in the fuel.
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

Held-out sequences use seeds 1019001 onwards.

**The matched neutral population (N1, N2).** Identical to A1 except that a
structure captures a quantum with a fixed probability that depends on
nothing, and a copy costs `base_charge_to_copy` whatever its state count.
Structures are still exposed to the fuel and their states still follow it,
so they hold a record; the record affects nothing. The two capture
probabilities bracket the turnover of the selected arms (a captured fraction
of 0.50 at the start and at most 0.80 at the end). Because capture ignores the fuel, the
same neutral populations are scored under each source's law.

**The fixed reader (F1 to F4).** A two-state structure that moves to the
state named by the arriving form and is prepared for that form. No
variation. Its predictive information is known exactly (0.0420 bits in
`hidden_regime` and `one_step`, 0 in the other two) and cannot change. It
shows what a reader that does not adapt holds, and calibrates the estimator.

**Before the registered runs.** Tests with known answers; the exhaustive
table extended to five states (six if feasible), committed as an addendum.
Trial runs with variation on a structured source are not allowed before the
registered runs: tests use `no_structure`, fixed readers, or reactors of at
most 200 sites with seeds outside the registered ranges, and their
information curves are not examined.

## Predictions

Levels used below, from `design/fuel_source_tables.md`:

| Source | Knowable (last 18 forms) | One-form reader | Best 3-state table | Best 4-state table |
| --- | --- | --- | --- | --- |
| `hidden_regime` | 0.1199 | 0.0420 | 0.0792 | 0.1029 |
| `two_step_delay` | 0.2781 | 0.0000 | 0.1625 | 0.2781 |
| `one_step` | 0.0420 | 0.0420 | 0.0420 | 0.0420 |

The **tolerance** for a source is one tenth of its knowable information:
0.0120 bits for `hidden_regime`, 0.0278 for `two_step_delay`.

### Claim 1: accumulation beyond the controls (A1, A2)

For a source, the **bar** is the larger of (a) the largest final typical
value among the forty neutral replicates scored under that source and (b)
the one-form reader's value, plus the tolerance. A replicate *shows a rise*
if its final typical value exceeds the bar.

- Supported for a source: at least 16 of 20 replicates show a rise.
- Not supported: at most 4 do.
- Otherwise inconclusive.

The same rule is applied to the final frontier, against the largest final
frontier among the neutral replicates plus the tolerance. A rise in the
typical value is accumulation. A rise in the sustained frontier beyond the
neutral frontier is the stronger claim, directionality (leaf 4.1). The two
are reported side by side, with the median and the mean.

Expected: supported for the typical value in both sources, and for the
frontier in `two_step_delay`. For the frontier in `hidden_regime` the margin
is small and the outcome is open: among tables drawn at random with eight or
sixteen states the largest hold 0.105 to 0.107 bits, close to what the
predicted types hold (0.103 to 0.119).

### Claim 2: where it stops

The condition: copies per epoch are proportional to (prepared fraction) /
(1 + `cost_per_state` × `state_count`), so a further state is kept only when
it raises the prepared fraction by a larger factor than it raises that
denominator. "Median state count" is the median over living structures at
the censuses of the final window.

| Arm | Predicted | Met in a replicate when | Contradicted in a replicate when |
| --- | --- | --- | --- |
| A1 `hidden_regime`, cost 0.01 | 4 to 6 states; typical value between the best 4-state and the knowable | final typical ≥ 0.0926 (nine tenths of 0.1029) and median state count ≤ 7 | median state count ≥ 8 |
| A5 `hidden_regime`, cost 0.08 | 2 states; typical value 0.0420 | final typical between 0.0378 and 0.0462, and median state count 2 | final typical ≥ 0.0713 (nine tenths of 0.0792) |
| A2 `two_step_delay`, cost 0.01 | 4 states; typical value 0.2781, all there is | final typical ≥ 0.2503 and median state count ≤ 5 | median state count ≥ 6 |
| A3 `one_step`, cost 0.01 | 2 states; typical value 0.0420 | median state count 2 | median state count ≥ 4 |
| A4 `no_structure`, cost 0.01 | 1 state | median state count 1 | median state count ≥ 3 |

For each arm: supported if met in at least 16 of 20 replicates; contradicted
if the contradicting outcome occurs in at least 16 of 20; otherwise
inconclusive. A replicate in A1 or A2 that neither meets nor contradicts has
*stalled*: it is reported with the level it reached, as a statement about
what developed in the time available and not about what the source could
support (leaf 0.2 keeps these apart).

The information values in A3 and A4 cannot exceed their ceilings (K01), so
no claim rests on them; the claims for those arms are about state count.

The contrast between A1 and A5 is the sharpest test: the same source, the
same variation, and the curve should end above 0.0926 bits in one and at
0.0420 in the other because of the cost alone.

When the addendum extends the exhaustive table, the levels in this section
are recomputed from it: "best n-state table" values are replaced by the
exhaustive ones, and the predicted set of state counts for A1 becomes every
state count whose copy rate is within 1% of the best. No other change.

### Checks that belong with the curve

- **Capture agrees with the exact prepared fraction.** For the five
  commonest types in the final window of each replicate, the fraction of
  arrivals captured in the run is within 0.005 of the exact prepared
  fraction of the type. This can fail if inheritance of the internal state,
  the order of steps or the long-run calculation is wrong.
- **Relaxation is not mistaken for accumulation.** `one_step` shows what an
  immediate ceiling looks like: one step and then flat. A rise in A1 or A2
  counts only beyond the one-form reader's level, which is what the bar
  encodes.
- **The cap is not binding.** If the 99th percentile of state count reaches
  16 in any selected arm, the cap may have shaped the result and that arm is
  inconclusive.

### Described, with no claim attached

- The history of each run: when the typical value passes each level of the
  ladder, how long it stays between levels, and whether the frontier moves
  in steps. Earlier models suggested steps (leaf 4.1); here the levels are
  properties of the sources, so steps in value are expected by construction
  and only their timing is informative.
- The fraction of offered fuel that is captured, over time, beside the
  curve. And, per type, captured fraction against predictive information,
  with the bound that a given amount of information allows.
- Memory held that is not predictive: the entropy of a type's internal
  state minus its predictive information.

## Ablation

None in this iteration. Scrambling the relationship between structures and
source (step 3 of the order of inquiry) and removing the advantage of
preparation while keeping cost and variation (step 4) are left for the next
proposal, where the comparison of gains, its uncertainty and its tolerance
will be registered as the programme requires (leaves 6.3 and 6.4).

## What would count against

- Claim 1 not supported in A1 and A2: in this class, with the premise posed
  directly, copying with variation does not accumulate predictive
  information beyond what exposure and drift give.
- Claim 1 supported for the typical value and not for the frontier:
  accumulation without evidence of direction beyond the neutral range.
- A5 ending well above 0.0420 bits, or A1 with eight or more states: the
  condition for stopping is wrong, and information is being kept that does
  not pay for itself by this account.
- Widespread stalling in A1 or A2 below the predicted level: what pays is
  not what develops. The account of variation, not of cost and return, is
  then the missing part.
- A3 or A4 keeping more states than predicted: memory is retained without
  return, and the rise in A1 and A2 cannot be attributed to return either.

## Check on built-in answers

Would these rules have been chosen without any interest in prediction?

- **Capture only when prepared in advance** is the premise under test, put
  in deliberately. It is physically ordinary (a binding site has to be in
  the right configuration before the substrate arrives, and reconfiguring
  takes time), and it is the reason the model exists.
- **A finite table as the form of a record** is a choice of architecture.
  Other forms are not explored.
- **A copy inherits the parent's present internal state.** Chosen so that a
  lineage's state follows the fuel continuously and the exact long-run
  calculation applies. If copies started in a fixed state, short-lived
  structures with many states would spend much of their lives out of step.
  This favours deeper tables relative to that alternative and is declared.
- **Fuel in excess.** Removes competition for fuel and with it the erosion
  of shared information (P21 to P23). The rise is then not opposed by
  crowding. Declared as a restriction.
- **The sources** were chosen by us to differ in how much there is to know.
  The ladder's levels are therefore set by hand at one remove, as in X11,
  though they are computed and not assigned.

Quantities set by hand, and why:

| Quantity | Value | Why |
| --- | --- | --- |
| `site_count` | 4,000 | Large enough that a 1% advantage is visible against drift, small enough to run 140 times. |
| `epoch_count` | 2,000,000 | About 50,000 turnovers. |
| `base_charge_to_copy` | 20 | Sets turnover near the regime length; with decay at 1/400 a one-state structure makes about ten copies in a lifetime, so sites stay occupied. |
| `cost_per_state` | 0.01 and 0.08 | Chosen from the design tables so that the condition predicts different stopping points in `hidden_regime` (four to six states, and two). |
| `variation_probability_per_copy` and weights | 0.02; 0.6, 0.2, 0.1, 0.1 | About 80 varied copies per turnover of the reactor. Adding and removing a state are equally likely, so variation has no built-in direction in state count. |
| `largest_state_count` | 16 | Well above every predicted state count; checked not to bind. |
| Source parameters | as listed | `hidden_regime` chosen from four candidates in the design calculation for the longest ladder with usable differences; `one_step` matched to it; `two_step_delay` at 0.8 for a ladder with large steps. |
| Tolerance | one tenth of the knowable | Set here, before any run. |
| 16 of 20 | | If each replicate showed an outcome with probability one half, 16 or more of 20 would do so with probability 0.006. |

No value will be changed after a registered run has been seen. Any change
before that is an addendum with its reason.
