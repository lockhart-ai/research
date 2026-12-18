---
key: gold2019-novelty-detection
citation: Gold J. M., England J. L. "Self-organized novelty detection in driven spin glasses." arXiv:1911.07216 (2019).
link: https://arxiv.org/abs/1911.07216
type: preprint
read: abstract, introduction and model definition from the PDF (L001); full text of the arXiv PDF through a tool's account (L005), figures as captions and the supplement not seen
checked: 2026-12-18
bears_on: [Q2.1, Q1.1, Q6.1, I001]
---

## What it asks

Does a glassy many-body system, driven by switching among a fixed set of
external fields, organise into states specific to that set of fields with no
training rule acting on its couplings?

## What it shows and how

Source reports (abstract and introduction): simulations of a random spin
glass with thermodynamically consistent (Arrhenius, locally detailed
balanced) spin-flip rates, driven by switching among several spatially
non-uniform fields. Over time the system settles into configurations that
absorb less work from the drive. These configurations are specific to the
fields used, so a field from outside the familiar set produces a transient
rise in dissipation. The authors describe the resulting state as one that
"embodies accurate predictions" about the drive's typical future.

Added in L005, from a tool's account of the full text:

- The regime studied is a single one (inverse temperature 3, barrier 4.5,
  fields switched every 100 s after a long relaxation with no field, about
  256 spins on a sparse random network). No sweep of temperature or field
  strength is reported, so the paper does not say where the decline in work
  absorption stops holding. Zhong et al. 2021
  (`zhong2021-many-body-learning.md`) call this the regime where learning
  is effective.
- Under a familiar drive the work absorption rate falls and levels off
  below its starting value. A new set of fields returns the flip rate to
  its initial level; going back to the first set gives a smaller rise than
  either earlier peak.
- No mutual information or other information measure is computed. The
  claims of novelty detection and prediction rest on work absorption and
  flip-rate transients.
- The paper does not discuss the cases in which adapted states absorb more
  work, and gives no condition separating the two.

## What it leaves open

Whether the effect survives outside the one regime; any information
measure; the relation to the high-absorption cases (see
`kedia2019-bistable-springs.md` and the L005 report on alert C1).

## What it means for us

Our reading:

- A clean precedent for acquisition in the programme's sense, in a model
  that is thermodynamically consistent.
- The direction matters for Q1.1 and for the root's "use it to capture free
  energy": here the drive-specific states take in less work, whereas in
  Kachman, Owen and England (2017, Phys. Rev. Lett. 119, 038001, abstract
  read) the drive-matched resonant states take in more, and Horowitz and
  England (2017, PNAS, abstract read) describe an "extremization" of
  forcing. The dissipative adaptation literature therefore does not give a
  single sign for the relation between carrying a record of the drive and
  capturing energy from it. We report this as it stands.
- No persistence or viability variable is involved, so function is not
  addressed.
