---
key: mahara2010-entropy-balance
citation: Mahara H., Yamaguchi T. "Calculation of the entropy balance equation in a non-equilibrium reaction-diffusion system." Entropy 12, 2436-2449 (2010).
link: https://doi.org/10.3390/e12122436
type: peer-reviewed (listed by the journal as a review)
read: full text through a fetch tool's account of the publisher page. The backward rate value quoted below should be checked against the paper.
checked: 2026-12-17
bears_on: [thermodynamically consistent reaction-diffusion, Q1.3, I001, models]
---

## What it asks

How can entropy production, entropy flow and entropy change be computed for
Gray-Scott patterns, given that the standard model's irreversible reactions
make entropy production undefined?

## What it shows and how

Source reports: a reversible Gray-Scott model with three species, in which
both the autocatalytic step and the decay step have backward reactions with
a small rate constant (0.001 in the main figures). A chemical potential
defined relative to the equilibrium state allows the entropy flow to be
evaluated at the boundary. For self-replicating spots the entropy production
rises quickly while spots divide and slowly once the pattern looks static,
roughly in proportion to pattern density. In the bistable region it takes
two values, so it does not act as a global Lyapunov function.

## What it leaves open

Time-dependent feeding; any informational reading of the pattern; the limit
of vanishing backward rate.

## What it means for us

Our reading: a ready-made reversible version of our working model exists,
with published entropy-balance calculations to test `lib/` code against.
The earlier papers that introduced it (Mahara and co-workers, J. Chem. Phys.
2004 and later) were located and not read; see `leads.md`. The modern
general framework is `falasco2018-turing-information` and the papers listed
with it in `map.md`.

## Addendum, L002 (2026-12-17)

The 2004 paper that introduced the model is now noted in
`mahara2004-reversible-gray-scott` (read through a tool's account). This
2010 paper was not re-read. For what the reversible model still lacks, and
for closed and chemostatted alternatives, see
`hao2025-variational-gray-scott` and `falasco2018-turing-information`.

