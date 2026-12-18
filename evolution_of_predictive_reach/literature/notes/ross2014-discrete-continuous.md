---
key: ross2014-discrete-continuous
citation: Ross. "Mutual information between discrete and continuous data sets." PLoS ONE, e87357 (2014).
link: https://pmc.ncbi.nlm.nih.gov/articles/PMC3929353
type: peer-reviewed
read: full prose of the PubMed Central page through a tool's account; equations and figures are images there and were not seen
checked: 2026-12-18
bears_on: [lib, I001, L005]
---

The estimator implemented as `mi_dc` in `lib/mi.py`.

## What it asks

How to estimate the mutual information between a discrete variable and a
continuous one without binning.

## What it shows and how

Source reports:

- For each point, find the distance to its k-th nearest neighbour among
  points with the same discrete value, then count the points of any value
  within that distance. The estimate averages a combination of digamma
  functions of these counts, of k, of the class sizes and of N.
- Tested against binning on square-wave and Gaussian distributions with
  three discrete values and known answers, with 10,000 and 400 points, 100
  data sets each. The nearest-neighbour method is reported as much more
  reliable than binning, which over- or under-estimates depending on bin
  size.
- k should be a small integer much less than N: larger k lowers sampling
  error and raises coarse-graining error.

The tool's account found no discussion of the estimator's behaviour when
the information approaches the entropy of the discrete variable, of ties,
or of classes with fewer than k + 1 points. No numerical bias values are
given in the prose.

## What it leaves open

Bias near the ceiling; unbalanced classes beyond the factors of two and
five used in the tests.

## What it means for us

Our reading: the source of our estimator does not characterise the regime
in which I001 used it (shares of 0.9 and above, class balance 0.71 to
0.87). The layout-dependent downward bias found by the I001 review is
therefore our own result, not a known property with a published
correction.
