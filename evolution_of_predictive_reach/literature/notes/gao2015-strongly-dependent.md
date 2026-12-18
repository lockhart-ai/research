---
key: gao2015-strongly-dependent
citation: Gao, Ver Steeg and Galstyan. "Efficient estimation of mutual information for strongly dependent variables." arXiv:1411.2003. A proceedings version (PMLR volume 38) appeared in search results and was not opened.
link: https://arxiv.org/pdf/1411.2003
type: peer-reviewed conference paper (read as the arXiv preprint)
read: full text of the arXiv PDF through a tool's account; figures not seen; one appendix garbled in extraction
checked: 2026-12-18
bears_on: [lib, I001, L005]
---

## What it asks

Why nearest-neighbour estimators of mutual information fail for strongly
dependent continuous variables, and how to correct them.

## What it shows and how

Source reports:

- For the plain nearest-neighbour estimator and for the
  Kraskov-Stogbauer-Grassberger estimator, the estimate is bounded above by
  roughly (d - 1) log N in d dimensions. To estimate a true mutual
  information I within epsilon therefore needs N >= C exp((I - epsilon) /
  (d - 1)) + 1 samples (their Theorems 2 and 3): the number of samples
  grows exponentially with the information. With too few samples the
  estimate falls short.
- The cause given is the assumption that the density is uniform within the
  neighbourhood of each point, which fails when the density is concentrated
  near a curve or surface.
- A local non-uniformity correction replaces the neighbourhood volume by
  that of a box aligned with the local principal axes, applied when the
  ratio of the two volumes falls below a threshold set empirically.
- Limits stated: assumes local linearity; the threshold is a heuristic; the
  theory is for continuous densities. A discrete variable paired with a
  continuous one is not treated.

## What it leaves open

The mixed discrete-continuous case that `lib/mi.py` uses.

## What it means for us

Our reading: the direction (downward) and the cause (strong dependence
breaks local uniformity) match what the I001 review found near the ceiling.
The theorem itself does not transfer: for a binary target the information
is at most one bit, so the exponential sample requirement is not the
binding limit. No correction in this paper applies to our estimator as it
stands.
