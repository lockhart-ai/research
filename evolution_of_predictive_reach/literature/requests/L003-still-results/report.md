---
id: L003
date: 2026-12-17
type: specific question
status: reported
---

> Numbering note added at merge: the alert entries this report calls A6 and C8 to C12 are A7 and C10 to C14 in `literature/alerts.md`.

# Report on L003: Still's results, and an index of the reference guide

Conventions. A statement attached to a citation is what that source
reports. Paragraphs or bullets headed **Our reading** are ours. "(not read
in full)" after a citation means that less than the main text was read;
the table in "What was read" says how much. Every paper was read in its
arXiv version, so no printed journal text was compared. Preprints are
labelled.

## Summary

Still's line of work establishes one equality and a family of bounds. The
equality says that when an exogenous signal does work on a system in a
heat bath, the part of that work lost in the work step equals the
information the system holds about the present signal value minus what it
holds about the next one
([Still et al. 2012](https://doi.org/10.1103/PhysRevLett.109.120604)).
The bounds say that an engine which stores observations and uses them
dissipates, per cycle, at least kT times the stored information that is
irrelevant to work extraction, and at two temperatures at least
k(T I_mem - T' I_rel)
([Still 2020](https://doi.org/10.1103/PhysRevLett.124.050601)). Neither
result gives a reason for a memory to exist, and at a single temperature
none of them allows a net gain. The programme's known results K04, K05,
K06, K11 and K12 are accurate against the papers, with conditions missing
from three of them.

## Part A

### 1. What each paper establishes

The full statements, with equation numbers, are in the notes. In brief:

| Work | Result | Kind | Over what | Rests on |
| --- | --- | --- | --- | --- |
| [Still et al. 2012](https://doi.org/10.1103/PhysRevLett.109.120604) | beta W_diss(work step) = I[s_t; x_t] - I[s_t; x_{t+1}] | equality | one work step, averaged over system and signal | discrete alternating work and relaxation steps; fixed Markov kernel; any signal; no feedback to the signal; dissipation defined as work minus change in free energy conditional on the signal |
| same | beta W_diss(total) = summed nostalgia minus the free-energy change in relaxation steps | equality | whole protocol | as above |
| same | summed nostalgia <= beta W_diss <= beta W_excess; heat released >= erased entropy plus summed nostalgia | bounds | whole protocol | as above, plus relaxation toward equilibrium and an equilibrium start |
| [Still 2020](https://doi.org/10.1103/PhysRevLett.124.050601) | heat to form memory >= kT I[M; X]; heat absorbed in extraction <= kT' I[M; Y]; cycle dissipation >= k(T I_mem - T' I_rel), which at T' = T is kT I_irrel | bounds | memory step; extraction step; one closed cycle | cyclic engine with applied protocols; memory map depends on observables only; system re-prepared and uncorrelated with memory each cycle; marginals unchanged; relevant variable fixed by the extraction device |
| same | the cycle bound is reached by a given Szilárd-Carnot cycle; efficiency 1 - T I_mem / (T' I_rel) | equality for that cycle | one cycle | quasi-static operation |
| same | minimising the cycle bound over memory maps is the Information Bottleneck with trade-off T'/T | equivalence of two optimisation problems | fixed statistics and temperatures | the bound is taken as the objective |
| [Still and Daimer 2022](https://doi.org/10.1088/1367-2630/ac6b30) | net work of the protocol is k(T' I_rel - T I_mem); optimal memories are probabilistic; number of states rises with T'/T through jumps; at T' = T the optimum stores nothing | equality for the quasi-static protocol; numerical optimum | one cycle | Still 2020's engine class, tilted-divider box |
| [Still 2009](https://doi.org/10.1209/0295-5075/85/28005) | optimal action policy and model for a learner maximising predictive power less complexity; policy balances control and exploration | solution of a postulated optimisation | one decision epoch | objective assumed; no thermodynamics |
| [Stopnitzky et al. 2019](https://doi.org/10.1103/PhysRevE.99.042115) | free-running two-state device extracts under 4% of what an unconstrained design does from a period-2 input; with an applied protocol all of it | numerical finding; construction | steady cycle | relaxation obeys detailed balance with one bath |
| [Ehrich, Still and Sivak 2023](https://doi.org/10.1103/PhysRevResearch.5.023080) | work to run a physical controller >= kT times the drop in its conditional entropy; over a run, >= the non-predictive information it keeps, less the gain in precision | bounds, reached by a given protocol | controller update; whole run | alternating updates by timescale separation; pre-set external schedule |
| [Crooks and Still 2019](https://doi.org/10.1209/0295-5075/125/40005) | marginal and conditional entropy production of one part of a coupled pair are each non-negative and at most the total | bounds | any trajectory segment | bipartite discrete-time Markov dynamics, feedback allowed |
| Daimer and Still 2023, preprints ([arXiv:2309.10476](https://arxiv.org/abs/2309.10476); [arXiv:2309.10580](https://arxiv.org/abs/2309.10580), not read in full) | closed-form optimal memories and break-even temperature ratios for an engine where a fraction of observations are informative | analytic optimum | one cycle | Still 2020's engine class |
| Daimer and Still 2025, preprint ([arXiv:2506.01561](https://arxiv.org/abs/2506.01561)) | a proposed principle: observers' strategies emerge so that strategy-dependent bounds approach fundamental limits | postulate | | none derived |

### 2. Which results need an external experimenter

**Free-running.** The 2012 results need no experimenter. The system
evolves under its own fixed dynamics and the "protocol" is the
environment's signal. In continuous time and at steady state the same
bound has been restated for a sensor coupled to an independently evolving
signal: the sensor's entropy production is at least the rate of nostalgia,
which there equals the learning rate
([Ehrich and Sivak 2023](https://doi.org/10.3389/fphy.2023.1108357), not
read in full). The second laws of Crooks and Still 2019 hold for
co-evolving subsystems with feedback.

**Externally driven.** Everything in Still 2020, Still and Daimer 2022 and
the two 2023 preprints is a clocked cycle of applied protocols: one on the
memory that depends on the observation, one on the system that depends on
the memory, a preparation step and the temperature changes. The bounds
would hold for any mechanism; reaching them needs quasi-static control.
Ehrich, Still and Sivak 2023 make the controller physical and remove
measurement and decision from the experimenter, but keep an external
schedule.

**How the limits on free-running devices bear (alert C2).** Still is a
co-author of the first of the two works behind C2. It reports that a
device left to relax with detailed balance cannot follow even a period-2
input, because that needs negative eigenvalues, and its authors say that
efficient extractors would have to become actively driven, with a
higher-level control structure
([Stopnitzky et al. 2019](https://doi.org/10.1103/PhysRevE.99.042115)).
The second gives the steady-state bound for an autonomous pair: output
power is at most k(T_X - T_Y) times the information flow between the
parts ([Leighton et al. 2024](https://doi.org/10.1103/PhysRevX.14.041038),
not read in full).

**Our reading.** The cost side of Still's results (the 2012 equality)
carries over to a free-running subsystem as long as the subsystem does
not affect its environment. The benefit side (work per relevant nat) does
not carry over: it is a bound that passive relaxation does not approach.
A free-running system gains from information only across two sources of
fluctuation, which is the autonomous form of Still's two-temperature
condition. In one respect the 2012 accounting is not observer-free: its
dissipation is defined relative to someone who knows the signal value.

### 3. Does compression follow from thermodynamics?

In one precise sense, yes, and in the sense the programme needs, no.

Derived: for an engine in Still 2020's class, the lower bound on
dissipation per cycle depends on the memory map only through
T I[M; X] - T' I[M; Y]. The map that minimises this bound is therefore the
solution of the Information Bottleneck with trade-off T'/T, and the
minimisers have been computed for two model engines
([Still 2020](https://doi.org/10.1103/PhysRevLett.124.050601);
[Still and Daimer 2022](https://doi.org/10.1088/1367-2630/ac6b30)). For
the 2012 setting the corresponding statement is verbal: at a given
memory, dissipation is least when predictive information is greatest.

Assumed, not derived: that the map is chosen to minimise the bound. Still
and co-authors present this as the choice a designer or an algorithm
makes, and in 2025 as a proposed principle with the status of a working
hypothesis (Daimer and Still 2025, preprint). Also assumed: that the
bound can be reached for every map, that storing a nat costs kT and
nothing else, and that the relevant variable is fixed beforehand by the
extraction device.

Two further points from the sources. At equal temperatures the minimum is
degenerate: storing nothing does as well as storing only relevant
information, and where the observable is only partly informative, storing
nothing is the optimum (Still and Daimer 2022; Daimer and Still 2023).
And the optimal curve of relevant against stored information is concave
with slope T/T', so returns to memory diminish.

**Our reading for leaf 4.2 and leaf 1.3.** Thermodynamics supplies the
objective's form and its exchange rate between stored and relevant nats.
It gives a reason to drop irrelevant information from a memory that
exists. It does not supply a reason to have the memory, a mechanism that
finds the optimum, or any statement about covering more of an environment
per bit. For leaf 1.3 the cost of predictive capacity in this line of
work is a lower bound of kT per stored nat per cycle, plus kT per
irrelevant nat that cannot be recovered; costs of states, read-out and
control are outside it.

### 4. A learner whose actions change its environment

Only Still 2009 treats one, and it has no thermodynamics. It assumes the
learner maximises predictive power less the coding cost of its model and
policy, and finds that the best policy mixes actions that make the future
match the model with actions that make it informative.

The thermodynamic papers avoid the case. The 2012 paper excludes
feedback. The engine papers let the agent act, but the system is
re-prepared identically each cycle. Two co-authored papers give
accounting that includes feedback: the marginal and conditional second
laws (Crooks and Still 2019), and the minimum work to run a controller
whose actions do change the controlled system's future (Ehrich, Still
and Sivak 2023). The review by Ehrich and Sivak (not read in full) states
that with feedback the sign of the information flow, and so of the
nostalgia rate, is no longer fixed.

**Our reading.** No result found derives the 2009 objective from a
physical bound, and no result gives the thermodynamic value of
exploration. For a subsystem that depletes or shapes its supply, the
2012 equality cannot be applied to the subsystem alone.

### 5. What is left open for the root question

**Spontaneous formation.** Nothing in this line of work forms an
observer. Memory, the relevant variable and the extraction device are
given. The one statement about emergence is the 2025 postulate, and its
authors note that it does not separate predicting from doing nothing.

**Use of the saving.** The 2012 model has no work output; at steady state
all work absorbed is dissipated
([Quenneville and Sivak 2018](https://doi.org/10.3390/e20090707)). The
engine papers include extraction, and show that at one temperature the
best case is break-even. Net gain requires that the memory be made
against weaker fluctuations than those the work is drawn from. An
experiment co-authored by Still, with a nonequilibrium bath, stores power
equal to 48.5% of the estimated minimum control cost, and its model
predicts a surplus at stronger forcing
([Saha et al. 2023](https://doi.org/10.1103/PhysRevLett.131.057101)).
Who or what retains a surplus is not addressed anywhere.

**Growth of capacity.** At a fixed temperature ratio the optimal memory
is finite and returns diminish. More capacity becomes worthwhile only if
the value of a relevant nat rises relative to the cost of a stored one,
or the environment offers more relevant information. No paper in the set
has memory that carries over between cycles, a store of earlier gains, or
capacity that is built.

**Our reading.** These three gaps are the programme's acquisition,
function and self-reinforcement parts. Still's results bound what each
could cost or return once the structure exists.

### 6. Check of `log/known-results.md`

The manuscript's Sections 2, 3, 6, 7 and 8 were read for this. Nothing in
`log/` was edited.

| Entry | Verdict | What the papers state, and what is missing |
| --- | --- | --- |
| K04 | Accurate. Conditions incomplete. | The work-step equality and the full-protocol lower bound are as in the 2012 paper. Missing from the conditions: no feedback from system to signal (the paper states it); dissipation means work minus the change in free energy conditional on the signal, not heat; the full-protocol statement is an equality with a relaxation term, from which the bound follows; values are sums over time that become m - q per update only when stationary. Non-negativity of m - q is K01's Markov assumption, not something the 2012 paper proves for general signals. |
| K05 | Accurate as a corollary. | It follows from the 2012 equalities when the relaxation loss is held fixed, as K05 says. "At fixed protocol" is loose: q can change at fixed m only if the kernel or the signal statistics change. The recoverability caveat is the manuscript's own; Still 2020 strengthens it (at one temperature a cycle cannot return more than its memory costs). |
| K06 | Accurate. Wording loose; later papers add to it. | It is the change in the Still term that vanishes along a fully predictive path; the term itself stays at its value. Still 2020 agrees: an added relevant nat costs at least kT and returns at most kT', so there is no direct gain at T' = T and a gain of k(T' - T) otherwise. Still and Daimer 2022 add that at fixed T'/T the best memory is finite. |
| K11 | Accurate against the manuscript; the work step is a correct instance of the 2012 equality. One condition missing. | We recomputed the Section 6.2 table (memory 0.4946, predictive information 0.3792, quench work 0.1325 and 1.3250, ideal net costs 0.1154 and 0.4946 kT) and it reproduces. The conditions should add that every slot is given a fixed external work account equal to the nuisance cycle cost. That account is the free-energy source; the Still saving is the unspent part of it. The reversible net cost per slot has the form of Still 2020's single-temperature bound, so each slot is a net consumer, as the manuscript says. |
| K12 | Accurate for the manuscript's cycle. Needs one condition. | The work account changes by the Still amount because the cycle recovers the post-quench free energy with a controlled protocol. With free relaxation that free energy is lost too, and it differs between the two slots: the quench work differs by 1.192 kT per update against a Still amount of 0.379 kT, about 3.1 times (our calculation from the manuscript's parameters). As a template for a function test in a free-running system, K12 should predict the change in total absorbed work, of which the Still amount is the part fixed by information. |

**Do later papers contradict any entry?** No. They extend K04 to engines
with a separate relevant variable and two temperatures, sharpen K05 and
K06 as described, and through Stopnitzky et al. 2019 give a reason why
the external clock noted in K11 and K13 is hard to remove.

**Our reading on one further point.** By Still's single-temperature
criterion the manuscript's predictive slot dissipates less than a
nuisance slot and more than no slot at all. The realisation starts from
slots that already exist and are already paid for. That is consistent
with K13 (seeding not shown) and it locates the gap exactly: the Still
gradient acts on what an existing memory holds, not on whether a memory
forms.

### Tests, extensions and criticisms by others

The 2012 equality has been confirmed in other frameworks and has not been
tested by experiment, as far as our searches found. It is recovered as a
special case of a top-down bound on finite-memory devices
([Garner 2021](https://doi.org/10.1063/5.0044741), not read in full), and
restated in continuous time as an information-flow bound
(Ehrich and Sivak 2023, not read in full).

Its tightness has limits. In two-state models the nostalgia is between
1/(1 + k_env/k_sys) and all of the total dissipation, reaching all only
when the system relaxes much faster than the signal changes
(Quenneville and Sivak 2018). A separate analysis notes that no guarantee
of tightness had been given for the continuous-time rate
(Marzen and Crutchfield 2017, preprint,
[arXiv:1707.03962](https://arxiv.org/abs/1707.03962), not read in full;
a journal version appeared in 2020 and was not opened).

The nearest criticism is aimed at the learning rate, which equals the
nostalgia rate at steady state: it can behave differently from the mutual
information a sensor holds, so maximising it can give a poor sensor, and
its authors question it as a measure of sensing
([Brittain et al. 2017](https://doi.org/10.1088/1742-5468/aa71d4), not
read in full). No paper was found that disputes the 2012 derivation or
the 2020 bounds.

On the benefit side, the two-source condition for net gain has an
autonomous proof (Leighton et al. 2024, not read in full) and one
experiment (Saha et al. 2023). The free-running limit is from Still's own
group (Stopnitzky et al. 2019). One preprint uses the 2012 result as a
premise for an argument about dissipative structures (L001 alert A4).

The forward citation step was done by keyword search only, because the
citation index was not available to our tools. A paper that tests or
disputes these results without using their vocabulary would have been
missed.

## Part B

`literature/bibliography.md` indexes all 101 external works in the guide,
one row each, with the guide's key, reference and DOI, its tag, short
paraphrases of its "use" and "check" lines, the part of the root each
page bears on, and where the work already appears in this folder.
`literature/project-history.md` lists the guide's eighteen project
entries with what the guide says of each.

- Of the 101 works, the L001 map cites 14 (13 with links, and Still et
  al. 2012 by name). The other 87 are new to the literature folder; three
  of them were in L001's `leads.md`.
- Seven of the 101 now have notes (three from L001, four from L003).
- The L001 map links 88 works that the guide lacks. They are listed in
  the bibliography. The map and the guide each hold 101 works and share
  14, so they are close to disjoint: the guide is strong on information
  thermodynamics, information value, selection and the wider
  implications; the map is strong on memory in matter,
  reaction-diffusion systems, records in the environment and identifying
  subsystems.
- Nothing in the guide's citation details looked wrong. All 92 DOIs it
  prints resolve to the works named. Crossref records a correction for
  three (`owen2019`, `marzen2016`, `price1970`), not opened. Three
  entries are identifications the guide itself marks as inferred
  (`vermeij2019`, `tottori2025`, `chen2026`). Nine have no DOI.
- Project entries: the guide lists p01 to p17 and a p18 attached to the
  current plan. The brief describes them as "p01 to p17 and the charter".
  p01 and p18 carry the same title. Which is the charter needs the
  owner's word.
- The "bears on" column is our sorting by guide page, not a reading of
  each work. The question tree is not in the repository, so leaf numbers
  were used only as `map.md`, `alerts.md` and the brief already use them.

## What was read

| Work | Version read | How much |
| --- | --- | --- |
| Still et al. 2012 | arXiv:1203.3271v3 | full text |
| Still 2020 | arXiv:1705.00612v3 | full text |
| Still and Daimer 2022 | arXiv:2103.15803v4 | full main text, Appendices A and B |
| Still 2009 | arXiv:0709.1948v2 | full text |
| Stopnitzky et al. 2019 | arXiv:1808.06908v1 | full main text; v1 only |
| Crooks and Still 2019 | arXiv:1611.04628v2 | full text |
| Ehrich, Still and Sivak 2023 | arXiv:2206.10793v2 | Sections I, II, III A to D, IV, V |
| Saha et al. 2023 | arXiv:2208.00288v1 | full main text; a correction to the journal version exists and was not opened |
| Daimer and Still 2023a | arXiv:2309.10476v3 | main text |
| Daimer and Still 2023b | arXiv:2309.10580v2 | abstract, introduction, conclusion |
| Daimer and Still 2025 | arXiv:2506.01561v2 | full main text |
| Quenneville and Sivak 2018 | arXiv:1807.00116v1 | Sections 1 to 3, start of discussion |
| Ehrich and Sivak 2023 | arXiv:2209.10644v2 | Sections I, V, VI A |
| Leighton et al. 2024 | arXiv:2308.06325v2 | abstract, introduction, Section III A, discussion |
| Garner 2021 | arXiv:1912.03217v3 | abstract, introduction, Section IV A |
| Brittain et al. 2017 | arXiv:1702.06041v2 | abstract, introduction, passages on nostalgia |
| Marzen and Crutchfield 2017 | arXiv:1707.03962v1 | abstract, passages on the non-predictive rate |
| Still 2014 (Entropy 16, 968) | publisher page, through a fetch tool's account | about the first two thirds; not used for any claim above |
| July 2026 manuscript | repository PDF | Sections 1 to 3, 6, 7, 8, 9, 10 |
| Reference guide | repository PDF | all 28 pages of text |

The DOI of every journal article cited above was resolved and matched to
title, first author and year. None is marked retracted. Preprints are
cited by their arXiv records.

## What could not be reached, or was not read

- No journal text was opened for any paper. Where the arXiv version
  differs from the printed one, we have the arXiv version.
- A complete list of Still's papers could not be retrieved from arXiv
  (the service was busy). The set of "later work" was assembled from a
  Crossref author search and web searches and may be incomplete.
- Found and not read: Grimsmo and Still 2016 (quantum version of the 2012
  result); Still and Precup 2012; Still, Crutchfield and Ellison 2010;
  Still 2014 "Lossy is lazy" (workshop paper, not located); Still 2024,
  "To Work is to Think" (book chapter); a manuscript by Still on a
  dynamical information bottleneck, cited as under review in 2023 and
  not located; a University of Hawaii repository item titled
  "Thermodynamics of physical observers" (author not confirmed);
  Stopnitzky and Still 2019 on
  nonequilibrium abundances; Barato, Hartich and Seifert 2014; Muruga et
  al. 2026 (abstract only); the 2020 journal version of Marzen and
  Crutchfield. These are in `leads.md`.
- Citing works were found by keyword search only.
- Partway through this request the coordinator changed the rule for
  fetching sources (no addresses built from identifiers; search results
  only). All the reading above was done before the change. Nothing was
  fetched after it.

## Alerts raised

One work that touches the framing (A6) and five constraints (C8 to C12)
were added to `literature/alerts.md`.

## Questions this raises for the programme

These are for assessment or synthesis. Nothing here changes the
programme.

1. Should K04, K11 and K12 carry the missing conditions (no feedback;
   the fixed work account; recovery of post-quench free energy)?
2. The function step compares a subsystem with and without the predictive
   content of its record. In a free-running system the predicted change
   is in total work absorbed, not the Still amount. Which quantity will
   the pre-registration name?
3. The working model's spots deplete their feed, so the environment is
   not exogenous. Is the 2012 equality being relied on anywhere it does
   not apply?
4. Net gain from information needs two sources of fluctuation. What plays
   the part of the second source in the working model?
5. If the programme states a principle for why predictive structure
   appears, how does it differ from the 2025 postulate, and what breaks
   the tie with holding no record?

Coverage: every paper was read as an arXiv preprint and seven are marked
as not read in full; exact numbers should be checked against the printed
versions before reuse. The search for citing work was by keyword only,
and a full list of Still's papers could not be retrieved, so later or
differently worded work may be missing. No experimental test of the 2012
equality was found, which is a statement about these searches.
