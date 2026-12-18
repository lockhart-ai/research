---
id: I008-theory
date: 2026-12-18
principles: [P26, P27, P07]
status: written before the production runs of I008; comparison added afterwards (2026-12-18)
---

# What a neighbour that holds the next level is worth: a reduced calculation

Written for I008 (brief, design constraint 5) before any production run, and
after the pilot at other parameters had been seen (the pilot's numbers are in
`iterations/I008-advance-information/prereg.md`). Script:
`theory/I008_lag_model.py`.

## Assumptions

1. **Substrate across a stationary boundary.** Within an interval the
   substrate is close to its steady profile (refill time 1/F of 20 to 100
   against an interval of 100). For a uniform loss rate the steady response
   to a step in the feed at a boundary is exponential with the substrate
   diffusion length ell = sqrt(Du/F), 4.5 at the high level, 10 at the low
   level, 5.8 at the mean. So the supply felt at x is the feed averaged with
   the kernel exp(-|z|/ell)/(2 ell): at distance x inside a region the
   neighbour's level has weight exp(-x/ell)/2. Consumption by pulses is
   ignored.
2. **Pulse response.** The pulse density at a point relaxes towards a value
   linear in the supply felt there (0.6 pulses per region at the low level,
   3.3 at the high level, I001), with time constant 326 when rising and 46
   when falling (I002's fitted gain and loss times). Nothing moves: no drift
   and no spread of pulses across a boundary.
3. The pattern, the jumps and the protocol are those of the experiment:
   history under a jump of 3, fork at a switch instant, arms +1, -1, +3, -3,
   +5, mean over the second to eighth interval, 300 patterns.

## Argument

Under a jump of one region the level of the neighbour on one side is the
region's next level and on the other side its previous level. The supply
felt in an edge zone is then (1 - w) L(k) + w L(k + 1) on one side and
(1 - w) L(k) + w L(k - 1) on the other, with w = exp(-x/ell)/2. Both have
the same distribution at one time as under a far jump, where the neighbour's
level is unrelated, but a lag-one autocorrelation of
w(1 - w)/((1 - w)^2 + w^2) instead of zero: 0.5 at the boundary, 0.25 at 5
length units, 0.1 at 10. The two sides are time reversals of each other.

A response that is linear in the supply has a mean that does not depend on
the supply's correlations, so with equal rise and fall times nothing
changes. With a fast fall and a slow rise the density sits near the running
low of the supply; a supply that changes in two smaller steps instead of one
larger one is low for less of the time, and the density is higher.

## Prediction

| ell | rise, fall | Contrast 1 (near minus far, whole ring) | Contrast 2 (advance minus retrospective edge) | Advance edge minus far | Retrospective edge minus far |
| --- | --- | --- | --- | --- | --- |
| 5.8 | 326, 46 | **+3.7%** (sd over patterns 1.6) | **+0.3%** (0.4) | +4.3% | +4.0% |
| 4.5 | 326, 46 | +2.6% | +0.4% | +3.3% | +2.9% |
| 10 | 326, 46 | +5.7% | +0.3% | +6.0% | +5.8% |
| 5.8 | 100, 100 or 326, 326 | 0 | 0 | 0 | 0 |
| 5.8 | 46, 326 (reversed) | -1.7% | -0.2% | -2.0% | -1.9% |
| 0 (no diffusion) | 326, 46 | -0.4% (sd 2.1; standard error 0.12) | 0 | | |

So: the first contrast should be **+2.6 to +5.7%, +3.7% at the mean
diffusion length**, and it should come from both edge zones alike, with a
second contrast of a few tenths of a per cent. The sign of the first
contrast comes from the asymmetry of rise and fall, and its size from the
ratio of the diffusion length to the region length.

The row without diffusion is a property of the design and not of the
neighbour: the pattern law matches the levels at a point between jumps up to
three switches apart, and from four switches on they differ (18.6 unequal
pairs of 32 at separation 4 against 19.8 at separation 12). It predicts a
bias of about -0.4% in the first contrast and a scatter of about 2% per
pattern and fork in the first contrast and in the third calibration
(+3 against +5: sd 1.9% in the calculation), none in the second contrast.

## Where it is expected to break

The calculation has no transport of pulses. If pulses spread across a
boundary into a region that has just turned high, from a neighbour that was
high before it (which under a jump of one region is always the neighbour
that "announced" the level), the edge zone on that side gains and the other
does not, and the second contrast is large. The pilot at other parameters
showed that pattern (advance edge +17%, retrospective edge -7%). The
calculation also ignores consumption by pulses in the substrate profile, and
uses one diffusion length for both levels.

## Comparison with the production runs

Added after the runs and revised after the independent review of I008
(`iterations/I008-advance-information/review.md`). Numbers are from the
second stage of I008 (histories under a jump of 7; the first stage's mirror
calibration failed, see the report); brackets are 95% intervals over 12
histories. The edges are named for what they are: the *ahead-side edge*
faces the neighbour that runs one interval ahead of the region (called the
advance edge above and in the script), the *behind-side edge* faces the one
that runs behind (the retrospective edge above).

| Quantity | Predicted here | Measured |
| --- | --- | --- |
| First contrast | +3.7% (+2.6 to +5.7) | +1.9% [-0.6, +4.4]; Bonferroni [-1.3, +5.1] |
| Second contrast | +0.3% | +26.2% [+21.5, +30.9] |
| Ahead-side edge against far arms | +4.3% | +16.8% [+12.3, +21.2] |
| Behind-side edge against far arms | +4.0% | -9.5% [-11.6, -7.4] |
| Middle zone against far arms | (not stated; positive in the calculation) | -8.0% [-11.1, -4.9] |

**The first contrast is not decided.** The registered test resolves 2.5% and
had 13% power against a true effect of 1% and 84% against the 3.7% predicted
here (reviewer's computation); its interval holds zero and the lower part of
the predicted range. The reviewer's exploratory estimate, after subtracting
what each arm's own sequences of levels predict, is +2.7% [+0.8, +4.5]. If
that is confirmed the size predicted here is about right, but not for the
reason given here: the reviewer finds the near arms ahead already in the
first 100 time units after a fork from fields that were not prepared, which
points to a gain after the switch from fields next door that fit the new
level, and not to a smoother supply at the edges.

**The picture behind the second prediction is wrong.** The calculation has
both edges gaining alike from a smoother supply; in the model one edge gains
and the other edge and the middle lose. The supply felt at the two edges is
the same process read forwards and backwards, so no local response to the
present supply, whatever its rise and fall times, can give an asymmetry of
this size (the calculation's own is +0.3%). The review shows what does: the
asymmetry is a trace of the pattern's past motion, present equally in far
arms wherever a neighbour happened to run ahead of a region for two or more
intervals, and a neighbour that now holds a high level lowers the count at
the facing edge. So the break is where "Where it is expected to break" put
it, in what the calculation leaves out about where the pattern came from;
the mechanism (drift, division across the boundary, unequal death) is not
identified.

**A second use of the same calculation**, made after the first production
histories and before any calibration was computed (`python3
theory/I008_lag_model.py designs`; prereg addendum of I008). It asks whether
an arm that reverses the history's jump is a fair mirror of one that
continues it. It is not: the reversed arm returns each region to levels it
held before, and the density still reflects them.

| Quantity | Calculated | Measured | Reviewer's table of count by a region's own sequence of levels |
| --- | --- | --- | --- |
| Histories under +3: arm +3 minus arm -3 | -1.23% | -2.99% [-4.58, -1.39] | -3.08% |
| Histories under +3: arm +1 minus arm -1 | -0.44% | -0.92% [-2.44, +0.59] | -0.57% |
| Histories under +1: arm +1 minus arm -1 (first-stage data) | -1.35% | -3.34% [-5.33, -1.35] | -2.76% |
| Histories under +7: arm +1 minus -1; +3 minus -3; +3 minus +7 | +0.14, -0.27, -0.48% | +0.06, +0.29, +0.50%, all within their intervals | +0.15, -0.27, -0.61% |

The sign is right each time and the size is a third to a half of what is
measured. The reviewer's table says why: a region that has been high for 1,
2, 3, 4, 5, 6 or more intervals holds 0.85, 1.49, 1.89, 2.27, 2.85, 3.25
pulses, so the count is still rising after 500 time units, and assumption 2
here gives it a single rise time of 326 towards 3.3. A response with a
longer or a second rise time would be needed to get the size. The
calculation of the +7 design also assumed, with the addendum, that no arm
returns a region to a recent level; with the wrap of the ring arm -3 does
so after 500 time units. The calculation itself includes the wrap (it
rotates the pattern on the ring), so its numbers for that design stand.
