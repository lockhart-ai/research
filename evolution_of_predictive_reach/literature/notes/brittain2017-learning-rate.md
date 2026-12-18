---
key: brittain2017-learning-rate
citation: Brittain, Jones and Ouldridge. "What we learn from the learning rate." Journal of Statistical Mechanics: Theory and Experiment (2017). Preprint arXiv:1702.06041. Journal, year and DOI as listed in `bibliography.md`; the journal page was not opened.
link: https://doi.org/10.1088/1742-5468/aa71d4 ; https://arxiv.org/pdf/1702.06041
type: peer-reviewed (read as the arXiv preprint)
read: full text of the arXiv PDF through a tool's account
checked: 2026-12-18
bears_on: [Q1.3, L005]
---

## What it asks

Whether the learning rate is a sound measure of how well a sensor senses,
and so whether its bound by entropy production is a thermodynamic bound on
sensing.

## What it shows and how

Source reports:

- The learning rate is the part of the rate of change of mutual information
  due to the sensor's own transitions. Equivalently, at steady state, it is
  minus the rate at which the information between the sensor now and the
  signal a moment later decays. The authors read it as the rate at which
  the sensor must keep updating to hold its information, and as a
  "nostalgia" rate.
- Cases where it parts from the instantaneous mutual information between
  sensor and signal: with feedback from sensor to signal at equilibrium the
  learning rate is zero while the mutual information is about 0.56 (for one
  stated parameter value), and driving the system raises the learning rate
  to a peak while the mutual information falls; as the number of signal
  states grows the mutual information rises to a plateau while the learning
  rate goes to zero; as the sensor's rate scale is raised the mutual
  information rises monotonically while the learning rate peaks at a finite
  rate.
- They do not dispute the inequality between learning rate and entropy
  production. They dispute its use as a bound on sensing, and note that
  entropy produced through the sensor's transitions need not be a resource
  the sensor consumes, since in their examples the driving is in the signal.
- No single replacement is offered. The instantaneous mutual information is
  preferred as reasonable, and predictive information between the sensor
  now and the signal later is mentioned as related.

## What it leaves open

What, in general, the thermodynamic cost of holding a given instantaneous
or predictive information is.

## What it means for us

Our reading: the disagreement is about interpretation, not mathematics. For
leaf 1.3 the consequence is that "cost of acquiring" cannot be read off the
learning-rate inequality: a high learning rate can accompany low
information held. The authors' remark that the learning rate is a nostalgia
rate links it to Still's non-predictive information, a connection worth a
derivation before any use. Our own quantities (information a subsystem
holds about the future of its environment) are of the kind this paper
prefers.
