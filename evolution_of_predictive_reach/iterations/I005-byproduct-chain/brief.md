---
id: I005
date: 2026-12-18
question: Q3.1 (with Q3.2 and Q4.1)
scope: supplied predictors; heredity where stated
standard: explanation
models: []
seeds: []
status: planned
verdict: pending
---

# Brief: does a chain of by-products supply a sequence of opportunities?

## Question

I003 showed that depleting a common stock erases the pattern that was
exploited and opens at most one further step. Anything that is to supply a
sequence of opportunities must add structure. A by-product is the simplest
candidate: one consumer's output is the next one's supply, after passing
through the first consumer's own dynamics.

In a chain of stocks, each fed by the by-product of the consumers of the one
before, answer by derivation with numerical checks:

1. How does the memory needed to forecast a stock's supply change with
   position in the chain? State it three ways, because I003's review showed
   they differ: for a reader confined to a finite window of its own stock's
   record; for a reader with a recursive memory of fixed size; and for a
   reader who can also observe stocks further up the chain (which is reach,
   not memory).
2. What is the value of that forecast at each position, in the sense of
   I003 (the part whose removal, with variance, activity and cost matched,
   changes what the consumer secures), as the supply shrinks along the chain?
3. Does forecasting by the consumers at one position change what there is to
   know, and what it is worth, at the next? Compare against the same chain
   in which upstream consumers take a constant fraction and forecast nothing.
   That comparison is the baseline of KL08: by-products open niches with no
   information involved, and a claim that exploitation creates demand for
   prediction has to beat it.
4. Given a cost per unit of memory, what is the greatest memory sustained
   anywhere in the chain, and how long is the chain, as functions of the
   external supply, the conversion efficiency and the cost? Where in the
   chain does the greatest memory sit, and what do the mean and the median
   do while it changes?

## Why this one now

It is the first of the two next steps named in the assessment of I003. It
bears on leaf 3.1 (what could supply a sequence), on 3.2 (can exploitation
make prediction more valuable for a later system) and on 4.1 (a frontier
that moves while most stay simple). Either outcome is useful. If memory
requirements do not grow along the chain, or the value does not survive the
shrinking supply, by-products are excluded as a source of a sequence, as
depletion now is. If they do, this is the first mechanism on record that
generates a graded sequence without placing it by hand, and question 4 gives
a scaling that can be tested.

## What is already known

Read these first and do not re-derive them. State in the report how each
constrained the work.

- **I003**: `iterations/I003-ceiling-with-feedback/` (report, review,
  assessment) and `theory/I003-ceiling-with-feedback.md`. Use the same
  framework and notation so results are comparable: the stock with
  carry-over, the harvest proportional to a forecast, mass-action uptake and
  the value factor. Carry its lessons: the linear model's divergences are
  artefacts (X19); a finite-window reader is not the same as limited memory
  (X20); the value factor applies to shared information at small
  fluctuations (P22); three of its checks could not fail.
- **P20 to P23, P09, P17, K22, X11.** In particular P09: every case so far of
  exploitation raising the value of prediction is loss avoidance over a
  fixed supply. Say whether a by-product is supply the undisturbed
  environment did not offer, and in what sense.
- **KL08, alert C17** (Goldford et al. 2018; Marsland et al. 2019): the
  baseline. **KL10, alert A9**: escalation is otherwise known only where the
  thing predicted is another predictor. Say whether forecasting a by-product
  is a case of that.
- **K01, K02**: a plain Markov supply gives no reason to hold more than the
  present. A by-product stream is not plain Markov if it has passed through
  dynamics with their own state.
- **KL01, KL07, D015**: one temperature. Name the fuel and the load at each
  position. A by-product chain is transduction with losses; total free
  energy secured falls along it.
- **K09, K10, K14**: the reinvestment law and its fixed-supply control.
- **I004** (`iterations/I004-neutral-frontier-null/`, under review): a null
  for a frontier when capacity brings no advantage. Question 4 should say
  how its prediction differs from that null.
- **Rule 7**: the consumers' rule refers to a forecast, so this is again a
  derivation about supplied predictors. Say so.

## Constraints

1. Pre-register, before any calculation, the setting, what will be derived
   and a stated expectation for each of the four questions, including the
   outcome that would exclude by-products.
2. Nothing placed by hand. The dynamics that a by-product passes through
   (how uptake becomes output, with what delay and what loss) must be the
   simplest physically motivated ones, stated as numbered assumptions, and
   the results must say which of those assumptions each depends on. Vary
   them: at least instantaneous conversion against conversion through a
   pool with its own turnover time.
3. Keep apart, as in I003: information available, information a reader of
   given memory holds, and the valued part.
4. For every claim that something grows along the chain, give the control
   in which it could have failed to: the chain with constant-fraction
   consumers, the chain with conversion that adds no state, and a single
   stock with a feed of the same autocorrelation function.
5. Check beyond the linear regime with a mass-conserving nonlinear
   simulation for at least one case of each main result, using exact
   information and not a Gaussian equivalent.
6. Classify, do not tune. State results as: under assumptions A, B, C the
   memory needed at position j is this function of j; without B it is that.
7. Prior art. Food-chain length and productivity, the filtering of signals
   through cascades, and cross-feeding are established fields. Search for
   what is known (web search and fetch tools and the PubMed connector may be
   used; no downloads from the shell; fetch only addresses a search returns;
   state the reading level of each source; paraphrase). Say what is restated
   and what, if anything, is new.
8. Where the derivation stops, say exactly where and why.

## Context given

- Programme snapshot: `programme/2026-12-18-programme.md`
- Log entries to read first: those named above, `knowledge/Q3.1.md`,
  `knowledge/Q3.2.md`, `knowledge/Q4.1.md`, `knowledge/gaps.md`
- `README.md` rules 1 to 9 and the templates

## What to deliver

- `prereg.md`, committed first
- `theory/I005-byproduct-chain.md`, every assumption numbered
- `iterations/I005-byproduct-chain/checks/`, scripts and outputs
- `report.md` from the template, with "Relation to what was already known"
  and "Novelty"

## Budget and stop rule

About two and a half hours. Checks light, one process: another agent is
running simulations on the same two cores. Commit and push work in progress
often; the session has been interrupted once tonight. Return with a result
or a blocker. Do not widen the question.
