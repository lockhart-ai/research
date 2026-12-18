---
id: L001
date: 2026-12-17
type: landscape
status: reported
branch: lit/L001-landscape
---

# L001 report: landscape for the root question

Deliverables are in `literature/`: `alerts.md`, `map.md`, `leads.md` and
sixteen notes in `notes/`. This file records how the pass was done, what
it found in brief, what could not be reached, and the questions the
literature raises. Statements about what a paper shows are the source's;
paragraphs marked "our reading" are ours.

## What was read first

The programme README files, the literature rules, the brief, and the three
logs. `programme/` holds no dated snapshot yet, so the programme document
linked from `programme/README.md` was read (read-only) to obtain the
question numbers used in `bears_on` fields and in the map. Nothing outside
`literature/` was edited.

## What was searched

Tools: web search, page fetches, the arXiv API for records and abstracts,
arXiv PDFs for five papers, and Crossref for DOI checks. About seventy web
searches were run and about a hundred and thirty arXiv records examined.

Vocabularies searched, each in several phrasings:

- Priority 1: self-organised or dissipative structures with predictive,
  semantic or mutual information and persistence; dissipative adaptation
  and its critics; physical learning; memory formation in matter; natural
  induction; semantic information and viability in physical, chemical,
  protocell and chemotaxis models; autonomous information engines; emergent
  Maxwell demons; minimal agency; precarious dissipative structures;
  autopoiesis and individuation in reaction-diffusion systems;
  metabolism-based behaviour; emergence of agents in cellular automata.
- Priority 2: Gray-Scott and reaction-diffusion spots with information
  measures; Gray-Scott under time-varying, periodic or fluctuating feed;
  hysteresis and memory in spot patterns; learning and anticipation in
  reaction-diffusion systems; chemical reservoir computing; depletion as a
  record.
- Priority 3: cost of sensing, memory, prediction and learning; fitness
  value of information; open-ended evolution theory; thermodynamics of
  evolution; stigmergy, trails, environmental memory, niche construction,
  self-generated gradients; predictive information, information bottleneck
  and generalisation; thermodynamically consistent and reversible
  reaction-diffusion models.
- Priority 4: semantic information against functional information.

Citation graph: backward through the reference lists of works read in full
(this is how the companion paper to alert A1 was found); forward by keyword
search only, because the citation index our tools use was refused without
an API key. The stop rule was applied to priorities 1 and 2: the final
searches in those vocabularies returned mostly works already listed, the
new items being two peripheral preprints.

## What was found

Details and citations are in `alerts.md` and `map.md`. In brief:

- **Root.** Not answered as a whole anywhere found. A verbal argument for
  it exists (Ueltzhöffer 2020, preprint). A 2025 perspective from the
  semantic information group calls the transition to information-using
  systems an open problem.
- **I001.** Its measurements were not found in the literature. Nearest:
  Gray-Scott spots with designed memory chemistry whose survival depends on
  the memory, with no information measure (Bartlett and Louapre 2022); and
  information in spot patterns under a constant supply (Lindgren 2015).
- **Function without design.** One preprint shows environment-specific
  states with a spatial advantage in a driven reaction-diffusion system
  with no designed learner (Rivoire and Bunin 2025). One peer-reviewed
  analytical paper bounds production by mutual information for sensor-less
  replicators (Piñero et al. 2026).
- **Acquisition.** Established and reviewed. The sign of its relation to
  energy uptake is not agreed.
- **Cost.** Well developed for given architectures.
- **Self-reinforcement.** No mechanism found. The nearest physics-alone
  models saturate. Whether evolution trends toward complexity is disputed.
- **Environmental records.** Mechanisms documented; almost no information
  measurements.
- **Generalisation.** Optimisation theory and evolved examples; no measure
  of reach.
- **Consistent reaction-diffusion.** A full framework and a reversible
  Gray-Scott model exist.
- **P06.** No stated relation found; the two terms overlap in use.

## How the sources were read

Stated per work in the notes and marked in the map. In summary:

- Read by us from the PDF text: Rivoire and Bunin 2025 (main text and
  Methods); parts of Bunin and Rivoire 2025, Gold and England 2019, Froese
  et al. 2014 and Brand et al. 2024.
