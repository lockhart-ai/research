---
id: R003
date: 2026-12-19
papers: [marzen2018 (bibliography entry; no note yet)]
bears_on: information paying for persistence: the second half of the central hypothesis (leaves 1.2, 3.3)
language: Python (exact calculation and optimisation on small chains); Rust only if the step beyond needs a population run
status: proposed
---

# R003: growth rate gained equals predictive information held, before any cost of memory

## The fundamental question (verbatim)

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

From the central hypothesis in the same file:

> Where additional predictive information enables access to previously inaccessible free energy, and the resulting return exceeds the physical costs of acquiring, maintaining and exercising that capability, conditions exist for its persistence and further development.

This reproduction serves the clause on return. It rebuilds the published
result that, for a population in a fluctuating environment, the gain in
the best attainable growth rate from a memory is exactly the predictive
information that memory holds. I010's stopping benchmark assumed a
different relation (copies in proportion to the fraction of arrivals a
structure is prepared for). The two need to be reconciled, and the step
beyond does that.

## Paper and how it was read

- [Marzen and Crutchfield 2018](https://doi.org/10.1103/PhysRevE.98.012408),
  "Optimized bacteria are environmental prediction engines". Read on 19
  December as arXiv:1802.03105 through a fetch tool's account of the
  full-text page, in two parts covering the whole page. That is an
  automatic summary of the text and not the text itself: the formulas
  below must be checked against the paper by the builder before any is
  used, and the builder writes the literature note.
- The paper says its derivation follows Bergstrom and Lachmann 2004,
  "Shannon information and biological fitness" (IEEE Information Theory
  Workshop) (not read in full), and extends Kelly's analysis of
  proportional betting. Rivoire and Leibler 2011 and Donaldson-Matasci et
  al. 2010 (both not read in full) treat the same value of information.

## What the paper states

The setting. An environment x_t follows a stationary process that the
population does not affect. Each individual carries a heritable memory
state y_t, set by what it has sensed, with a delay between sensing and
acting. At each step an individual takes a phenotype p with probability
Pr(p | y_t), and a phenotype p in environment x reproduces at rate
f(p, x). The population grows as n_{t+1} = Σ_p Pr(p | y_t) n_t f(p, x_t),
and the quantity optimised over the strategy Pr(p | y_t) is the expected
log growth rate.

| Target | Statement | Where |
| --- | --- | --- |
| T1 | Expected log growth rate r = Σ over (y_t, x_t) of Pr(y_t, x_t) log Σ_p Pr(p \| y_t) f(p, x_t). | Their equation 1 |
| T2 | When the matrix W of reproduction rates is invertible and the best strategy lies inside the simplex of probabilities, the best strategy has a closed form and the best rate is r* = −H[X_t \| Y_t] − Σ_x Pr(x) log (W⁻¹1)_x, with W[p, x] = f(p, x). The second term does not depend on the memory. **The paper prints the wrong index in this term; see below.** | Their equations 2 and 3 |
| T3 | Hence the gain in best growth rate from having the memory is the mutual information between memory state and environment at the time of action, I[Y_t; X_t], which the paper calls the instantaneous predictive information. | Their equation 4 |
| T4 | That information is at most what the sensed past holds about the present, which is at most the environment's entropy minus its entropy rate. Among memories that reach the bound, the smallest are the causal states of the environment; under limits on size the paper expects lossy versions of them. | Their equation 5 and the argument after it |

**An index error in the printed formula**, found by the independent review
and checked by us. With W[p, x] = f(p, x), the growth factors are Wᵀ
applied to the strategy, and the normalisation in their equation 2 gives
(W⁻¹1)_x, the sum of **row** x of the inverse. Their equation 3, and the
journal's Appendix A according to the review, print the sum of column x.
A symmetric W hides the difference, and so does T3, where the term
cancels.

The account read shows no worked numerical example in the paper. The
reproduction is therefore of the theorem, on environments we choose.

## What counts as a match

Version: arXiv:1802.03105 and the journal text; the builder records which
was used for each formula.

- **An absolute-rate test that tells the two formulas apart.** Two
  equally likely environments, no cue, W = [[4, 1], [2, 3]]. Direct
  optimisation gives a strategy of (1/4, 3/4), both growth factors 2.5,
  and a best rate of ln 2.5 = 0.916291. The row-sum form gives the same.
  The printed column-sum form gives 1.060132. Both outcomes are
  documented in the report.

For each of the programme's four fuel sources as the environment
(`iterations/I010-rising-curve/design/`), and for memories given by finite
tables with one to four states:

- T1 and T2: the growth rate found by numerical optimisation of the
  strategy agrees with the row-sum closed form to within 1e-8 whenever
  the paper's two conditions hold, and the optimiser's strategy agrees
  with the closed-form strategy.
- T3: the gain in best growth rate over a population with no memory
  equals the predictive information of the memory, in the same units, to
  the same tolerance, whenever the closed-form strategies are feasible.
- T4: no memory exceeds the bound, and the bound is reached by the
  smallest memory the source allows (one remembered form for `one_step`,
  two for `two_step_delay`).
- Where the conditions fail (the best strategy sits on the edge of the
  simplex), report by how much T3 fails and in which direction.

## The step beyond (one, registered here)

Why does I010's benchmark differ from this theorem, and which applies?

The first version of this brief put the difference down to stored
charge. The independent review showed that is not the first cause. With
one capture per copy and a shared forecast of 0.62, the best fraction of
a lineage to prepare for the likelier form is 0.62 if a parent is
replaced by its copy (multipliers 1 and 0), and 0.86 if the parent
survives either outcome (multipliers 2 and 1). Parent survival alone
moves the best policy most of the way from proportional betting toward
always preparing for the likelier form. We have checked both numbers.

So the step isolates one thing at a time.

- *Held fixed and declared:* the parent survives; charge left after a
  copy, for parent and for copy; the forecast is shared by the lineage;
  the policy does not see the stored charge; the population is uncrowded
  (no competition for sites).
- *Varied:* the number of captures stored before a copy, at two values, 1
  and 40.
- *Compared against* a population with no memory, at each value.
- *Control:* at one capture per copy, replacement against survival of the
  parent, which must give 0.62 and 0.86.
- *The outcome that changes the next decision.* If at 40 captures the
  growth gained from a memory follows the gain in prepared fraction and
  not the predictive information held, I010's benchmark is the right
  form for structures that store before copying, and the theorem
  applies to structures that do not. If it follows the information, the
  benchmark is wrong and is replaced before I010 resumes.

I010's competition for a fixed number of sites is a further difference.
It is left for a separate comparison using growth of an invader, and is
not part of this step.

## What it does not show

The population does not affect its environment. Memory is free: no cost
of states appears, so this is a gross benefit and return is not set
against cost. Memories and
strategies are optimised by us, not arrived at by the population. There
is no thermodynamic accounting; reproduction rates are given numbers.

## Ledger entries this would bear on

K09 and K10 (return per nat and the threshold for persistence), which
take a return per unit of predictive information as given. This would say
what that return is under two different laws of growth.
