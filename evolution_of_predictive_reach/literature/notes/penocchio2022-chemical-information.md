---
key: penocchio2022-chemical-information
citation: Penocchio E., Avanzini F., Esposito M. "Information thermodynamics for deterministic chemical reaction networks." J. Chem. Phys. 157 (3), 034110 (2022). Preprint arXiv:2204.02815.
link: https://doi.org/10.1063/5.0094849
type: peer-reviewed (the version read is the preprint)
read: arXiv v2 (4 August 2022), PDF text: Sections I to V in full through the self-assembly example and the set-up of the light-driven motor; the motor's numerical results and the conclusions in part; appendices not read. Equations were partly lost in extraction; the steady-state balances quoted below (their Eqs. 56 and 57) were recovered from the surrounding text. The journal text was not opened. Guide key `penocchio2022`. L001 had the abstract.
checked: 2026-12-18 (L004; new note)
bears_on: [Q1.2, Q1.3, Q1.4, KL01, alert C8, alert C10, alert C12, models/]
---

## What it asks

Can the second law be split between two coupled parts of a chemical
reaction network described by deterministic rate equations, with an
information flow between them, as is done for stochastic bipartite systems?

## What it shows and how

Source reports:

- **Setting.** Ideal dilute, well-mixed solutions at one temperature, with
  rate equations for concentrations. The network is open: some species are
  held fixed by chemostats, or photons are supplied by a light source.
  Chemostats and light are characterised by chemical potentials; a thermal
  light source is in equilibrium with the network only at the bath
  temperature.
- **Bipartite networks.** Some species carry two labels (x, y), for example
  an assembly state and a fuelled state. Every reaction changes at most
  one of the two. This splits the network into a subnetwork of x-changing
  reactions and one of y-changing reactions that share species but not
  reactions. Other species may be present.
- **Mutual information from concentrations.** The fraction of the labelled
  species in each double state is treated as a joint distribution, giving
  a mutual information between the two labels that is computed from
  measured concentrations. Because bimolecular reactions change the total
  concentration, extra terms appear that have no counterpart in the
  stochastic theory.
- **Main result (their Eq. 53).** A second law for each subnetwork. Each
  subnetwork's dissipation is balanced by the change of its own
  Shannon-like entropy, its entropy exchange with reservoirs, an
  information flow to or from the other subnetwork, and two terms from
  standard molar entropies and from the other species.
- **Chemically driven self-assembly.** Monomers and dimers, each with an
  activated form made by converting a fuel F to a waste W, both
  chemostatted. The fuelling reactions form one subnetwork and the
  assembly reactions the other. At steady state the work done by the
  chemostats, the fuel current times the difference of chemical potentials
  of F and W, goes entirely to the fuelling subnetwork. The assembly
  subnetwork is kept away from equilibrium only by an energy flow and an
  information flow from the fuelling one. The ratio of those two flows to
  the fuelling work is defined as the efficiency of internal free-energy
  transduction; it lies between zero and one.
- **Three parameter sets.** With an energetic preference for the activated
  dimer, the energy flow carries the transduction and the information flow
  is negative at weak driving (a cost) and positive at intermediate
  driving. With no energetic preference, the information flow is the only
  channel; the authors describe the fuelling subnetwork as a Maxwell demon
  powered by the chemostats. With an adverse preference, the information
  flow must exceed a negative energy flow. In all three the transduction
  stalls at strong driving, and efficiency peaks at intermediate driving.
- **A warning the authors draw.** The information flow matches the kinetic
  notion of an information ratchet only when no energy flow is involved.
- **Light-driven motor.** The same analysis with a photochemical
  subnetwork as the driven one, using experimental parameters.
- **Scope stated.** Autonomous, homogeneous, ideal solutions. Extensions to
  time-dependent driving, to non-homogeneous systems and to continuous
  injection are said to be possible, with references, and are not carried
  out.

## What it leaves open

Spatially extended networks. Networks without the two-label structure.
Information about anything outside the network, such as a time-varying
supply.

## What it means for us

Our reading:

- **This is the closest existing result to our case**: deterministic,
  nonlinear, isothermal, driven by chemostats. It shows that an
  information engine under chemical driving is an ordinary object. Its two
  sources are the two chemostats of one fuel reaction (F and W, held at
  different chemical potentials) on one side, and on the other the
  subnetwork that is held away from its own equilibrium.
- **It supplies a definition the programme lacks.** Alert C8 records that
  "capture of free energy" has no definition in the working model. Here
  the free energy delivered to the maintained subnetwork, the sum of the
  energy and information flows, is exactly that for a structure that is
  kept out of equilibrium without delivering work to an outside load, and
  the efficiency of internal transduction is the fraction of the fuelling
  work that arrives.
- **It does not cover the working model as it stands.** The mutual
  information is between two features of the same molecules in a
  well-mixed solution. A reaction-diffusion spot is a spatial pattern, the
  Gray-Scott species carry no second label, and the quantity the programme
  measures is information about the future of the supply. Applying this
  framework would need a model whose species have the two-label structure,
  or the spatial extension the authors only point to.
- **Information flow is not benefit.** Its sign depends on the regime, and
  it can be a cost to the driven side. With alert C12 this is a second
  reason not to read an information quantity as a gain without the energy
  balance beside it.
