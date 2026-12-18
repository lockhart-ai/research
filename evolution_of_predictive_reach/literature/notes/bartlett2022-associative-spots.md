---
key: bartlett2022-associative-spots
citation: Bartlett S., Louapre D. "Provenance of life: Chemical autonomous agents surviving through associative learning." Phys. Rev. E 106, 034401 (2022). arXiv:2210.05227 (arXiv title uses "Lyfe").
link: https://doi.org/10.1103/PhysRevE.106.034401
type: peer-reviewed
read: full text of the arXiv version through a fetch tool's account of the page (main text; supplementary information cut off). Exact parameter values below should be checked against the paper before reuse.
checked: 2026-12-17
bears_on: [I001, next iteration (function), Q1.2, Q2.1, Q2.2, Q1.3, D004]
---

## What it asks

Can a simple non-living dissipative structure show associative learning of
an environmental correlation, and does that learning help it survive?

## What it shows and how

Source reports:

- **Model.** A hand-designed chemical network with a stimulus species, a
  toxin, an antidote, a short-term memory species and a long-term memory
  species, first in a well-mixed (0-D) setting and then coupled to
  two-dimensional Gray-Scott spots (256 x 128 grid). In the spot version the
  short-term memory is produced only where the autocatalyst is present. All
  the added species diffuse.
- **Environment.** Periodic pulses of stimulus followed after a fixed delay
  by toxin. The toxin amplitude ramps up, ramps down, then stays at zero, so
  the stimulus-toxin association appears and disappears. Delivery is either
  uniform or from the domain boundary.
- **Comparison.** Four cases: no defence; antidote made in direct response
  to toxin; antidote made pre-emptively on every stimulus; antidote made on
  stimulus only when long-term memory of the association is present.
- **Result.** Without defence the spots are destroyed quickly; the direct
  response barely delays this; the pre-emptive response works early but the
  spots eventually disappear because antidote production consumes the
  autocatalyst; with the associative network the spots are damaged, recover
  as long-term memory builds, and recolonise. Spots at the edge of a cluster
  build memory and make antidote while interior spots are shielded.
- **Measurement.** Concentrations, spot counts, and the relation between
  the long-term memory concentration and the toxin amplitude. The memory
  species is described as a low-pass filter of the toxin amplitude.

Not in the paper (as far as the text read shows): no mutual information,
transfer entropy, predictive or semantic information; no analysis of what
the spots' consumption leaves in the environment; no entropy production or
reversible kinetics. Reactions are one-directional and the cost of antidote
is represented as consumption of the autocatalyst. The authors say the
network is designed by hand and parameters adjusted manually, and present
the work as a feasibility demonstration.

## What it leaves open

Whether such a network could arise without design; the authors propose
embedding it in larger networks with random side reactions. Robustness to
fast, short toxin events is flagged as a possible weakness. Experimental
realisation in protocells or coacervates is proposed.

## What it means for us

Our reading:

- This is the nearest prior art on the specific object of I001: Gray-Scott
  spots under a time-varying environment, carrying a memory of that
  environment, with persistence depending on it. The dependence is shown by
  comparing designed variants, which is close in spirit to the ablation in
  Q6.3 step 3.
- It does not do what I001 plans: it measures no information quantity, the
  varying input is an added toxin and stimulus and not the feed, the memory
  is carried by added species and not by the spot pattern itself, and the
  environmental record is not examined.
- Under the programme's rule 7 the designed memory network would count as
  putting the predictor in. The paper is therefore prior art for existence
  of function in spots with designed chemistry, and leaves the
  self-organisation standard untouched.
- The pre-emptive-versus-associative comparison is a worked example of
  Q1.2 (a forecast must beat the best simpler arrangement) and of Q1.3 (the
  simpler arrangement fails because of its cost).
