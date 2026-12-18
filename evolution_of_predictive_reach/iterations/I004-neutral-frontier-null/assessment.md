---
id: I004
date: 2026-12-18
status: assessed
verdict: supported, narrowed
---

# Assessment: the neutral null for a moving frontier

Written by the coordinating session from the report, the independent review
(`review.md`, commit d579b73) and the reviewer's checks. The review's
verdicts are accepted. The theorist was asked to resolve every objection and
to put the statistic, the test and the simulator in `lib/` with tests.

## Verdict

Supported, narrowed. The nulls and the shadow-trait test hold and are usable.
Three statements in the report do not stand and are withdrawn.

## What is now known

Scope: heredity assumed. A population in which capacity is inherited and
changes by small steps, with a lower bound at the simplest viable form.

1. **A frontier rises with no advantage to capacity.** When capacity does not
   affect reproduction, the expected number of individuals at or above a
   level is the population size times the probability that one line of
   descent is there. With a fixed population and no cost, the sustained
   maximum grows as the square root of variation rate times time once time
   exceeds the population size, and more slowly but more narrowly before
   that. Proved for the identity; derived with fitted constants for the
   scalings (the constants hold to within 5 to 20 per cent and the
   population size is the coalescent one).
2. **With a cost and no return the frontier stands still**, at a level set
   by variation against cost. This is the right comparison for an ablation
   of forecasting: capacity that costs and returns nothing.
3. **"The frontier moves while the simplest persist" is what the null
   produces.** In 90 per cent of runs at a time equal to the population size
   and 17 per cent at fifty times that. The pattern that motivates section 4
   of the programme is therefore not evidence of a drive, and the reading of
   P16 as one is withdrawn.
4. **A rise alone is not evidence, for the frontier or for the mean.**
   Growth exponent, minimum, range and record high do not separate a driven
   frontier from the null. McShea's minimum test is positive in most null
   runs. Against a matched null the mean has the same power as the frontier.
5. **A test that works.** Give every individual "shadow" traits, inherited
   through the same births under the same variation rule and affecting
   nothing, and rank the real trait's statistic among them. The test has the
   stated false-positive rate, including under selection on another trait.
   Its power depends on population size times variation rate, population
   size times the advantage, and time over population size.
6. **What a rejection means.** That capacity affects the genealogy. It does
   not show that capacity is advantageous to its bearer (a trait that changes
   everyone's turnover shifts the ranks) and it does not show that an
   advantage comes from forecasting. Only the ablation of leaf 6.4 shows
   that.

After the review the theorist resolved every objection (commit 65131d1)
and disputed nothing. Added by the revision: when only a minority climbs,
the frontier rejects in 71 to 89 per cent of runs against 19 to 72 per cent
for the mean, which is the reason to keep the frontier as the statistic;
with a ceiling on capacity the height test loses power once shadows reach
it and ranking first-passage times keeps it. The statistic, the test and a
reference null are in `lib/frontier_null.py` with twelve tests.

## What was wrong with the process

- A pre-registered failure criterion was exceeded in some rows and not
  reported.
- Nineteen citations were given from memory. Twelve have since been
  confirmed through tools; seven are unverified.
- Web access was closed part-way through and reopened; the record says which
  searches fell on which side.

## Changes to the log

- `log/index.md`: I004 verdict and result.
- `log/principles.md`: P24 added (a method and its null, heredity assumed).
  P16 annotated.
- `log/dead-ends.md`: X21 (statistics that do not separate a driven frontier
  from a neutral one).

## Changes to the programme

None to the document yet. For the next revision: section 4.1's sentence that
the frontier may move while most stay simple should say that a neutral
population does this too, and leaf 6.4 should name the shadow-trait test as
the screen that comes before the ablation.

## Hints for the theory

- A frontier of capacity under neutrality grows as the square root of time.
  Any driven account has to predict something faster, or something the
  shadows do not do.
- Cost without return gives a stationary frontier whose level falls with
  cost. A model in which the frontier keeps moving at a cost has shown a
  return, whatever its source.
- I005 predicts the greatest memory growing as the logarithm of supply and
  sitting at an interior position of a chain. That is a prediction about
  where the frontier is and how it scales with supply, which the null does
  not make.

## Next

No iteration follows directly. The test is used when a model next produces a
population with heritable capacity. The library code is delivered with the
theorist's revision.
