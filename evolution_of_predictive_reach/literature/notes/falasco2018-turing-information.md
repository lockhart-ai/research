---
key: falasco2018-turing-information
citation: Falasco G., Rao R., Esposito M. "Information thermodynamics of Turing patterns." Phys. Rev. Lett. 121, 108301 (2018). arXiv:1803.05378.
link: https://doi.org/10.1103/PhysRevLett.121.108301
type: peer-reviewed
read: arXiv version through a fetch tool's account of the page, which was cut off after the second figure; the Landau-type results near the bifurcation are known to us only from the abstract
checked: 2026-12-17
bears_on: [thermodynamically consistent reaction-diffusion, Q1.3, I001, models]
---

## What it asks

What is the thermodynamic cost and content of a reaction-diffusion pattern
when the chemistry is treated consistently?

## What it shows and how

Source reports: reaction-diffusion systems of elementary reversible
reactions obeying mass action and local detailed balance, opened by
chemostatted species. The excess free energy over equilibrium is a relative
entropy between the actual and equilibrium concentration fields. For a
pattern it splits into a part from the spatial means and a part from the
normalised spatial modulation, so a patterned state always has more free
energy than its homogeneous counterpart with the same means. Entropy
production splits into reaction and diffusion parts; chemical work splits
into driving work (time-dependent chemostats) and nonconservative work. The
work needed to change the state is bounded below by the change in relative
entropy. Different patterns can share the same relative entropy. The worked
example is a one-dimensional Brusselator, and the abstract describes the
Turing transition there as a genuine nonequilibrium phase transition.
Dynamics are deterministic.

## What it leaves open

Fluctuations (treated by others: Rana and Barato 2020, abstract read);
localised structures such as spots; any notion of information about the
environment. "Information" here is the relative entropy of the pattern.

## What it means for us

Our reading: this is the framework to use if the working model is made
consistent, and it already allows time-dependent chemostats, which is how a
time-varying feed enters. The word "information" in the title means
structure of the pattern, as in `lindgren2015-coarse-graining`, and does not
mean information about the drive. Companion papers extend the framework to
chemical waves (Avanzini et al. 2019; Crossref lists a publisher's note on that
paper, which we did not open) and to mutual information between coupled
chemical subnetworks (Penocchio et al. 2022); abstracts only were read. The
last of these is the closest existing formalism for "information a chemical
subsystem holds about another".
