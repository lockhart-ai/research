---
key: crooks2019-local-second-laws
citation: Crooks G. E., Still S. "Marginal and conditional second laws of thermodynamics." EPL (Europhysics Letters) 125, 40005 (2019).
link: https://doi.org/10.1209/0295-5075/125/40005
type: peer-reviewed
read: full text of the arXiv version, arXiv:1611.04628v2 (3 June 2018). The journal page was not opened.
checked: 2026-12-17
bears_on: [Q0.1, Q1.2, Q1.3]
---

## What it asks

Can a second law be written for one part of a strongly coupled pair of
systems, without the idealisations of weak coupling, external measurement
devices or information reservoirs?

## What it shows and how

What the paper states.

**Setting.** Two subsystems X and Y that update in alternation as coupled
discrete-time Markov chains. Each has its own heat bath at one common
temperature and its own idealised work source. They may share an
interaction energy, and each may influence the other (feedback).

**Results.**

- Entropy production is defined for the pair, for one part alone
  (marginal) and for one part given the other's trajectory (conditional),
  each as a log-ratio of forward to reverse path probabilities. Each is
  therefore non-negative on average, and each is at most the total
  (Eq. 19).
- The marginal entropy production of X equals its entropy change minus
  its heat, minus a "transferred dissipation" term that exists only
  because Y responds to X (Eqs. 14, 15). The conditional one adds the
  corresponding term for Y.
- Transferred dissipation is a transfer entropy in the forward direction
  minus its time-reversed counterpart (Eqs. 16, 17). Transfer entropy
  alone equals it only if the reverse process is taken to have no
  feedback.
- The naive expression, entropy change of X minus heat into X, has no
  guaranteed sign when there is feedback.

## What it leaves open

The paper is a framework. It has no example, no steady-state analysis and
no statement about predictive information.

## What it means for us

Our reading:

- This is the general form of which the 2012 result is the no-feedback
  case. With an exogenous signal the transferred term vanishes and the
  subsystem's own balance has a definite sign. With feedback, the balance
  of a subsystem is only meaningful with the transfer term included.
- For the programme this matters wherever a subsystem changes its supply,
  as reaction-diffusion spots do by depleting their feed. A dissipation
  assigned to a spot from its own entropy and heat alone would not be
  guaranteed non-negative.
- The paper says which of the two quantities applies depends on what the
  observer knows about the other subsystem. That is a statement about the
  accounting, and it bears on Q0.1's requirement to fix the subsystem
  rule in advance.
