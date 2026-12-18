---
id: L002
date: 2026-12-17
type: specific question
status: reported
branch: lit/L002-closest-prior-art
---

# L002 report: full reads of the closest prior art

Deliverables are in `literature/`: thirteen notes written or rewritten in
`notes/` and two given addenda, a new L002 section at the top of `alerts.md`, and an updated
`leads.md`. Statements about what a work shows are the source's. Paragraphs
marked "our reading" are ours. Nothing outside `literature/` was edited, and
`map.md` was left as L001 wrote it.

## What was read, and how

"PDF text" means the text layer of the PDF was extracted and read directly;
figures were then seen only through their captions. "Tool's account" means
a fetch tool's summary of the page, which is not a full read in the sense
of the brief.

| Item | Work | Status | Version read | How |
| --- | --- | --- | --- | --- |
| 1 | Rivoire and Bunin, PNAS 123, e2605428123 (2026); arXiv:2512.01007 | peer-reviewed since Aug 2026 | arXiv v2 in full; v1 title, abstract, parameters, conclusion | PDF text. Journal text not opened |
| 1 | Bunin and Rivoire, PNAS 122, e2425753122 (2025) | peer-reviewed | published Results and Discussion (PubMed Central); arXiv v1 in full with appendices | own text. Published SI not opened |
| 2 | Bartlett and Louapre, Phys. Rev. E 106, 034401 (2022) | peer-reviewed | arXiv v1 in full, including its supplement | PDF text. Journal text not opened |
| 3 | Corominas-Murtra, Seoane and Solé, J. R. Soc. Interface 15, 20180395 (2018) | peer-reviewed | arXiv v3 main text; appendices unread | PDF text |
| 4 | Lindgren, Eriksson and Eriksson 2004 | proceedings chapter | not reached | see "Could not be reached" |
| 5 | Mahara et al., J. Chem. Phys. 121, 8968 (2004) | peer-reviewed | repository PDF | tool's account only |
| 5 | Falasco, Rao and Esposito, Phys. Rev. Lett. 121, 108301 (2018) | peer-reviewed | arXiv v1 in full | PDF text |
| 5 | Hao, Liu, Wang and Yang, Math. Biosci. 385, 109453 (2025) | peer-reviewed | arXiv v2 in part | PDF text |
| 5 | Laurençot and Walker, arXiv:2512.03595 (2025) | preprint | introduction | PDF text |
| 6 | Sowinski et al., PRX Life 1, 023003 (2023) | peer-reviewed | arXiv v2 main text and Appendices A to C | PDF text |
| 6 | Brand et al., arXiv:2402.18465 (2024) | preprint | v2 in full | PDF text |
| 7 | Lee, Flack and Krakauer, Proc. R. Soc. B 291, 20241606 (2024) | peer-reviewed | published main text in full (PubMed Central); parts of preprint v2 | own text. Supplement unread |
| 7 | Czaczkes et al., Biol. Lett. 7, 521 (2011) | peer-reviewed | PubMed abstract; PubMed Central page | tool's account for the body |
| 7 | Martin et al., arXiv:2604.08756 (2026) | preprint | v1 main text | PDF text. Supplement unread |
| 7 | Govern and ten Wolde, PNAS 111, 17486 (2014) | peer-reviewed | PubMed abstract; key sections of preprint arXiv:1308.1449 v2 | PDF text, in part |

All DOIs above were resolved in Crossref and matched on title, authors and
year; none is flagged as retracted or corrected there.

## Item 1. Rivoire and Bunin, with the companion paper

**Record.** Current title: "Learning to outgrow the competition:
reaction-diffusion systems that adapt to time-dependent environments". v1
(30 Nov 2025) was titled "Adaptation to time-varying environments in a
reaction-diffusion model"; v2 (14 Aug 2026) carries the new title; the
paper appeared in PNAS on 24 August 2026 under the new title. The "later
check" that returned the old title is explained by a stored copy of the v1
abstract page, which our own fetch also returned. Geometry: two reactors
without periodic boundaries for all the core tests; a ring (the authors'
"closed one-dimensional chain", index taken modulo the number of reactors)
for the tests with more reactors. The note is corrected.

