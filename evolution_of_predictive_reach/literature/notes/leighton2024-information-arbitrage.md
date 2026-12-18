---
key: leighton2024-information-arbitrage
citation: Leighton M. P., Ehrich J., Sivak D. A. "Information arbitrage in bipartite heat engines." Physical Review X 14, 041038 (2024).
link: https://doi.org/10.1103/PhysRevX.14.041038
type: peer-reviewed (the version read is the preprint)
read: full text of the arXiv version, arXiv:2308.06325v2 (4 April 2024), from the arXiv HTML page: Sections I to V in full, Appendix A skimmed, Appendix B (calculation for the light-harvesting models) not read; figures through captions. The journal text was not opened. L003 had read the abstract, introduction, Section III A and the discussion; this note replaces that one.
checked: 2026-12-18 (L004)
bears_on: [Q1.2, Q1.4, KL01, K05, K06, P05, alert C2, alert C10]
---

## What it asks

What connects heat engines to information engines when the machine is a
pair of coupled components, each in contact with a different source of
fluctuations?

## What it shows and how

Source reports:

- **Setting.** Two coupled subsystems X and Y with bipartite dynamics
  (independent noise, or never changing state together), each with its own
  heat bath at temperature T_X or T_Y. Work is whatever is exchanged with
  work reservoirs through nonconservative forces; in the quantum-dot
  example this is electrons moved between leads at different chemical
  potentials.
- **Subsystem second laws at steady state (Eq. 17).** For each subsystem,
  the work into it from outside, plus the power transduced to it from the
  other, plus its temperature times the information flow, is non-negative
  (with the sign of the information flow opposite for the two).
- **Information-flow arbitrage relation (Eq. 18).** Total output power is
  at most k (T_X - T_Y) times the information flow due to the colder
  subsystem. Net output needs both a temperature difference and an
  information flow, and the colder subsystem must be the one whose
  dynamics build correlation. The bound is looser than Carnot's (Eq. 27).
- **Transduced-power relation (Eq. 19).** A companion bound on the
  temperature-weighted output powers in terms of power transduced between
  the subsystems.
- **Environment's view (Section III B).** The first relation limits the
  rate at which the pair can raise the free energy of its environment; the
  second limits the rate at which it can lower the environment's free
  entropy.
- **Periodic driving (Eq. 30).** The first relation holds per cycle for
  externally driven engines. A two-dimensional ideal gas with different
  temperatures in the two directions, taken round a cycle of compressions
  and partition swaps, saturates it and is shown to be a Szilard engine in
  which one direction serves as memory for the other.
- **Without bipartite structure (Eqs. 37, 38).** If each transition can be
  assigned to one of two baths, the same bound holds with the rate at
  which one bath's transitions change the system's entropy in place of the
  information flow.
- **Brownian gyrator.** A particle in a two-dimensional trap with different
  temperatures along two axes and a rotational force; the flows are
  computed exactly and both relations verified. Rewriting the variables
  turns it into a known feedback-cooling information engine.
- **Double quantum dot.** One dot between two leads at the same
  temperature and different chemical potentials; a second, capacitively
  coupled dot with a single lead acts as the measuring device. Electrons
  can be pumped against the potential difference only if the second dot is
  colder than the first. With equal temperatures the power diverted to run
  the second dot leaves no positive output (their Figure 5e).
- **Inference.** From output work and the two temperatures the relation
  gives a lower bound on internal information rates: about 7 bits per
  reaction for photosystem II, against about 9 computed in a published
  kinetic model.
- **Stated limits and extensions.** Biological processes are usually taken
  as isothermal; the paper's subject is departures from that (hot
  organelles, light, active fluctuations). Left open: dropping the
  bipartite assumption in general, information reservoirs, correlated
  noise.

## What it leaves open

An isothermal pair driven only by chemical potential differences is not
analysed as a case of its own. The quantum-dot example comes closest and
gives its controller only one reservoir.

## What it means for us

Our reading:

- This is the free-running counterpart of Still 2020's two-temperature
  bound (alert C10), as L003 recorded.
- **At one temperature the relation gives no net output at all.** Setting
  T_X = T_Y in Eq. 18, total work out of the pair is at most zero. With
  the paper's definition of work, which includes chemical work exchanged
  with particle reservoirs, this says an isothermal pair can never return
  more to its work and chemical reservoirs taken together than it draws
  from them. What it can do is move free energy from one reservoir to
  another. The two inequalities of Eq. 17 at a common temperature give the
  chain: chemical work into the driven subsystem, at least the transduced
  power plus kT times the information flow, at least the work out of the
  other subsystem. The paper does not write this chain; it is stated in
  Ehrich and Sivak 2023 (Eq. 46) and Lathouwers and Sivak 2022 (notes
  `ehrich2023-autonomous-flows`, `lathouwers2022-transduced-capacity`).
- **So "two sources of fluctuation" is the wrong phrase for our case.**
  Under two thermal baths the second source is the second bath. Under
  isothermal chemical driving the counterpart is a second reservoir of
  chemical work: one reaction that drives (a fuel held at a high chemical
  potential and its waste at a low one) and one that is driven (a load).
  KL01 should say which is meant. See the L004 report, question 3.
- The quantum-dot result is a clean illustration: a measuring subsystem
  with no drive of its own cannot power a pump at the same temperature.
