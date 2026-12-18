---
key: bartlett2022-associative-spots
citation: Bartlett S., Louapre D. "Provenance of life: Chemical autonomous agents surviving through associative learning." Phys. Rev. E 106, 034401 (2022). arXiv:2210.05227 (single version, 11 Oct 2022; arXiv title uses "Lyfe").
link: https://doi.org/10.1103/PhysRevE.106.034401
type: peer-reviewed
read: full text of arXiv v1 (PDF text, 39 pages: main text, both parameter tables, all figure captions, and the Supplementary Information, which is a two-page section at the end of the same PDF). Figures and the linked videos were not inspected, so statements about curves rest on the authors' descriptions. The Phys. Rev. E version was not opened; whether a separate supplement exists at the journal was not checked.
checked: 2026-12-17 (L002; replaces the L001 note, which rested on a tool's account)
bears_on: [I001, next iteration (function), Q1.2, Q1.3, Q2.1, Q2.2, D004, alert A2]
---

## What it asks

Can a simple non-living dissipative structure learn an association between
two environmental signals, and does that help it survive compared with
simpler defences?

## What it shows and how

Source reports:

- **Task.** A toxin T arrives in periodic boluses, each preceded by a
  bolus of a harmless stimulus S. Stimulus boluses have fixed size; toxin
  boluses have size set by an environmental parameter that ramps from 0 to
  1, back to 0, and then stays at 0 while the stimulus continues. Both
  decay quickly. T destroys the autocatalyst B. An antidote N destroys T
  but also destroys B at a much smaller rate, which the authors offer as
  either mild toxicity or the metabolic cost of making N.
- **Four chemistries compared.** No defence. Direct: B and T together make
  N. Pre-emptive: B and S together make N. Associative: S makes a
  short-lived species M; M and T together make a long-lived species L; B,
  S and L together make N. Decay times are set to the environment: M lasts
  about the stimulus-to-toxin interval, L about four delivery periods.
- **Well-mixed version.** B grows logistically. Period 1000, interval 400,
  40 000 steps, explicit Euler, reactions forward only, mass balance said to
  be kept by precursor species that are left out. Each chemistry has one
  free rate constant, tuned by line search to maximise the time average of
  B, so the three are compared at their best. Result as described: the
  direct network barely outlasts no defence; the pre-emptive network
  protects while toxin is present but over-produces antidote when toxin is
  weak or absent and holds B well below capacity; the associative network
  does best and B recovers fully once the association is gone. L follows
  the toxin amplitude with a lag, and the authors identify it as a discrete
  low-pass filter of that amplitude, shown also for a sum-of-sines
  amplitude. A scan over the free rate constant shows the associative
  network performing well over a wider range than the pre-emptive one. The
  authors note that with a rate constant about a hundred times larger the
  direct network would do as well, and argue such rates are unrealistic.
- **A steady state they point out.** Toxin is never fully removed, because
  L is renewed only by exposure to toxin: more antidote means less toxin,
  less L, and then less antidote.
- **Spot version.** Standard two-species Gray-Scott on a 256 x 128 grid
  (feed 0.03, removal 0.061, diffusion 0.2 and 0.1, the self-replicating
  spot regime), with the Gray-Scott autocatalyst playing the role of B. One
  change: M is made from S only where B is present. Every added species
  diffuses. Period 100, interval 50; toxin amplitude ramps up over 5000
  steps, down over 5000, then zero. Stimulus and toxin are delivered either
  uniformly or from the domain boundary. Rate constants were adjusted by
  hand from the well-mixed values and the three defences compared at one
  common value (0.15 uniform, 0.1 boundary). Observables: spatial mean of
  B and a spot count by thresholding.
- **Spot results as described.** Without defence and with the direct
  network the spots are destroyed. With the pre-emptive network antidote
  first damages the spots while toxin is low and is then insufficient, and
  they disappear; the authors say a sensitivity analysis found no value of
  its rate constant that lets the spots survive. With the associative
  network the spots are damaged, L builds up, antidote production rises,
  and the spots re-colonise the space they lost; the authors say this holds
  for any rate constant above about 0.08 in the uniform case. With boundary
  delivery, spots at the edge build L and make antidote while interior
  spots do not, whereas with the pre-emptive network all spots make similar
  amounts.
- **Supplement.** A reduced network with no short-term species, in which T
  alone makes L, performs as well as the full associative network in this
  environment. The authors explain that the long-lived species does not
  need to track the association itself; what matters is that antidote
  production is triggered by the stimulus and scaled by a running record
  of toxin. They keep M for use in richer environments planned for later
  work.
- **Authors' own limits.** The network is designed by hand and they say so;
  they present the work as showing that such learning is possible and when
  it is favoured, and propose as the real test embedding it in larger
  networks of random side reactions to see whether learning survives. They
  say the associative network could be worse when toxin events are short
  and fast, that in an environment with nothing to learn memoryless
  feedback would be best, and that the second law is "of limited utility"
  for predicting the outcome.

Counted from the text: eight spatial simulations in all (four chemistries,
two delivery modes). No replicate runs, seeds or error bars are mentioned,
apart from the two sensitivity analyses that are stated but not shown.

What is supplied by hand (my reading): all of the memory and response
chemistry (five added species, their reactions, rate constants, and decay
times matched to the delivery period and interval); the cue itself, a
dedicated stimulus species that reliably precedes the toxin; the cost of the
response, as a kinetic penalty; the environmental protocol. What arises by
itself: the spots, their replication and re-colonisation, and the spatial
division between edge and interior spots.

Not in the paper (my reading of the full text):

- No mutual information, transfer entropy, predictive or semantic
  information. The relation between L and the toxin amplitude is shown as
  time series and described as filtering.
- No reversible kinetics, entropy production, free energy or work. The cost
  of antidote is a reaction that removes B.
- No cost for the memory itself: M and L are made catalytically and consume
  nothing.
- No variation of the feed. The supply of the Gray-Scott substrate is
  constant; the time-varying inputs are the added stimulus and toxin. The
  record concerns a hazard, not the supply.
- No analysis per spot. The record is a diffusing concentration field made
  where spots are; whether a given spot's survival depends on its own
  record or on a shared field is not examined.
- No analysis of what the spots leave in their environment.

## What it leaves open

Whether such a network could arise or persist without design; robustness to
fast events; richer environments with several cues; experimental
realisation in droplets or coacervates.

## What it means for us

Our reading:

- Still the nearest prior art on the object of I001: Gray-Scott spots, a
  time-varying environment, a record of it, and survival that depends on
  the record. The full read sharpens three points.
- **The comparison with the pre-emptive network is already a record
  ablation of a kind.** The pre-emptive reaction is the associative
  reaction with L replaced by a constant. So the paper does compare "respond
  to the cue scaled by a record of recent toxin" with "respond to the cue
  scaled by a constant", in the well-mixed case with the constant tuned to
  its best value. What changes between the two arms is not only the
  record's correlation with the environment but also the total amount of
  antidote made, and hence the cost paid. Supply to the spots is the same
  in both arms; cost is not held fixed.
- **The supplement shows that the association is not what is used.** A
  record of toxin level alone does as well. In the programme's terms the
  predictive step (stimulus now, toxin soon) is wired into the reaction
  that makes antidote on the stimulus, and the stored quantity is a slow
  estimate of the present hazard level. The paper is an example of a
  designed forecast beating a designed reaction (Q1.2), not of a stored
  correlation being read out.
- **What a function claim in our sense would still need** (specific
  measurements or controls this paper does not provide):
  1. The record arising without being put in (rule 7; the
     self-organisation standard). Here all of it is put in.
  2. Information in bits: between L and the toxin amplitude now and at the
     next delivery, per spot, and a curve of survival against it.
  3. An ablation that holds cost fixed: the same L time course and the same
     total antidote production, with the correlation between L and the
     toxin amplitude removed (for example L replayed from a run with a
     different amplitude history, or shifted in time), following K12.
  4. A cost for holding the record, so that carrying non-predictive memory
     is penalised (K04).
  5. Capture of free energy: persistence here means not being destroyed by
     a toxin. The feed is constant and nothing about the record changes how
     much of it a spot takes, except through surviving. Our claim concerns
     information about the supply.
  6. Reversible kinetics, so that dissipation and the cost of the response
     are defined.
  7. The record held by the subsystem: a per-spot analysis, and a control
     for L diffusing between spots.
  8. Replicates and a range of environments (other ramps, random
     amplitudes with tunable predictability), in place of one protocol and
     one run per arm.
- The steady state the authors point out (the record is renewed only by the
  thing it protects against) is a simple example of feedback from use of a
  record onto its own maintenance, and it is stabilising: it bounds the
  record. That is worth recalling when self-reinforcement is modelled.
