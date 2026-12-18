---
key: panzeri2007-sampling-bias
citation: Panzeri S., Senatore R., Montemurro M. A., Petersen R. S. "Correcting for the sampling bias problem in spike train information measures." Journal of Neurophysiology 98, 1064-1072 (2007).
link: https://doi.org/10.1152/jn.00559.2007
type: peer-reviewed (review)
read: full text of a PDF copy on a university course page, through a tool's account; some equation signs were garbled in extraction
checked: 2026-12-18
bears_on: [lib, I001, L005]
---

## What it asks

How finite sampling biases plug-in estimates of entropy and mutual
information for discrete responses, and which corrections work.

## What it shows and how

Source reports:

- Plug-in entropies are biased downward. To leading order the bias of the
  response entropy is (R - 1) / (2 N ln 2) in magnitude, with R the number
  of responses with non-zero probability and N the number of trials; the
  bias of the conditional (noise) entropy is the corresponding sum over
  stimuli using the number of responses possible under each stimulus.
- The conditional entropy is the more biased, because each conditional
  distribution is estimated from fewer trials. Plug-in mutual information
  is therefore biased upward, by about
  [ sum over stimuli of (R_s - 1) - (R - 1) ] / (2 N ln 2).
- Where responses are reliable, so that few responses occur under each
  stimulus, the bias is smaller.
- Corrections reviewed: subtracting the leading term with a Bayesian count
  of relevant responses (Panzeri-Treves); quadratic extrapolation in 1/N
  from subsamples; Paninski's best-upper-bound estimator; the
  Nemenman-Shafee-Bialek Bayesian estimator; and a shuffled estimator whose
  bias largely cancels.
- Rules of thumb: uncorrected plug-in information needs about 32 trials per
  response; with a correction about 4; the shuffled estimator with a
  correction about 1. Nothing worked reliably with fewer trials per
  stimulus than responses.

## What it leaves open

Continuous responses and nearest-neighbour estimators. The paper does not
discuss the regime where entropy is close to its maximum.

## What it means for us

Our reading: applies to `mi_dd` in `lib/mi.py` (plug-in with a
Miller-Madow term). Near the ceiling, where one variable nearly determines
the other, the leading upward bias shrinks because few conditional bins are
occupied, so the discrete estimator is not the source of the downward bias
the I001 review found. See the L005 report's paragraph.
