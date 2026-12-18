---
key: bialek2001-predictability
citation: Bialek, Nemenman and Tishby. "Predictability, complexity, and learning." Neural Computation 13 (11), 2409-2463 (2001). Preprint arXiv:physics/0007070.
link: https://doi.org/10.1162/089976601753195969 ; https://arxiv.org/abs/physics/0007070
type: peer-reviewed (read as the arXiv preprint)
read: two 100,000-character windows of the ar5iv rendering through a tool's account (characters 0 to 100,000 and 200,000 to 300,000 of about 600,000): the opening sections and the derivation for finite-parameter models. The power-law case, the discussion of complexity measures and the conclusions were not read
checked: 2026-12-18
bears_on: [Q4, Q4.2, L005]
---

## What it asks

How much the past of a time series tells about its future, how that amount
grows with the length of past observed, and what it has to do with
complexity and learning.

## What it shows and how

Source reports:

- Predictive information is the mutual information between a past segment
  of duration T and the future of the same series:
  I_pred(T, T') = S(T) + S(T') - S(T + T'), with T' taken to infinity. It is
  the sub-extensive part of the entropy; the extensive part cancels, so
  I_pred(T) / S(T) tends to zero.
- T is the length of past observed (or the number of samples), not a
  forecast horizon.
- Growth with T falls into classes: a finite limit (a periodic process is
  the example given); logarithmic growth for processes described by a
  finite number of parameters; power-law growth for non-parametric cases.
- The finite-parameter result (their Eq. 63): S_1(N) is approximately
  (K/2) log2 N for N independent samples drawn from a model with K
  parameters, the parameters having a smooth prior. Conditions reported:
  finite K, non-singular Fisher information, a family in which distant
  parameters give distinguishable distributions; the derivation neglects
  fluctuations, whose control depends on the Vapnik-Chervonenkis dimension.
  If the parameterisation is redundant an effective dimension replaces K.
- The mutual information between the whole past and the whole future is
  identified with what others call excess entropy, effective measure
  complexity or stored information.

## What it leaves open

From what was read: the exponent and conditions of the power-law case.

## What it means for us

Our reading:

- The programme's terms table gives this as related usage for "predictive
  information", which is fair, with a difference worth stating: here both
  sides of the mutual information belong to one series. The programme's
  quantity is between a subsystem's state and its environment's future,
  which is Still et al.'s usage.
- The scaling recorded in `bibliography.md` (logarithmic in regular
  parametric cases) is accurate, with coefficient K/2 per the source, and
  the guide's check is right: the variable is sample length.
- The statement in section 4 that predictive information does not say how
  widely a record can be used is our inference; it is consistent with the
  source, which defines one scalar for one series.
