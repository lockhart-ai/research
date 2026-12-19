# Literature map

Landscape pass L001, checked 2026-12-17. Organised by the parts of the root
question. Question numbers (Q1.1 and so on) follow the programme document's
question tree.

Conventions. A statement attached to a citation is what that source reports.
Each area ends with a paragraph headed **Bearing**, which is our reading and
not the sources'. "(not read in full)" after a citation means that only the
abstract, or the abstract and part of the text, was read; details are in the
notes and in `requests/L001-landscape/report.md`. Works named in the brief's
"do not re-summarise" list are mentioned only where something new bears on
them. Preprints are labelled.

## Root question and planned work

### Prior art on the root

No work was found that shows the whole chain of the root question: a
self-organised subsystem that acquires predictive information, persists
because of it by capturing free energy, and goes on acquiring more. Three
works come close to the first two links, and each stops short in a
different place.

The nearest is a 2025 preprint in which a spatially extended chemical
system with many steady states, exposed to a repeating sequence of reactant
influxes, reaches states that then out-expand states trained on other
sequences; the authors stress that nothing in the model was designed for
learning or replication, and that the effect strengthens with repeated
exposure and carries over to related sequences
([Rivoire and Bunin 2025, preprint](https://arxiv.org/abs/2512.01007)). Its
base model, published separately, shows directional transitions, spatial
selection and compositional inheritance from thermally binding building
blocks alone, and its authors state that it is not open-ended because the
state space is finite and adaptation stops once the optimum is reached
([Bunin and Rivoire 2025](https://doi.org/10.1073/pnas.2425753122) (not
read in full)). The second is a simulation of Gray-Scott spots given a
hand-designed memory chemistry, which survive a recurring toxin only when
they hold a memory of the association between a warning stimulus and the
toxin ([Bartlett and Louapre 2022](https://doi.org/10.1103/PhysRevE.106.034401)).
The third is an analytical result for sensor-less molecular replicators in
a flow reactor: the gain in the production bound from a chemical trace of
the previous environment is proportional to the mutual information between
that trace and the next environment
([Piñero et al. 2026](https://doi.org/10.1038/s42005-026-02527-5)).

The root has also been argued for in words. One preprint combines
dissipative adaptation with the thermodynamics of prediction to argue that
a dissipative structure whose harvest barely covers its own maintenance is
pushed toward predictive efficiency, and that a hierarchy of such
structures sharpens the pressure; it contains no model or derivation
([Ueltzhöffer 2020, preprint](https://arxiv.org/abs/2009.04006)). A 2025
perspective by authors close to the semantic information framework names
the transition to information-using systems as a key step in abiogenesis
and says its conditions are not yet identified
([Bartlett et al. 2025](https://doi.org/10.1103/rsx4-8x5f)).

**Bearing.** The programme's order of inquiry (acquisition as a baseline,
function as the first new target) is consistent with what was found, with
one qualification: Rivoire and Bunin already show, without design, that a
state's spatial persistence under an environment depends on the record of
that environment it carries. What they do not show is the information
measurement, the ablation that removes the record's correlation while
keeping supply and cost, or the capture of free energy. Self-reinforcement
was not found demonstrated anywhere; the one physics-alone model that
addresses it reports saturation.

### Information in reaction-diffusion spots

Information has been measured in Gray-Scott patterns, and in every case
found it is information in the pattern, with a constant supply, and not
information the pattern holds about a varying supply. A scale-resolved
information density relative to equilibrium, with a flow across length
scales that ends as entropy production, has been defined for
reaction-diffusion systems and illustrated on self-replicating spots
([Lindgren 2015](https://doi.org/10.3390/e17053332)). Fisher information of
the spot-size distribution with respect to the feed and removal rates has
been used to map transitions between pattern types
([Har-Shemesh et al. 2016](https://doi.org/10.1088/1742-5468/2016/04/043301)
(not read in full)), and Shannon entropy and compressibility of
concentration profiles have been surveyed across the same parameter plane
([Adamatzky 2016, preprint](https://arxiv.org/abs/1610.09097) (not read in
full)). In the wider pattern-formation literature, information-theoretic
measures of self-organised patterns concern reproducibility of the pattern
itself: a decomposition into positional and correlational information for
developmental patterns ([Brückner and Tkačik 2023, preprint](https://arxiv.org/abs/2312.05895)
(not read in full)) and a bound on positional information capacity for
short-range systems ([Romeo et al. 2025, preprint](https://arxiv.org/abs/2511.01682)
(not read in full)).

Memory of the supply in spot patterns is known as a dynamical fact and has
not been quantified as information. In a one-dimensional spot-forming model
the number of spots at a given feed rate depends on the path by which the
feed rate was reached, with hysteresis and directionality
([Stich et al. 2013](https://doi.org/10.1371/journal.pone.0077337) (not read
in full)). In the related Schnakenberg model, a localised perturbation of
the feed rate pins, attracts or repels spots and changes how they replicate
([Wong and Ward 2020, preprint](https://arxiv.org/abs/2009.07882) (not read
in full)). Spots move toward food, leave trails of their own
waste that then steer them, and can be chased or killed by a moving sink
([Froese et al. 2014](https://doi.org/10.1162/ARTL_a_00096) (not read in
full)). Spots sharing a thermal gradient with convection cells deplete the
plumes that feed them and the two oscillate
([Bartlett and Bullock 2015](https://doi.org/10.7551/978-0-262-33027-5-ch074)).
Gray-Scott-type systems with many chemicals show spots that differentiate
into types ([Takagi and Kaneko 2001](https://doi.org/10.1209/epl/i2001-00500-3)
(not read in full)).

**Bearing.** For I001: no measurement was found of memory or predictive
information held by reaction-diffusion spots about a time-varying feed, nor
of the information carried by the depletion field they leave. The nearest
works are Bartlett and Louapre (time-varying input, memory, survival; no
information measure; designed memory species) and Lindgren (information
measure; constant supply). For the following iteration: dependence of a
spot's persistence on information has been shown only qualitatively and
only with designed chemistry. The I001 report should distinguish its
quantity from Lindgren's and Falasco's "information", which is pattern
structure.

## Parts of the root

### Acquisition

That driven matter comes to carry a record of its drive is established
across many systems, and the reviews treat it as generic. Memory formation
in materials is catalogued in a standard review
([Keim et al. 2019](https://doi.org/10.1103/RevModPhys.91.035002) (not read
in full)); a 2026 review of driven amorphous solids describes the resulting
correlation between a system's response and its environment as a sensing
mechanism and draws the comparison to simple organisms
([Mungan et al. 2026](https://doi.org/10.1146/annurev-conmatphys-082225-051908)
(not read in full)). Dissipation itself can serve as a read-out of the
stored memory ([Shohat and Lahini 2023](https://doi.org/10.1103/PhysRevLett.130.048202)
(not read in full)). Physical learning, in which a material's parameters
adapt by local rules, is reviewed by
[Stern and Murugan 2023](https://doi.org/10.1146/annurev-conmatphys-040821-113439)
(not read in full), with examples in elastic and flow networks
([Stern et al. 2021](https://doi.org/10.1103/PhysRevX.11.021045) (not read
in full); [Pashine et al. 2019](https://doi.org/10.1126/sciadv.aax4215) (not
read in full)) and in molecular self-assembly
([Evans et al. 2024](https://doi.org/10.1038/s41586-023-06890-z) (not read in
full)). Most of this work uses a designed training protocol or a designed
substrate. Examples closer to "no design" are a driven spin glass that
settles into drive-specific states
([Gold and England 2019, preprint](https://arxiv.org/abs/1911.07216) (not
read in full)), a viscoelastic spring network that improves at finding its
own low-energy states under random disturbance
([Buckley et al. 2024](https://doi.org/10.3390/e26090765) (not read in
full)), and the chemical model of Rivoire and Bunin above. Within biology,
with heredity assumed, a simple regulatory motif has been shown to learn
the statistics of a fluctuating environment
([Landmann et al. 2021](https://doi.org/10.7554/eLife.67455) (not read in
full)).

The literature disagrees on which way the record relates to energy uptake.
The general argument of dissipative adaptation is for a tendency toward
states formed through unusually reliable absorption and dissipation of work
from the drive ([Perunov et al. 2016](https://doi.org/10.1103/PhysRevX.6.021036)
(not read in full)). Simulated driven particles self-organise a resonance that
absorbs more work ([Kachman et al. 2017](https://doi.org/10.1103/PhysRevLett.119.038001)
(not read in full)); a random chemical network shows fine-tuned extremes of
forcing ([Horowitz and England 2017](https://doi.org/10.1073/pnas.1700617114)
(not read in full)); the driven spin glass settles into states that absorb
less. Separately, a critique shows by example that functional performance
does not in general rise with dissipation rate
([Baiesi and Maes 2018](https://doi.org/10.1088/2399-6528/aab654) (not read
in full)). An experiment on electrically driven beads reports a structure
that moves to where it draws more current and repairs itself
([Kondepudi et al. 2015](https://doi.org/10.1103/PhysRevE.91.050902)), which
its authors interpret through entropy production rate while remaining
agnostic about a maximum principle
([Kondepudi et al. 2020](https://doi.org/10.3390/e22111305)).

**Bearing.** The programme's standing for acquisition ("has precedents")
matches the literature. Two cautions follow from it. Retaining a record of
a repeated drive is what these systems show; a separate demonstration is
needed that the record is about the future in any sense beyond repetition.
And the sign of the relation between holding a record and capturing energy
is not settled in this literature, so acquisition results cannot be assumed
to point toward capture (Q1.1, Q2.1).

### Function

A formal definition and a measurement method exist, and they have been
applied only to designed agents. Semantic information has been measured as
a viability curve under sensor scrambling for a simulated forager, giving a
plateau and a sharp threshold set by geometry
([Sowinski et al. 2023](https://doi.org/10.1103/PRXLife.1.023003)), for a
simulated chemotactic bacterium, with a similar plateau
([Brand et al. 2024, preprint](https://arxiv.org/abs/2402.18465) (not read in
full)), and for a Daisyworld-type planetary model
([Sowinski et al. 2025](https://doi.org/10.3847/PSJ/ade310) (not read in
full)). The originating paper proposes using the measures to find agents in
physical systems and does not carry this out
([Kolchinsky and Wolpert 2018](https://doi.org/10.1098/rsfs.2018.0041)).

For populations, the value of information is established theory. The
growth-rate gain from a cue equals, in certain cases, the mutual
information between cue and environment, and is bounded by the entropy of
the environment
([Bergstrom and Lachmann 2005, preprint](https://arxiv.org/abs/q-bio/0510007)
(not read in full)); the mutual-information limit can be exceeded once
individual-level stochasticity is included ([Rivoire and Leibler 2011](https://doi.org/10.1007/s10955-011-0166-2)
(not read in full)); fitness and information obey fluctuation relations
([Kobayashi and Sughiyama 2015](https://doi.org/10.1103/PhysRevLett.115.238102)
(not read in full)); and the maximal growth rate in a memoryful environment
is linear in instantaneous predictive information, with causal states as
the optimal memory ([Marzen and Crutchfield 2018](https://doi.org/10.1103/PhysRevE.98.012408)
(not read in full)). Piñero et al. carry this into chemistry without
sensors. In living cells, chemotactic performance has been tied
quantitatively to information rate ([Mattingly et al. 2021](https://doi.org/10.1038/s41567-021-01380-3)
(not read in full)); the programme already cites this.

For autonomous information engines the thermodynamics is established and
it is restrictive. Information flow between coupled subsystems enters each
subsystem's second law ([Horowitz and Esposito 2014](https://doi.org/10.1103/PhysRevX.4.031015)
(not read in full); reviewed by [Ehrich and Sivak 2023](https://doi.org/10.3389/fphy.2023.1108357)
(not read in full)). A bipartite engine can produce net work only by acting
as an information engine, and an information engine can return more than
it costs only if its parts see different sources of fluctuation
([Leighton et al. 2024](https://doi.org/10.1103/PhysRevX.14.041038) (not
read in full)). Devices that extract work from temporal correlations lose
most of their efficiency when required to run as free, time-continuous
dynamics without an external protocol
([Stopnitzky et al. 2019](https://doi.org/10.1103/PhysRevE.99.042115) (not
read in full)). A biochemical device that converts mutual information to
work without external manipulation has been proposed
([McGrath et al. 2017](https://doi.org/10.1103/PhysRevLett.118.028101) (not
read in full)). An estimator for detecting whether a molecular motor
operates as a Maxwell demon from one observed coordinate is available
([du Buisson et al. 2025, preprint](https://arxiv.org/abs/2504.11329) (not
read in full)). These works analyse given machines; none asks whether the
machine's existence depends on the information.

**Bearing.** The programme's standing ("shown for designed information
engines, open for self-organised subsystems") is close to the literature
but needs the qualification given under the root. For Q1.2 the
autonomous-engine results matter: a self-organised subsystem is a
free-running device, and the cited limits apply to "when the correlation
supplies the work". The cases where information "points to fuel" (the
forager, the replicators) are the ones with positive results. The observed
viability curves are threshold-shaped, which should be compared with the
concavity premise in Q3.1.

### Cost

The cost of sensing, memory and prediction depends on the task and the
architecture. An equilibrium trajectory can carry information about a signal
even when any single observation is uninformative
([Barato et al. 2013, §V](notes/barato2013-information-vs-entropy.md)).
Energy costs for particular biochemical sensing tasks are discussed by
[Mehta and Schwab 2012](https://doi.org/10.1073/pnas.1207814109) (not read in full) and
[Lang et al. 2014](https://doi.org/10.1103/PhysRevLett.113.148103)
(not read in full). The thermodynamic learning rate in a bipartite
sensor at steady state is bounded by entropy production
([Barato et al. 2014](https://doi.org/10.1088/1367-2630/16/10/103024) (not
read in full)), though the physical meaning of that learning rate has been questioned
([Brittain et al. 2017](https://doi.org/10.1088/1742-5468/aa71d4) (not read
in full)); adding memory raises a sensor's capacity at the price of
efficiency ([Hartich et al. 2016](https://doi.org/10.1103/PhysRevE.93.022116)
(not read in full)); a general framework assigns thermodynamic costs to the information
handled in sensory adaptation
([Sartori et al. 2014](https://doi.org/10.1371/journal.pcbi.1003974) (not
read in full)); receptors and time, downstream molecules, and fuel are
three resource classes that cannot substitute for one another
([Govern and ten Wolde 2013, preprint](https://arxiv.org/abs/1308.1449) (not
read in full)); sending a bit across a cell has a minimum energy set by
geometry ([Bryant and Machta 2023](https://doi.org/10.1103/PhysRevLett.131.068401)
(not read in full)); and the product of precision and speed is bounded by
power in any channel faster than its signal
([Lahiri et al. 2016, preprint](https://arxiv.org/abs/1603.07758) (not read
in full)). For prediction specifically, linear signalling networks can
reach the optimal predictor for Markovian and some non-Markovian signals
([Becker et al. 2015](https://doi.org/10.1103/PhysRevLett.115.258103) (not
read in full)), and the bits of the past that are most informative about
the future are also the most expensive, so the optimum under a resource
budget is not at the information bound
([Tjalma et al. 2023, preprint](https://arxiv.org/abs/2301.03964) (not read
in full)). For static labels, [Goldt and Seifert 2017](https://doi.org/10.1103/PhysRevLett.118.010601)
bound a sum of changes in information held by individual weights
([supplement S29–S30](https://arxiv.org/pdf/1611.09428#page=8), read in part).
An observer with access to the initial weights has a different information
budget ([C27](alerts.md)). The non-predictive part of memory lower-bounds
dissipation (Still et al. 2012, in the brief), a bound that is saturated
under quasi-static driving ([Quenneville and Sivak 2018](https://doi.org/10.3390/e20090707)
(not read in full)); minimising the generalised bound yields a compression
rule that keeps predictive information
([Still 2020](https://doi.org/10.1103/PhysRevLett.124.050601) (not read in
full)); and closed-form predictive and dissipative metrics exist for
sensors driven by memoryful inputs
([Marzen and Crutchfield 2017, preprint](https://arxiv.org/abs/1707.03962)
(not read in full)).

**Bearing.** Q1.3's cost curve C(I) has many established pieces for fixed
designs, and P05's open issue (cost assumed, not derived) can draw on them.
Tjalma et al. is the closest to a derived cost-against-predictive-bits
trade-off. What was not found is a cost account for a self-organised
structure, or one that includes a record held in the environment.

### Self-reinforcement

No analytical theory or physical model was found in which information
about the environment accumulates without preset bound in a system with no
designed agent; this is the least developed part of the landscape. Formal
work on open-ended evolution gives definitions and necessary conditions:
unbounded evolution and innovation defined relative to an isolated
system's recurrence, with state-dependent update rules the only mechanism
found to scale ([Adams et al. 2017](https://doi.org/10.1038/s41598-017-00810-8)
(not read in full)); undecidability as a requirement for strong
open-endedness in computable systems
([Hernández-Orozco et al. 2018](https://doi.org/10.1162/artl_a_00254) (not
read in full)); and a postulate-based definition whose statistical form yields Zipf's law
and whose authors conclude that Shannon information is not conserved
through an open-ended process, so that standard information theory may be
the wrong tool for tracking information growth there
([Corominas-Murtra et al. 2018](https://doi.org/10.1098/rsif.2018.0395) (not
read in full)). None is thermodynamic. Thermodynamic treatments of
evolution exist and address other questions: bounds on selection strength
from the affinity of replication
([Kolchinsky 2025](https://doi.org/10.1098/rstb.2024.0436) (not read in
full)), and a phenomenological thermodynamics of evolution as learning in
which major transitions are phase transitions
([Vanchurin et al. 2022a](https://doi.org/10.1073/pnas.2120037119) (not read
in full); [Vanchurin et al. 2022b](https://doi.org/10.1073/pnas.2120042119)
(not read in full)). Whether evolution has any intrinsic direction toward
complexity or information is contested in print: a critique of the
functional information proposal argues that complexity evolves like any
other trait and that simple forms dominate
([Root-Bernstein 2024](https://doi.org/10.1073/pnas.2318689121)), and the
reply holds that some systems are bounded while life appears open-ended,
and concedes the reason is unclear
([Wong et al. 2024](https://doi.org/10.1073/pnas.2406598121)). The physics-
alone models nearest the programme saturate by their authors' own account
(Bunin and Rivoire; Piñero et al.). Persistence itself has a thermodynamic
limit: for Markov systems the entropy production rate bounds the lifetime
of slowly relaxing patterns
([Tzelios and Bishop 2021, preprint](https://arxiv.org/abs/2101.01469) (not
read in full)).

**Bearing.** The programme's claim that self-reinforcement is the central
open problem is supported: the searches found definitions, signatures and
disagreement about the phenomenon, and no mechanism of the kind Q3.1 to
Q3.3 ask for. The Corominas-Murtra et al. conclusion about Shannon
information bears on the programme's definition of sustained accumulation,
which is stated in terms of mutual information. The contested status of the trend itself bears on the
programme's motivating observation, which the programme already treats as
a conjecture.

### Environmental records

Records left in the environment are well documented as mechanisms for
navigation and coordination, and are rarely analysed as information. A
slime mould avoids its own extracellular slime and navigates a trap far
better with that record intact
([Reid et al. 2012](https://doi.org/10.1073/pnas.1215037109)). In a purely
physicochemical system, self-propelled droplets leave chemical trails that
repel other droplets and can cage them
([Hokmabad et al. 2022](https://doi.org/10.1073/pnas.2122269119) (not read in
full)). A dynamic environment that transiently stores the passage of
individuals can coordinate agents with no information processing of their
own ([Dias et al. 2023](https://doi.org/10.1038/s41467-023-43099-0) (not read
in full)). Theory treats trails as a shared memory field: fluctuating
hydrodynamics of trail-interacting particles
([Pineau et al. 2026](https://doi.org/10.1103/1rfx-w3rw) (not read in full))
and collective search with self-avoided trails, which is optimal at finite
memory strength because permanent trails cage the searcher
([Wysocki et al. 2026](https://doi.org/10.1103/qdlc-249z) (not read in
full)). On the evolutionary side, a model of when to stabilise the
environment in place of investing in internal memory derives a scaling of
optimal memory duration with environmental change
([Lee et al. 2022, preprint](https://arxiv.org/abs/2209.00476) (not read in
full)). Self-generated gradients (Tweedy et al., Cremer et al.) are
in the brief.

**Bearing.** D004's position, that a trace is an external record, a route
to retention and a source of opportunity, has mechanistic support and
almost no quantitative precedent. The finite-optimal-memory result for
trails is a concrete instance of the cost of a public, persistent record
mentioned under Q1.3. No work was found that measures the mutual
information between a depletion field and the remaining supply.

### Generalisation

Why compressed, general representations pay is established as optimisation
theory and has been observed in evolved systems; it has not been connected
to free energy capture in a self-organised system. Predictive information
and its scaling with model complexity are defined in
[Bialek et al. 2001](https://doi.org/10.1162/089976601753195969) (not read
in full); retinal populations encode predictive information near the limit
set by the stimulus ([Palmer et al. 2015](https://doi.org/10.1073/pnas.1506855112)
(not read in full)). Under rate-distortion constraints, perceptual cost
becomes independent of environmental complexity in a low-fidelity regime,
and evolution is argued to sit at the boundary of that regime
([Marzen and DeDeo 2017](https://doi.org/10.1098/rsif.2017.0166) (not read
in full)). With heredity assumed, evolution in systematically varying
environments can produce developmental organisation that generalises to
unseen environments, by the same conditions that govern generalisation in
learning ([Kouvaris et al. 2017](https://doi.org/10.1371/journal.pcbi.1005358)
(not read in full)), and materials designed under periodically switched targets
can change function with minimal changes to their parameters
([Falk et al. 2023](https://doi.org/10.1073/pnas.2219558120) (not read in
full)). A recent nonequilibrium theory splits the fitness of
an adaptive system into a static generalist part and a flux-sustained
tracking part, and finds that slow or very fast environments are not worth
tracking ([Yang et al. 2025, preprint](https://arxiv.org/abs/2506.19018)
(not read in full)). Rivoire and Bunin's carry-over to related sequences is
the only physics-alone generalisation result found.

**Bearing.** Q4.2's conjecture has supporting theory for why a compact
predictive representation is optimal once a predictor exists. Nothing
found measures extent per bit, the programme's "reach", or shows it
increasing.

## Supporting topics

### Consistent reaction-diffusion thermodynamics

A complete thermodynamic framework for reaction-diffusion systems exists,
and a reversible Gray-Scott model has been published and analysed. Open
chemical networks with time-dependent chemostats have a nonequilibrium
free energy with an information-theoretic form
([Rao and Esposito 2016](https://doi.org/10.1103/PhysRevX.6.041064) (not
read in full)); the extension to patterns gives the free energy of a
Turing pattern as a relative entropy
([Falasco et al. 2018](https://doi.org/10.1103/PhysRevLett.121.108301) (not
read in full)), to travelling waves a local free energy balance
([Avanzini et al. 2019](https://doi.org/10.1063/1.5126528) (not read in
full); Crossref lists a publisher's note, not opened), and to coupled subnetworks
a mutual information and separate second laws
([Penocchio et al. 2022](https://doi.org/10.1063/5.0094849) (not read in
full)). Trade-offs are known: pattern precision peaks at intermediate
dissipation in a stochastic Brusselator
([Rana and Barato 2020](https://doi.org/10.1103/PhysRevE.102.032135) (not
read in full)); pattern contrast is bounded by the driving force alone
([Liang et al. 2024](https://doi.org/10.1103/PhysRevLett.132.228402) (not
read in full)); and speed limits and uncertainty relations bound the
dissipation that goes into changing a pattern
([Nagayama et al. 2025](https://doi.org/10.1103/PhysRevResearch.7.033011)
(not read in full)). For Gray-Scott itself, adding small backward rates to
both reactions makes the entropy balance computable, and entropy production
tracks spot density during replication
([Mahara and Yamaguchi 2010](https://doi.org/10.3390/e12122436)).

**Bearing.** The working model can be made consistent by a route already in
print, with published curves to test against. None of these works includes
a subsystem's information about a time-varying environment.

### Semantic and functional information

No stated relation between semantic information in the Kolchinsky-Wolpert
sense and functional information in the Hazen-Szostak sense was found.
What was found is overlapping vocabulary: the semantic information paper
notes that other authors call its quantity functional information
(Kolchinsky and Wolpert 2018), and the replicator paper uses "functional
information" for correlations needed to achieve function while citing
Hazen (Piñero et al. 2026). The 2025 perspective relates semantic
information to the fitness value of information and is silent on Hazen's
measure (Bartlett et al. 2025). A protocell simulation applies Hazen-type
functional information to cofactor sequences and has viability in its
title ([Thomsen et al. 2024, preprint](https://arxiv.org/abs/2405.04654)
(not read in full)); whether it connects the two was not established from
the abstract. The Hazen et al. 2007 paper could not be opened in this
pass.

**Bearing.** P06 appears to be untested and unstated in the literature
searched. Before it is developed, the terms need separating, because part
of the literature would read P06 as a statement relating a quantity to
itself.

### Identifying subsystems

Several formal proposals exist for picking out a subsystem from dynamics,
and they disagree on whether the choice may depend on the quantity of
interest. Individuals have been defined as partitions that propagate
information from their past to their future
([Krakauer et al. 2020](https://doi.org/10.1007/s12064-020-00313-7) (not read
in full)); agents as integrated spatiotemporal patterns
([Biehl et al. 2016](https://doi.org/10.7551/978-0-262-33936-0-ch115) (not
read in full)); coherent structures as local deviations from a field's
hidden symmetries, found without reference to the equations of motion
([Rupe and Crutchfield 2018](https://doi.org/10.1063/1.5021130) (not read in
full)); and a local transfer entropy identifies gliders and domain walls as
the carriers of information transfer in cellular automata
([Lizier et al. 2008](https://doi.org/10.1103/PhysRevE.77.026110) (not read
in full)). For reaction-diffusion spots the working notion is
individuation and precariousness (Froese et al. 2014), with metabolism-
dependent behaviour modelled separately
([Egbert et al. 2010](https://doi.org/10.1371/journal.pcbi.1001004)).
Searches over continuous cellular automata now find localised structures
that move, keep their integrity and react to obstacles, using an optimiser
over the rules ([Hamon et al. 2025](https://doi.org/10.1126/sciadv.adp0834)
(not read in full)). The Markov-blanket route is disputed: its conditions
hold only for a narrow class of linear systems
([Aguilera et al. 2022](https://doi.org/10.1016/j.plrev.2021.11.001) (not
read in full)), and a formal account of when internal states may be read
as beliefs is still being built
([Virgo et al. 2021, preprint](https://arxiv.org/abs/2112.13523) (not read
in full)). A recent result shows that the entities which make a
deterministic system's fate predictable can themselves be constructed by
the dynamics over time
([Koopmans et al. 2026](https://doi.org/10.1038/s41467-026-77737-0) (not
read in full)).

**Bearing.** Q0.1 requires the subsystem rule to be fixed in advance. The
literature offers rules that could be fixed in advance (individuation,
local causal states, information-propagating partitions) and one
prominent proposal that chooses the partition to maximise the quantity
being measured (Kolchinsky and Wolpert's Section VI), which Q0.1 would
exclude.
