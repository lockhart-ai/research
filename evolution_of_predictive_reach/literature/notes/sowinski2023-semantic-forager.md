---
key: sowinski2023-semantic-forager
citation: Sowinski D. R., Carroll-Nellenback J., Markwick R. N., Piñero J., Gleiser M., Kolchinsky A., Ghoshal G., Frank A. "Semantic information in a model of resource gathering agents." PRX Life 1, 023003 (2023). arXiv:2304.03286 (v2 17 Oct 2023).
link: https://doi.org/10.1103/PRXLife.1.023003
type: peer-reviewed
read: full text of arXiv v2 (PDF text: main text, Appendices A to C in full, D and E skimmed; figures through captions only). Equations were recovered from two-column PDF text and the three quoted below were checked line by line; the dilation formula of Appendix D was not recoverable and is not used here. The PRX Life version was not opened.
checked: 2026-12-17 (L002; replaces the L001 note, which rested on a tool's account)
bears_on: [next iteration (function), Q1.1, Q1.2, Q3.1, Q0.1, D004, alert C3]
---

## What it asks

How much of the information an agent takes from its environment does it need
to stay alive, when the Kolchinsky-Wolpert idea of semantic information is
made operational in a concrete model?

## What it shows and how

Source reports:

- **Model.** A forager in a square field of point resources. Resources
  appear at random at a constant rate per area and decay at a constant
  rate. The forager has a fuel store drained at a fixed metabolic rate, a
  sensing radius R and a smaller collection radius r, and moves at constant
  speed. When the nearest resource enters the sensing radius the forager
  sets a heading toward it and keeps that heading until it collects
  something. Default: R = 4r. The field is much larger than the sensing
  disc, so the forager's effect on the resource density is negligible by
  construction.
- **Viability.** Expected lifetime of an ensemble, in units of the lifetime
  on a full store with no intake. The authors stress that it is defined by
  the dynamics and not by an external utility.
- **The intervention.** At each detection event the heading is drawn
  uniformly from an arc of half-width pi times eta centred on the true
  direction. eta = 0 is a perfect sensor; eta = 1 is a heading unrelated to
  the resource. Nothing else in the model changes: metabolic rate, speed,
  radii and the environment are the same at every eta. The authors call
  this a counterfactual intervention that scrambles the transfer of
  information from environment to agent.
- **The information measure.** The transfer entropy from the position of
  the nearest resource to the forager's new heading, conditioned on the
  forager's prior state, at a detection event. For the uniform arc it equals
  log2(1/eta) bits. It diverges for a perfect sensor.
- **Procedure.** 200 values of eta, 10^4 foragers each, every one started at
  half store in an equilibrated field.
- **Result.** Viability stays within a small margin of its noiseless value
  for eta below a critical value and falls steeply above it. The critical
  value satisfies sin(pi eta_c) = r/R, and the corresponding transfer
  entropy, log2(pi) - log2(arcsin(r/R)), is named the semantic threshold.
  For R = 4r this evaluates to about 3.6 bits (my arithmetic from their
  formula). Viability gained per bit peaks at the threshold. The threshold
  depends only on r/R. Speed changes the height of the plateau and of the
  floor, not the position of the threshold; the floor, for a sensor with no
  information, has a closed form in the speed. Diffusive, intermittent and
  Lévy variants of the search rule give the same threshold with lower
  plateaus.
- **Why there is a threshold (the authors' derivation).** A resource is
  first sensed at distance R. The forager then moves in a straight line and
  collects anything within r of its path. If the heading error is less than
  arcsin(r/R), the resource still falls inside the swept strip and is
  always collected; the only loss is a slightly longer path, which the
  authors treat as a small dilation of distances and turn into a lower
  bound on the plateau. Because the scrambling has a hard edge at pi eta,
  every error is below that angle as long as eta is below eta_c. Above
  eta_c some targets are missed outright, and a miss can mean starvation.
- **Simplifications they state.** The full Kolchinsky-Wolpert construction
  over the joint state space was not attempted. The joint distribution is
  reduced to heading, target flag and nearest resource; the measure is a
  transfer entropy at detection events; and one one-parameter family of
  interventions is used.
- **What they leave for later.** The thermodynamic cost of accumulating
  semantic information, and strong back-reaction on the environment. They
  suggest the threshold may help with the question of what separates an
  agent from other driven systems, without analysing it.

## What it leaves open

How an agent arises. Any cost of sensing: precision is free here. Memory:
the forager keeps nothing but a heading. The record the forager leaves in
the field: depleted regions are mentioned only as what moves a diffusive
searcher on.

## What it means for us

Our reading:

- This is the worked template for the function step: fix an intervention
  family in advance, change only the fidelity of one channel, hold
  everything else fixed, and plot persistence against bits. It has the
  same logic as K12.
- **The threshold is a property of this channel and this actuator, not of
  semantic information in general.** It exists because the collection
  radius gives the action a tolerance, and it is sharp because the
  scrambling noise has bounded support and every target is acquired at the
  same distance. With unbounded noise, or targets acquired at a spread of
  distances, the same argument would give a rounded shoulder. Brand et al.
  (note `brand2024-semantic-chemotaxis`) find a curve that is nearly
  straight in a scarce environment and S-shaped in a rich one. Alert C3
  should be read with this.
- The curve read from left to right is convex and then flat: little gain
  per bit at first, the largest gain per bit at the threshold, none above
  it. A convex stretch means a mixture of two fidelities can beat the pure
  intermediate one, so the best payoff over mixed strategies (the object in
  Q3.1) would be the concave envelope of this curve and not the curve
  itself. That reconciles the two statements in principle; it has not been
  checked by anyone.
- What the method does not give us: the information is about the present
  position of a resource, not its future; the channel was built by the
  modeller, so removing it is well defined, whereas in a self-organised
  subsystem the channel has first to be identified (Q0.1); and nothing is
  paid for fidelity, so the curve says what information is worth and not
  whether it can be afforded.
