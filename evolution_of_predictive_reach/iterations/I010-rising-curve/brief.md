---
id: I010
date: 2026-12-18
question: Q0.1, Q4.1, Q5 (order of inquiry, steps 1 and 2)
scope: possibility of holding a record, copying and variation supplied; selection not supplied as a rule; no predictor supplied
standard: existence, with one registered prediction towards explanation
models: [M02-prepared-capture (new)]
seeds: registered in prereg.md
status: proposed
verdict: pending
---

# Brief: the rising curve

## The fundamental question (verbatim, from `programme/FUNDAMENTAL-QUESTION.md`)

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

And the one thing to show, in the owner's words:

> The only thing I want to show is that in a driven kinetic thermodynamic system that supports encoding information about the environment in subsystems, there is a way to show that that environmental information quantity can increase naturally so if you play such a system forward you see rising quantities of encoded environmental information. Everything else follows as paths towards why that would be not just permitted by the second law, but inevitable in some way, when the surrounding environment supports it.

This iteration serves: **directionality** and **limits**, and the first half of
the central hypothesis (information opens free energy that is otherwise out of
reach). It produces the curve and tests one stated condition for where the
curve stops. It does not address emergence of record-holding, localization,
recurrence, or compression and reach, and says so below.

## Question

In a driven system whose structures can hold a record and are copied with
variation, where fuel can be captured only by a structure that was prepared
for it before it arrived, and nothing in the rules mentions prediction:

1. Does the predictive information held by structures rise from zero when
   the system is run forward, beyond what a reader that does not adapt holds
   and beyond what a matched population holds in which the record affects
   nothing?
2. Does it stop where a stated condition says it should: a further internal
   state is kept only when it raises the fraction of arrivals a structure is
   prepared for by more than it raises the cost of a copy?

These are steps 1 and 2 of the order of inquiry (`programme/programme.md`,
leaf 6.3), with a prediction registered for the limit (section 5).

## Why this one now

The programme has one target, a curve, and no model that meets the
requirements for producing it ("The one thing to show", items 1 to 5). Every
model of 18 December offered its whole supply to any consumer, so none posed
the premise of the hypothesis. This iteration builds the smallest system that
does pose it and measures the curve to the standard the programme set.

Whichever way it comes out:

- **The curve rises beyond both controls and stops where predicted.** The
  programme has its object: a system, a measurement and a quantitative
  condition for accumulation. Steps 3 to 5 of the order of inquiry (use,
  cause, where the next opportunity comes from) then have something to act
  on.
- **It rises but stops short of, or beyond, the prediction.** The condition
  is wrong or incomplete, and the manner of failure says which part: the
  account of what pays, or the account of what variation can reach in the
  time available.
- **It does not rise beyond the controls.** Even with the premise posed as
  directly as possible, copying with variation is not enough in this class.
  That would send the programme to the kinetics of variation before anything
  else.

## The system in brief

Full rules are in `prereg.md`. In outline:

- A reactor with a fixed number of sites. Each epoch the inflow delivers fuel
  in one of two forms. Which form is decided by a fixed stochastic source
  that nothing in the reactor affects.
- A structure captures a quantum of fuel only if it was already prepared for
  the form that arrives. What it is prepared for is fixed by its internal
  state before the fuel arrives. Fuel not captured in its epoch leaves in the
  outflow. Fuel is offered in excess: what limits capture is preparation.
- After each arrival, a structure's internal state changes according to its
  own transition table and the form that arrived.
- A structure that has captured enough makes a copy, which displaces a
  random occupant. A copy costs more for a structure with more internal
  states. Copies vary: a transition changes, a prepared form flips, a state
  is added or removed. Structures decay at a constant rate.
- Every structure starts with one internal state and therefore holds no
  information.

No rule refers to prediction, information or complexity. There is no fitness
function and no selection step: a structure persists by capturing fuel and
being copied.

### What is supplied and what is not (leaf 0.2)

