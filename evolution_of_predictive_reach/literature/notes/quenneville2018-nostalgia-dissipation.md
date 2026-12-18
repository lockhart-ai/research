---
key: quenneville2018-nostalgia-dissipation
citation: Quenneville M. E., Sivak D. A. "Energy dissipation and information flow in coupled Markovian systems." Entropy 20, 707 (2018).
link: https://doi.org/10.3390/e20090707
type: peer-reviewed
read: Sections 1 to 3 and the start of the discussion of the arXiv version, arXiv:1807.00116v1 (the version submitted to the journal). The rest of the discussion and the journal's final text were not read.
checked: 2026-12-17
bears_on: [Q1.3, K04, K05, K12]
---

## What it asks

How tight is the bound of Still et al. 2012? What share of a driven
system's dissipation is the non-predictive information, and what sets it?

## What it shows and how

What the paper states. It works in the 2012 setting (alternating work and
relaxation steps, detailed-balance system dynamics, a signal with no
feedback) at steady state, with two-state systems driven by a two-state
Markov environment.

- It writes the 2012 result per time step as an equality: total
  dissipation equals nostalgia minus the free-energy change in the
  relaxation step.
- The ratio phi of nostalgia to total dissipation is the share of
  dissipation that occurs in work steps. At steady state it equals the
  learning rate of Barato, Hartich and Seifert divided by the heat
  released, and total work, dissipated work and heat released are all
  equal.
- Derived for weak driving: phi = 1 / (1 + k_env / k_sys) in the
  continuous-time limit, where k_sys is the system's equilibration rate
  and k_env the environment's switching rate.
- Found numerically across the parameter ranges explored, and proposed as
  general: 1 / (1 + k_env / k_sys) <= phi <= 1. The bound of 2012 is
  saturated (phi = 1) when the system equilibrates much faster than the
  environment changes.
- Nostalgia itself grows with the energy gap and with k_sys / k_env.

## What it leaves open

The lower bound on phi is shown for two-state models and argued, not
proved, for larger ones. Non-Markov signals and feedback are not treated.

## What it means for us

Our reading:

- This is the direct quantitative follow-up to the 2012 paper and it
  supports the equality while showing how much lies outside it. For a
  system that responds slowly compared with its environment, most of the
  loss is in relaxation and the Still term is a small part.
- It bears on K05 and K12. The manuscript's "Still amount" is the whole
  difference between a predictive and a non-predictive slot only because
  the realisation recovers the post-quench free energy with a controlled
  protocol. With free relaxation the relaxation loss differs between the
  two slots as well. Using the manuscript's own Section 6.2 numbers
  (which we recomputed), the quench work differs by 1.192 kT per update
  against a Still amount of 0.379 kT, a factor of about 3.1.
- In these models a system that tracks its environment faster has more
  nostalgia, not less. Responsiveness raises the Still term unless what is
  tracked persists.