**System; by hand; by itself.** N reactions, each making a product from its
own supplied resource, coupled by sparse, reciprocal, random inhibition;
well-mixed reactors coupled by diffusion; reduced at low noise to on-off
variables with an effective energy equal to minus the number of active
reactions and Metropolis dynamics. By hand: the species families and their
specificity, the inhibition topology, the timescale separation, the
reactor boxes, a strictly periodic on-off drive, parameter values chosen to
sit in the regime of many slowly visited state-cycles, and the train-then-
compete protocol. By itself: which state-cycle is reached, its specificity
to the drive, and its advantage.

**Measured; by what control.** The Hamming distance of the outcome of a
two-reactor competition to each of the two seeded states, averaged into a
signed score. Controls, all with the test sequence fixed in advance:
a competitor trained for equal time on an unrelated sequence, on a sequence
sharing its last steps, or on the same steps in a different order; a
younger state from the same run; a competitor trained on a random
permutation while training and test use different variants of a master
sequence; taught against untaught; larger against smaller trained systems.

**Dependence on a record; ablation.** Yes: under a given periodic supply,
which composition takes over depends on the supply history each carries.
The same-steps-different-order control comes close to removing the record
with supply held fixed, and the record costs nothing in this model. It was
not done with the competitor matched on its own stability or productivity,
so "holds a record of this drive" and "is a lower-energy state under this
drive" are not separated (our reading).

**Energy.** None accounted for. The companion paper's microscopic model is
built from activation energies but no entropy production or work is
computed. The companion paper states that selection does not come from
competition for the supplied substrates, which are never exhausted.

**Limits and saturation.** Companion paper: not open-ended; the state space
is fixed and finite, the best state is reached in finite time, and
adaptation then stops. This paper: an untaught reactor eventually adapts
fully, so teaching helps only for a while. v2 states no other limits.

**What our function claim would need that these do not provide.**

1. Memory and predictive information in bits (state against sequence, and
   against the next step of the drive), split into predictive and
   non-predictive parts.
2. A curve of advantage against bits, not a win or loss against one
   alternative.
3. A drive whose future is not a copy of its past (stochastic, tunable
   one-step predictability), so that retention and forecast come apart.
4. A competitor matched on number of active reactions and on depth in the
   effective energy landscape over the test cycle, with only its
   correlation to the test sequence removed.
5. Supply converted and dissipation per cycle, for winner and loser, in a
   version of the model where both are defined.
6. Absolute persistence: a subsystem that ceases to exist without capture.
   Here nothing can.
7. A subsystem that bounds itself, in place of a reactor fixed by the
   modeller.
8. A cost of holding the record.

## Item 2. Bartlett and Louapre

**System; by hand; by itself.** Gray-Scott spots (standard two-species
model, constant feed) plus five added diffusing species: stimulus, toxin,
antidote, a short-lived and a long-lived memory species. By hand: all of
the added chemistry, its rate constants and decay times matched to the
delivery schedule, the cue that reliably precedes the toxin, the cost of
antidote as a reaction that removes autocatalyst, and the environment
(periodic boluses, toxin amplitude ramping up, down, then zero). By itself:
the spots, their replication and re-colonisation, and the difference
between edge and interior spots under boundary delivery.

**Measured; by what control.** Spatial mean of the autocatalyst and a spot
count over time, and the time course of the long-lived species against the
toxin amplitude. Control: four chemistries (none; antidote on toxin;
antidote on stimulus; antidote on stimulus scaled by the long-lived
species), tuned to their best in the well-mixed case and compared at one
hand-set rate in the spatial case. Eight spatial runs; no replicates are
mentioned.

**Dependence on a record; ablation.** Spots survive only with the fourth
chemistry. The third is the fourth with the record replaced by a constant,
so a record ablation is present (our reading); it changes the antidote
made, so cost is not held fixed, and the record itself is free. The
supplement reports that dropping the short-lived species, so that toxin
alone builds the record, loses nothing: the association is not what is
stored.

**Energy.** None. Reactions are one-way; mass balance is by omitted
precursors; the authors call the second law of limited use here.

**Limits.** Stated by the authors: the network is hand-designed; the test
they propose is whether it survives in larger random networks; it may be
worse for short, fast toxin events; with nothing to learn, memoryless
feedback is best.

**What our function claim would need that this does not provide.**

1. A record that is not put in.
2. Bits: long-lived species against toxin amplitude now and at the next
   delivery, per spot, and survival against it.
3. An ablation at fixed cost: same record time course and same total
   antidote, correlation with the environment removed (replayed or
   time-shifted record).
