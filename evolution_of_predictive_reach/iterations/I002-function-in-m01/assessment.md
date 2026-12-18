---
id: I002
date: 2026-12-18
status: assessed
verdict: supported, narrowed
---

# Assessment: function in M01

Written by the coordinating session from the report, the independent review
(`review.md`, commit af708e3) and the reviewer's reruns. The review's
verdicts are accepted. The builder was asked to apply the seven required
changes.

## Verdict

Supported, narrowed. The measurements stand and regenerate bit for bit. The
persistence of pulses in M01 depends on their statistical relationship to
the feed. Three of the four readings in the report were worded too strongly
or rested on a control that did not test what it was meant to.

## What is now known

Scope: physics alone. Standard: existence, in one model. No rule in M01
refers to prediction, and the interventions are measurements on forked
copies of a run.

1. **Function exists in M01, in its weakest form.** Continuing pulses under
   fields from a history unrelated to the feed that shaped them, against a
   twin that shares the feed, leaves 20 per cent fewer pulses over 200 time
   units under the persistent feed [−26, −14], with lineage survival 0.65
   against 0.88. With a constant feed the difference is zero (+0.03 per cent
   over 126 histories). This is the first test of this kind on a
   self-organised subsystem that we know of.
2. **What the information is.** It is held in how many pulses each region
   carries, it is acquired by differential death and division, and at least
   about four fifths of the effect is accounted for by matching each
   region's present feed level. Its value exists only because the level
   persists: at a switch instant the value is zero under the unstructured
   feed and about −20 per cent under the persistent one (the reviewer's
   eight histories gave −13; the builder's twelve fresh ones, under a rule
   committed first, gave −21.8 [−27.9, −15.8]; pooled and adjusted for donor
   pulse numbers, −19.2 [−20.8, −17.7]). By the programme's own
   definitions that is predictive information with a value. It is a forecast
   by persistence, which is the same thing as reaction to the present, and
   for a feed that is a Markov chain it is all there can be (K01, K02).
   The report's "tracking, not prediction" is narrowed accordingly.
3. **The present substrate field away from pulses matters little.**
   Replacing the whole ring's substrate changes pulse numbers by about 1 per
   cent. A donor with unrelated pulse positions under the same feed gives
   +0.01 per cent [−0.29, +0.31], so nothing specific to a run's own pulses
   was detected, to a limit of 0.3 per cent. Nothing tested was memory of
   the past: P08's record remains a record that nothing has been shown to
   use.
4. **Advance information: no usable answer.** The test changed the present
   spatial structure of the feed as well as what it announced, and that
   effect is large (regions at a stationary boundary hold 21 to 34 per cent
   more pulses). Inconclusive, and not negative.
5. **What M01 lacks for anticipation**, in the reviewer's words and accepted
   here: a future the local present does not determine; a response that has
   to begin before the change and that a pulse can begin on a cue (amplitude
   follows the substrate within 11 time units, division takes 70 to 100
   against a lead of 18 to 40, and pulses do not move at the pattern's
   speed); and a cue that is not itself the supply (the only carrier of a
   precursor is substrate diffusing in, so every announcement is also a
   delivery).

After the review the builder applied all seven required changes (commit
05ff45c) and disputed one size, not a verdict: the switch-instant figure
above.

## What was wrong with the process

- The calibration failed its pre-registered rule and was extended after the
  fact. The reviewer's 96 fresh histories under a rule stated first show the
  failure was chance, and that the two arms are exchangeable by
  construction. The extension was disclosed.
- The twin was used as the sham for the part of the record specific to a
  run's own pulses. The twin's pulses sit where the run's do, so that
  contrast tested nothing.
- The third intervention confounded what it announced with what it
  delivered.
- The builder had no web access for most of the run, so novelty was checked
  only by the reviewer, briefly, from abstracts and tool summaries.

## Changes to the log

- `log/index.md`: I002 verdict and result.
- `log/principles.md`: P26 added. P08 annotated.
- `log/dead-ends.md`: X24 (a sham that shares what is being tested), X25
  (an advance-information test that changes the present structure of the
  supply).

## Changes to the programme

None to the document. For the next revision, the standing of function in
the root table can change from "no evidence outside designed devices" to
"shown once, in its weakest form, in one model".

## Hints for the theory

- Function arrives before anticipation. A population of persistent
  subsystems whose numbers adjust to a persistent supply holds valued
  predictive information with no mechanism beyond differential survival.
  This agrees with I006's result (under review) that reacting loses nothing
  against committing ahead when the supply has one timescale.
- Anticipation needs three things together: a future not fixed by the local
  present, a slow response, and a cue distinct from the supply. The third is
  new to the ledgers. In a medium where the only thing that travels is the
  resource, a precursor and a delivery cannot be told apart.
- The information is held by the population of pulses in a region and not by
  any one pulse. What counts as the subsystem matters to what it holds.

## Next

I008: the reviewer's clean test of advance information in M01 as built, a
feed pattern that rotates in jumps so that every arm has the same spatial
and temporal statistics and only the place where the next level can be
found differs. I006 predicts a null. Whatever a changed model is to be (a
slower pattern, pulses that follow a gradient, a second species that carries
a cue) is a design decision for the next checkpoint with the programme
owner, because it decides what the programme will count as a subsystem
arising without design.
