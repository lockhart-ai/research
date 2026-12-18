---
key: moffett2022-minimal-information
citation: Moffett A. S., Eckford A. W. "Minimal informational requirements for fitness." Phys. Rev. E 105, 014403 (2022). Preprint arXiv:2112.02193.
link: https://doi.org/10.1103/PhysRevE.105.014403
type: peer-reviewed (the version consulted is the preprint)
read: a tool's account of the arXiv v1 page (dated 7 December 2021), from two queries; the tool reported that the page held the full body with figures as captions only. The text itself was not read here: the one search-returned address for the PDF was refused by the network proxy. The journal reference is from the reference guide and was not checked. Everything below is the tool's report and should be checked before reuse. Guide key `moffett2022`.
checked: 2026-12-18 (L004; new note; see `leads.md`)
bears_on: [Q1.1, Q1.2, Q3.1, K32 (archive), alert C3, alert C13]
---

## What it asks

Earlier work bounds from above the fitness a population can gain from a
given amount of information. What is the least information needed to reach
a given growth rate, or a given advantage over another population?

## What it shows and how

Source reports (through the tool's account):

- **Framework.** Rate-distortion theory with distortion defined as growth
  rate lost through imperfect sensing, in a Kelly-type model of a
  population choosing phenotypes from cues. Environment, cue, internal
  representation and phenotype form a chain; all are finite; environmental
  states are independent from one time step to the next. The mapping from
  cue to representation is what evolves.
- **Results.** The rate-distortion function, the least mutual information
  for a given loss, is found in closed form for a binary environment with
  uninformative cues (zero for any loss, with proportional betting
  optimal) and with noiseless cues at even odds, and numerically
  otherwise.
- **Cost.** A cost that is convex and increasing in mutual information is
  added, and a unique optimum is proved under the assumption that the
  rate-distortion function is strictly convex and decreasing over the
  relevant range.
- **A non-convex case.** In a model of inducible antibiotic resistance the
  authors report numerically computed rate-distortion functions that are
  not convex, which they attribute to plateaus where lowering the
  information leaves the loss unchanged.
- **Stated limits.** Temporal correlation and memory are not treated. The
  Kelly assumptions (unlimited growth, no dependence on history or on
  frequency) are called restrictive by the authors.

## What it leaves open

Environments with memory. A cost derived from physics.

## What it means for us

Our reading, with the caution above:

- **It is the exact frontier of which the mutual-information bound is the
  outer envelope.** The known bound says the gain is at most the
  information; this paper asks for the smallest information that achieves
  a given gain in a specific system. Where the rate-distortion function is
  convex, the best growth rate as a function of the information budget is
  concave, which is the premise of leaf 3.1.
- **The reported non-convex example needs a direct read.** In the standard
  theory a rate-distortion function is convex because two codes can be
  mixed. If this paper's functions are truly non-convex, mixing is somehow
  unavailable in its setting, and the premise of leaf 3.1 (K32, archive,
  proposed: concave under free mixing) would need the same condition
  spelled out. It may equally be a numerical or definitional matter. I
  could not tell from the tool's account.
- It is silent on prediction in time, so it bears on the value of a cue
  about the present and not on predictive information.
