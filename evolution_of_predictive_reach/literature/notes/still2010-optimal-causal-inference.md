---
key: still2010-optimal-causal-inference
citation: Still, Crutchfield and Ellison. "Optimal causal inference: estimating stored information and approximating causal architecture." Chaos 20, 037111 (2010), https://doi.org/10.1063/1.3489885 (journal details as checked by L003 in `leads.md`; the journal page was not opened). Read as the preprint arXiv:0708.1580, version dated August 2010.
link: https://arxiv.org/abs/0708.1580
type: peer-reviewed (read as the arXiv preprint)
read: first 100,000 of about 230,000 characters of the ar5iv rendering through a tool's account: through the proof of the first corollary. Finite-data estimation, examples and conclusions were not read
checked: 2026-12-18
bears_on: [Q4.2, L005]
---

## What it asks

How to build a model of a process that trades predictive power against
model complexity, and how that relates to the causal states of
computational mechanics.

## What it shows and how

Source reports:

- Objective: choose an assignment of pasts to model states R that maximises
  I[R; future] - lambda I[past; R]. This is the Information Bottleneck with
  the future as the relevant variable.
- As lambda goes to zero (prediction given priority) the assignment becomes
  deterministic and the optimal partition is the causal-state partition.
  Other maximally predictive partitions score lower by lambda times their
  excess statistical complexity.
- At finite lambda the abstract reports a graded hierarchy of approximate
  models, with abrupt changes marking scales of structure, and a correction
  for finite-sample fluctuations that prevents over-fitting.
- No thermodynamics; "cost" is coding rate only.

## What it leaves open

From what was read: the finite-sample method in detail. One learner, one
process, one future.

## What it means for us

Our reading: this ties the bottleneck of leaf 4.2 to causal states for a
passive observer of one process. Together with Still 2009
(`still2009-interactive.md`) and Still 2020 (KL02) it completes a chain:
the same objective appears as optimal causal inference, as optimal
interactive learning and as the minimiser of a dissipation bound. None of
the three says how many different futures one record serves, which is what
reach needs. The programme does not cite this paper.
