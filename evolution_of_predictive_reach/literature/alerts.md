# Prior-art alerts

Prior work that pre-empts, contradicts or constrains something the
programme plans. Newest request first. Each entry separates what the source
reports from our reading and names what it bears on. Nothing here changes
the programme; that happens only through `log/decisions.md`.

## What a sensor retains (2026-12-19)

**C27. Conditioning on an earlier state can credit an observer’s memory to the sensor.**

- Source reports. [Takahashi and Hayashi, Lemma 1](notes/takahashi2026-physical-intelligence.md)
  bound information conditional on the initial state using the learner’s marginal
  entropy change and heat. [Goldt and Seifert, supplement S29–S30](https://arxiv.org/pdf/1611.09428#page=8)
  integrate a learning rate for static labels. [Barato et al., §V](notes/barato2013-information-vs-entropy.md)
  show that trajectories can share information at equilibrium.
- Our reading. [The finite calculation](../theory/retained-information.md)
  challenges the first inequality under its stated assumptions. Keep the
  separate warning about uncharged memory in Proposition 1.
- Bears on Q0.1, Q1.3 and Q2.3. In I010 use the present internal state for
  the main score. A previous fuel form may be supplied separately in the
  diagnostic. Neither score measures dissipation.

## From L005 (2026-12-18)

Request L005 checked the programme's own statements against the works it
cites. The table of statements, what was read for each work, and the
answers on the C1 sign, holding cost and estimator bias are in
`requests/L005-programme-citations/report.md`. Notes are named below.
Numbering continues from L003.

Numbering: these entries were renumbered when L005 was merged after L004. In L005's own report and notes they appear as C15 to C21; here they are C20 to C26.

### Summary

- Nothing found pre-empts a planned iteration.
- One entry revises C1 (C20). Three concern the programme's wording and
  are for assessment or synthesis (C21 to C23). Two bear on method and on
  leaf 1.3 (C24, C25). One bears on leaf 4.1 (C26).

### Points that constrain an assumption or a method

**C20. Revises C1: matter adapted to a drive absorbs more work or less,
and one of the cited papers reports both.** Horowitz and England 2017
(https://doi.org/10.1073/pnas.1700617114 , abstract and significance
statement read): fixed points are biased toward extremal forcing, in rare
states either atypically weakly or atypically strongly coupled to the
drive. Kachman, Owen and England 2017
(https://doi.org/10.1103/PhysRevLett.119.038001 , abstract read): resonant
structures absorb more, and the abstract ties their stability to that.
Gold and England 2019 (preprint, full text through a tool's account): less,
in the one regime studied, with no information measure computed. Kedia et
al. 2019 (preprint, arXiv:1908.09332, full text through a tool's account):
less, with the mechanism that absorbed work drives transitions out of the
configuration that absorbs it, at intermediate drive strength. Notes:
`horowitz2017-fine-tuning`, `kachman2017-resonance`,
`gold2019-novelty-detection`, `kedia2019-bistable-springs`. Bears on: Q1.1,
Q2.1, the function step, step 2 of the order of inquiry. Our reading: the
sign follows whether absorbed work destabilises a configuration or helps
hold it together; the second half of that rests on an abstract. The
best-documented cases of drive-specific memory in thermodynamically
consistent models are low-absorption cases. A function claim should say
which class its model is in.

**C21. England 2013 does not support the programme's row on dissipative
adaptation.** England 2013 (https://doi.org/10.1063/1.4818538 , arXiv
version read in full through a tool's account) derives a lower bound on
the heat a self-replicator releases. It does not treat matter matched to a
drive or memory of a drive. Note: `england2013-self-replication`. Bears on:
the programme's section 6.1 row "Dissipative adaptation and many-body
learning" and the literature line of leaf 2.1. Our reading: the row needs
another source for dissipative adaptation; Chvykov et al. 2021 supports
drive-specific states and, in the part read, not retention of information;
Zhong et al. 2021 supports retention, in simulation of one model in one
regime (`chvykov2021-low-rattling`, `zhong2021-many-body-learning`).

**C22. Lan et al. 2012 is a trade-off for sensory adaptation, not for
sensing.** (https://doi.org/10.1038/nphys2276 , main text read.) Dissipation
rate is about a constant times adaptation speed times the logarithm of
inverse adaptation error. Note: `lan2012-energy-speed-accuracy`. Bears on:
Q1.3, "Sensing trades energy against speed and accuracy". Our reading: the
sentence should name adaptation, and cite Govern and ten Wolde 2014 for
sensing precision.

**C23. The square-root relation in E. coli is the form of a bound and
holds along the measured curve by linear response.** Mattingly et al. 2021
(https://doi.org/10.1038/s41567-021-01380-3 , full text read): drift speed
is at most a factor times the square root of the information rate; speed
was measured linear in gradient steepness over 0.1 to 0.4 per mm; the
information rate was computed as proportional to steepness squared; cells
reach about 65% of the bound. Note: `mattingly2021-information-limited`.
Bears on: Q6.2, Q1.1, K33, KL05. Our reading: the statement is right in
form. It should not be used as an independently measured shape for an
access curve, and its performance variable is speed, not power.

**C24. Costs of holding a record as a function of lifetime and error exist
for stated implementations, and none is universal.** Chiuchiù et al. 2018
(arXiv:1703.05544, full text through a tool's account): one bit kept by
periodic refresh; minimum heat (t / t_R) kT ln(sigma_f / sigma_i); no fixed
floor. Tanabe 2026 (arXiv:2611.35518, unreviewed preprint, through a tool's
account): a minimum steady dissipation per bit for memory repaired against
noise that cannot be switched off, with a capacity set by the ratio of
repair to noise rates. Tzelios and Bishop 2021 (preprint, read in part):
driving buys lifetime in networks without barriers, as a numerical trend.
Notes: `chiuchiu2018-remembering-bit`, `tanabe2026-storage-noise`,
`tzelios2021-patterns-persist`. Bears on: Q1.3 ("Holding"), Q5, N003, X06.
Our reading: consistent with X06. The knowledge file's statement that no
such result is in our sources can be narrowed. None covers a record in the
environment or a self-organised structure.

**C25. No published correction covers the mixed discrete-continuous
estimator near the ceiling.** Ross 2014 (the estimator in `lib/mi.py`; prose
read through a tool's account) does not examine the regime where the
information approaches the entropy of the discrete variable. Gao, Ver Steeg
and Galstyan (arXiv:1411.2003) show nearest-neighbour estimators
under-estimate under strong dependence, for continuous pairs. Holmes and
Nemenman 2019 give a subsample-drift diagnostic. Paninski 2003 and Panzeri
et al. 2007 cover the discrete case, where the sign of the bias of mutual
information is usually upward and not guaranteed. Notes:
`ross2014-discrete-continuous`, `gao2015-strongly-dependent`,
`holmes2019-controlled-bias`, `paninski2003-entropy-estimation`,
`panzeri2007-sampling-bias`. Bears on: `lib/`, I001, X08. Our reading: the
bias the I001 review found is in the expected direction and has no
off-the-shelf fix; calibrate on matched synthetic cases and add the drift
check.

**C26. Anticipatory responses evolved in the laboratory were often
transient.** López García de Lomana et al. 2017
(https://doi.org/10.1093/gbe/evx116 , full main text read): the
cue-dependent response in yeast appeared within 50 to 150 generations and
in several lines was lost or replaced by constitutive resistance while the
cue sequence was still imposed. Mahilkar et al. 2022
(https://doi.org/10.3389/fmicb.2021.796228 , full main text read): two of
three E. coli lines by 600 generations. Notes:
`lomana2017-adaptive-prediction`, `mahilkar2022-anticipatory-regulation`.
Bears on: Q6.2, Q4.1 (reversal), Q2.2 (establishment and retention). Our
reading: living-system evidence for emergence comes with evidence that a
cheaper non-predictive solution can displace the predictive one, which is
the comparison leaf 1.2 asks for.

## From L004 (2026-12-18)

Request L004 read works bearing on self-reinforcement and on what a
chemically driven subsystem can gain from information. What was read for
each work is stated in its note and in
`requests/L004-self-reinforcement-reads/report.md`. Numbering continues
from L003: A8 to A10 and C15 to C19.

### Summary

- One planned derivation is pre-empted: the bound for an isothermal pair
  driven by chemical reservoirs exists (A8). It was the "smallest next
  question" of `knowledge/Q1.2.md`.
- One statement in `knowledge/Q3.3.md` needs a qualification: a
  designed-agent model reports escalation of predictive memory with no
  saturation short of the model's limit (A9).
- Self-generated gradients are measured cases in which depletion writes a
  cue that its writer uses (A10).
- Five points constrain wording or method: how KL01 reads at one
  temperature (C15); what the available chemical information measure does
  and does not cover (C16); by-product niches as a baseline that needs no
  information (C17); optima that jump, regress or may not be concave
  (C18); and what "no cost of memory" means in KL03 (C19).
- Nothing found generates, from supply, transport and depletion alone, a
  sequence of opportunities that each demand a finer forecast. C7 stands.

### Works that pre-empt part of the plan or touch the framing

**A8. The bound for an isothermal pair driven by two chemical reservoirs
is known, and so are worked chemical information engines.** Ehrich and
Sivak 2023 (https://doi.org/10.3389/fphy.2023.1108357 , preprint;
Sections II to IV, VI and VII now read); Lathouwers and Sivak 2022
(preprint arXiv:2111.08781, read through the derivation of the bound);
Penocchio, Avanzini and Esposito 2022
(https://doi.org/10.1063/5.0094849 , preprint, main text read); Leighton,
Ehrich and Sivak 2024 (https://doi.org/10.1103/PhysRevX.14.041038 ,
preprint, now read in full). Notes: `ehrich2023-autonomous-flows`,
`lathouwers2022-transduced-capacity`, `penocchio2022-chemical-information`,
`leighton2024-information-arbitrage`.

- Sources report: for two coupled subsystems at one temperature, each
  driven by its own chemical reservoir, the power drawn by the upstream
  subsystem is at least the power it transduces to the downstream one plus
  kT times the information flow, and that sum is at least the downstream
  output (Ehrich and Sivak, Eq. 46; the same in Lathouwers and Sivak, who
  compute it for a model of two coupled rotary motors). For deterministic,
  nonlinear, well-mixed reaction networks with chemostats, a fuelled
  self-assembly model is split into a fuelling and an assembly
  subnetwork; the chemostats' work enters only the first, and the second
  is held away from equilibrium by an energy flow and an information flow,
  in one parameter set by the information flow alone (Penocchio et al.).
  A measuring subsystem with only one reservoir cannot power a pump at the
  same temperature (Leighton et al., double quantum dot).
- Bears on: `knowledge/Q1.2.md`, sections 5 and 6 (the derivation proposed
  there, and the item "KL01 has no proof in the sources for an isothermal,
  chemically driven system"); KL01; Q1.4; P05.
- Our reading: the derivation does not need doing. What remains open is
  narrower: a spatially extended system, a subsystem that is a pattern and
  not a component with labelled states, and information about the future
  of a supply. None of the four works covers those.

**A9. Escalation of predictive memory without saturation has been reported
for designed agents with heredity.** Seoane and Solé 2023 (Phys. Rev. E
108, 044407; preprint arXiv:1910.14339 v4 read in full from the supplied
copy). Note: `seoane2023-turing-parasites`. The earlier model it builds
on: Seoane and Solé 2018 (https://doi.org/10.1098/rsos.172221 , read in
full), note `seoane2018-predictability`.

- Source reports: hosts earn by predicting a random tape; parasites earn
  by predicting their hosts, at the hosts' expense. With mutation of
  memory size in steps of one, both climb from parameter settings at which
  hosts alone stay at the smallest size, through plateaus and collapses,
  until the model's limit (memory cannot exceed the environment's length)
  stops the run. The authors suggest the process is open-ended.
- Bears on: Q3.3 and the sentence in `knowledge/Q3.3.md` that no model
  shows the quantity rising without preset bound; P04; K20 and AP1
  (archive, proposed); alert C7.
- Our reading: C7 is about physics-alone models and stands. For
  heredity-assumed models the sentence should be qualified: memory size
  rises without observed saturation in one designed model, driven by an
  arms race and with unlimited external supply; predictive information is
  not reported along the runs; the thing predicted is another predictor.
  It is the published counterpart of the legacy arms-race models and
  should be cited where they are discussed.

**A10. Depletion that writes a cue which its writer then uses is measured
biology.** Tweedy et al. 2016
(https://doi.org/10.1371/journal.pbio.1002404 , main text read in full);
Cremer et al. 2019 (https://doi.org/10.1038/s41586-019-1733-y , main text
read in full). Notes: `tweedy2016-self-generated-gradients`,
`cremer2019-navigated-expansion`.

- Sources report: cells that degrade or consume an attractant make a steep
  local gradient where none was supplied and follow it. Only cells at the
  front are guided; behind the front the attractant is gone (measured
  directly by mass spectrometry in Tweedy et al.). Tweedy et al. report
  guidance over about 5 mm and 7 hours against roughly 1 mm for imposed
  gradients. Cremer et al. report expansion at about 3.2 mm per hour with
  a low-dose attractant against 0.62 without, faster growth of the total
  population, and no gain for a mutant that cannot sense the attractant.
- Bears on: Q3.2; D004 and N001 (the depletion left by consumers as a
  record); P08; Q3.3 (what could make a return private); AX6 (archive,
  proposed).
- Our reading: the record is used at once by its writers, the usable part
  is at the moving edge only, and the depleted interior carries no cue.
  The advantage is earlier access to supply that was already present.
  Neither paper measures information or energy. Cremer et al. contains a
  sensing ablation (the receptor mutant) that the archive's review of an
  earlier reading did not credit; see the note.

### Points that constrain an assumption or a method

**C15. At one temperature there is no net gain to be had; KL01's "two
sources" becomes a fuel and a load.** Leighton et al. 2024, Eqs. 17 and
18; Ehrich and Sivak 2023, Eq. 46 (as in A8). Bears on: KL01, Q1.2, Q1.4,
P05, K11, the function step. Our reading: with chemical work counted as
work, an isothermal subsystem pair returns to its reservoirs at most what
it draws. "A subsystem gains by predicting" can then only mean one of two
things: free energy passed from a driving reservoir to a driven one, or
free energy held in a structure kept away from its own equilibrium. Any
claim of gain in the working model has to name the driving reaction and
say which of the two it means. A model with a single driving reaction and
nothing driven uphill has only the second available.

**C16. The available chemical information measure is between two labelled
features of the same molecules in a well-mixed solution, and its sign is
not a benefit.** Penocchio et al. 2022 (as in A8). Bears on: `models/`,
`lib/`, alert C8, alert C12, Q1.3. Our reading: (i) the framework gives a
ready definition of free energy delivered to a maintained structure and an
efficiency for it, which alert C8 found missing; (ii) it applies only to
networks whose species carry a double state with every reaction changing
one of the two, which Gray-Scott does not have, and the spatial extension
is cited, not done; (iii) in one regime of the worked example the
information flow is a cost to the driven side, and the authors say it
corresponds to the kinetic idea of an information ratchet only when no
energy flow is involved.

**C17. By-products of consumption open further niches without any
information, and the niches are a cascade of the one supply.** Goldford et
al. 2018 (https://doi.org/10.1126/science.aat1168 , main text read);
Marsland et al. 2019 (https://doi.org/10.1371/journal.pcbi.1006793 , main
text read). Notes: `goldford2018-emergent-simplicity`,
`marsland2019-energy-fluxes`. Both citations, which entered
`knowledge/Q3.1.md` from an agent's memory, are confirmed. Bears on: Q3.1,
Q3.2, AP1 (archive, proposed), alert C7. Our reading: that exploitation
can generate further resources, in an order nobody wrote down, is
established ground and should be cited as such. The by-product matrix and
the list of resource types are prescribed; each conversion passes on only
part of the energy; consumers are fixed strategies at steady state. It is
a baseline in which a sequence of opportunities exists and none of them
demands a forecast.

**C18. The optimal amount of memory can jump and can fall as resources
improve; one source reports a non-convex trade-off between information and
growth.** Tottori and Kobayashi 2025 (https://doi.org/10.1103/nz4j-tyv1 ,
preprint v1 read); Moffett and Eckford 2022
(https://doi.org/10.1103/PhysRevE.105.014403 , through a tool's account of
the preprint). Notes: `tottori2025-resource-transitions`,
`moffett2022-minimal-information`. Bears on: Q3.1 (the concavity premise
and the open item on routes between optima), K09 and P05 (a smooth law),
X02, alert C3, alert C13. Our reading: in a linear-quadratic estimation
problem the memoryless strategy remains a local optimum after a
memory-using one has become better, and a better sensor can switch memory
off. Accumulation by small steps is therefore not implied by a higher
optimum. The reported non-convex rate-distortion functions would, if
confirmed by a direct read, mean that concavity of the best return in the
information budget needs its mixing condition stated; I could not confirm
them.

**C19. In Lee, Flack and Krakauer the only cost of memory inside the
feedback falls as memory lengthens.** Preprint arXiv:2209.00476 v2,
Results 3 and 4 and SI Appendix C read. Note:
`lee2024-constructing-stability`, section added in L004. Bears on: KL03,
alert A6, Q3.3. Our reading: KL03's "no cost of memory" should say "no
cost that rises with memory duration". The source does not test whether
such a cost would stop the ratchet. The published supplement was not
reached.

### What was searched

No new landscape search was made. Searches were for the named works, plus
two for chemically driven information engines following the reference
list of Ehrich and Sivak 2023. Works not reached are in `leads.md`.

## From L003 (2026-12-17)

Request L003 read Still's papers on the thermodynamics of prediction and
memory in full, with the work that extends them. Details and equation
numbers are in the notes named below and in
`requests/L003-still-results/report.md`. Numbering continues from L001.

Numbering: these entries were renumbered when L003 was merged after L002. In L003's own report and notes they appear as A6 and C8 to C12; here they are A7 and C10 to C14.

### Summary

- Nothing found pre-empts a planned iteration.
- One work touches the framing of the root question (A7).
- Five points constrain how Still's results may be used (C10 to C14). Two
  of them concern entries in `log/known-results.md` (K04, K11, K12) and
  are for assessment to decide.

### Works that touch the framing

**A7. A principle for the emergence of predictive observers has been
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

**C10. At one temperature, information cannot return more than it costs.**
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

**C11. The Still amount is the whole difference only when relaxation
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

**C12. Still's equality assumes the environment is not affected by the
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

**C13. Compression is derived only as the minimiser of a bound.** Still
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

**C14. Free-running relaxation cannot follow a changing input.**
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

## From L002 (2026-12-17)

Full reads of the closest prior art. Each item says what changed and
whether the change is in what the source reports or in our reading. What
was read for each work is stated in its note.

### Summary

- A1 is now a peer-reviewed paper, and its controls are stronger than L001
  recorded. It still leaves the function claim open, for reasons listed in
  its note.
- A2's own supplement shows that the stored association is not what the
  spots use.
- One new work pre-empts part of the framing of self-reinforcement (A6).
- C3 and C4 are narrower than L001 stated. C7 stands.
- Two new constraints on method: what the feed term of the working model
  means thermodynamically (C8), and what an external record can and cannot
  be assumed to do (C9).

### Changes to entries from L001

**A1 (Rivoire and Bunin).**

- Source, corrected record: now published as Rivoire O., Bunin G.,
  "Learning to outgrow the competition: Reaction-diffusion systems that
  adapt to time-dependent environments", Proc. Natl. Acad. Sci. USA 123
  (35), e2605428123 (2026), https://doi.org/10.1073/pnas.2605428123 . The
  arXiv title changed between v1 (30 Nov 2025) and v2 (14 Aug 2026); the
  current title is the one above. Geometry: an open pair of reactors for
  all the core tests, a ring for the tests with more than two reactors.
  Read: arXiv v2 in full; the journal text was not opened.
- Source, read in full in L002: the companion paper (Bunin and Rivoire
  2025). Its statements stand as L001 reported them, with one addition:
  selection there is said not to come from competition for the supplied
  substrates, which are never exhausted, but from relative stability of
  states and competition for space.
- Our reading, changed: L001 said the paper "does not ablate the record
  while holding supply and cost fixed". That is too strong. Its swap and
  permutation tests pit two states of equal age whose training sequences
  contain the same events in a different order, so supply is matched event
  for event and, the record being free in this model, so is cost. What is
  still missing for a function claim in our sense: information in bits and
  a curve of advantage against it; a drive whose future is not a copy of
  its past; a competitor matched on its own stability and productivity
  with only the correlation removed; any measure of supply converted or
  dissipated; persistence in the absolute sense (nothing in the model can
  cease to exist); a self-bounded subsystem; a cost of the record.
- Bears on: unchanged. The standing of function as "open for
  self-organised subsystems" should now be worded with care: open for
  self-bounded subsystems whose persistence depends on capture, with a
  measured information quantity. Relative spatial takeover that depends on
  a record of the supply's history has been shown.

**A2 (Bartlett and Louapre).** Read in full in L002 (arXiv version,
including its supplement).

- Source, added: the supplement reports that a network with no short-term
  memory species, in which toxin alone builds the long-lived species,
  performs as well as the associative network in the environment used. The
  authors explain that the long-lived species need not track the
  association. They also report, without showing it, that no value of the
  pre-emptive network's rate constant lets the spots survive. Eight
  spatial runs in all; no replicates are mentioned.
- Our reading, changed: the pre-emptive network is the associative one
  with the long-lived species replaced by a constant, so the paper does
  contain a record ablation; it does not hold the cost (antidote made)
  fixed. The record costs nothing to hold. The predictive step is wired
  into the response; what is stored is a slow estimate of present hazard.
- Bears on: unchanged (I001, function step).

**A5 (Lindgren).** No change. The 2004 paper could not be reached in L002
either; see `leads.md`.

**C3 (viability curves).** Narrowed.

- Source, read in full in L002 (Sowinski et al. 2023, arXiv v2): the
  threshold is derived from geometry. A target first sensed at the sensing
  radius is still swept up if the heading error is below the arcsine of
  collection radius over sensing radius, and the scrambling noise has a
  hard edge, so below a critical noise no target is ever missed.
- Source, read in full in L002 (Brand et al. 2024, preprint): in the
  scarcest environment tested, viability rises roughly linearly with
  transfer entropy; the curve becomes S-shaped only as resources become
  abundant.
- Our reading, changed: "measured viability curves are threshold-shaped"
  should read "one measured curve has a sharp threshold, for a reason
  specific to its sensor and actuator; another is close to linear when
  resources are scarce". The curve in Sowinski et al. is convex below the
  threshold, so a mixture of fidelities can beat an intermediate one; the
  concave envelope is the object Q3.1 refers to. No one has checked this.

**C4 (Corominas-Murtra et al.).** Narrowed. Read in L002 (main text of
arXiv v3; appendices unread).

- Source: the vanishing quantity is the mutual information between the
  system's own state distribution at a fixed early time and at a late
  time, for a statistical ensemble whose set of states grows by one per
  step under a minimal-change rule. One-step transmission stays high and
  the entropy grows without bound. The authors state that the result does
  not invalidate statistical treatments of information flows within a
  system.
- Our reading, changed: it does not bear on predictive information between
  a subsystem and its environment at adjacent times. It does argue against
  defining accumulation by the size of the subsystem's own state, which
  the programme does not do.

**C7 (saturation).** Stands; the companion paper was read in full. Add from
Rivoire and Bunin: the benefit of an already adapted neighbour disappears
at long times because an untaught reactor adapts fully by itself.

### New entries

**A6. A feedback from fit to environmental persistence to longer memory,
with the condition under which it runs.** Lee E. D., Flack J. C.,
Krakauer D. C., "Constructing stability: optimal learning in noisy
ecological niches", Proc. R. Soc. B 291, 20241606 (2024),
https://doi.org/10.1098/rspb.2024.1606 ; preprint arXiv:2209.00476 under
the title "Outsourcing memory through niche construction". Published main
text read in full; supplement unread. Note:
`notes/lee2024-constructing-stability.md`.

- Source reports: for an agent that tracks a binary environment with
  exponential forgetting, the best memory duration grows as the square
  root of the environment's persistence time and the error falls as its
  inverse square root. If agents that fit the environment well slow its
  switching, and only they experience the slower environment, they take
  over and ratchet toward ever slower environments and longer memory. If
  the slower environment is shared, the stabilisers are displaced by
  free-riders and the effect unwinds. No costs of memory or sensing are in
  the published model; the feedback rule is chosen, not derived.
- Bears on: Q3 and the framing of self-reinforcement; Q3.3 and K10
  (returns must stay with whoever paid); D004.
- Our reading: a designed-agent, heredity-assumed precedent for a
  self-reinforcing loop between holding information and the conditions
  that make holding it worthwhile. It should be cited where the programme
  states self-reinforcement as open. It is not growth of reach: the
  environment is first-order Markov (K02), the gain is a lower error on
  one fixed bit (refinement within fixed capacity, K06), and the ratchet's
  end point is not analysed.

**C8. In a thermodynamically consistent model the Gray-Scott feed is a
reservoir, and classical patterns are long transients of a closed
system.** Hao et al. 2025 (https://doi.org/10.1016/j.mbs.2025.109453 , read
in part) and Laurençot and Walker 2025 (preprint, arXiv:2512.03595,
introduction read), on the closed four-species model of Liang et al. 2022
(not opened); Mahara et al. 2004 (https://doi.org/10.1063/1.1803531 , read
through a tool's account); Falasco, Rao and Esposito 2018
(https://doi.org/10.1103/PhysRevLett.121.108301 , read in full). Notes:
`hao2025-variational-gray-scott`, `mahara2004-reversible-gray-scott`,
`falasco2018-turing-information`.

- Source reports: with all reverse reactions and an explicit reservoir
  species, the closed model has a free energy that only decreases and no
  lasting pattern; classical patterns persist for a time inversely
  proportional to the small reverse rate while the reservoir is converted
  to product. Making only the reactions reversible, with the flow feed
  kept, preserves self-replicating pulses for reverse rates near 10^-3
  and gives an entropy production, but no account of the feed. The general
  open-system framework defines chemical work by chemostats, including
  time-dependent ones.
- Bears on: I001 and the function step ("capture of free energy" has no
  definition in the classical working model); Q1.3; `models/`.
- Our reading: any claim about free energy captured by a spot needs at
  least reversible reactions and a chemostatted supply with a chemical
  potential. Entropy production alone (the Mahara route) is not enough.

**C9. An external record is not always a store of information about the
resource, and can bind as well as help.** Czaczkes et al. 2011
(https://doi.org/10.1098/rsbl.2011.0067 , read through a tool's account):
ants with route memory walk faster and straighter when a trail is also
present, with neither alone giving the effect; accuracy and food intake
were not measured. Martin et al. 2026 (preprint, arXiv:2604.08756, main
text read): learning agents need fewer parameters when a path is visible,
clearly for paths placed by the experimenter and at one capacity for
self-laid fading paths. Govern and ten Wolde 2014
(https://doi.org/10.1073/pnas.1411524111 , read in part from the preprint):
readings of a source taken faster than it renews are redundant but each
still costs fuel and a storage molecule.

- Bears on: D004 and any iteration that treats the depletion left by spots
  as memory.
- Our reading: substitution of external for internal memory has direct
  support only for placed records; for self-laid records the evidence
  read here is thin; one clear case of complementarity exists in which the
  external record adds confidence and not content. An iteration on
  environmental records should measure which of these it has.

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
`notes/rivoire2025-rd-adaptation.md`. [Updated in L002, above: now
published in PNAS; geometry and our reading corrected.]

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
`notes/bartlett2022-associative-spots.md`. [Updated in L002, above.]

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

**C3. Measured viability curves are threshold-shaped.** [Narrowed in
L002, above.] Sowinski et al.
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
information as the quantity that grows.** [Narrowed in L002, above.] Corominas-Murtra, Seoane and Solé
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
