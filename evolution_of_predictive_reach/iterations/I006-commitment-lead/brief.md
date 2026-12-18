---
id: I006
date: 2026-12-18
question: Q1.2 (with Q1.1, Q3.3 and Q5)
scope: supplied predictors; heredity where stated
standard: explanation
models: []
seeds: []
status: planned
verdict: pending
---

# Brief: the commitment lead

## Question

Three results from tonight point at one variable. In the function test on
M01 (I002, under review), pulses' persistence depended on tracking the
present state of the feed and not on anything ahead of it; their response is
about ten times faster than the feed changes. In the by-product chain (I005,
under review) one symbol captured nearly all the value at every position,
and deeper memory mattered only when consumers had to commit further ahead.
In I003 the consumers committed one step ahead by assumption. `knowledge/Q1.2.md`
lists as open: nobody has computed what a subsystem that reacts on arrival
loses against one that commits a lead time earlier.

In the framework of I003 and I005, with the lead between commitment and use
as an explicit variable, answer by derivation with numerical checks:

1. **Reacting against committing.** What does a consumer that responds to
   the present supply with its own response time lose against one that
   commits ahead, as a function of the lead, the response time and the
   supply's correlation structure? When is the loss zero, so that tracking
   suffices (the M01 case)?
2. **The access curve as a function of lead.** How much of the supply can a
   consumer secure with a given amount of information, at lead L: the curve
   of leaf 1.1 with L as a parameter. How do the information that is valued
   and the memory needed scale with L, for a supply with one timescale, with
   several separated timescales, and with long memory? Does the one-symbol
   sufficiency of I005 break, and where?
3. **Where the lead comes from.** A lead set by hand explains nothing. Derive
   it from the simplest physical account of commitment: capacity that has to
   be built before it can be used, at a rate limited by what the consumer
   secures, and that decays or costs to hold. Does a consumer that secures
   more, and so builds more, commit further ahead? State the relation between
   the scale of what is built and the lead.
4. **Whether that closes a loop, and what stops it.** If more secured means a
   longer lead, and a longer lead means more valued information, is there a
   loop from predictive information to more predictive information that the
   exploitation of the forecast does not erase (contrast P21, and I005's
   finding that forecasting erases the grading along a chain)? K01 bounds
   information about the supply at lead L by the supply's own predictability
   at that lead. Does that set a greatest viable lead, and so a greatest
   viable scale, in terms of the supply's correlation structure? State it as
   a formula if it exists.
5. **With competitors.** P22: a shared forecast loses its value as it is
   used. Does a lead change that, and does it change the open-access factor
   of two?
6. **A prediction for M01.** In M01's terms (pulse response about 11 time
   units, substrate refill 20 to 100, division several hundred, feed switch
   interval 100, travelling-drive speed 0.25), state the parameter condition
   under which the derivation predicts that advance information about the
   feed would change pulse persistence, and by roughly how much, so that the
   next simulation can test it. If the derivation predicts it never would in
   M01 as built, say what the model lacks.

## Why this one now

It is the one variable that all three of tonight's results name, it is the
content of leaf 1.2, and it may connect three parts of the root: function
(when prediction, as distinct from tracking, has value), self-reinforcement
(a loop through scale and lead that exploitation does not erase) and limits
(a greatest viable lead). If the loop does not exist, that is a third
exclusion after depletion and by-products, and the programme needs to know
it before building a spatial model.

## What is already known

Read these first and do not re-derive them. State in the report how each
constrained the work.

- **I003 and I005**: reports, reviews (I005's may not be finished; use what
  is there), assessments, theory notes. Same framework and notation. Their
  lessons: linear divergences are artefacts (X19); a finite-window reader is
  not limited memory (X20); the value factor applies to shared information
  at small fluctuations (P22); no check that cannot fail.
- **I002**: `iterations/I002-function-in-m01/report.md` (read-only path
  below; under review).
- **K01, K02, P07**: ceilings without feedback; a transport-set horizon.
- **K30, K33**: two derivations for designed devices that tie a return to a
  delay (a mode pays only if still correlated after the delay; a delay
  before the first move erodes the work). **K26, K27**: extent per bit under
  a law of motion; reach against invasion. **K29**: a closed form for
  information about a telegraph drive a time ahead.
- **K09, K10, K14**; **KL01, KL07, D015** (one temperature: name fuel and
  load; no net gain); **P09** (loss avoidance over a fixed supply: say
  whether a lead changes that, and whether securing supply that would
  otherwise decay unused counts as access); **P24** (a frontier rises under
  neutrality; say what this derivation predicts that the null does not).
- `knowledge/Q1.1.md`, `Q1.2.md`, `Q1.3.md`, `Q3.3.md`, `Q5.md`.
- **Rule 7**: supplied predictors. Say so.

Prior art to find and read before claiming novelty (search tools and the
PubMed connector may be used; state reading levels; paraphrase): optimal
prediction by cellular signalling networks when the response takes time
(Becker, Mugler and ten Wolde 2015); the value of information and of
sensing against stochastic switching in changing environments (Kussell and
Leibler 2005; Rivoire and Leibler 2011); anticipatory regulation in microbes
(Mitchell et al. 2009; Tagkopoulos et al. 2008, abstracts only so far);
prediction under delay in control and estimation (multi-step prediction
error; the Smith predictor); lead times in inventory theory. These are from
the coordinating session's memory and are not verified: confirm each exists
and says what is claimed before relying on it.

## Constraints

1. Pre-register before any calculation: the setting, what will be derived,
   a stated expectation for each of the six questions, and the outcome that
   would exclude a loop through the lead.
2. Nothing placed by hand. The account of building in question 3 must be the
   simplest physically motivated one, its assumptions numbered, and each
   result must say which assumptions it depends on. Vary it at least once
   (for example build time proportional to amount built against build time
   independent of it).
3. Keep apart: information available at lead L, information a reader of
   given memory holds, and the valued part.
4. For every claim that something grows, the control in which it could have
   failed to: zero lead; a lead that does not depend on scale; a supply with
   no structure beyond one step; the fixed-supply control of K14.
5. Check beyond the linear regime with a mass-conserving nonlinear
   simulation for at least one case of each main result, with exact
   information.
6. Classify, do not tune.
7. Where the derivation stops, say exactly where and why.

## Context given

- Programme snapshot: `programme/2026-12-18-programme.md`
- `README.md` rules 1 to 9 and the templates

## What to deliver

- `prereg.md`, committed first
- `theory/I006-commitment-lead.md`, assumptions numbered
- `iterations/I006-commitment-lead/checks/`
- `report.md` from the template, with "Relation to what was already known",
  "Novelty", and the M01 prediction as its own section

## Budget and stop rule

About two and a half hours. Checks light, one process. Commit and push work
in progress often. Return with a result or a blocker. Do not widen the
question.