4. A cost for holding the record.
5. Capture: the record here concerns a hazard, the feed is constant, and
   nothing about the record changes how much supply a spot takes.
6. Reversible kinetics, so dissipation and cost are defined.
7. A per-spot analysis and a control for the record diffusing between
   spots.
8. Replicates and a family of environments with tunable predictability.

## Item 3. Corominas-Murtra, Seoane and Solé

**Claim.** Open-ended evolution is defined by three postulates on the
Kolmogorov complexity of a system's history: it never decreases per step,
it is unbounded, and each step changes as little as possible. Translated to
a statistical ensemble that gains one state per step, these give Zipf's law
as the asymptotic distribution and a mutual information between the
ensemble at a fixed early step and at a late step that goes to zero. The
authors conclude that Shannon information is of little use for
understanding persistence of memory of past states in such systems, offer
an informal argument that algorithmic mutual information can persist, and
add that their result does not invalidate statistical treatments of
information flows within a system.

**Does it apply to predictive information held by a subsystem?** Not
directly (our reading). Their two variables are one system at two distant
times; ours are a subsystem and its environment at adjacent times. Their
entropy grows without bound and one-step transmission stays high; only
long-lag self-information is lost. It does argue against measuring
accumulation by the size of a subsystem's own state, and it pictures what a
tracker of an ever-growing environment would face. The appendices, which
hold the proofs, were not read.

## Item 4. Lindgren, Eriksson and Eriksson 2004

Not reached (see below). A second pass over Lindgren 2015, through a tool's
account, confirms that the 2015 paper defers to the 2004 paper for the
Gray-Scott details and gives no reactions, rates or numbers itself. Alert
A5 stands unchanged.

## Item 5. A thermodynamically consistent Gray-Scott type model

**What the sources report.**

