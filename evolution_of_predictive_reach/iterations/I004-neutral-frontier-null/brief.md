---
id: I004
date: 2026-12-18
question: Q4.1
scope: heredity-assumed
standard: explanation
models: []
seeds: []
status: planned
verdict: pending
---

# Brief: the neutral null for a moving frontier

## Question

For a population with heritable capacity and no advantage to capacity, what
is the distribution of the sustained maximum capacity as a function of
variation rate, population size and time? ("Smallest next question" of
`knowledge/Q4.1.md`.) The deliverable is a null against which any later claim
of a driven frontier can be tested, with a stated procedure for the test.

"Sustained maximum" is the programme's frontier (leaf 4.1): the greatest
capacity held over an interval under a persistence criterion fixed in
advance. It is not a record high.

## Why this one now

Section 4 of the programme asks why the frontier might move while most stay
simple. Growth laws, acceleration and the mean cannot tell a driven frontier
from the tail of a diversifying population (X01, K07, K08). No source
computes the sustained maximum under matched neutral branching for any model
here (`knowledge/Q4.1.md`, section 5). Without this null, no frontier result
from a later iteration can be interpreted. It is rank 4 in
`knowledge/gaps.md` and needs no simulation campaign.

## What is already known

Read these first and do not re-derive them. State in the report how each
constrained the work.

- `knowledge/Q4.1.md` in full, including what was and was not read of Roberts
  2013 (the leading particle of branching Brownian motion; unlimited growth
  in numbers and no cost of position, so a warning and not the matched null)
  and McShea 1994 (three tests that separate a driven from a passive trend:
  a rising minimum, an excess of increases among ancestor and descendant
  pairs far from the boundary, and skew in subclades drawn from the tail;
  abstract only).
- X01 (growth-law signatures were an artefact), K07, K08, K20, P16, P15, P03.
- Leaf 6.4 of the programme: the comparison that would count holds supply,
  costs, variation, population history and time fixed and removes only the
  advantage of forecasting.
- N002 and decision D017: capacity held, capacity held with the record, and
  capability on a common task are reported separately.

What this adds: the distribution of the sustained maximum under neutrality
for a population of limited size, with a lower bound on capacity and with a
cost of capacity, and a test procedure built on it.

## Constraints

1. Treat at least these cases, each stated with its assumptions: (a) fixed
   population size, capacity changing by heritable steps up and down, a
   reflecting lower bound at the simplest viable form, no cost; (b) the same
   with a cost of capacity that rises with capacity (a neutral case is then
   one in which capacity brings cost and no return, which is the right
   comparison for an ablation of forecasting); (c) a growing population, to
   connect with the branching results.
2. Give the mean, the spread and the tail of the sustained maximum, for a
   persistence criterion with a stated window, and how each scales with
   variation rate, population size and time. Say which statements are
   proved, which are derived under an approximation and which rest on
   simulation.
3. Say which observable statistics separate a driven frontier from this
   null, and which do not. Include McShea's three tests and say what each
   becomes for a sustained maximum. Give the power of the comparison for a
   plausible effect size.
4. Use published results where they exist (extremes of branching random
   walks; fronts in populations of fixed size; neutral trait clouds). Cite
   them with what you read and at what level. Search tools may be used;
   fetch only addresses a search returns; never wait on an approval. Do not
   present a published result as new.
5. Check every formula with a small simulation or an exact computation, and
   commit the scripts.
6. Write the test as a procedure a later iteration can follow without
   reading the derivation.

## Context given

- Programme snapshot: `programme/2026-12-17-programme.md`
- Log entries to read first: `knowledge/Q4.1.md`, `knowledge/gaps.md`,
  `log/known-results.md`, `log/principles.md`, `log/dead-ends.md`,
  `literature/alerts.md`
- `README.md` rules 1 to 9 and the templates. The prereg states, before any
  calculation, the cases, the statistics and what each outcome would mean.

## What to deliver

- `prereg.md`, committed first
- `theory/I004-neutral-frontier-null.md`
- `iterations/I004-neutral-frontier-null/checks/`
- `report.md` from the template, with "Relation to what was already known"
  and "Novelty", and the test procedure as its own section

## Budget and stop rule

About two and a half hours. Checks must be light: one process, each run
seconds to a few minutes, because another agent is running simulations on
the same two cores. Return with a result or a blocker. Do not widen the
question.
