---
id: I003
date: 2026-12-18
question: Q3.3 (with Q5 and Q3.1)
scope: both, stated per result
standard: explanation
models: []
seeds: []
status: planned
verdict: pending
---

# Brief: the ceiling on prediction where a subsystem alters its environment

## Question

Two linked questions, to be answered by derivation with numerical checks.

1. For an environment with a part the subsystem does not alter (the feed) and
   a part it does (the substrate left after consumption), what upper bound on
   predictive information about the altered part replaces K01, in terms of
   the subsystem's memory, the feed's own predictability and the strength of
   the feedback? ("Smallest next question" of `knowledge/Q5.md`.)
2. In the reinvestment law of K09 and K10, the ceiling Q is a constant. Let
   it be whatever part 1 says it is when consumers leave a record of finite
   lifetime (P08). Is there any physically derived dependence for which the
   fixed point Q(1 - 1/R) gives way to continued growth? Does the answer
   survive when the record can be read by everyone? ("Smallest next question"
   of `knowledge/Q3.3.md`.)

## Why this one now

Self-reinforcement is the third part of the root and the one with the least
behind it (`knowledge/gaps.md`, rank 2). Every model on record saturates, and
no source says which assumption is responsible. A proof that the loop
saturates under stated assumptions, with the one that matters named, is as
useful to the programme as a route to growth: it says what a model must
contain before it is worth building.

## What is already known

Read these before deriving anything, and do not re-derive them. State in the
report how each constrained the work.

- **K01, K02** and the I001 assessment, item 6: the ceilings need an
  environment that is not affected by the system. They hold for the feed and
  fail for the substrate.
- **K09, K10, K14, K15.** The law, its threshold and ceiling, the optimum,
  and their conditions: the optimum exists only when reinvesting raises
  future supply, and the law is a seeded deterministic limit. Run the
  fixed-supply control of K14 on anything you propose.
- **KL01, KL07, D015.** No net gain at one temperature. Any statement that a
  subsystem gains must name a fuel and a load, or be worded as persistence.
- **KL03, alert C19.** Lee, Flack and Krakauer: memory lengthens when the
  return is private and shortens when shared; it settles or unwinds. The
  nearest existing model of this feedback. Say exactly how your result
  differs from theirs or reduces to it.
- **P09; K21, K22; KL08; KL10.** Every recorded case of exploitation raising
  the value of prediction is loss avoidance over a fixed supply. By-products
  open niches with no information involved. Escalation without saturation is
  known only where the thing predicted is another predictor, with heredity
  and a prescribed game. Growth here would have to come through access to
  supply the undisturbed environment did not offer, and not through an arms
  race.
- **P08, P12, P17, X11.** A record of use exists in M01 with a finite
  lifetime. In the well-mixed trace model the record's balance is a
  sufficient statistic and the model stops after one step. A dependence
  placed by rule explains nothing: any dependence of the ceiling on activity
  must follow from supply, transport and depletion.
- **Alerts C12, C13.** With feedback, memory minus prediction is not a
  dissipation. Compression is derived only as the minimiser of a bound.
- **Still's results** (`literature/requests/L003-still-results/report.md`).

What this iteration adds: a bound for the altered part of the environment,
and a classification of the reinvestment law when its ceiling is produced by
the consumers themselves.

## Constraints on the derivation

1. Use the smallest setting in which the question can be posed exactly, and
   say why it is enough. A linear Gaussian setting (a feed with adjustable
   autocorrelation, a substrate with refill, depletion and a finite-lifetime
   record, one or many consumers with memory) or a two-state Markov
   equivalent would allow closed forms. A spatial version, where the record
   is transported, should follow if the well-mixed one is solved.
2. Separate three quantities that are easily merged: the information
   available about the future substrate, the part of it a consumer of given
   memory can hold, and the part whose removal changes what the consumer
   secures (its value). A ceiling that rises is not a return that rises.
3. Private against public. Treat separately the information a consumer has
   about its own past depletion and the information held in a record anyone
   can read. Say who is able to read what and why.
4. Consider, and either prove or refute, the hypothesis that competent
   exploitation of a predictable pattern removes the pattern from what is
   left, so that the residual supply is unpredictable to consumers of the
   capability that produced it. If true, say whether structure remains for a
   greater capability and how much supply it carries. The archive's relay
   (K22, X10, X11) placed that structure by hand; the question is whether
   depletion produces it.
5. Classify, do not tune. The deliverable is a statement of the form: under
   assumptions A, B and C the loop has a finite fixed point given by this
   expression; without assumption B it does this instead. A parameter choice
   that happens to grow is not a result. Run the K14 control and a control
   with the record made public.
6. Check every formula numerically (a short script per formula, exact where
   possible, simulation otherwise) and commit the scripts.
7. State scope for each result: physics alone, or heredity assumed.
8. Where the derivation stops, say exactly where and why.

## Context given

- Programme snapshot: `programme/2026-12-17-programme.md`
- Log entries to read first: `log/known-results.md`, `log/principles.md`
  (P07 to P19), `log/dead-ends.md`, `log/decisions.md` (D015),
  `knowledge/Q3.1.md`, `Q3.2.md`, `Q3.3.md`, `Q5.md`, `knowledge/gaps.md`,
  `literature/alerts.md`, `legacy/july-2026-manuscript/` (Theorems 3 and 4)
- `README.md` rules 1 to 9 and the templates. This iteration has no
  simulation campaign, so the prereg states, before any calculation, the
  setting, the quantities to be derived and what each possible outcome would
  mean.

## What to deliver

- `prereg.md`, committed first
- `theory/I003-ceiling-with-feedback.md`: the derivation, with every
  assumption numbered
- `iterations/I003-ceiling-with-feedback/checks/`: scripts and their outputs
- `report.md` from the template, including "Relation to what was already
  known" and "Novelty"

## Budget and stop rule

About three hours. Numerical checks must be light: another agent is running
simulations on the same two cores. Return with a result or a blocker. Do not
widen the question.
