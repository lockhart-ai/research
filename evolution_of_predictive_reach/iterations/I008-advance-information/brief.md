---
id: I008
date: 2026-12-18
question: Q2.2 (with Q1.2)
scope: physics-alone
standard: existence
models: [M01]
seeds: []
status: planned
verdict: pending
---

# Brief: a clean test of advance information in M01

## Question

In M01 as built, does the persistence of pulses depend on information about
the feed's future that is available now somewhere other than at the pulse?
I002's test of this was confounded and gave no usable answer. Its reviewer
specified a design that removes the confound. This iteration runs that
design.

## Why this one now

It completes the function result for M01. I002 showed function in its
weakest form (a forecast by persistence, equal to reaction). The one place
where anticipation was possible in M01 is a feed whose future at a point is
present elsewhere. I006 (a derivation, under review) predicts no effect in
M01 as built, for stated reasons. A pre-registered null with a stated
half-width settles the question for this model and tests that derivation; a
non-zero result would be the first evidence of anticipation in a
self-organised subsystem and would have to survive the reviewer's caveat
that in M01 the cue is the supply.

## What is already known

- **I002**: report, review and assessment. The design to run is the section
  "A clean test of advance information" of
  `iterations/I002-function-in-m01/review.md`. Follow it as written: the
  jump-rotation feed option, the histories and arms, the measures, the three
  calibrations with their rule, the three primary contrasts with Bonferroni
  correction, and the statement of what would count. Depart from it only
  where it cannot be implemented, and say so in the prereg.
- **X24, X25, X08, X09**: a sham must not share what is being tested; an
  advance-information test must not change the present structure of the
  supply; pilot at parameters other than production.
- **K01, K02, P07, P26**; **D015, KL07, alert C8** (persistence and
  consumption only; no claim about free energy).
- **I006** (report, review and assessment; section on M01). Its review found
  that the percentages it gives for M01 rest on analogy and that one
  statement marked proved is false: M01's feed switches on a fixed clock,
  so time since the last switch is usable information (X27). In the jump
  design every region switches at the same instants in every arm, so the
  clock is the same everywhere; say so in the prereg. The one prediction of
  I006 a simulation can test is its displacement test: add it as a
  secondary, clearly separated analysis, with the direction and range the
  review specifies (the gaining arm is new(x) = old(x − d), with d of 6 to
  10 length units), if it can be run from the same histories without
  changing the primary design.
- **Rule 7**: the new feed option is a property of the environment chosen to
  pose the question. Nothing that acts on pulses may refer to the future of
  the feed. Declare the option in `SPEC.md` and test that the feed at each
  step depends only on the pattern and the step count.

## Design constraints

1. Pre-register before any production run: the design above, the
   expectation from I006, the detection limit expected, and the reading of
   each possible outcome, including the caveat that a neighbour that
   announces a high level also supplies substrate before it arrives.
2. All three calibrations must pass by the stated rule before any contrast
   is read. If the far-case calibration fails, widen the design as the
   review says and report it.
3. Implement the feed option in `rd1d.c` with tests: bit-identical behaviour
   of existing options; the rotation does what the specification says; the
   pattern has the stated pair counts.
4. Everything regenerable from one script; committed outputs under about
   30 MB.
5. Attempted derivation: before production, a short note predicting the
   size of the first contrast from substrate diffusion across a stationary
   boundary and the pulse response time. Compare afterwards.

## Context given

- Programme snapshot: `programme/2026-12-18-programme.md`
- `README.md` rules 1 to 9 and the templates
- Models: `models/M01-rd-spots/`, `lib/`

## What to deliver

- `prereg.md`, committed before any production run
- model change with tests; `SPEC.md` updated
- `runs/`, `analysis/`, one script to regenerate
- `report.md` from the template, with "Relation to what was already known"
  and "Novelty"
- the derivation note in `theory/`

## Budget and stop rule

About two and a half hours. Two CPU cores shared with light agents; the
integrator stays in C; at most two processes; long jobs in the background
with polling. Commit and push work in progress often. Return with a result
or a blocker. Do not widen the question and do not change the model's
dynamics.
