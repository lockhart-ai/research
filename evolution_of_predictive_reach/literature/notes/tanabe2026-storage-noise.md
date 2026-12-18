---
key: tanabe2026-storage-noise
citation: Tanabe K. "Thermodynamic limits of information storage under persistent noise." arXiv:2611.35518 (2026). Date inferred from the arXiv identifier.
link: https://arxiv.org/pdf/2611.35518
type: preprint (single author; no journal version known to us)
read: full text of the arXiv PDF through a tool's account, including methods and supplementary notes; equations as the tool reported them
checked: 2026-12-18
bears_on: [Q1.3, Q5, L005]
---

Found during L005 in a search for the cost of holding a record. Not in the
reference guide. A recent preprint: treat as unreviewed.

## What it asks

What steady dissipation is needed to hold information in a memory whose
bits are flipped by noise that repair cannot switch off.

## What it shows and how

Source reports:

- Model: M binary bits holding a K-bit message, density R = K/M. Each bit
  flips independently at rate lambda. Repair flips one bit at a time at a
  rate per bit of at most r. The kinetic resource is rho = r / lambda.
- Capacity: with q* = 1 / (2 + rho), the largest density that can be held
  is R* = 1 - h2(q*), the capacity of a binary symmetric channel with error
  q*. Above it, information decays at rate 2 lambda + r whatever the
  encoding.
- Minimum maintenance dissipation: for R below R*, the least entropy
  production rate per bit, in units of lambda, is
  Psi_rho(R) = (1 - 2 q_R) ln[ rho (1 - q_R) / ((rho + 2) q_R - 1) ],
  where h2(q_R) = 1 - R. It diverges logarithmically as R approaches R*,
  and at low density the cost per unit density tends to
  4 ln 2 (1 + 1/rho). Example values: rho = 10 gives R* = 0.586 and
  Psi(0.5) = 2.59; rho = 100 gives Psi(0.5) = 1.69.
- Achievability by autonomous memories built on linear codes, in the limit
  of large memory, with retention time exponential in M at fixed slack
  below capacity.
- Passive memories are set apart: where an energy barrier suppresses the
  noise itself, the bound does not apply. For such a memory the barrier
  must grow like ln M minus the log of the tolerated error, in units of
  kT.
- The author says the cost is a rate of upkeep, distinct from Landauer's
  cost of a logical operation, and that the numbers depend on the assumed
  noise model.

## What it leaves open

Local or asymmetric noise; cost of the decoder and of the repair machinery;
finite sizes (numerical checks use codes of 16 to 40 bits).

## What it means for us

Our reading: the closest thing found to a power for holding a record
reliably. It gives upkeep per bit per unit time as a function of density,
noise rate and repair rate, for actively repaired memory under one noise
model. Lifetime enters through code size, not through a simple law, and
error probability enters only logarithmically. It supports the programme's
statement that Landauer's analysis sets no price on storage per unit time,
and X06 (no universal holding price): the price exists only once the noise
and the means of repair are specified. As an unreviewed preprint read
through a tool, none of its formulas should be used before a full read.
