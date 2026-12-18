# Prior-art alerts

Prior work that pre-empts, contradicts or constrains something the
programme plans. Newest request first. Each entry separates what the source
reports from our reading and names what it bears on. Nothing here changes
the programme; that happens only through `log/decisions.md`.

## From L003 (2026-12-17)

Request L003 read Still's papers on the thermodynamics of prediction and
memory in full, with the work that extends them. Details and equation
numbers are in the notes named below and in
`requests/L003-still-results/report.md`. Numbering continues from L001.

### Summary

- Nothing found pre-empts a planned iteration.
- One work touches the framing of the root question (A6).
- Five points constrain how Still's results may be used (C8 to C12). Two
  of them concern entries in `log/known-results.md` (K04, K11, K12) and
  are for assessment to decide.

### Works that touch the framing

**A6. A principle for the emergence of predictive observers has been
proposed by Still's group.** Daimer D., Still S., "Physical observers and
quantum reconstructions", arXiv:2506.01561 (preprint, v2 June 2025; no
journal version found). https://arxiv.org/abs/2506.01561 . Main text read
in full. Note: `notes/daimer2025-observers.md`.

- Source reports: a proposal, called a working hypothesis, that
  information-processing strategies emerge in physical observers so that
  strategy-dependent bounds come as close as possible to fundamental
  limits. Applied to dissipation it selects the most predictive record
  for a given amount stored. The authors note that keeping no record
  satisfies it equally. There is no model or dynamics.
- Bears on: the root's framing; acquisition; Q4.2.
- Our reading: a precedent to cite if the programme states a principle of
  its own. It pre-empts no planned result. Its acknowledged tie between
  predicting and doing nothing is the gap the programme's function part
  has to close.

### Points that constrain an assumption or a method

