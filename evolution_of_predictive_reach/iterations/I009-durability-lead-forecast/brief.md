---
id: I009
date: 2026-12-18
question: Q3.3 (with Q1.2, Q1.4 and Q5)
scope: heredity assumed; supplied predictors
standard: explanation
models: []
seeds: []
status: planned
verdict: pending
---

# Brief: durability, lead and forecasting under competition

## Question

The review of I006 left one thing undone and named it: a joint account of
durability, lead and forecasting under competition. Larger, more durable
consumers turn over more slowly and so commit further ahead (if loss scales
as a surface, or once heredity acts on durability). A consumer that commits
further ahead has less information available at its own lead, and with free
entry the fastest consumers take the value of any shared forecast. So is a
forecast what lets a long-lead design persist under a fluctuating supply,
and does that make a loop?

In I003's framework (a well-mixed stock with carry-over, mass-action uptake,
a fixed external feed), with consumer designs that differ in size, answer by
derivation and by mass-conserving nonlinear simulation:

1. **Which designs persist with no forecast at all?** Designs that differ in
   size, with loss set by a stated law, share one fluctuating stock. Which
   win, which coexist, and what limits durability once a cost of durability
   is stated? This is the baseline every later claim is measured against.
   Give it for at least three loss laws (proportional to capacity; through a
   surface; one other with a physical motivation) and for supplies with one
   timescale, several, and long memory.
2. **What does a forecast change, for whom?** Give each design a forecast of
   the supply at its own lead, valued by matched removal. Does the forecast
   decide whether a long-lead design persists, where a reacting design of
   the same size does not? Is the effect larger for larger designs in
   absolute terms, per unit of capacity, and net of a cost of memory that
   does not scale with size (state that assumption; X23)? What does the
   buffering that comes with size do to it?
3. **Who keeps the value?** I006 found that a lone late committer keeps the
   structure shorter than the crowd's lead and that a crowd of late
   committers takes everything. With designs of several leads present, each
   forecasting, which keeps what? Does grading by lead persist (do fast and
   slow coexist), and on what does that depend?
4. **Is there a loop?** With heredity acting on size and on memory, does the
   population move toward larger, slower designs that hold more predictive
   information, compared with the same population denied forecasts (the
   ablation of leaf 6.4) and with the neutral null of `lib/frontier_null.py`
   (rank against shadow traits)? If it moves, what stops it: the supply's
   own predictability at the lead, the cost of durability, the fast taking
   the value, or the fixed supply?
5. **The class.** For each result state the class of models it covers and
   the nearest class it does not. Do not state an exclusion beyond the class
   tested.

## Why this one now

It is the second of tonight's two leads on self-reinforcement, and unlike
the first it would tie the growth of predictive information to scale, which
is what a frontier that moves while most stay simple would look like. It is
also the first place tonight where anticipation, and not reaction, might be
necessary for persistence.

## What is already known

Read these first. State in the report how each constrained the work.

- **I006**: report, theory note, review (the whole of "Result by result" and
  "Bearing on the root"), the reviewer's scripts `review/R2*` (loss laws,
  displacement under heredity) and `review/R3*` (scale times forecastable
  fraction; the leaking store), and the assessment. Reuse the scripts,
  saying so. **I003, I005**: assessments and reviews.
- **P20 to P29**; **X19, X20, X22, X23, X26**; **P09** (loss avoidance over
  a fixed supply: say whether anything here is more than that); **P24** and
  `lib/frontier_null.py` (use it for question 4); **K09, K10, K14**; **K30,
  K33**; **KL01, KL07, D015** (one temperature; shares and persistence).
- Known ecology that this must not rediscover as new: the minimum-resource
  rule and competitive exclusion; coexistence of fast and slow consumers
  through relative nonlinearity and the storage effect; the scaling of
  turnover and mortality with size; life-history theory on generation time
  and environmental variability; bet-hedging against plasticity. Search and
  read before claiming novelty (search and fetch tools and the PubMed
  connector may be used; state reading levels). What is asked here that
  that literature may not have asked is what a forecast is worth to each
  design and who keeps it.

## Constraints

1. Pre-register before any calculation: the setting, the loss laws and
   supplies, parameter ranges, a stated expectation for each question, and
   for each expectation what result would contradict it.
2. Nothing placed by hand. The loss law, the cost of durability and the cost
   of memory are numbered assumptions, each varied, and each result says
   which it depends on. The lead of a design must follow from its turnover,
   not be assigned.
3. Keep apart: information available at a lead, information held, the valued
   part.
4. Baseline first. No claim about forecasts before the no-forecast outcome
   for the same designs is on the page.
5. No check that cannot fail: each script's header states what outcome would
   contradict the claim. Exact information, not Gaussian equivalents.
6. Every main result over the pre-registered ranges, with the fraction of
   the range in which it holds and the cases where it fails.
7. Where it stops, say exactly where and why. Space is out of scope; say
   what a spatial version would change.

## Context given

- Programme snapshot: `programme/2026-12-18-programme.md`
- `README.md` rules 1 to 9 and the templates

## What to deliver

- `prereg.md`, committed first
- `theory/I009-durability-lead-forecast.md`, assumptions numbered
- `iterations/I009-durability-lead-forecast/checks/`
- `report.md` from the template, with "Relation to what was already known"
  and "Novelty"

## Budget and stop rule

About three hours. One process; runs of seconds to a few minutes; other
agents share two cores. Commit and push work in progress often. Return with
a result or a blocker. If the five questions cannot all be done in the
budget, do 1, 2 and 3 properly and say what remains of 4.