| Capacity | Status |
| --- | --- |
| Holding a record | The possibility is supplied: a structure can have internal states that its exposure to fuel changes. At the start no structure has more than one state, so no record is held. States are added only by variation. |
| Copying | Supplied. |
| Variation | Supplied, with stated kinds and rates. |
| Selection | Not supplied as a rule. Differences in persistence come only from capture and copying. |
| A predictor | Not supplied. The form of a possible predictor is: a finite table from (state, arriving form) to next state. That architecture is a choice and is declared as one. |
| The premise of the hypothesis | **Built in, deliberately.** Capture requires preparation before arrival. Mathematically that is a reward for a correct guess of the next form. A constant guess already captures half the supply, so the imposed benefit is for capture in excess of one half. No rule computes or refers to information, and no structure that earns the excess is supplied. |

**What kind of result this can be.** A conditional existence test: given such a
gate, do variation and turnover produce sustained accumulation, how far, and
where does it stop? It cannot establish why such a gate would arise or recur.
That is the owner's "when the surrounding environment supports it" taken as
given, and it is where the central challenge of the programme begins.

The origin of record-holding is not addressed. Because states arise here by
a supplied rule of variation, nothing in this iteration bears on abiogenesis
or on the boundary of memory.

## Four fuel sources

Chosen so that the amount there is to know differs in kind. All numbers are
exact and come from `design/fuel_source_tables.md`.

| Source | Law | Bits about the next form in the last 1, 2, 4, 18 forms | What it is for |
| --- | --- | --- | --- |
| `no_structure` | Independent fair forms | 0, 0, 0, 0 | Nothing to know. Control. |
| `one_step` | Repeats the previous form with probability 0.62 | 0.0420, 0.0420, 0.0420, 0.0420 | Everything knowable is in the last form. An immediate ceiling. Control. |
| `two_step_delay` | Repeats the form of two epochs earlier with probability 0.8 | 0, 0.2781, 0.2781, 0.2781 | The last form says nothing; the one before says everything. A ceiling reached in three steps. |
| `hidden_regime` | A regime that switches with probability 0.02 per epoch sets the usual form; each delivery departs from it with probability 0.25 | 0.0420, 0.0660, 0.0940, 0.1199 | More to know the more is remembered, with diminishing returns. The whole past holds between 0.1199 and 0.1202 bits (lower and upper bounds in the design tables); no finite record holds all of it. |

`two_step_delay` and `hidden_regime` are the sources with more structure
than a one-form reader can hold, which the programme requires (item 2).
`one_step` has the same relation between successive forms as `hidden_regime`
and nothing beyond it, so the pair isolates what further structure adds.

### The decisive comparison

Proposed by the independent review and adopted as the main diagnostic.
`hidden_regime` and `one_step` both repeat the previous form with probability
0.62. For any structure, score the **information beyond the last form**: what
its internal state says about the next form once the last form is already
known. Under `one_step` this is exactly zero for every table, because the last
form is all there is. Under `hidden_regime` a one-form reader also scores
zero, and anything above zero is a record of history that simple tracking
does not have. A real population that holds more than a small tolerance of
it has gone beyond tracking, and a gain in it over the matched neutral
population is tested separately. Only a real population that does not
exceed the tolerance is described as tracking: failing to beat the shadow
in this quantity is not evidence of tracking, since by the chain rule any
structure that clears the one-form reader's level already holds something
beyond the last form (`prereg.md`, Claim 1).

## What the design calculation already shows

Done for this proposal without running any population
(`design/characterise_fuel_sources.py`; every transition table with one to
four states examined exactly).

1. **There is a ladder, and it differs by source.** The largest fraction of
   arrivals a structure can be prepared for, by number of internal states:

   | Source | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | `one_step` | 0.5000 | 0.6200 | 0.6200 | 0.6200 | | | |
   | `two_step_delay` | 0.5000 | 0.5833 | 0.7167 | 0.8000 | | | |
   | `hidden_regime` | 0.5000 | 0.6200 | 0.6429 | 0.6784 | 0.6845 | 0.6917 | 0.6896 |

   (`hidden_regime` beyond four states: saturating counters, a lower bound.)
   The fuel a one-state structure cannot reach is half the supply. With four
   states it is 20% in `two_step_delay` and 32% in `hidden_regime`.