**C8. At one temperature, information cannot return more than it costs.**
Still 2020 (https://doi.org/10.1103/PhysRevLett.124.050601 , full text
read) bounds a cycle's dissipation below by kT times the stored
information that is irrelevant to work extraction, so the best case is
break-even. Net work needs the memory to be formed at a lower temperature
than the one at which work is extracted. Still and Daimer 2022
(https://doi.org/10.1088/1367-2630/ac6b30 , main text read) find that
with partial observation the single-temperature optimum is to store
nothing. Leighton, Ehrich and Sivak 2024
(https://doi.org/10.1103/PhysRevX.14.041038 , read in part) prove the
steady-state counterpart for an autonomous pair of subsystems. Saha et
al. 2023 (https://doi.org/10.1103/PhysRevLett.131.057101 , main text of
the preprint read) is the one experiment found. Notes:
`still2020-memory.md`, `still2022-szilard.md`,
`leighton2024-information-arbitrage.md`,
`saha2023-nonequilibrium-bath.md`. Bears on: Q1.2, Q1.4, P05, K05, K06,
K11, and alert C2, which this extends. Our reading: a "saving" from
prediction is a smaller loss out of a supply that something else
provides. Any claim that a subsystem gains by predicting needs a second
source of fluctuations, out of equilibrium with the first, to be
identified in the model.

**C9. The Still amount is the whole difference only when relaxation
losses are recovered.** Still et al. 2012
(https://doi.org/10.1103/PhysRevLett.109.120604 , full text of the
preprint read) give an equality for the work step and, for the whole
protocol, a further non-negative relaxation term. Quenneville and Sivak
2018 (https://doi.org/10.3390/e20090707 , read in large part) report that
the Still term is between 1/(1 + k_env/k_sys) and all of the total. The
July manuscript's cycle removes the relaxation term with a controlled
recovery protocol. Without recovery, and with the manuscript's own
Section 6.2 parameters, the predictive and nuisance slots differ by
1.192 kT of absorbed work per update, against a Still amount of 0.379 kT
(our calculation). Notes: `still2012-prediction.md`,
`quenneville2018-nostalgia-dissipation.md`. Bears on: K05, K12, and the
function step planned after I001, which uses K12 as its template. Our
reading: for a free-running subsystem the pre-registered prediction
should be stated for total work absorbed, with the Still amount as the
part fixed by information alone.

**C10. Still's equality assumes the environment is not affected by the
subsystem.** The 2012 paper states the assumption. Ehrich and Sivak 2023
(https://doi.org/10.3389/fphy.2023.1108357 , Sections I, V and VI A
read) report that with feedback from the subsystem to its environment the
information flow that plays the part of nostalgia has no fixed sign.
Crooks and Still 2019 (https://doi.org/10.1209/0295-5075/125/40005 , full
text of the preprint read) give the accounting that replaces it. For
signals with memory longer than one step the sign is also not guaranteed
(our reading; K01 covers the Markov case). Notes:
`ehrich2023-autonomous-flows.md`, `crooks2019-local-second-laws.md`.
Bears on: K04, whose conditions column omits this; I001, where spots
deplete the feed they respond to; the programme's position that a trace
left in the environment is a record. Our reading: m - q should not be
read as a dissipation for a subsystem that alters its own supply.

**C11. Compression is derived only as the minimiser of a bound.** Still
2020 and Still and Daimer 2022 show that the memory map minimising the
lower bound on dissipation solves the Information Bottleneck with the
temperature ratio as trade-off. That the map is so chosen is put in by
hand, and at equal temperatures the minimum is shared with storing
nothing. The optimal curve of relevant against stored information is
concave, so at a fixed temperature ratio the best memory is finite.
Bears on: Q4.2, Q1.3, Q3.1 (a derived case of the concavity premise; see
alert C3) and K06. Our reading: the programme can cite
this for the form of the trade-off and the price of a stored nat. It
cannot cite it for why a self-organised subsystem would hold a compact
predictive record, or for extent covered per bit.

**C12. Free-running relaxation cannot follow a changing input.**
Stopnitzky, Still, Ouldridge and Altenberg 2019
(https://doi.org/10.1103/PhysRevE.99.042115 , main text of the preprint
read; L001 had the abstract) show that dynamics obeying detailed balance
with one bath have only positive eigenvalues and so cannot track even a
period-2 input, and that an applied protocol removes the limit. The
authors say efficient extractors would need active driving and a
higher-level control structure. Note: `stopnitzky2019-free-running.md`.
Bears on: K11 and K13 (the external clock), Q1.2, and alert C2, which
this makes specific. Our reading: the limit is for passive relaxation. A
subsystem kept out of equilibrium by a second source could have
oscillatory internal dynamics, and would pay for them. Whether the
working model's subsystems do is worth measuring before a function claim
is made.

### What was searched

Works by Still and co-authors were collected from a Crossref author
search and web searches; the arXiv author listing could not be retrieved.
Work citing the 2012 and 2020 papers was sought by web search under:
nostalgia and non-predictive information with dissipation; experimental
tests; partially observable information engines; learning rate; finite
models; free-running and autonomous information engines. The citation
index was not available, so the forward step was by keyword only. No
experimental test of the 2012 equality was found by these searches.

## From L001 (2026-12-17)

### Summary

- No work was found that answers the root question as a whole, or that
  demonstrates self-reinforcement in a system with no designed agent.
- No work was found that measures what I001 measures (memory or predictive
  information that reaction-diffusion spots hold about a time-varying feed,
  and the information in the depletion they leave). The searches behind
  this statement are listed at the end.
- Five works pre-empt part of the framing or part of the planned work
  (A1 to A5). Seven points from the literature constrain an assumption or a
  planned method (C1 to C7).

### Works that pre-empt part of the plan

**A1. Adaptation without design in a driven reaction-diffusion system.**
Rivoire O., Bunin G., "Learning to outgrow the competition:
reaction-diffusion systems that adapt to time-dependent environments",
arXiv:2512.01007 (preprint; v1 November 2025, v2 August 2026).
https://arxiv.org/abs/2512.01007 . Read in full. Note:
`notes/rivoire2025-rd-adaptation.md`.

- Source reports: a multistable chemical network on a chain of diffusively
  coupled reactors, driven by a repeating sequence of reactant influxes,
  reaches states that out-expand states trained on other sequences. The
  effect is specific to the sequence, improves with repeated exposure,
  carries over to related sequences, appears in a single reactor before any
  competition, and is helped by spatial coupling. The authors state that
  nothing in the model is designed for learning or replication. The
  companion paper (Bunin and Rivoire 2025, PNAS,
  https://doi.org/10.1073/pnas.2425753122 , not read in full) states that
  the model is not open-ended.
- Bears on: the function step planned after I001; the programme's standing
  for function ("open for self-organised subsystems"); Q2.1, Q2.2, Q4.2.
- Our reading: this already shows, for a self-organised system and with a
  protocol fixed in advance, that spatial persistence under an environment
  depends on the record of that environment a state carries. It does not
  measure information, does not ablate the record while holding supply and
  cost fixed, does not measure free energy capture, and uses a binary
  reduction of a multistable network, not localised spots.

**A2. Gray-Scott spots whose survival depends on a memory of their
environment.** Bartlett S., Louapre D., "Provenance of life: Chemical
autonomous agents surviving through associative learning", Phys. Rev. E
106, 034401 (2022). https://doi.org/10.1103/PhysRevE.106.034401 . Read in
full through a tool's account of the arXiv version. Note:
`notes/bartlett2022-associative-spots.md`.

- Source reports: spots given a hand-designed chemistry with short- and
  long-term memory species survive a recurring toxin by producing antidote
  on a warning stimulus only while the stimulus-toxin association is held
  in memory. Spots with no defence, a reactive defence or an unconditional
  pre-emptive defence die. No information measure is computed. The authors
  say the network is designed.
- Bears on: I001 (same model family, time-varying environment, memory) and
  the function step (persistence depends on the record).
- Our reading: prior art for existence of function in spots with designed
  chemistry. It leaves I001's measurements undone and does not meet the
  self-organisation standard, since the memory is put in.

**A3. An analytical curve of production against bits, without sensors.**
Piñero J., Sowinski D. R., Ghoshal G., Frank A., Kolchinsky A.,
"Information bounds production in replicator systems", Communications
Physics (2026). https://doi.org/10.1038/s42005-026-02527-5 . Read in full
through a tool's account of arXiv v3. Note:
`notes/pinero2026-information-production.md`.

- Source reports: for replicators in a flow reactor under a fluctuating
  environment, the bound on average production rises in proportion to the
  mutual information between the winner in the next environment and the
  chemical trace of the previous one. The trace helps only for positively
  correlated environments. Thermodynamic cost is not treated; memory is one
  step and reset each cycle.
- Bears on: Q1.1 (this is a derived P*(I) for one physical setting), Q1.2,
  Q2.1, P05, P06. The programme cites it under Q1.4 only.
- Our reading: it is closer to the programme's function claim than its
  current placement suggests, and it is silent on accumulation.

**A4. The root question argued verbally.** Ueltzhöffer K., "On the
thermodynamics of prediction under dissipative adaptation",
arXiv:2009.04006 (2020, preprint; no journal version found).
https://arxiv.org/abs/2009.04006 . Read in full through a tool's account.
Note: `notes/ueltzhoffer2020-prediction-dissipative.md`.

- Source reports: a qualitative argument that dissipative structures whose
  harvest barely exceeds their maintenance cost are driven to be
  predictive, with a hierarchy of structures sharpening the pressure. No
  model, bound or simulation.
- Bears on: the root's framing; P05; Q3.1.
- Our reading: the framing has a precedent that should be cited. No
  planned result is pre-empted. Its argument runs through efficiency, which
  the programme explicitly does not claim.

**A5. Information already measured in Gray-Scott spots, as a different
quantity.** Lindgren K., "An information-theoretic perspective on
coarse-graining, including the transition from micro to macro", Entropy
17, 3332 (2015). https://doi.org/10.3390/e17053332 . Read in full through
a tool's account. Note: `notes/lindgren2015-coarse-graining.md`. The
earlier paper it builds on (Lindgren, Eriksson and Eriksson 2004) was not
read.

- Source reports: a position- and scale-resolved information density of a
  chemical pattern relative to equilibrium, whose flow to the finest scale
  equals entropy production, illustrated on self-replicating spots under a
  constant supply.
- Bears on: I001's terminology and `lib/`.
- Our reading: I001 should say plainly that it measures information about
  the supply, which this does not.

### Points that constrain an assumption or a method

**C1. The sign of the relation between holding a record of the drive and
taking energy from it is not agreed.** Gold and England 2019 (preprint,
https://arxiv.org/abs/1911.07216 , abstract and introduction read) report
drive-specific states that absorb less work; Kachman, Owen and England 2017
(https://doi.org/10.1103/PhysRevLett.119.038001 , abstract read) report
resonant states that absorb more; Horowitz and England 2017
(https://doi.org/10.1073/pnas.1700617114 , abstract read) report extremes
of forcing; Baiesi and Maes 2018
(https://doi.org/10.1088/2399-6528/aab654 , abstract read) give examples
where performance falls as dissipation rises. Bears on: Q1.1, Q2.1, and the
root's "use it to capture free energy". Our reading: acquisition results
cannot be assumed to point toward capture.

**C2. Free-running devices are limited in extracting work from
correlations.** Stopnitzky et al. 2019
(https://doi.org/10.1103/PhysRevE.99.042115 , abstract read) report that
requiring time-continuous dynamics without an external protocol sharply
lowers the efficiency of engines that exploit temporal correlations.
Leighton, Ehrich and Sivak 2024
(https://doi.org/10.1103/PhysRevX.14.041038 , abstract read) report that an
information engine returns more than it costs only with access to distinct
sources of fluctuation. Bears on: Q1.2 ("when the correlation supplies the
work") and Q1.4. Our reading: a self-organised subsystem is a free-running
device, so these limits apply to it; the positive results found are all of
the "information points to fuel" kind.

**C3. Measured viability curves are threshold-shaped.** Sowinski et al.
2023 (https://doi.org/10.1103/PRXLife.1.023003 , read through a tool's
account) and Brand et al. 2024 (preprint, https://arxiv.org/abs/2402.18465
, read in part) report a plateau of viability with a sharp fall below a
critical information level; Kolchinsky and Wolpert 2018 note that the
viability value of information can be negative. Bears on: Q3.1's premise
that the best payoff is concave in the information budget. Our reading:
not a contradiction, because the premise concerns an optimum over mixed
strategies and these are single intervention families, but the difference
should be resolved before Q3.1 is used in a derivation.

**C4. A formal treatment of open-ended evolution questions Shannon
information as the quantity that grows.** Corominas-Murtra, Seoane and Solé
2018 (https://doi.org/10.1098/rsif.2018.0395 , abstract read) conclude that
statistical information is not conserved through an open-ended process and
that standard information theory may be unsuitable for tracking its growth.
Bears on: the programme's definition of sustained accumulation and Q4. Our
reading: needs a full read before anything is concluded from it. Two of its
authors wrote works the programme already cites.

**C5. The semantic information framework proposes choosing the partition
to maximise the measure.** Kolchinsky and Wolpert 2018, Section VI
(https://doi.org/10.1098/rsfs.2018.0041 , read through a tool's account).
Bears on: Q0.1, which requires the subsystem rule to be fixed in advance.
Our reading: the programme's rule is stricter than the framework it
borrows from, and should say so.

**C6. "Functional information" is used in two senses.** Kolchinsky and
Wolpert 2018 note that their semantic information has been called
functional information by others; Piñero et al. 2026 use the term for
correlations needed for function. Hazen et al. 2007
(https://doi.org/10.1073/pnas.0701744104 , could not be opened in this
pass) define it by the rarity of configurations reaching a level of
function. Bears on: P06. Our reading: no stated relation between the two
quantities was found, and P06 needs its terms fixed before testing.

**C7. The nearest physics-alone models saturate.** Bunin and Rivoire 2025
state that adaptation stops once a finite state space is explored; in
Piñero et al. 2026 the usable information is bounded by the entropy of a
fixed environment and the memory is reset each cycle. Bears on: Q3 and the
definition of sustained accumulation. Our reading: this supports the
programme's view that self-reinforcement is the open problem, and gives
two concrete baselines in which it is known not to occur.

### What was searched to establish the gaps

For the root and for I001, web searches and arXiv look-ups were run in
these vocabularies, each with several phrasings: Gray-Scott or
reaction-diffusion spots with mutual, predictive, semantic or transfer
information; Gray-Scott under time-varying, periodic or fluctuating feed;
memory, hysteresis, learning, anticipation and reservoir computing in
reaction-diffusion media; semantic information and viability applied to
chemical, protocell, active-matter and chemotaxis models; dissipative
adaptation, physical learning, memory formation in matter, novelty
detection; precarious and individuated dissipative structures, autopoiesis,
minimal agency, metabolism-based behaviour; autonomous information engines
and emergent Maxwell demons; natural induction; open-ended evolution
theory; stigmergy, trails, environmental memory, niche construction;
thermodynamically consistent and reversible reaction-diffusion models;
functional information against semantic information. The citation graph
was followed backward through reference lists of the works read and
forward only by keyword search, because the citation index used by our
tools was not available. Absence of a result here means it was not found
by these searches, not that it does not exist.
