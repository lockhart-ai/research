---
key: falasco2018-turing-information
citation: Falasco G., Rao R., Esposito M. "Information thermodynamics of Turing patterns." Phys. Rev. Lett. 121, 108301 (2018). arXiv:1803.05378 (v1 14 Mar 2018).
link: https://doi.org/10.1103/PhysRevLett.121.108301
type: peer-reviewed
read: full text of arXiv v1 (PDF text, 5 pages; equations partly garbled in extraction and reconstructed from the surrounding prose; figures through captions). The published letter and any supplement were not opened.
checked: 2026-12-17 (L002; replaces the L001 note, which was cut off after the second figure)
bears_on: [thermodynamically consistent reaction-diffusion, Q1.3, I001, models]
---

## What it asks

How should a reaction-diffusion system be described as a proper
thermodynamic system, in contact with chemical reservoirs that may vary in
time, with work and entropy production defined?

## What it shows and how

Source reports:

- **Ingredients.** A dilute ideal mixture in a vessel with closed walls.
  Every reaction is elementary and reversible with mass-action rates. The
  ratio of forward to backward rate constants is fixed by the standard
  chemical potentials (local detailed balance), and this is taken to hold
  whatever the state. Some species are chemostatted: an external current
  holds or drives their concentration. The solvent keeps everything at one
  temperature. Each species has a chemical potential equal to its standard
  value plus the logarithm of its local concentration.
- **Forces and dissipation.** The thermodynamic forces are minus the
  gradient of chemical potential (diffusion) and the chemical potential
  difference across each reaction (affinity). Entropy production is the
  sum over space of diffusion current times diffusion force and reaction
  current times affinity, and is never negative.
- **Free energy as relative entropy.** The nonequilibrium Gibbs free energy
  equals its equilibrium value plus a relative entropy between the actual
  and the equilibrium concentration fields. In a closed system it only
  decreases. The relative entropy splits into a part for the spatial means
  and a part for the normalised spatial modulation, so a patterned state
  has more free energy than the uniform state with the same means.
  Different patterns can have the same relative entropy.
- **Open systems.** The chemostats do chemical work: the integral of
  chemical potential times chemostat current. The conservation laws of the
  network (the moieties) decide which chemostats must be taken as reference
  to build the right potential, a semigrand free energy. With it the second
  law reads: driving work plus nonconservative work minus the change of
  that free energy equals entropy production. Driving work comes from
  changing the reference chemostats' chemical potentials in time;
  nonconservative work is the cost of sustaining flows between chemostats
  held at different potentials. Integrated between two states this gives a
  lower bound on the work needed to change the concentration field, which
  the authors call a nonequilibrium Landauer principle.
- **Example.** A one-dimensional Brusselator with four chemostatted species
  and all four reactions reversible, backward rate constants 10^-4 against
  forward ones of 1. Near the Turing threshold, from the amplitude
  equation: the semigrand free energy has a kink at the threshold as a
  function of the control chemical potential, which the authors take as
  the mark of a genuine nonequilibrium phase transition; the reaction part
  of the entropy production falls below its uniform-state value and a
  diffusion part appears, the total being continuous.
- Dynamics are deterministic. "Information" in the title is the relative
  entropy of the concentration field.

## What it leaves open

Fluctuations; localised structures such as spots; any notion of information
about the environment; a Gray-Scott example.

## What it means for us

Our reading:

- This is the framework a consistent version of the working model should
  be written in, and the only one read here that already covers a supply
  that varies in time: the varying feed is a chemostat with a
  time-dependent chemical potential, and the work it does is the driving
  work.
- It gives the two quantities the function claim needs and the classical
  model cannot supply: chemical work delivered by the supply, and entropy
  production split into reaction and diffusion parts, both as local
  densities that can be integrated over a spot's neighbourhood.
- The bound on work in terms of relative entropy concerns the structure of
  the concentration field, not what the field records about the drive. A
  statement linking work to information about the supply would be new.
- Companion papers (Avanzini et al. 2019 on waves; Penocchio et al. 2022 on
  mutual information between chemical subnetworks) remain unread; see
  `leads.md`.
