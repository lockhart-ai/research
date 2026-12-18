---
id: I008
date: 2026-12-18
question: Q2.2 (with Q1.2)
scope: physics-alone
standard: existence
models: [M01]
seeds: [35001, 35011, 35021, 35031, 35041, 35051, 35061, 35071, 35081, 35091, 35101, 35111]
status: preregistered
verdict: pending
---

# Addendum to the pre-registration: what is done if a mirror calibration fails

Committed while the production campaign of `prereg.md` was running: four of
the twenty-four histories had finished, no calibration and no contrast had
been computed from production output, and no run of the stage described here
had been made. It adds a conditional second stage. It changes nothing in
`prereg.md`: the campaign runs to its end as registered, its calibrations
are evaluated by the registered rule, and if they pass, this addendum is not
used.

## What prompted it

Two things, both seen after `prereg.md` was committed.

1. A check of the structure of the first output files printed the mean
   pulse count of each arm for the first history of each condition. In both,
   the arms that reverse the direction of the history's own jump were higher
   than the arm that continues it (H3 history 0: arm -3 38.3 against arm +3
   36.1; H1 history 0: arm -1 34.1 against arm +1 32.7, arm -3 34.8 against
   arm +3 31.2). One history each; no interval.
2. That made me look for a reason, and there is one. The review's argument
   for calibrations 1 and 2 is that the two arms are mirror images in law.
   That is true of the feed after the fork. It is not true of the fields at
   the fork, which carry the history's past. In a history under a jump of
   +3, the level a region had one interval before the last is now three
   regions towards high x, the one before that six regions, and so on. Arm
   -3 moves the pattern back along that line: after the fork every region
   receives, interval by interval, the levels it held two, three, four, ...
   intervals before the fork, in reverse order. Pulse numbers take about 300
   time units to rise, so the fields are still partly adapted to those
   levels. Arm +3 presents levels the region has never held. The reduced
   calculation, extended to ask this (`python3 theory/I008_lag_model.py
   designs`), gives for histories under +3: arm +3 minus arm -3 = -1.23%
   (standard error 0.08 over 120 patterns); arm +1 minus arm -1 = -0.44%
   (0.04), because arm -1 returns each region in its third interval to the
   level it held two intervals before the fork; arm +3 minus arm +5 = -0.02%
   (0.18). The same holds for contrast 3: in histories under +1, arm -1
   returns every region at once to its previous level (-1.35% in the
   calculation), so "acquired use" cannot be told from a return to
   remembered levels.

So calibration 2 may fail for a reason that is a property of the design: the
far reference of contrast 1 contains an arm that is helped by the fields'
memory of the past. The pre-registered rule already says what follows from a
failure: the contrasts are not read from that design.

## The second stage, run only if calibration 1 or 2 of `prereg.md` fails

**Design.** As `prereg.md`, with one change: the base histories of the far
condition run under a jump of **+7** (condition H7), and the pattern is
balanced for jumps of 1, 3 and 7 (exactly 16 unequal pairs at separations 1,
2, 3; 3, 6, 9; 7, 14, 11). Twelve fresh histories, seeds 35001 to 35111,
forks at 2000, 2400, ..., 4800, continuation 800, arms +1, -1, +3, -3, +7.
With a history under +7, a region's past levels lie 7, 14, 21, ... regions
towards high x. Arm -1 and arm -3 reach the first of them only in their
seventh interval (600 to 700 after the fork, 800 time units after the level
was held), and arms +1, +3, +7 never. No arm returns a region to a level it
held within the 700 time units before. The reduced calculation gives for
this design: arm +1 minus arm -1 +0.14% (0.06), arm +3 minus arm -3 -0.27%
(0.08), arm +3 minus arm +7 -0.48% (0.18), first contrast +3.9%.

The model needs one addition for this: a key that names the set of jumps for
which the pattern is balanced (default 1, 3, 5, which must reproduce the
production runs bit for bit; tested before the stage runs). It will be added
only after the production campaign has ended, so that the binary in use is
not replaced during it.

**Calibrations** (H7 histories, same measure, window, reference and rule):
1. arm +1 minus arm -1; 2. arm +3 minus arm -3; 3. arm +3 minus arm +7
(75 against 175 length units; the far-against-farther check, with the
continuing arm as the farther case). The zone zero: the mirror of contrast 2
in arms +3 and -3. All must pass before a contrast of this stage is read.
There is no third stage: if one fails here, that is the result.

**Contrasts** (Bonferroni over three, as before). 1 and 2 from H7 histories,
defined as in `prereg.md` with arms +3 and -3 as the far arms. 3 from the
H1 histories already run (arm +1 minus arm -1), read only if the stage's
calibrations pass, and reported as "continuing against reversing", not as
acquired use, for the reason above. The 1% threshold on contrast 1 stays.

**What the first stage is then used for.** Its calibrations are reported as
failed, with their numbers. Its contrasts are given in a table marked "not
read: calibration failed", so that a reader can see them, and nothing is
concluded from them. The zone contrast of the first stage is a difference
between the two edges within an arm, which a return to remembered levels
affects on both edges alike; whether it agrees with the second stage will be
stated as a consistency check and not as evidence. The displacement arms
(from H1 histories, against the continuing arm) do not involve a reversed
arm and are reported as registered.

**Expectations for the second stage**, stated as in `prereg.md`: from I006,
contrast 2 is zero; from the reduced calculation, contrast 1 +2.6 to +5.7%
and contrast 2 a few tenths of a per cent; from the pilot at other
parameters, contrast 2 large and positive. Detection limits as before.
Readings of each outcome and the three caveats as in `prereg.md`.

**Cost.** About 30 minutes on two cores. The brief's stop rule allows it
only if the first campaign ends in time; if it cannot be run, the failure
is returned as a blocker with this design as the proposal.

---

## Note added on 2026-12-18 after the independent review

The text above is as committed in 62496fd and has not been edited. Two of
its statements are wrong, and one statement of `prereg.md` needs the same
qualification. The review (`review.md`, "Order and integrity", "The failed
calibration" and "Errors") found all three.

1. **"Four of the twenty-four histories had finished."** Nine had. The
   ninth (H3 history 4) finished three seconds before the commit and its
   output file is in that commit. Only the first history of each condition
   had been looked at.
2. **"No arm returns a region to a level it held within the 700 time units
   before."** False. The statement ignored the wrap of the ring of 32
   regions (3 = 7 x 5 mod 32). Under a history with a jump of +7, arm -3
   gives every region, in its first interval after the fork, the level it
   held 500 time units before the fork. Arms -1, +1 and +3 make their first
   return after 700 time units (in their third, fourth and sixth intervals;
   arm -1 again in its seventh), and arm +7 makes none. The full list for
   every arm of every condition is in `analysis/out_stage2/posthoc.md`
   ("Returns to levels held before the fork") and in the report's
   deviations. The consequence was looked for and not found: the second
   stage's calibrations show nothing interval by interval, and the
   reviewer's table of pulse count by a region's own sequence of levels
   predicts +0.15%, -0.27% and -0.61% for them.
3. **`prereg.md`, "the same law of the feed in time at every point"** (and
   "the temporal law at a point up to three switches" under Ablation). True
   between arms after the fork. Across the fork the sequence of levels at a
   point mixes the history's jump with the arm's, and it differs between
   arms. This is what broke the first stage.

Also for the record: the second stage is a registered test for contrasts 1
and 2 only. Contrast 3, which this addendum lists among "the contrasts" of
the stage, is computed from the first stage's H1 histories and is not
second-stage data; the report now says so.
