# Reproductions

Published models, rebuilt by us, checked against the numbers their papers
report, and then probed with the programme's own measurements. Proposed by
the programme owner on 19 December 2026 (decision D022).

## Why

From `programme/FUNDAMENTAL-QUESTION.md`:

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

Until now nearly everything the programme calls known has been read, often
in part, and nothing has been rebuilt. The errors of 18 December came
mostly from reasoning on top of results we had not reproduced. A rebuilt
model gives three things a note cannot: code that is checked against an
answer somebody else published; a working system on which our own quantity
can be measured; and a part that later models can be assembled from.

This also answers a weakness the independent review found in the first
experiment proposed (I010): its gate and its costs are rules we wrote.
Several published models pose the same premise with full energy accounting.

## Rules for every reproduction

1. **Name the target before building.** The brief states the exact
   published equation, figure or number to be matched, and how close counts
   as a match. A reproduction with no stated target is not started.
2. **Read the paper in full first.** The brief records how each paper was
   read. A paper read only in part is marked, and the builder reads the
   rest before writing code.
3. **Match, then take one step beyond.** Once the target is matched, make
   one registered measurement of the programme's own quantity on that
   system. One step, stated in the brief, tied to a part of the fundamental
   question. Not an open-ended exploration. To keep it to one step the
   brief registers: the version of the paper; the range of parameters; the
   tolerances; and the one outcome that would change the next decision. An
   unexplained mismatch with a published target stops the step beyond and
   leaves the ledger entry open.
4. **Say what the model does not show.** Each paper answers its own
   question. The brief says which part of ours it bears on and which parts
   it leaves untouched.
5. **Record the status.** A ledger entry that rested on reading is marked
   reproduced, or corrected, when the reproduction is accepted.
6. **Build to the shared layout**, so that models can be combined later.

## Shared layout

```
reproductions/
  README.md                       this file, with the table below
  R00N-<slug>/
    brief.md                      the proposal: papers, targets, match criteria, the step beyond
    SPEC.md                       the model's rules in sentences, with a table from the paper's symbols to our names
    parameters/                   one named parameter file per run
    <code>                        Python for exact calculation and analysis; Rust for simulation cores
    tests/                        known answers, including the paper's own numbers
    report.md                     what matched, what did not, the step beyond
    review.md                     an internal reviewer's reruns
lib/
  environment_processes.py        hidden Markov sources shared by every model (to be built from I010's design script)
  information_measures.py         exact mutual and conditional information for finite chains
```

Code follows `WORKFLOW.md`, "How the code is written": Python and Rust
only, meaningful names for every variable and structure, small named
functions in place of deeply nested loops, parameters in files.

## How reproductions move through review

One proposal pull request can cover several reproductions (this one covers
three). Each reproduction then has its own results pull request. Both are
reviewed as in `WORKFLOW.md`.

## The track

| ID | Papers | What is rebuilt | Part of the question it bears on | Status |
| --- | --- | --- | --- | --- |
| R001 | Still et al. 2012; Quenneville and Sivak 2018 | A driven two-state system with heat accounting: the equality between wasted work and memory that does not predict | Why prediction is efficient (the owner's point 2): a loss that prediction avoids. It does not price a record. | Proposed |
| R002 | Boyd, Mandal and Crutchfield 2017 (two papers) | An engine that extracts work from temporal correlations only if it has memory | Free energy that is out of reach without information: the first half of the central hypothesis, with thermodynamics | Proposed |
| R003 | Marzen and Crutchfield 2018 | A growing population whose best growth rate rises by the predictive information its memory holds | The growth benefit of a memory before any cost of memory is charged: one side of the second half of the central hypothesis | Proposed |

**Order.** R002 first: it tests access to work from correlations directly.
R001 isolates a loss. R003 measures a gross benefit.

**What none of the three shows.** In each, the response to the environment
is supplied by us or optimised from outside. None shows progressive
accumulation, and none contains a mechanism that would select for it. Both
remain open after all three.

### Queued, not yet proposed

Each has a note in `literature/notes/`; the depth of reading is recorded
there, and each is read in full before it is proposed.

| Candidate | Why |
| --- | --- |
| Net work with and without a record in the same apparatus (source to be chosen) | Proposed by the independent review as the next step for leaf 1.3: the same engine at matched input, cycle time and load, with writing, retention, reset and external drive all accounted for. The margin is what a record is worth net of what it costs; I010 can then ask what that margin buys in persistence. |
| Kolchinsky and Wolpert 2018, with Sowinski et al. 2023 | A test of whether information is used: scramble it and measure viability. Step 3 of the order of inquiry. |
| Kachman, Owen and England 2017; Chvykov et al. 2021 | Driven matter settling into states matched to its drive, with no heredity. The boundary of memory. |
| Tagkopoulos et al. 2008; Adami, Ofria and Collier 2000 | Anticipation and stored information rising under selection. The nearest published rising curves. |
| Goldt and Seifert 2017 | Information learned bounded by dissipation. Needed before any model with heat accounting charges for memory. |
| Ehrich and Sivak 2023 | Energy and information flows in an autonomous engine. Needed for the ledger wording on returns at one temperature. |
