---
key: holmes2019-controlled-bias
citation: Holmes and Nemenman. "Estimation of mutual information for real-valued data with error bars and controlled bias." arXiv:1903.09280 (2019). A journal version (Physical Review E 100, 022404) appeared as a search-result address and was not opened.
link: https://ar5iv.arxiv.org/html/1903.09280
type: peer-reviewed (read as the arXiv preprint)
read: first 100,000 of about 175,000 characters of the ar5iv rendering through a tool's account: through the fourth figure. Details of reparameterisation and the conclusions were not read
checked: 2026-12-18
bears_on: [lib, I001, L005]
---

## What it asks

How to tell, from the data alone, whether a nearest-neighbour estimate of
mutual information is biased, and how to put an error bar on it.

## What it shows and how

Source reports:

- Split the data into non-overlapping subsets of several sizes and estimate
  on each. The variance across subsets, fitted as inversely proportional to
  sample size, extrapolates to an error bar at full size. Bootstrap
  resampling is said to be unsuitable for this.
- Bias shows as drift of the estimate with sample size by more than its
  standard deviation. Choose k for which there is no such drift, the
  standard deviation is smallest, and the estimate is stable for nearby k.
- Large k tends to under-estimate; small k has large variance and bias of
  either sign.
- Transforming each variable to normal marginals reduces the bias; the
  mutual information is unchanged by such transformations.
- There is no universally unbiased estimator for continuous data, and the
  asymptotic form of this estimator's bias is not known.

## What it leaves open

The mixed discrete-continuous estimator is not the subject. How the needed
sample size depends on the size of the information was not in the part
read.

## What it means for us

Our reading: a procedure, not a correction. `lib/mi.py` already applies
normal scores. The subsample-drift check and the k-stability check are
cheap to add and would have flagged the near-ceiling case.
