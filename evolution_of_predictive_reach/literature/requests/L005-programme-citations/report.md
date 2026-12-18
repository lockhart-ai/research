> Numbering note added at merge: the alert entries this report calls C15 to C21 are C20 to C26 in `literature/alerts.md`.

---
id: L005
date: 2026-12-18
type: specific question
status: reported
---

# Report on L005: are the programme's own citations accurate?

Conventions. A statement attached to a citation is what that source reports.
Text headed **Our reading**, and every proposed wording, is ours. "Through a
tool's account" means the text was read by a fetch tool that returns an
answer about the page and not the page itself, so equations and numbers from
those readings should be checked against the paper before they are used.
Where a row says PubMed or PubMed Central, the text was retrieved through
the PubMed connector: according to PubMed, with the DOI linked in the row. Preprints are labelled. Nothing in `programme/` was edited.

## Summary

- Nineteen programme statements were checked against their sources. Eight
  are accurate. Nine are accurate with a condition the programme omits. One
  needs rewording. One citation does not support the statement it is
  attached to. One further statement (on Landauer) was not checked.
- **The square root (leaf 6.2) is right in form.** It is the form of an upper
  bound that Mattingly et al. 2021 derive, and along their measured curve it
  follows from linear response: measured speed is proportional to gradient
  steepness and the information rate is computed as proportional to its
  square. The finding is that cells climb at about 65% of the bound.
- **England 2013 is the wrong source for dissipative adaptation.** It is a
  bound on the heat a self-replicator must release.
- **"Sensing trades energy against speed and accuracy" is broader than Lan et
  al. 2012**, which is about sensory adaptation.
- **Alert C1: the sign is either**, and one of the cited papers reports both.
- **Cost of holding a record:** three results were found. None is a universal
  price.
- **Estimator bias near the ceiling:** the published corrections do not cover
  the estimator `lib/` uses in the regime where I001 used it.

## 1. Statements checked

Status key: **A** accurate; **AC** accurate with a condition the programme
omits; **RW** needs rewording; **NS** not supported by the cited work.
"(prov.)" marks a status resting on an abstract.

