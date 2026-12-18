---
key: ehrich2023-autonomous-flows
citation: Ehrich J., Sivak D. A. "Energy and information flows in autonomous systems." Frontiers in Physics 11, 1108357 (2023).
link: https://doi.org/10.3389/fphy.2023.1108357
type: peer-reviewed review
read: not read in full. Sections I, V (sensors) and VI A (external against autonomous control) of the arXiv version, arXiv:2209.10644v2 (6 April 2023). Sections II to IV and the rest of VI were not read.
checked: 2026-12-17
bears_on: [Q1.2, Q1.3, K04, alert C2]
---

This is the work under the guide's key `ehrich2023`. L001 cited it from
the abstract.

## What it asks

How are the first and second laws split between the two parts of an
autonomous, continuously running pair of coupled stochastic systems, and
what do the resulting information flows mean for sensors and engines?

## What it shows and how

What the review states, in the sections read.

- For a bipartite Markov process each subsystem has its own second law,
  which contains an information flow: the rate at which that subsystem's
  own transitions change the mutual information between the two.
- **Sensor case.** When the signal Y evolves independently of the sensor
  X, the information flow due to Y is never positive, and the sensor's
  entropy production is bounded below by its magnitude (Eq. 40). The
  review identifies this bound with the result of Still et al. 2012,
  restated in continuous time, and identifies the flow with the rate of
  nostalgia. At steady state the same quantity equals the learning rate of
  Barato, Hartich and Seifert (Eq. 44).
- **With feedback.** When X also influences Y, the sign argument no longer
  holds, and no model-independent statement can be made about the
  direction of information flow.
- **External against autonomous control.** In single-molecule experiments
  an apparatus varies a control parameter along a set path, which fixes
  what counts as work. Biological machines have no such parameter; they
  sit between fixed, mutually inconsistent reservoirs. One component can
  be read as controlling another, with two differences from external
  control: the "protocol" is stochastic, and the controlled part acts
  back on the controlling one, because the upstream part's dynamics obey
  local detailed balance. The review says both can give counterintuitive
  results if single-system energetics are applied to one part of a
  strongly coupled pair.
- The review reports (from Brittain, Jones and Ouldridge 2017) that the
  learning rate and the static mutual information can behave differently,
  so that maximising the first can give a poor sensor.

## What it leaves open

Not established from the sections read.

## What it means for us

Our reading:

- This is the clearest statement found of when Still's bound applies to a
  free-running system: it does, in continuous time and at steady state,
  provided the environment is not affected by the subsystem.
- It is also the clearest statement of where it stops. Once the subsystem
  acts on its environment, the non-negative nostalgia is replaced by an
  information flow of either sign. A subsystem that depletes its own
  supply is in that case.
- K04's conditions should name the absence of feedback for this reason.
