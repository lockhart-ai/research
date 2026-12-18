# I002 review: rules stated before the reviewer's own runs

Written and committed by the reviewer before any of the runs below was
started and before the stored per-window values of the travelling drive were
opened. At this point I have read the report, the pre-registration, the code
and the builder's tables; I have run the model's tests and my own restart
checks, and nothing else.

## R1. Constant drive, fresh histories (calibration)

Code reading says the twin and the independent run are exchangeable under the
constant drive: the drive stream is not used, both are separate runs from the
same initial condition with their own noise seeds, and every arm continues
under the noise stream of the third run. The expected difference is exactly
zero unless the seeds are correlated or the driver treats the two arms
differently.

Run: 96 histories, seeds 25001 to 25953 (`configs_review.json`, condition
D0r), the builder's driver unchanged, forks at 2000 and 2600, drive arms
only, continuation 200 (the measure is the pulse count over (0, 200], which a
longer continuation does not change).

Rule, the pre-registration's own: the calibration fails if the 95% Student
interval over the 96 histories of independent minus twin, pulse count over
(0, 200], excludes zero and the estimate exceeds 1% of the count in
magnitude. Beside it: a two-sided sign test over the 96 histories, and the
pooled estimate over all 126 histories (the builder's 6 and 24 and my 96).

Reading fixed now. If my 96 pass the rule and the sign test gives p > 0.05, I
accept chance as the reading of the builder's first six. If my 96 give an
interval that excludes zero, there is an asymmetry in the driver or the
seeding and no contrast of one per cent or less in the report stands until it
is found. With a per-history standard deviation of about 3% of the count (the
builder's 30), 96 histories resolve 0.6% (half-width), so a bias of the size
of the pooled estimate (+0.75%) would be seen with a probability of about
two thirds, and one of +1.4% almost surely.

## R2. Markov drive, forks at a switch instant

The report calls the whole drive effect "tracking of the present feed level,
not prediction". Under the Markov drive the present level is also the only
predictor of the next one. A fork at a switch instant separates the two
words: the twin's fields match the levels of the interval that has just
ended, the levels in force from the fork on are redrawn (each kept with
probability 0.9), and so whatever the twin's fields are worth, they are worth
it only through the correlation of the old levels with the new ones.

Run: 8 histories, seeds 27001 to 27073 (condition D1s), forks at 2000, 2600,
3200 and 3800, arms untouched, twin and independent, continuation 600.

Expectation stated now: independent minus twin, pulse count over (0, 200], is
negative and of the order of the builder's inside-interval value scaled by the
persistence of a level across one switch (correlation 0.8): between -10% and
-20%. With 8 histories the half-width will be about 8%. If the value came out
at zero, the effect would be a relation to the level in force and to nothing
after it; if it comes out as expected, the effect is the value of a forecast
by persistence, and "not prediction" is the wrong wording for it.

## R3. The ring's own seam under the travelling drive (stored data)

The travelling pattern enters the ring at x = 0, so in every untouched run the
first window of 25 length units has an upstream neighbour (the last window)
whose feed is unrelated to what will arrive, and the last window has a
downstream neighbour unrelated to what has just left. These are the comb's
roles U and D, present since time zero, with no intervention. The stored
per-window counts at the fork instants (untouched arms, 12 histories, 8
forks) give their stationary pulse numbers.

Expectation stated now, from the report's reading that a seam raises the
pulse number and more so for role D: the last window holds more pulses than
interior windows (2 to 29), by more than the comb's +3.4% because the comb's
effect was still growing at 400; the first window holds somewhat more than
interior windows and fewer than the last. If instead the first window holds
clearly fewer pulses than interior windows, the stationary effect of an
unannounced arrival is a loss and the comb's early gain is a transient.
Intervals: Student t over the 12 histories, forks averaged first.

## R4. Bootstrap

Headline intervals are recomputed by resampling histories with replacement
(20000 resamples, percentile intervals), from the committed per-arm outputs
with my own code, not from `results.json`.

## R5. The record specific to a run's own pulses (added before it was run)

Added after R1 to R4 were run and after two descriptive checks that involve
no outcome under intervention (`substrate_profile.py`, `twin_overlap.py`):
under D1 the twin's pulses sit where the run's own pulses sit (78% of the
run's pulse cells are pulse cells in the twin; substrate fields correlate at
0.85), so twin minus untouched cannot test the part of the record that is
specific to where a run's own pulses are. A probe, again with no outcome
under intervention, showed that a run under the same drive realisation
started from 13 initial pulses instead of 16, with another noise seed, has
pulse positions about as unrelated to the run's as the density of its
regions allows (58% of pulse cells shared, against 78% for the twin and 30%
for the independent run; substrate correlation 0.63).

Run: the 12 production histories of D1 (seeds as in `runs/configs.json`), the
four inside-interval forks, continuation 200. For each: A, its twin, and a
run C (drive seed of A, noise seed s0 + 5, 13 initial pulses). Arms:
untouched; substrate replaced beyond r of A's pulses from the twin and from
C, for r = -1 (whole ring), 0 and 2. The twin arms repeat stored production
arms and must reproduce their stored pulse counts exactly.

Contrast: C-donor minus twin-donor, pulse count over (0, 200], percent of the
untouched run, Student t over the 12 histories. This is the value of the part
of the record tied to the positions of a run's own pulses, with the drive
history, the region densities and the kind of change held equal.

Rule stated now. The report's sentence "the part of the record specific to a
run's own pulses has no detectable value" is supported if all three intervals
include zero. It fails if the interval at r = -1 or r = 0 excludes zero. I
expect a non-zero value at r = -1 and r = 0, of a few tenths of a per cent to
about one per cent, because an unrelated arrangement puts undepleted substrate
next to the run's pulses (substrate profile); I do not predict the sign. At
r = 2 I expect less.
