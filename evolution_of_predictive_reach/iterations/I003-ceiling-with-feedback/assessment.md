---
id: I003
date: 2026-12-18
status: assessed
verdict: supported, narrowed
---

# Assessment: the ceiling on prediction where a subsystem alters its environment

Written by the coordinating session from the report, the independent review
(`review.md`, commit b9f8809) and the reviewer's own checks. The review's
verdicts are accepted in full. The theorist was asked to apply the seven
required changes; this assessment records the results as narrowed.

## Verdict

Supported, narrowed. For a fixed, well-mixed supply with forecasters
supplied, the loop from prediction to more prediction closes. The algebra
is correct and reproduces. Two headline claims were too strong as written:
that one assumption (crowding) is responsible for saturation, and that
depletion produces a graded sequence of opportunities.

## What is now known

Scope for all of it: a derivation about supplied predictors (the harvest
rule refers to a forecast, so rule 7 is not met and nothing here bears on
self-organisation). One well-mixed stock, a fixed external feed, linear and
Gaussian unless stated. One temperature: every "return" is a share of a
fixed supply or a loss avoided (D015).

1. **The ceiling with feedback.** Where a subsystem alters part of its
   environment, what it holds about that part's future can exceed K01's two
   ceilings by at most T, the information its own state carries about the
   next value that the present environment does not. This is the chain rule;
   the new part is the reading. The excess is about the subsystem's own
   imprint and has no value by itself: added private randomness raises it and
   lowers what is secured. Stands.
2. **Using a forecast of a common stock lowers what there is to know.** The
   information available about the next stock falls as activity rises to
   the point of complete exploitation, and stays at or below the undisturbed
   value up to twice that activity. Beyond it consumers overshoot and write
   the pattern back reversed; the information then rises to a finite peak
   (2.57 nats against 1.01 undisturbed in the case simulated) and returns to
   about the undisturbed level. The divergence in the linear formula is an
   artefact. Stands narrowed.
3. **Complete exploitation leaves a residue its makers cannot predict
   linearly, and the sequence this opens has one step.** At the sole
   owner's optimum the residue is uncorrelated with everything its makers
   held. If the makers read a finite window of the record and the feed is
   hidden, structure remains one lag deeper. But a reader with one more
   symbol, or one keeping three numbers recursively, recovers everything at
   every stage. In terms of memory capacity the depletion-generated sequence
   has a single step, which agrees with P17. If the feed's conditional mean
   is not linear, a nonlinear reader of the same symbols predicts 2 to 9 per
   cent of the residue. Competing consumers do not stop at the whitening
   point; they go to about twice that activity. Stands narrowed. The
   qualitative fact is known from the minority game and from rational
   expectations; the closed form is probably new.
4. **Shared information loses its value as it is used; information the
   crowd lacks keeps it.** For a forecast every consumer holds, the valued
   part falls as 1 − θg and reaches zero while available and held
   information are still positive (θ is one half at small effort, from mass
   action). A consumer whose forecast refines the crowd's keeps the value of
   the part the crowd lacks. First order in fluctuations, good below about a
   tenth of the mean. Stands narrowed. Known in substance (Grossman and
   Stiglitz; ideal free distribution); the coefficient applied to forecast
   value is new to the ledgers.
5. **The reinvestment law with a ceiling the consumers produce.** The
   threshold of K09 is unchanged. With crowding the fixed point is finite
   and below K09's. Without crowding the nonlinear model still settles at a
   finite state, set by the non-negativity of the stock and the noise in the
   supply. Both branches saturate; crowding decides which cap binds. With N
   identical readers of one record each reader's share falls as 1/N (open
   access); unequal readers give exclusion. The last two assume heredity.
   Stands narrowed, as a classification within this setting.
6. **Uptake never exceeds the feed.** Mass balance. In the case simulated,
   forecasts account for 0.017 of the feed; the rest of the uptake needs
   none. Stands; same kind as K06.

On the ratchet paper (Boyd, Mandal and Crutchfield 2017, read in part): it
supports the work bound in terms of entropy rates and that a memoryless
ratchet uses only single-symbol statistics. It says such a ratchet reduces
its input's temporal correlations. The pointer the coordinating session gave
from memory, that a low-memory stage leaves higher-order structure intact,
was wrong.

After the review the theorist applied all seven required changes (commit
41ac7b7) and disputed one number: the review's second fixed point was
computed with a Gaussian-equivalent ceiling and is about 2.0 nats at g near
4, not 2.4 at 4.8, with exact information. The conclusion is unchanged. The
peak is 2.54 or 2.57 nats depending on the run; both are recorded.

## What was wrong with the process

- The coordinating session's pointer to the ratchet paper was from memory
  and partly wrong. It was labelled unverified and the theorist treated it
  so, but it should have been checked before it was sent.
- Three of the theorist's checks could not fail. The reviewer caught them.
- The report attributed saturation to one assumption on the strength of a
  linear model run to its edge.
- The iteration ran through a server restart with no loss.

## Changes to the log

- `log/index.md`: I003 verdict and result.
- `log/principles.md`: P20 to P23 added as candidates in one derived
  setting. P09 gains a seventh instance, the first that is derived.
- `log/dead-ends.md`: X19 (attributing saturation to one assumption from a
  linear model), X20 (a depletion ladder from a fixed, well-mixed supply).
- `log/known-results.md`: KL12 (information ratchets), KL13 (prior art for
  results 3 and 4, mostly from the reviewer's knowledge and marked so).

## Changes to the programme

None to the document. The result sharpens leaf 3.1: of the four places a
sequence of opportunities might come from, depletion of a common stock is
now excluded as a source of more than one step. It also sharpens 3.3: the
question is no longer whether crowding removes the value of prediction (it
does, for shared information) but what keeps information private.

## Hints for the theory

- **Depletion erases structure.** A consumer that takes what it forecasts
  flattens the pattern it used. Anything that is to supply a sequence must
  add structure, not remove it. Two candidates in the ledgers do that:
  by-products, which pass the supply through the consumer's own dynamics
  (KL08), and transport, which carries a pattern past consumers that sit in
  different places (P07).
- **Value attaches to the difference from the crowd.** Shared information is
  worth nothing at open access; private information keeps its value. This is
  the same condition as K10 and KL03 (returns must stay with whoever paid),
  now derived for information itself. Space is the obvious source of
  privacy: what a consumer can know about what is about to arrive depends on
  where it is.
- **A bounded supply bounds what is secured, not what is known**, but only
  through overshoot, which is information about the consumers' own imprint
  and is collectively worthless.
- **The sole owner stops at whitening; competitors go to twice that.** The
  factor of two is the open-access result of fisheries economics. An
  individuated subsystem that owns its supply behaves differently from a
  population sharing one.

## Next

Two derivations follow directly, in the same framework so that results are
comparable:

1. **A by-product chain** (I005). If each consumer's by-product is the next
   one's supply, does the memory needed to forecast the supply grow with
   position in the chain, and what does the value of that memory do as the
   supply shrinks? This tests the first hint against the KL08 baseline.
2. **Private information from transport** (after I002 reports). A supply
   pattern carried past consumers at different places. Does crowding still
   remove the value of a forecast when what each consumer can know depends
   on where it is?
