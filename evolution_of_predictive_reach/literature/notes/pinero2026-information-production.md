---
key: pinero2026-information-production
citation: Piñero J., Sowinski D. R., Ghoshal G., Frank A., Kolchinsky A. "Information bounds production in replicator systems." Communications Physics (2026). arXiv:2501.00396.
link: https://doi.org/10.1038/s42005-026-02527-5
type: peer-reviewed
read: full text of arXiv v3 through a fetch tool's account of the page (last ~5% of the page not covered). The journal version was not opened. Equations and numbers below should be checked against the paper before reuse.
checked: 2026-12-17
bears_on: [Q1.1, Q1.2, Q1.4, Q2.1, P05, P06, Q3.1, Q6.1]
---

## What it asks

How can simple replicators with no sensors acquire and use information about
a fluctuating environment, and how much does that information raise their
productivity?

## What it shows and how

Source reports:

- **Model.** Autocatalytic replicators competing for one reactant in a
  well-mixed flow reactor. The environment is a discrete random variable
  (in the application, weak or strong light) that sets which replicator
  wins. Active phases alternate with closed, inactive phases in which
  exchange reactions partly rebalance the replicators.
- **Decomposition.** Average productivity equals the ideal productivity
  minus a constant and minus a term proportional to a cross-entropy, which
  splits into the entropy of the winner's identity, minus the mutual
  information between the winner and whatever the system's preparation
  retains (side information), plus a divergence between the optimal and the
  actual initial composition.
- **Bound.** The gain in the productivity bound from side information is a
  system constant times that mutual information, independent of other
  chemical detail. The optimal composition resembles Kelly's proportional
  betting, with a bias toward slower replicators.
- **Memory without sensors.** The composition at the start of an active
  phase retains a trace of the previous environment. The memory is one step
  deep and is reset in each active phase. It helps only when successive
  environments are positively correlated; with uncorrelated or
  anticorrelated environments full erasure is best, because the
  one-dimensional inactive dynamics cannot invert the trace.
- **Application.** A model of two synthetic photocatalytic macrocycles, with
  a proposed flow-reactor experiment. No experiment is reported.
- **Terms.** The paper calls the correlations needed for a functional
  outcome "functional information", citing Hazen et al. among others, and
  cites Kolchinsky and Wolpert's semantic information as related, without
  setting out a formal relation between the two.

Not in the paper: thermodynamic cost (no entropy production or free energy
accounting); stochastic effects; accumulation of information over time. The
strategy is fixed and the memory is reset each cycle.

## What it leaves open

The authors list longer memories, coexisting winners, more complex networks,
noise, and strategies that change over time as future work.

## What it means for us

Our reading:

- This is an analytical result of the kind Q1.1 asks for, in a system with
  no designed agent: a curve of accessible production against bits about
  the future, linear in the mutual information up to the entropy of the
  environment. The programme already cites it under Q1.4.
- Production in a flow reactor is closer to "capture of supply" than the
  viability functions used in the semantic information papers.
- The finding that an unsensed chemical trace helps only for positively
  correlated environments is a precise statement about what a physical
  precursor of a useful trace (Q2.1) can and cannot do.
- For P06: the same group uses "functional information" for what
  Kolchinsky and Wolpert call semantic information. A reader of P06 should
  know the two terms are sometimes used as near-synonyms, and that Hazen's
  quantity (rarity of configurations reaching a performance level) is a
  different object.
- It does not address self-reinforcement: the information is bounded by the
  entropy of a fixed environment.