- Mahara et al. 2004 (tool's account): make both reactions reversible with
  a small backward rate, keep the product as a third diffusing variable,
  keep the flow feed. Entropy production (reaction part plus diffusion
  part) is then defined; self-replicating pulses survive at a backward rate
  of 10^-3 and the classical bifurcation structure is lost near 10^-2. The
  feed and the entropy flow are not treated.
- Liang et al. 2022 as described by Hao et al. 2025 and by Laurençot and
  Walker 2025: add the reverse reactions and an explicit reservoir species
  that interconverts with the substrate. The system is then closed, has a
  free energy that only decreases, and ends in a uniform state. The
  classical model is its limit for a large, slowly consumed reservoir;
  classical patterns are transients lasting a time inversely proportional
  to the small reverse rate, during which reservoir is turned into product.
- Falasco, Rao and Esposito 2018: the general open-system framework.
  Elementary reversible reactions with mass action and local detailed
  balance; chemostatted species; chemical potentials from concentrations;
  entropy production as currents times forces; chemical work by the
  chemostats, split into driving work (time-dependent chemostats) and
  nonconservative work (sustained flows); free energy as a relative entropy
  to equilibrium.

**What our working model would need (our reading).**

1. Reverse steps for both reactions, with rate ratios tied to standard
   chemical potentials.
2. The product kept as a field.
3. The feed replaced by exchange with a reservoir species at a stated
   chemical potential; for a time-varying supply, a chemostat whose
   chemical potential is the control.
4. Removal of autocatalyst and product treated the same way, not as an
   unexplained sink.
5. Diagnostics: local entropy production (reaction and diffusion parts) and
   chemical work delivered by the chemostat, integrable over a spot's
   neighbourhood.
6. A check that spots still exist in two dimensions at the chosen reverse
   rates; only one-dimensional pulses and transients have been reported in
   what was read.

**Cost in complexity.** One extra field and one small parameter for
entropy production alone (the Mahara route), which does not define work by
the supply. Two extra fields, or one plus a chemostat, and one or more
small parameters for the full account, with a wide separation of
concentration scales for the numerics to handle. Fluctuations are a further
step not covered by anything read here.

## Item 6. Semantic information by intervention, and the threshold

**Sowinski et al.** A forager with a sensing radius and a smaller
collection radius moves straight at a sensed resource. The intervention
draws the heading, at each detection, uniformly from an arc centred on the
true direction; the arc's half-width is the single scrambling parameter.
Nothing else changes. The information measure is the transfer entropy from
resource position to heading at detection, which for this noise is the
base-2 logarithm of one over the scrambling parameter. Viability is mean
lifetime over 10^4 foragers at each of 200 noise levels. The threshold is
derived: a target first sensed at the sensing radius is still swept up if
the heading error is below the arcsine of the ratio of the two radii, and
the noise has a hard edge, so below a critical noise no target is missed
and only the path lengthens slightly; above it, misses begin. The
threshold depends on the ratio of radii alone (about 3.6 bits for a ratio
of 4, our arithmetic from their formula). The full Kolchinsky-Wolpert
construction was not attempted; sensing is free; back-reaction on the
environment is suppressed by construction.

**Brand et al. (preprint).** A lattice run-and-tumble agent; the
intervention caps the nutrient count it can register; transfer entropy is
estimated from ensembles on a reduced state; viability is the surviving
fraction; semantic information is the least transfer entropy that keeps
viability within 10% of the unaltered value. In the scarcest environment
viability is roughly linear in transfer entropy; the curve becomes S-shaped
as nutrients become abundant.

**Our reading.** The threshold belongs to that sensor and actuator, and its
sharpness to bounded noise and a single acquisition distance. Alert C3 is
narrowed. The method itself (fix the intervention family in advance, change
one channel's fidelity, hold all else fixed, plot persistence against bits)
is the template for the function step and matches K12.

## Item 7. Four leads from the programme owner

**Lee, Flack and Krakauer.** Found. Correct citation: Proc. R. Soc. B 291,
20241606 (2024), "Constructing stability: optimal learning in noisy
ecological niches"; the preprint, arXiv:2209.00476, is titled "Outsourcing
memory through niche construction".

- Derived: for an agent tracking a binary environment whose bias reverses
  at random, optimal memory duration grows as the square root of the
  environment's persistence time, and the error at the optimum falls as
  the inverse square root. The argument balances being wrong for about one
  memory duration after each reversal against the logarithmic gain from
  averaging while the environment is steady. Derived for memory much
  shorter than persistence, checked numerically, said to hold with the
  feedback present.
- Assumed about the organism: a one-parameter exponential filter, a fixed
  noisy sensor, probability-matching behaviour, no cost of memory or
  sensing in the published model, memory already at its optimum when types
  compete, heredity, and a chosen rule by which a good fit changes the
  environment's switching rate.
- The feedback: if stabilisers alone experience the slower environment
  they create, they win and ratchet toward slower environments and longer
  memory. If the slower environment is shared, free-riders displace them
  and memory shortens to the passive optimum. Without feedback memory
  settles at the square-root optimum. The ratchet is argued by invasion
  reasoning, not simulated, and its end point is not analysed.
- Our reading: a close neighbour of self-reinforcement and a new alert
  (A6). It is refinement of a one-bit estimate of a first-order Markov
  environment, so by K02 and K06 it is not growth of reach.

**Czaczkes and colleagues.** Found: Czaczkes, Grüter, Jones and Ratnieks,
Biol. Lett. 7, 521-524 (2011). Abstract read directly; body through a
tool's account. *Lasius niger* foragers with route memory walked about 25%
faster and 30% straighter when trail pheromone was also present, and kept
laying trail; neither source alone gave the effect. "Did better" in the
lead means faster and straighter; accuracy and food intake were not
measured.

**Reinforcement-learning preprint.** Best match: Martin, Mince, Saleh and
Pajak, "Artifacts as memory beyond the agent boundary", arXiv:2604.08756
(9 April 2026), main text read. A visible path lets agents with fewer
value-function parameters match or beat larger agents without it, clearly
for paths placed by the experimenter and at one capacity for a self-laid,
fading path. The lead named no authors, so the match is our judgement; two
other candidates are in `leads.md`.

**Thermodynamics of cellular sensing.** Most plausible match: Govern and
ten Wolde, PNAS 111, 17486-17491 (2014), read in part from its preprint.
Readings of the same receptor taken closer together than about twice its
correlation time are not independent; each stored reading still costs a
readout molecule and fuel; the stated optimum is about one reading per
correlation time. The underlying point is from Berg and Purcell 1977, not
opened. The lead named no authors, so this match is also our judgement.

**Substitute, complement, or too costly to re-read (our synthesis).**

- Substitute: shown for records placed in the environment (Martin et
  al.); thinly for self-laid ones. In Lee et al. a slower environment
  lowers the rate at which information is needed, with nothing stored
  outside.
- Complement: Czaczkes et al., where the external record adds confidence
  to an internal one and is useless alone; Lee et al., where a more
  persistent environment makes a longer internal memory optimal.
- Cost of re-reading: Govern and ten Wolde, where reading a source faster
  than it renews adds cost and no information.
- Not found in what was read: a case in which a self-organised subsystem's
  own trace is shown, by ablation, to substitute for internal state.

## Could not be reached

- Lindgren, Eriksson and Eriksson 2004: publisher link refused by our
  fetch tool, no file at the authors' institution, no other copy found.
- The journal text of Rivoire and Bunin 2026 and the published supplement
  of Bunin and Rivoire 2025 (publisher refused; PubMed Central returned no
  full text for the first). The arXiv abstract page for version 2 of the
  preprint was refused twice by the fetch service's rate limit; version
  dates come from the arXiv API and the PDF stamps.
- arXiv v2 of Bunin and Rivoire (download failed); the published main text
  was read instead.
- Mahara et al. 2004 and the body of Czaczkes et al. 2011 were reached
  only as a tool's account.
- Appendices of Corominas-Murtra et al.; supplements of Lee et al. and
  Martin et al.; Liang et al. 2022; Berg and Purcell 1977.
- Whether Brand et al. has a published version was not checked.

Late in this request the coordinator changed the fetching rule: no
addresses built from identifiers, no retry of a refused fetch. All reading
was complete by then; nothing was fetched afterwards, and none of the items
above was retried. Each is recorded in `leads.md` or in its note.

## Changes to `alerts.md`

A1 corrected and its reading revised; A2 revised; C3 and C4 narrowed; C7
confirmed; new A6 (Lee et al.), C8 (thermodynamic status of the feed) and
C9 (external records). Details are in the L002 section of that file.

## The function step: shown, and not yet shown

"Shown" means reported by the source named, in the system named. The last
column is our reading of what remains.

| Element of the function claim | Already shown | By whom, in what | Not yet shown |
| --- | --- | --- | --- |
| A record of the environment arises without design | Yes, as a state selected by the drive's history | Rivoire and Bunin 2026: multistable inhibition network in reactors, periodic on-off supply | In a self-bounded structure such as a spot; under a stochastic drive |
| The record is specific to the environment | Yes, by Hamming distance and competition | Rivoire and Bunin 2026 | In bits; as memory against predictive information |
| Persistence or spread depends on the record | Yes, for relative spatial takeover | Rivoire and Bunin 2026 | For absolute persistence of a subsystem that can cease to exist |
| | Yes, for survival of spots | Bartlett and Louapre 2022: Gray-Scott spots with designed memory chemistry against a toxin | With a record that is not designed |
| Record removed, supply held fixed | Close: same events in a different order | Rivoire and Bunin 2026 | With the competitor matched on its own stability and productivity |
| | Partly: record replaced by a constant | Bartlett and Louapre 2022 (our reading of their pre-emptive arm) | With cost (response made) held fixed |
| Record removed, cost held fixed | No | (the record is free in both models) | A model in which holding a record costs, and an ablation at fixed cost (K12) |
| Persistence against information, as a curve | Yes, for designed agents with a built sensor | Sowinski et al. 2023; Brand et al. 2024 (preprint) | For a self-organised subsystem, where the channel must first be identified |
| The record is about the future, not only the past | No: tests repeat or closely vary the training drive | Rivoire and Bunin 2026 | Retention separated from forecast, with tunable predictability |
| | Timing of response is anticipatory by design | Bartlett and Louapre 2022 | Anticipation that is not wired in |
| The record enables capture of free energy | No | Bunin and Rivoire 2025 say selection is not competition for supply; Bartlett and Louapre's record concerns a hazard | Supply converted and work delivered, measured with and without the record |
| Free energy, work, entropy production accounted | Only for patterns without any record | Mahara et al. 2004; Falasco et al. 2018; Hao et al. 2025 | A consistent model of spots under a varying supply, with a record |
| An analytical bound of production by bits | Yes, for sensor-less replicators | Piñero et al. 2026 (L001 note; not re-read in L002) | With thermodynamic cost; with memory beyond one step |
| The subsystem holds the record itself | Reactor state; diffusing field around spots | Rivoire and Bunin 2026; Bartlett and Louapre 2022 | A per-subsystem analysis with a subsystem rule fixed in advance (Q0.1) |
| Holding the record leads to holding more | Only as a ratchet argued for designed agents with private returns | Lee, Flack and Krakauer 2024 | Any demonstration without a designed agent; any analysis of where the ratchet ends |