| # | Programme statement | Leaf | Source | How read | Status | Condition or proposed wording |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | In shallow gradients, the speed at which E. coli climbs varied with the square root of the estimated rate of information acquisition. | 6.2 | Mattingly et al. 2021 ([DOI](https://doi.org/10.1038/s41567-021-01380-3)) | Full text, PubMed Central | AC | The square root is the form of a derived upper bound. Speed was measured in four gradients (0.1 to 0.4 per mm) and was linear in steepness; the information rate was computed as 0.22 bits/s per mm^-2 times steepness squared, from measurements in immobilised cells, and was not measured in each gradient. Proposed: "In shallow gradients (0.1 to 0.4 per mm), E. coli climbed at about 65% of a derived upper bound that grows as the square root of the rate of information acquisition. Speed was measured; the information rate was estimated from single-cell responses and scales with the square of gradient steepness." |
| 2 | Later work separated the information available from molecule arrivals from the information encoded within the cell. | 6.2 | Mattingly et al. 2026 ([DOI](https://doi.org/10.1038/s41567-025-03111-4)) | Full main text, PubMed Central | A | Could add the finding: the encoded rate is at least two orders of magnitude below the arrival limit. The consequence for speed is predicted and simulated, not measured. |
| 3 | The measured curve relates movement to information rate as gradients vary. It is not yet the power curve of leaf 1.1. | 6.2 | Mattingly et al. 2021 | Full text | A | Axes are drift speed and bits per second; one background concentration; no energy quantity. |
| 4 | Investment in motility has been related to the competitive benefit of chemotaxis. | 6.2 | Ni et al. 2020 ([DOI](https://doi.org/10.1073/pnas.1910849117)) | Full main text, PubMed Central | A | Benefit is relative fitness in co-culture against a non-chemotactic mutant, compared across carbon sources of differing quality. The authors call the match anticipatory: the investment is made with no gradient present. |
| 5 | In cyanobacteria, the advantage of an internal clock depends on its match to the environmental cycle. | 6.2 | Woelfle et al. 2004 ([DOI](https://doi.org/10.1016/j.cub.2004.08.023)) | Abstract (PubMed); a 2012 review and Ouyang et al. 1998 through a tool's account | AC (prov.) | The advantage appears only in mixed-culture competition and only in a cycling environment; in constant light it disappears. The detailed period-matching experiments are in Ouyang et al. 1998, which the programme does not cite. |
| 6 | Laboratory evolution in yeast and in E. coli reports the emergence of anticipatory regulation. | 6.2 | López García de Lomana et al. 2017 ([DOI](https://doi.org/10.1093/gbe/evx116)); Mahilkar et al. 2022 ([DOI](https://doi.org/10.3389/fmicb.2021.796228)) | Full main text of both, PubMed Central | AC | In yeast the response emerged in 50 to 150 generations but was often transient: lost or replaced by constitutive resistance within the same experiment, and sustained in one of three clonal lines. In E. coli it appeared in two of three lines by 600 generations. Proposed addition: "In yeast the response was often lost again while the cue sequence was still in force." |
| 7 | An anticipatory response has also been lost when the association between cues changed. | 6.2 | Mitchell et al. 2009 ([DOI](https://doi.org/10.1038/nature08112)) | Abstract (PubMed and journal page) | A (prov.) | Closer: lost in E. coli strains evolved with the first cue no longer followed by the second. Whether cost drove the loss is not known from what was read. |
| 8 | In these examples the environmental sequence was already available to be learned. | 6.2 | The four works above | As above | A | In the two evolution experiments the sequence was imposed by the experimenters. |
| 9 | Driven many-body systems retain information about the drives applied to them. (Root table, standing of acquisition; also section 2 opening and step 2 of 6.3.) | Root, 2, 6.3 | Zhong et al. 2021 ([DOI](https://doi.org/10.1038/s41598-021-88311-7)); Gold and England 2019 (preprint) | Zhong: full main text, PubMed Central. Gold: full text through a tool's account | AC | Shown in simulation of one spin-glass model in one parameter regime. What is retained identifies the drive that was applied; it is a record of the past, and no forecast of the environment beyond a stationary drive is involved. Gold and England compute no information measure; Zhong et al. report classification scores, not bits. Proposed: "Has precedents in simulation. A driven spin glass, in one parameter regime, settles into configurations from which the drive applied to it can be identified." |
| 10a | Dissipative adaptation and many-body learning (England 2013; ...): how driven matter self-organises into states matched to its drive and retains information about that drive. | 6.1 | England 2013 ([DOI](https://doi.org/10.1063/1.4818538)) | Full text of the arXiv version through a tool's account | NS | The paper derives a lower bound on the heat released by a self-replicator. It does not treat matter matched to a drive, memory of a drive or learning. Proposed: replace England 2013 in this row with Horowitz and England 2017 and Kachman, Owen and England 2017 (peer-reviewed; abstracts read here), and keep England 2013, if at all, under leaf 2.2 as a bound that presupposes replication. |
| 10b | The same row, for Zhong et al. 2021 and Chvykov et al. 2021. | 6.1 | Zhong et al. 2021; Chvykov et al. 2021 (preprint read) | Zhong: full main text. Chvykov: main text through a tool's account | AC | Chvykov et al. show drive-specific steady states in a robot collective (probability falling exponentially with "rattling"); in the part read they neither say the collective retains information nor measure any. The "retains information" half rests on Zhong et al. |
| 11 | The rate of acquiring information and the rate of entropy production are distinct quantities. | 1.3 | Barato et al. 2013 ([DOI](https://doi.org/10.1103/PhysRevE.87.042104)) | arXiv version through a tool's account, whole text | AC | True for the rate of mutual information between the trajectories of signal and sensor, which the paper shows is not bounded by entropy production and can be non-zero at zero dissipation. A different rate, the learning rate, is bounded by entropy production (Barato et al. 2014), and its meaning is disputed (section 3 below). |
| 12 | Sensing trades energy against speed and accuracy. | 1.3 | Lan et al. 2012 ([DOI](https://doi.org/10.1038/nphys2276)) | Main text, PubMed Central | RW | The relation is for sensory adaptation: dissipation rate is about a constant times adaptation speed times the logarithm of inverse adaptation error. Accuracy there is how closely activity returns to its set point, not measurement precision. Proposed: "Sensory adaptation trades energy dissipation against the speed and accuracy of adaptation. For sensing precision itself, time, read-out molecules and fuel each set a limit and do not substitute for one another (Govern and ten Wolde 2014)." |
| 13 | Landauer's analysis concerns logically irreversible operations, and it sets no price on storage per unit time. | 1.3 | Landauer 1961 | Not opened | Not checked | Consistent with what was read on holding cost (section 4 below). |
| 14 | Predictive information: the mutual information between a subsystem's present state and the future of its environment. Related usage: Bialek et al. 2001; Still et al. 2012. | Terms | Bialek et al. 2001 ([DOI](https://doi.org/10.1162/089976601753195969)) | Two parts of the arXiv version through a tool's account | AC | In Bialek et al. both sides of the mutual information are the past and future of one series, and the variable T is the length of past observed. The programme's definition is Still et al.'s. "Related usage" is fair; the difference is worth a clause. |
| 15 | Neither predictive information nor functional information, as usually measured, says how widely a particular physical record can be used. | 4 | Bialek et al. 2001; Wong et al. 2023 ([DOI](https://doi.org/10.1073/pnas.2310223120)) | Bialek as above; Wong: local PDF, defining sections | A | Our inference, consistent with both: one is a scalar for one series, the other is defined per function. |
| 16 | Functional information (Wong et al. 2023): the rarity of configurations meeting a performance criterion. | 6.1 | Wong et al. 2023 | Local PDF, defining sections | A | The definition is minus log2 of the fraction of configurations reaching a degree of function. The row omits that the paper's main claim is a proposed law of increase under selection. |
| 17 | Histories that differ in countless ways may imply the same distribution over the futures that matter. | 4.2 | Shalizi and Crutchfield 2001 ([DOI](https://doi.org/10.1023/A:1010388907793)) | arXiv version, main text, through a tool's account | AC | Causal states group pasts by the distribution over the whole future of the same process, known exactly, with no outside information and no cost. "The futures that matter" is the programme's extension; the source only remarks that restricting to finite-length futures allows coarser states. |
| 18 | Requisite variety (Boyd et al. 2017): what memory an engine needs to exploit correlations in its input. | 6.1 | Boyd, Mandal and Crutchfield 2017 ([DOI](https://doi.org/10.1007/s10955-017-1776-0)) | Local PDF: abstract, introduction and summary of results; rest in part | A | The paper also reports that finite-state ratchets do not reach the bounds, which matters if a bound is used as an access curve. |
| 19 | More lineages produce more extreme variants without any selection for the trait. Speed alone can mislead. | 4.1 | Roberts 2013 ([DOI](https://doi.org/10.1214/12-AOP753)) | Introduction and theorems of the arXiv version through a tool's account | AC | For branching Brownian motion the median position of the leading particle is sqrt(2) t minus (3 / (2 sqrt(2))) log t plus a bounded term. The model has unlimited exponential growth in numbers and no cost of position, so it is a warning, not the matched null the leaf asks for. |

Counts: 19 checked. A: 8 (statements 2, 3, 4, 7, 8, 15, 16, 18). AC: 9
(1, 5, 6, 9, 10b, 11, 14, 17, 19). RW: 1 (12). NS: 1 (10a). Two statuses are
provisional (5, 7). One statement was not checked (13).

Knoll and Bambach 2000 is listed under leaf 4.1 but no sentence of the leaf
rests on it alone; its abstract was read and a note written. McShea 1994,
Still, Crutchfield and Ellison 2010, and the works on holding cost and on
estimators are not cited by the programme; they were read because the brief
asked.

## 2. Alert C1: does matter adapted to a drive absorb more work, or less?

**Answer: either. The sources read give a mechanism for each case and no
single criterion.**

| Work | Read | Reported outcome |
| --- | --- | --- |
| Horowitz and England 2017 ([DOI](https://doi.org/10.1073/pnas.1700617114)), peer-reviewed | Abstract and significance statement (PubMed) | Fixed points of a random driven chemical network are biased toward extremal forcing: stabilised in rare states that are either atypically weakly or atypically strongly coupled to the drive. Both signs, in one paper. |
| Kachman, Owen and England 2017 ([DOI](https://doi.org/10.1103/PhysRevLett.119.038001)), peer-reviewed | Abstract, through a tool's account | Periodically forced reacting particles form a resonance matched to the drive; the greater work absorbed by the resonant structures is said to be key to stabilising them. More work. |
| Gold and England 2019, preprint (arXiv:1911.07216) | Full text through a tool's account | A driven spin glass settles into drive-specific states of lower work absorption. One parameter regime; no sweep. Less work. |
| Kedia, Pan, Slotine and England 2019, preprint (arXiv:1908.09332) | Full text through a tool's account | A network of bistable springs settles, at intermediate forcing amplitude, into drive-specific states of atypically low work absorption. Less work. The authors name the other outcome "energy-seeking" and treat it as a separate class. |
| Zhong et al. 2021, peer-reviewed | Full main text | Restates the spin-glass result: absorbed power shrinks in a "Goldilocks" regime. |

**The condition, as far as the sources state it.** Kedia et al. give the
mechanism for the low-absorption case: absorbed work is what drives
transitions over barriers out of the current configuration, so
configurations that absorb much are left quickly and one that absorbs
little is trapped. It needs intermediate drive strength: too weak and the
starting state is never left, too strong and nothing is retained. The
Kachman abstract states the opposite dependence for its system: absorbing
more work stabilises the resonant structure.

**Our reading.** The sign is set by whether work absorbed from the drive
destabilises the configuration that absorbs it or helps to hold it
together. The first half of that sentence is in a source read in full; the
second half is from an abstract, and the full text of Kachman et al. could
not be reached. Horowitz and England's "extremal" summarises both. For the
programme: acquisition results do not point toward capture, as C1 already
said, and now more specifically, the best-documented cases of
drive-specific memory in thermodynamically consistent models are cases of
absorbing less. A subsystem that must absorb work to persist is in the
other class, and the function step should say which class its model is in.
No source read here computes an information quantity in bits for either
class.

## 3. The learning-rate disagreement

- Barato, Hartich and Seifert 2013 (arXiv version, whole text through a
  tool's account): the rate of mutual information between signal and sensor
  trajectories is not bounded by the sensor's entropy production.
- Barato, Hartich and Seifert 2014 (arXiv version, first part through a
  tool's account): the learning rate, the rate at which the sensor's own
  transitions reduce the conditional entropy of the signal, satisfies
  l_y <= sigma_y <= sigma at steady state for a bipartite process whose
  signal is unaffected by the sensor.
- Brittain, Jones and Ouldridge 2017 (arXiv version, full text through a
  tool's account): do not dispute the inequality. They dispute reading the
  learning rate as the quality of sensing. It is the rate at which the
  sensor must keep updating to hold what it has, and it can be zero while
  the sensor holds substantial information, or peak while the information
  held falls. They prefer the instantaneous mutual information between
  sensor and signal and mention predictive information.

**Our reading.** A disagreement about interpretation, reported as such. For
leaf 1.3, the learning-rate inequality cannot be used as the cost of
acquiring a given amount of information held.

**Govern and ten Wolde 2014** ([DOI](https://doi.org/10.1073/pnas.1411524111)).
Read here: abstract and significance statement (PubMed). They confirm the
statement in alert C9 and `knowledge/Q1.3.md` in kind: three classes of
resource (receptors and their integration time, read-out molecules, fuel)
each set a limit on sensing precision and cannot compensate for one
another. The specific figures in the knowledge file (about twice the
correlation time; about 4 kT) come from L002's partial read of the preprint
and were not re-checked.

## 4. The cost of holding a record over time

`knowledge/Q1.3.md` says no result in our sources gives the power needed to
hold a record as a function of its lifetime and error rate. Three were
found. None was in the reference guide.

1. **Chiuchiù et al. 2018** (Phys. Rev. A 97, 052108 by a search-result
   title; arXiv:1703.05544 read in full through a tool's account;
   peer-reviewed). One bit in a double-well potential, kept by periodic
   refresh. Loss probability over time t with refresh interval t_R is
   1 - [1 - P_0(t_R)]^(t/t_R). Minimum heat over the lifetime is
   (t / t_R) k_B T ln(sigma_f / sigma_i), where the distribution in the well
   spreads from width sigma_i to sigma_f between refreshes. No fixed floor
   per refresh. Our own step from these formulas, unchecked against the
   paper: in the limit of continuous refresh the average power is
   k_B T (sigma_w^2 - sigma_i^2) / (2 tau_w sigma_i^2), zero when the record
   is held at its equilibrium width sigma_w.
2. **Tanabe 2026** (arXiv:2611.35518; unreviewed single-author preprint; full
   text through a tool's account). M bits flipped independently at rate
   lambda, repaired at a rate of at most r per bit. Greatest density that
   can be held: 1 - h2(1/(2 + r/lambda)). Below it, a minimum steady
   entropy production per bit per unit time, in closed form, diverging
   logarithmically at capacity; at low density the cost per unit density
   tends to 4 ln 2 (1 + lambda/r) in units of lambda. The author sets
   barrier-protected memories aside: where a barrier suppresses the noise
   itself the bound does not apply.
3. **Tzelios and Bishop 2021** (arXiv:2101.01469; preprint; about two thirds
   through a tool's account). In Markov networks with equal state
   lifetimes, the longest-lived patterns obtainable grow far faster with
   size when the network is driven than at equilibrium, and lifetime rises
   with entropy production. Reported as a trend from numerical optimisation,
   not a proved bound.

**Our reading.** The gap in the knowledge file can be narrowed: holding
costs as functions of lifetime and error exist for stated implementations.
All three agree with the programme's sentence and with X06: there is no
universal price per bit per second. A barrier holds a record for free; a
record kept sharper than equilibrium, or kept against noise that cannot be
switched off, costs a steady power that depends on the relaxation time, the
noise rate and the means of repair. None treats a record held in the
environment, a self-organised structure, or correlated re-reading. The first
is the most usable for proposal N003 and should be read by a person first.

## 5. Estimator bias near the entropy ceiling (for `lib/`)

For discrete data the picture is settled. Plug-in entropy is biased downward
for every non-degenerate distribution, by (m - 1)/(2N) to leading order for
m occupied bins and N samples, and no unbiased estimator of entropy or
mutual information exists
([Paninski 2003](https://www.cns.nyu.edu/pub/eero/paninski-infoEst-2003.pdf),
most of the text through a tool's account). Because conditional
distributions are sampled more thinly, plug-in mutual information is
usually biased upward, by about [sum over conditions of (R_s - 1) minus
(R - 1)] / (2 N ln 2) bits, and the bias shrinks where each condition
produces few distinct outcomes, which is the case near the ceiling
([Panzeri et al. 2007](https://doi.org/10.1152/jn.00559.2007), full text
through a tool's account). Paninski adds that the upward sign is not
guaranteed. Corrections for this case are Miller-Madow, Panzeri-Treves,
quadratic extrapolation, the Nemenman-Shafee-Bialek estimator and shuffling,
with the rule that none is reliable below about one sample per response per
condition. For nearest-neighbour estimators on continuous data the bias near
strong dependence is downward: the estimate is capped near (d - 1) log N,
so the sample size needed grows exponentially with the true information,
because the assumption of locally uniform density fails
([Gao, Ver Steeg and Galstyan](https://arxiv.org/pdf/1411.2003), full text
through a tool's account). Their correction is for continuous pairs. The
estimator `lib/mi.py` uses for a continuous state and a discrete target is
that of [Ross 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3929353)
(prose through a tool's account), whose paper tests it on well-sampled
cases and does not examine the regime where the information approaches the
entropy of the discrete variable.
[Holmes and Nemenman 2019](https://ar5iv.arxiv.org/html/1903.09280) (first
part through a tool's account) offer a procedure in place of a correction:
estimate on non-overlapping subsamples of several sizes, treat drift with
sample size beyond one standard deviation as bias, choose k where there is
no drift and the estimate is stable across neighbouring k, take error bars
from the subsample variance, do not bootstrap, and transform to normal
marginals. **Conclusion:** the downward, layout-dependent bias that the
I001 review found near the ceiling agrees in direction with the
nearest-neighbour literature, but no source read gives its size or a
correction for the mixed discrete-continuous estimator. The defensible
practice is calibration: add the subsample-drift and k-stability checks to
`lib/`, test against synthetic cases with known answers matched for class
balance, sample size and layout of the information across coordinates, and
treat any difference smaller than the calibrated bias as unranked. This
supports dead end X08 as recorded.

## 6. What was read

| Work | Type | Read |
| --- | --- | --- |
| Mattingly et al. 2021 | Peer-reviewed | Full text (author manuscript, PubMed Central); supplement not read |
| Mattingly et al. 2026 | Peer-reviewed | Full main text (PubMed Central); supplement not read |
| Ni et al. 2020 | Peer-reviewed | Full main text (PubMed Central) |
| Woelfle et al. 2004 | Peer-reviewed | Abstract only |
| López García de Lomana et al. 2017 | Peer-reviewed | Full main text (PubMed Central) |
| Mahilkar et al. 2022 | Peer-reviewed | Full main text (PubMed Central) |
| Mitchell et al. 2009 | Peer-reviewed | Abstract only |
| England 2013 | Peer-reviewed | Full text of the arXiv version, through a tool |
| Zhong et al. 2021 | Peer-reviewed | Full main text and methods (PubMed Central) |
| Chvykov et al. 2021 | Preprint read | Main text, through a tool; not full |
| Gold and England 2019 | Preprint | Full text, through a tool |
| Kachman, Owen and England 2017 | Peer-reviewed | Abstract only |
| Horowitz and England 2017 | Peer-reviewed | Abstract and significance statement only |
| Kedia et al. 2019 | Preprint | Full text, through a tool |
| Lan et al. 2012 | Peer-reviewed | Main text through the derivation; not full |
| Barato et al. 2013 | Peer-reviewed | Full text of the arXiv version, through a tool |
| Barato et al. 2014 | Peer-reviewed | First part of the arXiv version, through a tool; not full |
| Brittain et al. 2017 | Peer-reviewed | Full text of the arXiv version, through a tool |
| Govern and ten Wolde 2014 | Peer-reviewed | Abstract and significance statement only (in L005) |
| Chiuchiù et al. 2018 | Peer-reviewed | Full text of the arXiv version, through a tool |
| Tanabe 2026 | Preprint | Full text, through a tool |
| Tzelios and Bishop 2021 | Preprint | About two thirds, through a tool; not full |
| Bialek et al. 2001 | Peer-reviewed | About one third of the arXiv version, through a tool; not full |
| Still, Crutchfield and Ellison 2010 | Peer-reviewed | First part of the arXiv version, through a tool; not full |
| Shalizi and Crutchfield 2001 | Peer-reviewed | Main text of the arXiv version, through a tool; appendices in part |
| Roberts 2013 | Peer-reviewed | Introduction and theorems of the arXiv version, through a tool; not full |
| McShea 1994 | Peer-reviewed | Abstract only |
| Knoll and Bambach 2000 | Peer-reviewed | Abstract only |
| Boyd, Mandal and Crutchfield 2017 | Peer-reviewed | Local PDF (arXiv version): abstract, introduction, summary of results; rest in part |
| Wong et al. 2023 | Peer-reviewed | Local PDF: abstract, definitions, the proposed law; rest in part |
| Panzeri et al. 2007 | Peer-reviewed review | Full text, through a tool |
| Paninski 2003 | Peer-reviewed | Most of the text, through a tool |
| Gao, Ver Steeg and Galstyan | Conference paper, arXiv version | Full text, through a tool |
| Ross 2014 | Peer-reviewed | Prose in full, through a tool; equations not seen |
| Holmes and Nemenman 2019 | Peer-reviewed, arXiv version read | First part, through a tool; not full |

Secondary sources, used only where stated: Ma, Woelfle and Johnson 2012
(review) and Ouyang et al. 1998, each through a tool's account, for
Woelfle et al.; a Weizmann Institute press piece for Mitchell et al.; a
Quanta Magazine article for Horowitz and England and Kachman et al.

## 7. Not reached

- **Creutzig, Globerson and Tishby 2009.** The PubMed page returned a
  browser check. Not retried. Nothing is known here beyond the title.
- **Kachman, Owen and England 2017, full text.** The repository's file link
  failed. Not retried. The condition in section 2 depends on it.
- **Horowitz and England 2017, full text.** PubMed Central supplied no body
  text.
- **Mitchell et al. 2009 and Woelfle et al. 2004, full text.** Paywalled or
  not found; statuses 5 and 7 are provisional.
- **McShea 1994 and Knoll and Bambach 2000, full text.**
- **Landauer 1961 and Wolpert 2019** (leaf 1.3), **Tishby et al. 1999 and
  Kawan 2018** (leaf 4.2), **Vermeij 2019** (leaf 4.1): outside the brief's
  list and not opened.
- **Govern and ten Wolde 2014, published text**: the figures quoted in the
  knowledge file were not re-checked.
- Parts of Bialek et al. 2001 (power-law case), Barato et al. 2014
  (adaptation model), Chvykov et al. 2021 (supplement), Tzelios and Bishop
  2021 (experiment), Holmes and Nemenman 2019 (reparameterisation).
- The programme's citations in leaves 1.1, 1.2, 1.4, 2.2, 3.1 to 3.3, 5 and
  the implications were outside this request.

One departure from the fetching rule, for the record: the Kachman file link
was taken from the repository page that a search returned, not from a
search result itself. It failed and nothing came of it.

## 8. For assessment or synthesis to decide

These are observations. Nothing here changes the programme.

1. Statement 10a: the citation of England 2013 in section 6.1 (and its
   listing under leaf 2.1) should be replaced or moved.
2. Statement 12: reword the sensing sentence in leaf 1.3.
3. Statement 1: consider the proposed wording, which states the bound and
   the 65%.
4. Statement 9 and section 2 of this report: the standing of acquisition
   could say that the precedents are simulated, concern a record of the
   applied drive, and in the best-documented cases go with absorbing less
   work.
5. `knowledge/Q1.3.md`, "Holding": three sources now exist.
6. `knowledge/Q6.2.md`: the square root can be marked verified with its
   conditions; statuses for all seven citations are in the table above.
7. `lib/`: add the subsample-drift and k-stability checks and near-ceiling
   calibration cases.
