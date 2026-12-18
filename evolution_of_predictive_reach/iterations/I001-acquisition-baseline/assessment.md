---
id: I001
date: 2026-12-17
status: assessed
verdict: supported
---

# Assessment: acquisition baseline

Assessed under the autonomy delegated by the programme owner on 17 December
(decision D013), using the independent review in `review.md`. For review at
the next checkpoint.

## Verdict

Supported, with the claims narrowed as the review requires. The iteration is
reproducible and its pre-registration preceded its runs. Its headline as first
worded does not stand.

## What is now known

Scope: physics alone. Standard: existence, in one model (M01, one dimension,
one parameter set). Observer removal leaves the dynamics unchanged.

1. **Correlation with the drive is held by the medium as well as by the
   pulses.** In M01, self-organised pulses carry information about their feed,
   and so does the depleted substrate between them, in comparable amounts with
   the pre-registered descriptors. Acquisition therefore cannot be the
   programme's claim. This is a physical instance of K03.
2. **Under a Markov drive, predictive information is memory of the present,
   relayed through the drive's own statistics.** Verified under every variation
   the reviewer tried. This restates K01 and K02 with a sharper bound. It is
   not a new principle.
3. **"Pulses hold no more than passive medium" is not resolved.** At zero lag
   both sit at the ceiling. With more noise, on identical rows at one step of
   lag, or once a pulse's age is counted, pulses hold more. The lag-zero
   passive result is built into the model's feed term and is a calibration,
   not a finding.
4. **Under a travelling drive, the local future is not determined by the local
   present, and information about it is held over a horizon of about 10 length
   units.** The short-lead result survives a stricter null. The argument that
   the horizon is transport length over pattern speed predicts the decay with
   lead and underpredicts the dependence on speed.
5. **Activity leaves a record in the substrate that is specific to it for
   about 320 time units.** Beyond that, the profile adds nothing to the current
   positions of live pulses. That no trace exists without consumers follows
   from the form of the feed term and is specific to M01.
6. **The no-feedback assumption behind K01 and K02 holds for the feed and
   fails for the substrate**, because the pulses deplete it. The substrate is
   the part of the environment where those ceilings do not apply.

## What was wrong with the process

- The brief did not give the builder the July manuscript, so items 1 and 2
  were re-derived. Fixed by rule 8 and `log/known-results.md`.
- Most pre-registered expectations replicated a pilot run at the production
  parameters, so they were weak tests. In future, pilot at different
  parameters or pre-register before information values are seen.
- The comparison in item 3 could not have failed in the interesting direction.

## Changes to the log

- `log/index.md`: add I001.
- `log/principles.md`: add P07 (horizon under a travelling drive) and P08
  (substrate record) as candidates in one model. No entry for relayed memory:
  it is K01 and K02.
- `log/dead-ends.md`: add X08 (comparing subsystem and medium at the ceiling)
  and X09 (pre-registering after a pilot at production parameters).
- `log/known-results.md`: note under K01 to K03 that I001 gives a physical
  instance and where the no-feedback assumption fails.

## Changes to the programme

None. The result supports decision D002: the first new claim is function.

## Hints for the theory

- The ceilings K01 and K02 need no feedback from subsystem to environment. In
  M01 the feed has none and the substrate has plenty. Any growth of predictive
  information beyond those ceilings has to come through the part of the
  environment the subsystem alters.
- Where the environment is spatially extended and moving, "the future here" is
  "the present elsewhere". Reach in space and prediction in time are then the
  same quantity, with a horizon set by transport.
- Whether a subsystem holds more than passive medium depends on noise and on
  history-dependent descriptors such as age. The interesting comparison is off
  the ceiling.

## Next

No new model iteration until the groundwork is complete (D012). The
reviewer's requested repairs (matched rows, tests of the estimator near the
ceiling, conditional estimates for the record, a within-run null) are carried
into the next iteration that uses M01.
