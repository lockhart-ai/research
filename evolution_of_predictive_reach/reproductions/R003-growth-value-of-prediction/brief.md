---
id: R003
date: 2026-12-19
papers: [marzen2018 (bibliography entry; no note yet)]
bears_on: information paying for persistence: the second half of the central hypothesis (leaves 1.2, 3.3)
language: Python (exact calculation and optimisation on small chains); Rust only if the step beyond needs a population run
status: proposed
---

# R003: growth rate gained equals predictive information held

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
| T2 | When the matrix W of reproduction rates is invertible and the best strategy lies inside the simplex of probabilities, the best strategy has a closed form and the best rate is r* = −H[X_t \| Y_t] − Σ_x Pr(x) log Σ_p (W⁻¹)_{p,x}. The second term does not depend on the memory. | Their equations 2 and 3 |
| T3 | Hence the gain in best growth rate from having the memory is the mutual information between memory state and environment at the time of action, I[Y_t; X_t], which the paper calls the instantaneous predictive information. | Their equation 4 |
| T4 | That information is at most what the sensed past holds about the present, which is at most the environment's entropy minus its entropy rate. Among memories that reach the bound, the smallest are the causal states of the environment; under limits on size the paper expects lossy versions of them. | Their equation 5 and the argument after it |

The account read shows no worked numerical example in the paper. The
reproduction is therefore of the theorem, on environments we choose.

## What counts as a match

For each of the programme's four fuel sources as the environment
(`iterations/I010-rising-curve/design/`), and for memories given by finite
tables with one to four states:

- T1 and T2: the growth rate found by numerical optimisation of the
  strategy agrees with the closed form to within 1e-8 whenever the
  paper's two conditions hold, and the optimiser's strategy agrees with
  the closed-form strategy.
- T3: the gain in best growth rate over a population with no memory
  equals the predictive information of the memory, in the same units,
  to the same tolerance, whenever the conditions hold.
- T4: no memory exceeds the bound, and the bound is reached by the
  smallest memory the source allows (one remembered form for `one_step`,
  two for `two_step_delay`).
- Where the conditions fail (the best strategy sits on the edge of the
  simplex), report by how much T3 fails and in which direction. The
  paper states the conditions; it does not say how large the gap is.

## The step beyond (one, registered here)

In the paper each generation's offspring number multiplies the last, so
the population's growth is governed by the average of a logarithm, and
the best policy spreads its bets in proportion to the forecast. In I010 a
structure stores charge over about forty epochs before it copies, so what
governs is closer to a plain average, and the best policy always prepares
for the likelier form. These give different answers about what a memory
is worth.

Take the gate of I010 as the reproduction matrix (a structure reproduces
only when prepared for the form that arrives) and vary one thing: how
many captures must be stored before a copy is made, from one to forty.
Compute the best policy and the growth gained from a memory at each
value.

This tells us where I010's benchmark sits between the two regimes, which
relation between predictive information and return applies to which kind
of structure, and whether storing energy changes what information is
worth. It can be done exactly for small numbers of stored captures and by
a short population run for larger ones.

## What it does not show

The population does not affect its environment. Memory is free: no cost
of states appears, so return is not set against cost. Memories and
strategies are optimised by us, not arrived at by the population. There
is no thermodynamic accounting; reproduction rates are given numbers.

## Ledger entries this would bear on

K09 and K10 (return per nat and the threshold for persistence), which
take a return per unit of predictive information as given. This would say
what that return is under two different laws of growth.
