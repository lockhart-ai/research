---
key: paninski2003-entropy-estimation
citation: Paninski L. "Estimation of entropy and mutual information." Neural Computation 15, 1191-1253 (2003).
link: https://www.cns.nyu.edu/pub/eero/paninski-infoEst-2003.pdf
type: peer-reviewed
read: first 100,000 of about 125,000 characters of a PDF copy on a university page, through a tool's account: main text and the first appendix
checked: 2026-12-18
bears_on: [lib, I001, L005]
---

## What it asks

What can be proved about the bias and variance of entropy and mutual
information estimators for discrete data, especially when the number of
bins is comparable to the number of samples.

## What it shows and how

Source reports:

- The plug-in entropy estimator is biased downward for every distribution
  that is not degenerate, with -log(1 + (m - 1)/N) <= bias <= 0 for m bins
  and N samples, and bias -(m - 1)/(2N) to leading order at fixed m. The
  Miller-Madow correction adds (m' - 1)/(2N), with m' the number of
  occupied bins; it is described as a poor remedy when N is not large
  compared with m.
- No unbiased estimator of entropy or of mutual information exists for
  discrete data.
- When N/m tends to a constant the plug-in bias does not vanish; when N is
  much smaller than m no consistent estimator exists. Variance is small by
  comparison, so bias dominates the error unless N is large relative to m.
- A best-upper-bound estimator is constructed to minimise worst-case bias
  plus variance.
- For mutual information, the belief that the plug-in estimate is biased
  upward everywhere is called a misunderstanding: there are distributions
  for which it is biased downward. The sign of the leading term depends on
  how many joint bins have support. The tool's rendering of that
  coefficient was garbled and is not copied here.

## What it leaves open

Continuous variables; nearest-neighbour estimators.

## What it means for us

Our reading: two cautions for `lib/`. The sign of the bias of a plug-in
mutual information is not guaranteed, so "the estimate is an upper bound"
is not a safe reading. And a bias correction is itself an estimate: with
few samples per occupied bin, no correction is reliable.
