---
key: brand2024-semantic-chemotaxis
citation: Brand L., Wang Y., Magarini M., Schober R., Lotter S. "Semantic information in MC: Chemotaxis beyond Shannon." arXiv:2402.18465 (v1 28 Feb 2024, v2 4 Apr 2024). The arXiv comment says it was submitted in part to IEEE GLOBECOM 2024; no published version was looked for or confirmed.
link: https://arxiv.org/abs/2402.18465
type: preprint
read: full text of v2 (PDF text, 7 pages; figures through captions only)
checked: 2026-12-17 (L002; new note)
bears_on: [next iteration (function), Q1.1, Q3.1, alert C3]
---

## What it asks

Can the Kolchinsky-Wolpert measure of semantic information be computed for a
standard run-and-tumble model of a chemotactic bacterium, and how does the
information the cell uses relate to its survival? (MC is molecular
communication; the authors are communication engineers.)

## What it shows and how

Source reports:

- **Model.** One agent on a 10 x 10 lattice. A nutrient source emits
  nutrients onto neighbouring cells at a set rate and jumps to a new
  position every few steps; nutrients vanish after a while. The agent
  counts nutrients on its own and the eight adjacent cells (0 to 9). If the
  count fell since the last step, or is zero, it moves to a random
  neighbour; otherwise it keeps going straight. It loses weight every step,
  gains on reaching a nutrient, and dies at zero.
- **Viability.** Fraction of an ensemble (20 000 runs) still alive at a
  given step.
- **Interventions.** A discrete family fixed in advance: cap the count the
  agent can register at n, for n from 0 to 9 (9 is the unaltered agent, 0
  never senses anything), plus two reference cases, an agent held at a
  fixed place and a dead agent. Interventions start after an initial
  transient.
- **Information measure.** Transfer entropy from nutrient positions to the
  agent's next position given its present position, summed over time,
  estimated from the ensemble on a reduced environment state (the full set
  of nutrient configurations being too large to sample). Mutual information
  between agent position and nutrient positions is shown as a check that
  the interventions do reduce the correlation.
- **Semantic information.** The smallest transfer entropy, over the
  interventions, at which viability is still at least 90% of the unaltered
  value (the authors add this tolerance to the original definition).
- **Results.** Viability rises with transfer entropy across interventions.
  At the lowest nutrient production rate the agent needs a cap of 3 to keep
  viability; at the two higher rates, 4, which the authors attribute to
  saturation of a small sensor at higher concentrations. In the scarcest
  environment viability rises roughly linearly with transfer entropy; the
  relation becomes more S-shaped as nutrients become more abundant, with
  little gain above a threshold.
- **Stated omissions.** Memory in the decision rule, energy costs of
  acquiring and storing information, noise in signalling, and several
  agents are all left for later.

## What it leaves open

Costs; memory; whether the reduced state space biases the estimate (not
tested); any analytical account of the curve's shape.

## What it means for us

Our reading:

- A second, independent application of the intervention method, with a
  different channel (a saturating count instead of an angular noise) and a
  different viability (survival fraction instead of mean lifetime).
- It shows that the shape of the viability curve depends on the
  environment: no sharp threshold when resources are scarce. Together with
  the geometric origin of the threshold in Sowinski et al., this weakens
  the statement in alert C3 that measured viability curves are
  threshold-shaped. Two curves from two models are not a law either way.
- Its intervention is closer to what we could do to a chemical subsystem
  than angular noise is: it limits the dynamic range of a response.
