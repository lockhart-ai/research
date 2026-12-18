---
key: daimer2023-uncertainty
citation: (a) Daimer D., Still S. "Thermodynamically rational decision making under uncertainty." arXiv:2309.10476 (2023; v3 July 2024). (b) Daimer D., Still S. "The physical observer in a Szilárd engine with uncertainty." arXiv:2309.10580 (2023; v2 July 2024).
link: https://arxiv.org/abs/2309.10476 and https://arxiv.org/abs/2309.10580
type: preprint (both). No journal version of either was found in Crossref on 2026-12-17.
read: (a) main text of v3, seven pages. (b) abstract, introduction, opening of the model section and conclusion of v2 only; the 37-page body was not read.
checked: 2026-12-17
bears_on: [Q1.2, Q1.3, Q4.2, K05, K06]
---

## What it asks

For the simplest decision problem with uncertainty, can the memories that
maximise an engine's net work be written down in closed form, and how do
they differ from coarse graining?

## What it shows and how

What the papers state. Both use the engine class of Still 2020.

**Setting.** A Szilárd engine in which a fraction v of the observable
outcomes reveal with certainty which side is empty and the rest reveal
nothing. Memory is formed at temperature T_M and work is extracted at T,
with tau = T / T_M. A "thermodynamically rational" observer is defined as
one that uses the map p(m | x) maximising the upper bound on net work
output, k(T I[M; U] - T_M I[M; X]).

**Results of (a).**

- The obvious three-way coarse graining (left, uninformative, right)
  captures all v bits of usable information and stores h_2(v) further bits
  about whether an outcome was informative, which cannot be turned into
  work. Its net output bound is negative when tau - 1 < h_2(v) / v, and at
  equal temperatures it loses at least kT h(v) per cycle.
- The optimal maps are soft partitions with one, two or three memory
  states. The transitions between them are at tau = 1/v (one to two, for
  v > 1/2), tau = 2 (two to three, for every v > 1/2) and
  tau = 1 + log_2(1/v) (one to three, for v <= 1/2). Below the first
  transition the best strategy is to store nothing.
- With two states, uninformative outcomes are assigned at random, which
  costs nothing. With three, they go to a "do nothing" state, and
  informative outcomes are sometimes sent there as well to save cost.
- There is a region of (v, tau) where the optimal observer obtains
  positive net work and an observer restricted to coarse graining does
  not.

**Stated in (b)** (abstract and conclusion): in standard information
engines the demon's strategy is laid down in advance by an external
experimenter; the optimal strategies here come from maximising net work
with an iterative algorithm; observers limited to the parameterised soft
partitions do as well as unconstrained ones; observers limited to coarse
graining do worse.

## What it leaves open

Not treated in what we read: finite-time operation; how a physical
observer would come to use the optimal map; the cost of the machinery
that applies the protocols. Paper (b) says the optimal map, once known,
can be built into machinery as a code book.

## What it means for us

Our reading:

- These papers extend Still 2020 and 2022 without changing the logic. The
  optimum is found by an algorithm and then built in. The external
  experimenter is replaced by an optimisation, not by a dynamics.
- They give the cleanest statement of a point that matters for K05 and
  K06: storing information that is accurate but unusable is a net cost,
  and at equal temperatures the best memory is none.
- "Thermodynamically rational" is a definition. It is not a claim that
  physical systems behave this way.
- The threshold tau = 1 + log_2(1/v) is a closed-form example of a
  break-even condition for holding any memory at all, of the same kind as
  K09's threshold, with the temperature ratio in the role of the return.
