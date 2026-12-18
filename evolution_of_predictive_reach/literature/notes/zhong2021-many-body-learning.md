---
key: zhong2021-many-body-learning
citation: Zhong W., Gold J. M., Marzen S., England J. L., Yunger Halpern N. "Machine learning outperforms thermodynamics in measuring how well a many-body system learns a drive." Scientific Reports 11, 9333 (2021).
link: https://doi.org/10.1038/s41598-021-88311-7
type: peer-reviewed
read: full text of the main article and methods (PubMed Central, PMC8085166, through the PubMed connector); supplementary notes not read
checked: 2026-12-18
bears_on: [Q2.1, Q6.1, Q6.3, L005]
---

According to PubMed Central, record PMC8085166, [DOI](https://doi.org/10.1038/s41598-021-88311-7).
Citation details confirmed in the PubMed record (33927225).

## What it asks

How to measure, in a system-independent way, how much a driven many-body
system has learned about the drive applied to it.

## What it shows and how

Source reports:

- The system is the simulated spin glass of Gold and England: 256 classical
  spins with random couplings, driven by fields drawn at random from a fixed
  set, in the regime where learning is effective by the thermodynamic
  measure (inverse temperature 3 per kelvin, barrier 4.5 K), which the
  authors call a Goldilocks regime.
- In that regime absorbed power falls as the drive is repeated, rises
  sharply under an unfamiliar field, and rises less when familiar fields
  return.
- A variational autoencoder is trained, without drive labels, on spin
  configurations. Scores computed from its latent space measure four
  things: classification (which drive produced this configuration), memory
  capacity (how many fields can be told apart), discrimination, and novelty
  detection.
- The latent-space scores detect more than absorbed power does. With five
  drives each made of 40 fields out of 50, absorbed power identifies the
  drive at chance (about 20%) while the latent-space score rises over about
  150 field changes and levels off near 0.45. For novelty detection the two
  measures do about equally well.

## What it leaves open

The scores are classification accuracies, not mutual information in bits.
What is identified is the drive that was applied, a record of the past. No
future of the environment is predicted beyond the fact that the drive set is
stationary. One simulated system, one parameter regime. Nothing here concerns
persistence, capture of free energy or growth of the record.

## What it means for us

Our reading: this supports the programme's standing for acquisition
(driven many-body systems retain information about the drives applied to
them), with conditions: simulation, one model, one regime, and a record of
the applied drive, not a forecast. It is also a method precedent for
step 2 of leaf 6.3: an unsupervised read-out of what configurations encode
about the drive.
