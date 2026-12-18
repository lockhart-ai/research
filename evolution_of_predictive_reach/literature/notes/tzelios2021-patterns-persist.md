---
key: tzelios2021-patterns-persist
citation: Tzelios P. M., Bishop K. J. M. "Patterns that persist: heritable information in stochastic dynamics." arXiv:2101.01469 (2021). Whether a journal version exists was not checked.
link: https://arxiv.org/abs/2101.01469
type: preprint
read: the first 200,000 of about 320,000 characters of the ar5iv rendering, through a tool's account in two parts; the experiment and appendices were not read
checked: 2026-12-18
bears_on: [Q1.3, Q2.2, L005]
---

Listed in `leads.md` by L001 from its abstract; read further in L005.

## What it asks

What makes a pattern in a stochastic system persist, and what persistence
costs.

## What it shows and how

Source reports:

- Setting: continuous-time Markov processes on N states with every state
  given the same mean lifetime. Heritable information is the mutual
  information between the state now and the state a lag earlier. A
  persistent pattern is a slowly relaxing mode.
- Persistence is rare among randomly sampled networks.
- Networks optimised for persistence: with detailed balance the slowest
  relaxation rate can be made to fall only algebraically with size, about
  47 N^-3; with strong driving it can fall like 1 / Gamma(N/2 + 1), far
  faster. Across optimised networks the slowest rate decreases as entropy
  production rises.
- The authors read this as a thermodynamic cost of persistence, with
  entropy production bounding the lifetime. In the part read this is an
  observed trend from numerical optimisation, not a proved inequality.
- They note the results depend on the assumption of equal state lifetimes,
  and that real systems can have low-energy states that trap for long
  times.

## What it leaves open

A proved bound. Memories protected by energy barriers, which the equal
lifetime assumption excludes.

## What it means for us

Our reading: a second source on holding cost, of a different kind: where
barriers are not available, dissipation is what buys lifetime. It is an
empirical trend in a model class, so it constrains nothing yet. Relevant to
leaf 2.2 (retention under the physics-alone scope) as well as leaf 1.3.
