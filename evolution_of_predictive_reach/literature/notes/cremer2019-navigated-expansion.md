---
key: cremer2019-navigated-expansion
citation: Cremer J., Honda T., Tang Y., Wong-Ng J., Vergassola M., Hwa T. "Chemotaxis as a navigation strategy to boost range expansion." Nature 575 (7784), 658-663 (2019).
link: https://doi.org/10.1038/s41586-019-1733-y
type: peer-reviewed
read: full main text, from the PubMed Central author manuscript (PMC6883170), retrieved through the PubMed connector; figure and extended-data captions read in part; methods skimmed; supplementary text (model equations, parameter tables) not read. Citation details confirmed in PubMed (PMID 31695195).
checked: 2026-12-18 (L004; new note; `knowledge/` previously held only the archive's reading of this paper)
bears_on: [Q3.2, Q1.2, Q1.1, K06, D004, N001, AX6 (archive)]
---

## What it asks

What is chemotaxis for, when nutrients are plentiful?

## What it shows and how

Source reports:

- **Experiment.** Motile E. coli inoculated at the centre of soft agar
  containing a saturating primary carbon source and a small amount of an
  attractant (aspartate or serine, about 100 micromolar). The population
  expands as a ring at constant speed.
- **Speed rises with growth rate**, across carbon sources and strains,
  roughly as its square root, although single-cell swimming speed and run
  length barely change with growth rate.
- **Profile.** With attractant: a density bulge at the front followed by a
  broad region in which density rises exponentially; about 3.2 mm per hour
  in the reference medium (glycerol plus aspartate). Without attractant,
  or for a mutant lacking the aspartate receptor in the reference medium:
  no bulge, a flat interior, and expansion matching the Fisher-Kolmogorov
  wave of growth plus random motion with no free parameter (0.62 mm per
  hour observed against 0.59 predicted on glycerol).
- **Model.** Growth and attractant are separate variables: cells grow on
  the nutrient and drift up the gradient of the attractant, which they
  consume. One fitted parameter, the chemotactic coefficient. The model
  reproduces front position, profiles, and the dependence of speed on
  growth rate and on attractant concentration (fastest at a moderate
  level). Changing the uptake rate of the attractant hardly changes the
  speed.
- **Pioneers and settlers.** Cells in the bulge drift forward; random
  motion leaves some behind, where they grow on nutrient that the front
  did not use up.
- **Benefit.** Total population on the plate grows faster with the
  attractant supplement than without. The receptor mutant gains nothing
  from the supplement, so the gain is not nutritional. The gain needs the
  attractant to be at low concentration, and holds when the main nutrient
  is itself an attractant.
- **Authors' interpretation.** The attractant acts as a cue for expansion
  into unoccupied territory before local nutrients run out, which they
  contrast with unguided expansion that leaves no nutrient behind. They
  note that turning motility on only at starvation would come too late.

## What it leaves open

No information quantity, no cost of sensing or motility, no work or energy
account. Competition between a navigating and a non-navigating strain on
one plate is not in the main text.

## What it means for us

Our reading:

- **Depletion writes the cue, and the writer uses it.** The gradient exists
  only because the front consumes the attractant. As in Tweedy et al.
  (note `tweedy2016-self-generated-gradients`) the cue is local to the
  front.
- **What is prescribed and what arises.** Prescribed: evolved chemotaxis
  machinery; a medium with a cheap cue separate from the main fuel.
  Arises: the gradient, the front, the split into pioneers and settlers.
- **The advantage measured** is expansion speed (about five times the
  unguided wave in the reference medium, from the two figures above) and
  the growth of total population. It is an advantage in reaching supply
  that was already there, sooner. That is the kind of return K06 says
  prediction must have: access, not efficiency. It is not new supply.
- **A sensing ablation is in the paper.** The receptor mutant in the same
  medium removes the response to the cue while leaving growth, motility
  and the medium unchanged; its expansion matches the unguided wave and it
  gains nothing from the supplement. The archive's review of an earlier
  reading of this paper (AX6, proposed; `knowledge/Q1.2.md`) recorded that
  there was no zero-information baseline. On my reading the mutant is such
  a baseline for expansion, though not in bits, not at matched cost of the
  receptor, and not for work. The two readings should be reconciled when
  AX6 is verified.
- **"Foresight" here is spatial.** The gradient at the front tells a cell
  where unexploited medium lies, which is information about where growth
  will be possible later. It fits P07 (information about a location's
  future is present elsewhere now) better than it fits prediction of a
  time-varying supply.
