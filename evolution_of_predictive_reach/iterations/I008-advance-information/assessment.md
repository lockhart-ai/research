---
id: I008
date: 2026-12-18
status: assessed
verdict: inconclusive
---

# Assessment: a clean test of advance information in M01

Written by the coordinating session from the report, the independent review
(`review.md`, commit 7a67267) and the reviewer's reruns. The review's
verdicts are accepted. The builder was asked to apply the required changes.

## Verdict

Inconclusive on anticipation, with two things learned. M01 as built shows
no response before a change, to a stated limit. The registered test could
not decide whether the relation between a region's next level and its
neighbour's present level has value, because its resolution was three to
five times worse than planned. A by-product of the failed calibration is
the first evidence in M01 that the past matters: how many pulses a region
carries depends on the sequence of levels it has held.

## What is now known

Scope: physics alone; one model, one dimension.

1. **The design as registered failed one of its three zeros, for a reason
   that is itself a result.** Reversing the direction in which the feed
   pattern rotates returns each region to levels it held before, and the
   fields remember them: pulse numbers differ by 3 per cent. A table of
   each region's own level sequence, fitted on independent histories,
   predicts −3.08 per cent against −2.99 observed. So the number of pulses
   in a region depends on its history over several switch intervals, and
   not only on its present level.
2. **A second stage, registered in an addendum before its runs, passed all
   three zeros.** It is a legitimate test for the first two contrasts only.
3. **Whole-ring contrast: no effect detected at the registered resolution.**
   Near arms minus far arms, +1.9 per cent [−0.6, +4.4]. The power against a
   true effect of 1 per cent was 13 per cent; resolving 1 per cent needs
   about 62 histories. The reviewer's estimate adjusted for the arms' level
   sequences, +2.7 per cent [+0.8, +4.5], is exploratory.
4. **The edge contrast is large and is not about the future.** The edge of
   a region facing the neighbour that holds its next level carries 26 per
   cent more pulses than the other edge. The same asymmetry appears in the
   far arms, where nothing is announced, wherever a neighbour happened to
   run one interval ahead. It is retrospective: that neighbour is also the
   one that previously held the region's present level. A neighbour that is
   currently high lowers the facing edge count by 2.7 per cent.
5. **The third contrast is the reversal effect of item 1** and says nothing
   about acquired use.
6. **Displacement.** Shifting the fields against the pattern costs or gains
   a few per cent as P26 would predict under this feed. It does not test the
   derivation of I006.

In sum: no pulse in M01 is shown to respond before a change. The value of a
neighbour that announces is probably between 1 and 3 per cent of pulse
number and arises after the switch, by spread from the neighbour, which is
delivery and not anticipation. The reviewer of I002 was right that in a
model where the cue is the supply such a value cannot be attributed.

After the review the builder applied all required changes (commit 211cc89)
and disputed one minor point that changes no verdict. The zone measure now
lives in `lib/zones.py` with known-answer tests.

## What was wrong with the process

- The design, written by a reviewer and adopted by the coordinating session
  without a pilot of its calibrations, assumed mirror arms from a directed
  history are mirror images. They are not, because the fields remember.
- Detection limits were three to five times worse than registered.
- The addendum misstated how many histories had finished and made a false
  statement about returns on the ring. Both are corrected in a dated note.
- The first-stage contrast table was read after the second stage was fixed
  and before the report; the builder disclosed it.
- Two server restarts occurred during the campaign. Detached jobs survived
  and all output files were verified complete.

## Changes to the log

- `log/index.md`: I008 verdict and result.
- `log/principles.md`: P31 added (pulse numbers depend on a region's level
  history). P08 and P26 annotated.
- `log/dead-ends.md`: X29 (mirror arms from a directed history treated as
  mirror images), X30 (a side asymmetry within an interval read as evidence
  of time direction).

## Changes to the programme

None.

## Hints for the theory

- The record in M01 does something after all. I002 found nothing specific
  to a run's own pulses in the present substrate field; I008 finds a 3 per
  cent dependence on level history. The memory is in the population of
  pulses and the fields together, and it is retrospective.
- Anticipation cannot be tested in M01 as built, for the reason I002's
  reviewer gave. Two iterations have now run into it. The next model has to
  separate a cue from the supply before the question is asked again.
- Every asymmetry found here was explained by what a region or its
  neighbour held in the past. In this model the past is a sufficient
  explanation of everything measured.

## Next

No further test of anticipation in M01 as built. What a changed model should
be is for the checkpoint with the programme owner.