- Read through a fetch tool's account of the full-text page, not the text
  itself: Bartlett and Louapre 2022, Piñero et al. 2026, Sowinski et al.
  2023, Kolchinsky and Wolpert 2018, Ueltzhöffer 2020, Bartlett et al.
  2025, Lindgren 2015, Mahara and Yamaguchi 2010, Kondepudi et al. 2015 and
  2020, Bartlett and Bullock 2015, Egbert et al. 2010, Reid et al. 2012,
  and the Root-Bernstein and Wong letters. Any exact number taken from
  these should be checked against the paper before it is reused.
- Partly covered by such an account: Falasco et al. 2018 (cut off before
  the results near the bifurcation), Buckley et al. 2024 (first third),
  Ehrich and Sivak 2023 (first fifth).
- Abstract only: every other work cited in `map.md`.

All DOIs cited in the map and alerts were resolved against Crossref and the
returned title, authors and year compared with the work meant; none carried
a retraction mark. Crossref lists a publisher's note attached to Avanzini
et al. 2019; its title was seen and it was not opened. Works cited by arXiv number have no DOI in their arXiv record or
were read only as preprints.

## What could not be reached or verified

- Hazen et al. 2007 (functional information): the copy tried returned a
  browser check. Its definition is therefore not verified here.
- PubMed Central pages for Ueltzhöffer et al. 2021, Hledík et al. 2022 and
  Yang et al. 2025 redirected to an address the fetch tool would not open.
- The supplementary information of Bartlett and Louapre 2022.
- The journal versions of Piñero et al. 2026, Bartlett et al. 2025 and
  Tjalma et al.; the arXiv versions were read.
- The forward citation step (what cites Kolchinsky and Wolpert 2018, Still
  et al. 2012, Bartlett and Louapre 2022, Bunin and Rivoire 2025) could not
  be run from a citation index. This is the main gap in coverage. arXiv
  itself was searched only for known titles, so preprints from the last few
  weeks may be missing.
- Conference abstracts were not searched separately.
- Several works are cited as preprints because the preprint is what was
  read (for example Bergstrom and Lachmann, Govern and ten Wolde, Tjalma et
  al., Lee et al., Yang et al.). Journal versions may exist and were not
  looked up, except where `leads.md` says so.
- Works listed in `leads.md` as metadata-only or title-only.

## Questions the literature raises for the programme

These are questions, not proposals.

1. Rivoire and Bunin show that a state's spatial persistence depends on
   the environmental record it carries, without design. Which of the
   following does the programme's function claim require beyond that: an
   information measurement, an ablation of the record at fixed supply and
   cost, an account of free energy captured, or localised subsystems?
2. The acquisition literature tests systems on the drive they were exposed
   to, or close variants. What observation would separate a record of a
   repeated past from information about a future?
3. In one line of the dissipative adaptation literature the drive-specific
   states absorb less work, in another more. Does the root require the
   record to raise capture, and how would a record that lowers absorption
   be classified?
4. Free-running devices are reported to be poor at turning correlations
   directly into work, while the positive results use information to reach
   fuel. Is the function claim about the second route only?
5. Measured viability curves are plateaus with thresholds. How does that
   sit with the concavity premise in Q3.1?
6. One formal treatment of open-ended evolution concludes that Shannon
   information is the wrong quantity for tracking growth. Does the
   definition of sustained accumulation survive that argument?
7. The semantic information framework proposes choosing the partition to
   maximise the measure; Q0.1 fixes it in advance. Which pre-fixed rule is
   intended for spots, and is the individuation criterion from the
   reaction-diffusion literature acceptable?
8. Bartlett and Louapre add memory species by hand. Where does rule 7 draw
   the line between extending a model's chemistry and putting a predictor
   in?
9. Rivoire and Bunin describe correlation between successive states as
   heredity arising from the physics, and composite Gray-Scott spots pass
   on tails. How does the scope rule (physics alone or heredity assumed)
   classify heredity that emerges?
10. "Functional information" is used for Hazen's rarity measure and, by
    some authors, for semantic information. Which does P06 mean on each
    side of its inequality?
11. Information in a spot pattern relative to equilibrium (Lindgren;
    Falasco et al.) is a different quantity from information about the
    supply. Is the first wanted as a baseline in I001?
12. Trail-memory models find that a persistent public record can trap its
    maker and that search is best at finite memory. Does the cost of an
    environmental record in Q1.3 need a term of this kind?
