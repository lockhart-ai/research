---
key: ehrich2023-autonomous-flows
citation: Ehrich J., Sivak D. A. "Energy and information flows in autonomous systems." Frontiers in Physics 11, 1108357 (2023).
link: https://doi.org/10.3389/fphy.2023.1108357
type: peer-reviewed review
read: arXiv version, arXiv:2209.10644v2 (6 April 2023). L003 read Sections I, V (sensors) and VI A. L004 read Sections II to IV, VI B, VI C and VII from the PDF text (equations partly lost in extraction; Eq. 46 was recovered and checked). Appendices not read. The journal text was not opened.
checked: 2026-12-17 (L003); 2026-12-18 (L004)
bears_on: [Q1.2, Q1.3, Q1.4, K04, KL01, alert C2, alert C10]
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

## Added in L004: the sections on energy, entropy and engines

What the review states, in the sections read in L004.

- **Setting.** The systems considered are isothermal and are driven by
  chemical reactions and external loads; they do not obey detailed balance
  and settle into nonequilibrium steady states. Chemical and work
  reservoirs are treated as large and weakly coupled, like the heat bath.
  Work has a chemical part (energy entering from chemical reservoirs) and
  a mechanical part.
- **Transduced work (Section III C).** The power one subsystem delivers to
  the other is defined by treating the first as if it were an external
  control parameter acting on the second.
- **Subsystem second laws (Section IV).** Each subsystem's entropy
  production is non-negative only when an information flow is included.
  When the flow due to Y is positive, the usual expression for X's entropy
  production can be negative: the Maxwell-demon case.
- **Two modes of one machine (Section VI B).** A two-component machine such
  as ATP synthase is a transducer of chemical work: a stronger upstream
  chemical gradient drives a downstream reaction against its natural
  direction. It can do so by doing work on the downstream part, or by
  building correlations that the downstream part uses to rectify its own
  thermal fluctuations, or by a mixture.
- **Transduced capacity (Section VI C, Eq. 46).** At steady state: input
  power into the upstream subsystem, at least the transduced power plus kT
  times the information flow, at least the output power from the
  downstream subsystem. The middle quantity is called the transduced
  capacity. The review attributes the bound to Lathouwers and Sivak 2022
  and to Barato and Seifert 2017.
- **Open problems it lists.** More than two subsystems (information flow
  can be defined; transduced work between a pair cannot, in general);
  which of the two pathways efficient machines use; application to
  measured machines. It points to an analysis of a synthetic chemically
  fuelled motor (Amano et al. 2022) and to information thermodynamics for
  deterministic chemical networks (Penocchio et al. 2022).

Our reading of these sections:

- **This is the statement of KL01 for an isothermal, chemically driven
  pair**, and it is already in the literature. There is no net output:
  output is bounded by input. Information flow is one of two channels
  through which the driven part can power the other, and is not required.
- The two reservoirs in such a machine are two chemical ones: the upstream
  gradient and the downstream one.

## What it leaves open

Spatially extended systems; systems that are not bipartite; subsystems that
are themselves patterns and not components of a molecule.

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
