# I002, post hoc: Markov drive, forks at a switch instant

Written and committed before the run. Not part of the pre-registration: this
run was asked for by the independent review (`review.md`, required change 1)
and by the assessor, and is reported as post hoc.

## Why

All pre-registered forks under the Markov drive D1 are 50 time units into a
switch interval, so the level in force at the fork is certain to last 50 more
time units. The report read the resulting effect as tracking of the present
level. The reviewer's point is that fields matched to a level are worth
something only in so far as that level goes on. A fork at a switch instant
separates the two: the twin's fields match the levels of the interval that
has just ended, and every level is redrawn at the fork, each kept with
probability 0.9. Under the unstructured drive D3 the same fork phase gave
zero (+0.4% [-4.3, +5.1], pre-registered calibration), because there the old
levels say nothing about the new ones.

## What I have already seen

The reviewer's own run of this design: 8 histories, seeds 27001 to 27073,
independent minus twin -13.2% [-19.7, -6.6] in pulse count over (0, 200],
lineage survival to 200 lower by 0.221. This run is therefore a replication
with fresh seeds from the builder's driver, not a blind test.

## Run

`runs/configs_d1s.json`, condition D1s: 12 fresh histories, seeds 28001 to
28113, model parameters and driver as in production, forks at 2000, 2600,
3200 and 3800 (switch instants), arms untouched, twin and independent,
continuation 600. Analysed by the unchanged `analysis/analyse.py`.

## Measure and rule

Independent minus twin, number of live pulses, mean over (0, 200], percent of
the twin arm; Student t over the 12 histories, forks averaged first.

- The reading "the value of the relationship exists through the persistence
  of the level" is supported if the 95% interval excludes zero on the
  negative side.
- If the interval includes zero, the reviewer's result is not replicated and
  the report will say so and keep both numbers.

## Expected size, stated now

The correlation of a region's level across one switch is 2 x 0.9 - 1 = 0.8.
At a switch instant the twin's fields match the new level in nine regions of
ten, the independent fields in five of ten, so the mismatch that the
intervention adds is 0.8 of what it adds inside an interval. Inside an
interval the measured effect was -20.1%. Expected here: -16% (range -12% to
-20%), with lineage survival to 200 lower by about 0.18. The time course
should have the same shape as inside an interval: excess pulses in
currently-low regions lost within about 50 time units, the deficit in
currently-high regions closing only after about 100.
