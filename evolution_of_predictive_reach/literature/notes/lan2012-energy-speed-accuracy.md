---
key: lan2012-energy-speed-accuracy
citation: Lan G., Sartori P., Neumann S., Sourjik V., Tu Y. "The energy-speed-accuracy tradeoff in sensory adaptation." Nature Physics 8 (5), 422-428 (2012).
link: https://doi.org/10.1038/nphys2276
type: peer-reviewed
read: main text of the author manuscript (PubMed Central, PMC3378065, through the PubMed connector), read through the derivation of the trade-off; the E. coli model details, experiments section and supplement were skimmed or not read
checked: 2026-12-18
bears_on: [Q1.3, Q2.1, L005]
---

According to PubMed Central, record PMC3378065, [DOI](https://doi.org/10.1038/nphys2276).
Citation details confirmed in the PubMed record (22737175).

## What it asks

What sensory adaptation costs in energy.

## What it shows and how

Source reports:

- Adaptation here means the return of a sensor's output activity to a set
  level after a change in stimulus, through a slow negative-feedback
  variable (in E. coli, receptor methylation).
- For a generic three-node negative-feedback network described by two
  coupled Langevin equations, feedback requires cross-couplings of opposite
  sign, which breaks detailed balance. An equilibrium version of the model
  does not adapt: the adapted state is unstable.
- The dissipation rate W, adaptation speed omega_m and adaptation error
  epsilon obey W approximately (c_0 sigma_a^2) * omega_m * ln(epsilon_0 /
  epsilon) (their Eq. 7), with constants set by the network. Faster or more
  accurate adaptation costs more.
- The relation is checked in a detailed model of the E. coli chemosensory
  system, and the abstract reports measurements in which adaptation slows,
  without losing accuracy, as starving cells run down.

## What it leaves open

The accuracy in the relation is accuracy of adaptation (how closely activity
returns to its set point), not the precision with which a concentration or
its rate of change is measured. The energy unit is an effective one for the
coarse-grained model. Nothing is said about information acquired.

## What it means for us

Our reading: the programme's sentence "Sensing trades energy against speed
and accuracy" (leaf 1.3) is broader than this source. What is shown is a
trade-off for sensory adaptation. The guide's check line says the same. For
the precision of sensing itself the relevant result read in this repository
is Govern and ten Wolde 2014 (`govern2014-sensing-resources.md`): time and
receptors, read-out molecules, and fuel each set a limit and do not
substitute for one another. A reworded sentence is proposed in the L005
report.
