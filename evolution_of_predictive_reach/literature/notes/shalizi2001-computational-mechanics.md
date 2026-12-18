---
key: shalizi2001-computational-mechanics
citation: Shalizi and Crutchfield. "Computational mechanics: pattern and prediction, structure and simplicity." Journal of Statistical Physics 104 (3-4), 817-879 (2001). Preprint arXiv:cond-mat/9907176.
link: https://doi.org/10.1023/A:1010388907793 ; https://arxiv.org/abs/cond-mat/9907176
type: peer-reviewed (read as the arXiv preprint, v2)
read: first 100,000 of about 138,000 characters of the arXiv PDF through a tool's account: main text and appendices up to part of Appendix G
checked: 2026-12-18
bears_on: [Q4.2, L005]
---

## What it asks

What the simplest representation of a process is that predicts its future
as well as the whole past does.

## What it shows and how

Source reports:

- Causal states are classes of pasts: two pasts belong together when they
  give the same conditional distribution over the entire future of the
  process, for futures of every length.
- Theorems: causal states predict as well as the full past and are
  sufficient statistics for the future; among partitions that predict as
  well they have the least statistical complexity; they are unique up to
  relabelling; their transitions are the least random; the excess entropy
  (mutual information between whole past and whole future) is at most the
  statistical complexity.
- A remark notes that if only a future of fixed finite length need be
  predicted, states can be merged into simpler ones: the optimality of
  causal states depends on predicting the whole future.
- Stated limits: a stationary, discrete-time, discrete-valued process whose
  probabilities are known exactly; prediction from the process's own past
  only, with no outside source of information; no cost of observation.

## What it leaves open

Inference from finite data; an observer predicting something other than
the process it observes; any physical cost.

## What it means for us

Our reading: the programme's sentence in leaf 4.2 (histories that differ in
countless ways may imply the same distribution over the futures that
matter) is a fair statement of the causal-state idea, with conditions. The
source's classes are defined over all futures of one process observed
exactly. "The futures that matter" is the programme's extension; the
source's remark on finite-length futures shows that restricting the futures
gives a coarser, cheaper partition, which is the direction the programme
needs, but the source does not develop it. The guide's check line (state
complexity and predictive information can differ) matches the theorem that
excess entropy is at most statistical complexity.