2. **Variation alone produces information.** Transition tables drawn at
   random (and scored from internal state 0, the convention of the design
   calculation) hold predictive information: with sixteen states, a median of
   0.033 bits in `hidden_regime` (27% of what there is to know) and 0.023
   bits in `one_step` (55%). A structure driven by the fuel holds a record
   of it whether or not the record does anything. So a rising curve is not
   evidence by itself, as P24 already warned for capacity, and the matched
   neutral population is a necessary control here and not a formality.

3. **A benchmark for where the rise stops, stated before any run.** It is a
   prediction and not a derived optimum: it ignores charge lost when a
   structure is displaced or decays, and the timing of captures. If
   copies per epoch are proportional to (prepared fraction) / (cost of a
   copy), and the cost of a copy is proportional to 1 + (cost per state) ×
   (number of states), then a further state is kept only when it raises the
   prepared fraction by a larger factor than it raises the cost. For
   `hidden_regime` this predicts four to six states at a cost per state of
   0.01 and two states at 0.08. For `two_step_delay` it predicts four states
   at either cost, and for `one_step` two. The registered predictions in
   `prereg.md` follow from this and can fail.

## What is already known

From the ledgers:

- **K01, K02.** Without feedback, what a structure holds about its
  environment's future is capped by its memory and by the environment's own
  predictability. Here: at most log2(number of states), and at most the
  right-hand column of the source table. The curve cannot exceed these, and
  a result that merely reaches them in `no_structure` or `one_step` is not a
  finding.
- **K09.** A threshold for persistence of predictive information under a
  stated reinvestment law (return over cost above one). The condition in
  point 3 above is the same idea in this system's kinetics: derived from
  rates, per added state.
- **P24.** A frontier of heritable capacity rises with no advantage to
  capacity. `lib/frontier_null.py` holds a null and a rank test.
- **P21 to P23.** Under a shared, well-mixed supply the value of shared
  information is used up. Avoided here by design: fuel is in excess and what
  a structure captures takes nothing from another. That is a restriction,
  and recurrence under competition is left for later.
- **X11.** In earlier ladder models the steps were placed by hand. Here the
  steps are properties of a fixed source and of finite tables, computed
  before any run. They are still properties of sources chosen by us.

From the literature. Each of these was confirmed to exist and its abstract
read on 18 December; the full texts have not been read, and a literature
note on them is a deliverable of this iteration.

