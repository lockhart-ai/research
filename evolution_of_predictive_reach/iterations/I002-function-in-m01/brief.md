---
id: I002
date: 2026-12-18
question: Q2.2 (with Q3.2 item 2)
scope: physics-alone
standard: existence
models: [M01]
seeds: []
status: planned
verdict: pending
---

# Brief: function in M01

## Question

In M01, does the persistence of pulses depend on the statistical relationship
between their state and their environment, and on the record earlier pulses
left in the substrate? Leaf 2.2, and item 2 under "Open" in
`knowledge/Q3.2.md`.

This is the function part of the root, in the only reading M01 allows
(decision D015): a subsystem's persistence depends on its information. It is
not a question about net gain or about free energy captured.

## Why this one now

Function has no evidence outside designed devices (`knowledge/gaps.md`, rank
1). Decision D002 made it the first new target. If persistence in M01 does
not depend on any relationship between pulses and their environment, nothing
in M01 can reinforce itself and the model has to change before sections 3 and
4 are attempted in it. If it does, the size and the time horizon of the
dependence tell us what a later iteration on self-reinforcement has to work
with.

## What is already known

Read these entries before designing anything. State in the report how each
constrained the design.

- **D015, KL01, KL07, alert C8.** At one temperature under chemical driving
  there is no net gain from information. M01 has a material budget and no
  energy budget. Report persistence and substrate consumption. Make no claim
  about free energy, work or gain.
- **K12, K16.** The template for a function test: remove the informational
  content, hold everything else fixed, measure the change. Both are designed
  devices. This iteration would be the first such test on a self-organised
  subsystem.
- **Kolchinsky and Wolpert 2018** (`literature/notes/`, and the terms table in
  the programme): the value of information is the change in viability when
  the statistical relationship between system and environment is destroyed
  while each keeps its own statistics. Use this as the definition.
- **I001 and its review; X08, X09; alert C25.** Pulses and passive medium
  both sit at the drive's entropy ceiling at zero lag. Do not compare
  information there. Do not pre-register expectations after a pilot at
  production parameters. If any information estimate is reported, calibrate
  the estimator on synthetic cases with a known answer first, and work on
  matched rows off the ceiling.
- **K01, K02.** For a drive that is a first-order Markov chain with no
  feedback (D1, D3), the future is predicted only through the present. A
  dependence of persistence on the drive's present state is therefore not
  evidence of prediction. Only two places in M01 escape these ceilings: the
  travelling drive D2, where a location's future is present upstream (P07),
  and the substrate, which the pulses alter (I001 assessment, item 6).
- **P08.** Consumption leaves a record in the substrate specific to past
  presence for about 320 time units. Whether anything uses it is untested.
  The forward-looking content of that record is not established (I001 review;
  `knowledge/Q3.2.md`).
- **P09.** In every hand-built model so far, exploitation raises the value of
  prediction only as loss avoidance. Expect the same here and say whether it
  is what you see.
- **Rule 7.** Nothing added to the model may refer to prediction or reward
  it. The interventions below are measurements made on forked copies of a
  run. They do not change the model's dynamics.

What this iteration adds: the first measurement of whether a self-organised
subsystem's persistence depends on its relationship to its environment, with
the perturbation itself controlled for.

## Design constraints

1. **Restart facility.** Add to `rd1d.c` the ability to write the full state
   (both fields, the drive's state and both random streams) and to restart
   from it, optionally with (a) a different drive stream from that moment,
   (b) the substrate or the autocatalyst field replaced from another state
   file, over the whole ring or over a mask. Test that write followed by
   restart reproduces the uninterrupted run bit for bit. Update `SPEC.md`.
2. **Twin-run control.** Every intervention is compared with a sham that
   makes the same kind of change without removing the relationship under
   test. The natural sham is a twin: a run with the same drive realisation
   and a different noise stream. Replacing a field with its twin's perturbs
   the state by about as much as noise does. Replacing it with a field from a
   run under an independent drive realisation of the same law removes the
   relationship as well. The effect of interest is the difference between the
   two, never the difference from the untouched run.
3. **Interventions.** At most three, chosen and fixed in the prereg. Two are
   required:
   - *Relationship to the drive.* Continue the fields under a drive
     realisation independent of the one that shaped them, against the twin
     sham. Under the constant drive D0 the difference must be zero: use it as
     the calibration that the method cannot manufacture an effect.
   - *Record substitution.* Replace the substrate outside the immediate
     neighbourhood of live pulses with the substrate from an independent
     history, against the twin sham, and vary the size of the neighbourhood
     left intact. This is the "smallest next question" of `knowledge/Q2.2.md`.
   A third is wanted if feasible, because it is the only one that isolates
   prediction from present-state tracking:
   - *Advance information.* Under the travelling drive D2, compare the fate
     of pulses when the feed sequence at their location arrives with its
     spatial precursor and when the same local sequence arrives without one
     (for example, the same levels imposed region by region at the moment of
     arrival). Same local supply over time, with and without information
     about it ahead of time. This is K12's matched intervention in M01. Say
     in the prereg exactly what is held equal and what is not.
4. **Viability.** Fix the measures in the prereg before looking at any of
   them under intervention: number of live pulses, total autocatalyst,
   survival of individual pulses to a stated horizon, and substrate
   consumption rate (the SPEC's stand-in for supply captured). Report the
   time course after the intervention, not only an endpoint, with intervals
   from independent forks.
5. **What would count.** State in the prereg what result would show that
   persistence does not depend on the relationship, and the smallest effect
   the design can detect. A null with a stated detection limit is a result.
6. **Separating the two readings.** If the drive intervention shows an
   effect, say how much of it is explained by pulses simply being where the
   feed is currently high. That part is tracking of the present, not
   prediction, and by K01 and K02 it is all there can be under D1 and D3.
7. **Attempted derivation.** Before production runs, write down a prediction
   of the size and duration of the effect from the model's timescales (pulse
   response about 1/kappa, substrate refill 1/F, division time, drive switch
   interval) and compare afterwards. Put it in `theory/`.

## Context given

- Programme snapshot: `programme/2026-12-17-programme.md`
- Log entries to read first: `log/known-results.md` (K01, K02, K12, K16,
  KL01, KL07), `log/principles.md` (P07, P08, P09), `log/dead-ends.md` (X08,
  X09, X11), `log/decisions.md` (D015), `knowledge/Q2.2.md`,
  `knowledge/Q3.2.md`, `knowledge/gaps.md`,
  `iterations/I001-acquisition-baseline/` (report, review, assessment)
- Models to start from: `models/M01-rd-spots/`, `lib/`
- `README.md` rules 1 to 9 and the templates

## What to deliver

- `prereg.md`, committed before any production run
- model changes with tests, and `SPEC.md` updated
- `runs/` (keep committed outputs under about 30 MB) and `analysis/`, all
  regenerable from one script
- `report.md` from the template, including "Relation to what was already
  known" and "Novelty"
- the derivation note in `theory/`

## Budget and stop rule

About three hours. Two CPU cores and no GPU, so simulation stays in C and
runs are sized to fit. Return with a result or a blocker. Do not widen the
question: no new model, no change to the model's dynamics, no information
estimates beyond what the function test needs.