- [Marzen and Crutchfield 2018](https://doi.org/10.1103/PhysRevE.98.012408),
  "Optimized bacteria are environmental prediction engines". With a delay
  between sensing and action, the largest attainable growth rate is linear
  in the predictive information between a cell's inherited markers and
  future environments. This is the closest prior result. It optimises
  expected log growth over distributions of phenotypes under feasibility
  conditions (their equations 2 to 4). That is context for this iteration and
  not the optimum of this reactor, which has finite numbers, thresholds of
  charge and displacement. It does not run a population from no memory under
  kinetic rules with costs.
- [Rivoire and Leibler 2011](https://arxiv.org/abs/1010.5092), "The value
  of information for populations in varying environments". Mutual
  information bounds the growth value of information.
- [Hellman and Cover 1970](https://doi.org/10.1214/aoms/1177696958),
  "Learning with finite memory". Optimal finite-state machines for deciding
  between two hypotheses. `hidden_regime` is a switching version of that
  problem, and the finding above that counters are best up to four states
  should be checked against it.
- Adami, Ofria and Collier 2000 and Donaldson-Matasci et al. 2010, already
  in leaf 6.1 of the programme.

**What this adds beyond them.** Not a new phenomenon. That selection in a
varying environment can store information about it, and that at the optimum
growth and predictive information are tied, are known. What is missing, and
what the programme needs before it can ask its own question, is the curve
itself to the programme's standard: predictive information about a declared
future, held by declared structures, rising from zero under a fixed supply
law with no objective, scored exactly and on held-out histories, against
both controls, beside an independently counted fuel ledger, and with its
stopping point predicted in advance from the source and the cost. The
programme's own claim, that the process helps produce its next opportunity,
starts after this.

## What this iteration does not test

- **Recurrence.** The opportunities are fixed by the source. The ladder is
  finite or has diminishing returns, and nothing a structure does creates
  the next step. The strongest version of the hypothesis is untouched.
- **Use and cause** (steps 3 and 4 of the order of inquiry). Scrambling the
  relationship between structures and source, and removing the advantage of
  preparation while keeping costs and variation, are the proposed next
  iteration. In this system the second is cheap and its outcome may look
  obvious, which is a reason to register it properly and separately and not
  to fold it in here.
- **Localization.** One structure is the unit by construction.
- **Emergence of record-holding.** See the table of what is supplied.
- **Total entropy production.** The ledger counts fuel offered, captured and
  left unused. Captured fuel is spent on copies and lost at decay. Whether
  total dissipation rises depends on what happens to unused fuel downstream,
  outside the reactor. No claim is made, and Still's bound is not tested:
  the kinetics are coarse, with irreversible steps and no heat accounting.
- **Information per unit of dissipation.** An added internal state is fresh
  memory. Its only charge is a higher price for a copy, set by hand; nothing
  is charged for writing, resetting or maintaining a state, and no heat is
  counted. Where fresh memory enters a boundary uncharged, information
  gained and dissipation inside the boundary need not be linked at all
  (Takahashi and Hayashi 2026, Proposition 1; note in
  `literature/notes/takahashi2026-physical-intelligence.md` on `main`). So
  this iteration can relate held information to fuel captured, which it
  counts, and can say nothing about bits per unit of heat or about any
  Landauer-scale bound. A reactor with heat accounting would have to charge
  for memory before such a statement could be made.
- **Competition for fuel.** Excluded by offering fuel in excess.
- **Other architectures for a record** than a finite table.

## Context given to the builder

- `programme/FUNDAMENTAL-QUESTION.md`, `programme/programme.md` ("The one
  thing to show", leaves 0.1, 0.2, 4.1, 6.3), `WORKFLOW.md` ("How the code
  is written").
- Ledger entries K01, K02, K09, P24, X11.
- `design/` in this folder: the characterisation script, its output and the
  tables.
- `lib/mi.py` and `lib/frontier_null.py`.

## What to deliver (after the proposal is merged)

- `models/M02-prepared-capture/`: the simulation core in Rust using the
  standard library only (no downloaded crates; the random number generator
  is implemented in the model and tested against published reference
  values), `SPEC.md` stating the rules in sentences in the order the code
  applies them, parameter files, tests with known answers.
- `lib/finite_table_information.py` (Python): exact predictive information
  and prepared fraction of a transition table under a source, with tests
  whose answers are known in closed form.
- Before any registered run: the exhaustive table extended to five states
  (and six if it can be done), committed as an addendum. The registered
  bands are recomputed from it by the formulas in `prereg.md` and by nothing
  else.
- In the model: a neutral shadow table at every site, the recording of each
  structure's state before every arrival, and the mutation-free invasion
  tests, all as specified in `prereg.md`.
- The registered runs, the analysis, and `report.md`.
- A literature note on the four papers above, from their full texts.
- `review.md` from an internal reviewer who did not build the model: reruns
  of a sample of runs, the order of commits, and whether the code reads as
  `WORKFLOW.md` requires.

## Budget and stop rule

About 140 long runs and 100 short ones, each a few minutes or less on the
present two cores. No further compute is needed. If the tests with known answers
fail, or the check of the sampled estimate against the exact value fails,
stop and report. Do not change a parameter after a registered run has been
seen. Do not widen the question: the next steps are a separate proposal.
