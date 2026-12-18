# Assignment 01 memo: can a less-informed system capture as much work?

Dec 17, 2026 · @Jared Lockhart

**Verdict: required within scope.** In the case I examined, no strategy without gradient sensing comes near the guided rate of capture. Unguided E. coli fronts move at 0.6 to 0.9 mm/h against 3.2 mm/h guided. The best ceiling I can justify for a sensor-free rival in the same gel with the same cells is about 1.8 mm/h.

The verdict holds under these conditions:

- The return is a rate: front speed, population at a fixed time, or gross power.
- The gel (0.2 to 0.25% agar), the swimming hardware, the growth rate and the fuel supply are held fixed.
- The cue sits in its working window, roughly 1 to 100 µM aspartate.

Two limits belong beside it:

- **Total work.** With no deadline and no competitor, an unguided colony on a closed plate eventually consumes the same glycerol. For total work the requirement is defeated by waiting.
- **Amount of information.** The information rate was never measured in this system. A bound from a different system suggests real cells use about 2.4 times the minimum. How much information is needed is still open.

## The case and why I chose it

The case is navigated range expansion in Cremer et al. 2019. An E. coli colony spreads through soft agar on glycerol. A trace of aspartate, about 0.3% of the carbon by my arithmetic, acts as a cue that cells follow outward into unused glycerol.

| Case | Event | Signal before commitment | Outcome measured or bounded | Best alternative considered | Missing link | Source and location |
| --- | --- | --- | --- | --- | --- | --- |
| Navigated range expansion (chosen) | Colony spreads through 0.25% agar on 40 mM glycerol | Gradient of 100 µM aspartate, made by the colony’s own uptake | Front speed 3.2 against 0.6 to 0.9 mm/h; population at 15 h about 5 times larger (measured) | Receptor mutant in the same medium; wild type without cue; diffusion and growth ceiling | Information rate in the gel; conversion to watts | Cremer 2019, Fig. 2b, 2d, 4c; Ext. Data Fig. 1d, 5 |
| Gradient climbing in liquid | Cells climb a fixed shallow attractant gradient | 0.22 g² bits/s, g in mm⁻¹ | Drift speed, bounded by Eq. 1 | Ideal transducer; cells reach 0.65 of the bound | No fuel, fitness or energy return | Mattingly 2021, Eq. 1 |
| Betting bound | Population bets phenotypes on a random environment | Side information I(C;Y) | Loss of log growth rate, bounded by rate distortion | Proportional betting with zero information | Theory only; growth rate, not work; unlimited growth assumed | Moffett and Eckford 2022, Eq. 11, Sec. VI.A, Sec. XI |
| Honeybee dance | Colony forages on natural flower patches | Direction and distance in the waggle dance | Mass change 4 ± 55 g against −112 ± 45 g per period, significant only in winter; a later study found disoriented colonies lost 29% less weight | Odour-only recruitment, which brought about one third as many recruits | Sign of the effect varies with season and site; no information measure; no ceiling for the rival | Sherman and Visscher 2002, p. 921, Fig. 2b, Table 1; I’Anson Price 2019, Fig. 1A |
| Cyanobacterial clock | Growth under day and night cycles | Internal clock phase | Clock strains win only in competition under matching cycles; growth alone is equal | Arrhythmic and mismatched mutants | Return is relative fitness; original paper not read | Ma, Woelfle and Johnson 2012 (review) |
| Anticipatory regulation | One stimulus reliably precedes another | The earlier stimulus | Fitness gain from early response, as reported in the abstract | Not reconstructed | Abstract only; no calculation possible | Mitchell 2009 (abstract) |
| Marine nutrient patches | Bacteria exploit a short-lived nutrient patch | Gradient of the nutrient itself | About 3 times the nutrient exposure | Nonmotile cells | The cue is the fuel, so it fails the separate-fuel condition | Stocker 2008 |

I chose range expansion for four reasons.

1. The cue is separate from the fuel. The paper reports that growth rate is set by glycerol, with little contribution from aspartate, and that glycerol is not an attractant.
2. The less-informed rival was run in the same plates: a mutant lacking the aspartate receptor, and the wild type without the cue.
3. A sensor-free strategy has a known ceiling, the diffusion and growth wave speed. That gives the simpler strategy a fair and checkable chance.
4. The decisive number can be recomputed from the paper’s own measurements.

The honeybee case was the runner-up. Its return reaches stored food, but the sign of the effect changes between studies and the rival has no ceiling to test against.

## Necessity and rival, side by side

| Quantity | Guided | Best rival with less information | Where to check |
| --- | --- | --- | --- |
| Front speed | 3.2 mm/h; about 4 mm/h in the growth-rate series | 0.62 mm/h measured; about 0.9 mm/h for wild type without cue and for the receptor mutant with cue | Fig. 2b; Ext. Data Fig. 5; Ext. Data Fig. 1d (my readings) |
| Front radius at 15 h | about 33 mm | about 10.5 mm | Fig. 3b (my readings) |
| Population at 15 h | about 1.5 × 10⁸ cells | about 3 × 10⁷ cells, both rivals | Fig. 4c (my readings) |
| Ceiling with zero sensing, same gel, same cells | not applicable | 0.59 to 0.71 mm/h | My calculation from Ext. Data Fig. 3 and 5 |
| Ceiling if the gel cost nothing | not applicable | 1.5 to 1.8 mm/h | My calculation from liquid diffusivity in Ext. Data Fig. 3 |
| Ceiling with gel and tumbling both removed | not applicable | 4.0 to 4.8 mm/h | My calculation; changes medium and hardware |
| Glycerol consumed with unlimited time | all of it | all of it | My reasoning |
| Information used | at least 0.004 bits/s per pioneer cell, if the liquid bound transfers | zero | My extrapolation from Mattingly 2021, Eq. 1 |

**The case for necessity (published).** Cells that sense the aspartate gradient drift outward at about 0.9 µm/s at the front. The front outruns the diffusion and growth wave and leaves glycerol behind it for later growth. The authors call this foresight. The receptor mutant in the same medium gains nothing from the cue, and neither does the wild type when the cue is absent.

**The rival (my construction).** I gave the rival every option that needs no gradient sensing: retuned tumbling, mixed phenotypes, motility that depends on density or on the current cue level, and waiting. All but waiting change only how fast cells diffuse. None reaches the guided speed in the gel. Waiting matches the total but not the rate.

## The decisive calculation

A front driven only by random motility and growth moves at u = 2√(Dλ), where D is cell diffusivity and λ is growth rate.

- **Check of the published number.** With D = 41.5 µm²/s and λ = 0.59 per hour, I get 0.594 mm/h. The paper states 0.59 and observes 0.62 (Ext. Data Fig. 5). The claim reproduces.
- **What the rival would need.** Reaching 3.2 mm/h without drift needs D = u²/(4λ), about 1,030 to 1,200 µm²/s. That is 20 to 29 times the measured gel value and 3 to 5 times the liquid value for the same cells.
- **Why the ceiling covers every sensor-free strategy.** This step is my reasoning, not a published theorem for this system. The front is pulled by its sparse leading edge, where growth is already at its maximum. Without sensing there is no net drift, so no strategy can exceed 2√(Dλ) at the largest D it can reach.
- **Independent evidence on the largest D.** Wolfe and Berg 1989 tuned tumbling in cells with no chemotaxis machinery. More tumbling helped, by up to about 2.5 times in my reading of their Fig. 5. The best such strain still moved at under a tenth of the wild-type band speed. Cells that never tumble were trapped and moved at about 2% of it (p. 6974).

**The step I could not check.** No one has measured how many bits pioneer cells acquire in the gel. My figure rests on a bound derived for another strain in liquid, in gradients about ten times shallower. I treat it as an order of magnitude only.

## The assumption most likely to reverse the conclusion

The verdict assumes the return is counted against a clock. On a closed plate with no competitor, the unguided wave arrives later and consumes the same glycerol. For a plate of 45 mm radius, taken as an illustration, that is roughly 50 to 73 hours against 19. If work means total work with unlimited time, the verdict becomes requirement defeated.

The second assumption is that no sensor-free swimming pattern raises diffusivity in the gel twentyfold. Wolfe and Berg support it but tested only three tumbling levels and did not search for an optimum.

## The opposing position

The strongest argument against my verdict runs as follows.

- The paper never shows a deadline. Its fitness measure is population at a chosen time, which builds the clock into the result.
- The advantage is fragile. Wolfe and Berg found it vanished at 0.1 µM and at 0.1 to 1 mM aspartate (p. 6974, Fig. 4). Croze et al. 2011 found that at 0.35% agar even chemotactic cells spread as a plain diffusion and growth wave.
- With the gel and tumbling removed, the zero-information ceiling of 4.0 to 4.8 mm/h includes the target. The requirement is then a property of the gel, not of prediction as such.
- The guided front leaves most of the glycerol behind it. Cells that stay behind without following the cue may capture much of that fuel.

I find the first and last points the hardest to answer. They are the basis of the follow-up below.

## Published findings and my reconstruction

Published and read by me at the source:

- Guided and unguided front speeds, the diffusion and growth prediction, the population curves, and the statement that the receptor mutant gains nothing (Cremer 2019).
- Sensor-free mutants spread more slowly, tumbling helps in gel, and a non-adapting strain gains nothing from aspartate on glycerol plates (Wolfe and Berg 1989, pp. 6974 to 6977).
- The bound linking drift speed to information rate, and the efficiency of 0.65 (Mattingly 2021, Eq. 1).

My own reconstruction:

- Every value marked as my reading, taken from figure images.
- The ceilings for sensor-free strategies and the diffusivity needed to match the guided speed.
- The claim that waiting equalises total work.
- All bit estimates for the gel, and the 2.4 times figure for excess information.

## Unsuccessful approaches

- **Bits for the chosen system.** I found no measurement. Worth revisiting if single-cell tracking in gel under steep gradients exists.
- **Conversion to watts.** The yield values are in supplementary tables I could not open. Worth revisiting with the supplement in hand.
- **Applying the betting bound to this case.** The environment is not random draws and growth is limited by fuel. Worth revisiting if a spatial version of the bound exists.
- **A published search for the best sensor-free tumbling rate in gel.** I found only Wolfe and Berg’s three levels. Worth revisiting if a later study scanned tumble bias at matched growth rate.

## Recommended follow-up

I recommend one follow-up: find or design a head-to-head test in which sensing and non-sensing cells draw on the same glycerol in the same plate, and compare the share of fuel each captures.

- **If the sensing strain takes most of the fuel,** priority turns the rate advantage into a work advantage. The verdict strengthens to required for work wherever a competitor is present.
- **If non-sensing cells behind the front capture a comparable share,** the requirement is defeated for work even under competition. Information would then buy territory, not fuel.

A companion paper from the same group may bear on this (Liu et al. 2019, Nature 575:664). I cite it from recall and have not opened it. The choice of follow-up is yours.

## Review note

- **Claim.** In soft-gel range expansion, gradient sensing is required to capture work at the guided rate. It is not required to capture the same total work when time is unlimited. The amount of information needed is unmeasured.
- **Reason.** The unguided speed reproduces from the paper’s own numbers (Ext. Data Fig. 5). A sensor-free rival would need 20 to 29 times the measured diffusivity. Wolfe and Berg’s mutants show nothing close.
- **Challenge.** Waiting survives as a rival for total work. A sensor-free pattern with far higher diffusivity in gel, or evidence that cells behind the front capture the fuel, would reverse the conclusion.
- **Decision.** For you. I suggest the head-to-head comparison on shared fuel, because it settles whether rate becomes work.

## Sources and how far I read each

Read in full:

- Cremer J, Honda T, Tang Y, Wong-Ng J, Vergassola M, Hwa T. Chemotaxis as a navigation strategy to boost range expansion. Nature 575:658–663 (2019). doi:10.1038/s41586-019-1733-y. [Author manuscript, PMC6883170](https://pmc.ncbi.nlm.nih.gov/articles/PMC6883170/). Main text, methods and Extended Data captions read; figures read as images. Supplementary tables and code not opened.
- Wolfe AJ, Berg HC. Migration of bacteria in semisolid agar. Proc Natl Acad Sci USA 86:6973–6977 (1989). doi:10.1073/pnas.86.18.6973. [PMC297974](https://pmc.ncbi.nlm.nih.gov/articles/PMC297974/). Read from the copy you supplied.
- Sherman G, Visscher PK. Honeybee colonies achieve fitness through dancing. Nature 419:920–922 (2002). doi:10.1038/nature01127. Read from the copy you supplied.
- Croze OA, Ferguson GP, Cates ME, Poon WCK. Migration of chemotactic bacteria in soft agar: role of gel concentration. Biophys J 101:525–534 (2011). doi:10.1016/j.bpj.2011.06.023. Read from the copy you supplied, except the end of the appendix.

Read through targeted questions to a fetch tool, not line by line:

- Mattingly HH, Kamino K, Machta BB, Emonet T. Escherichia coli chemotaxis is information limited. Nat Phys 17:1426–1431 (2021). doi:10.1038/s41567-021-01380-3. [PMC8758097](https://pmc.ncbi.nlm.nih.gov/articles/PMC8758097/).
- Moffett AS, Eckford AW. Minimal informational requirements for fitness. Phys Rev E 105:014403 (2022). doi:10.1103/PhysRevE.105.014403. arXiv:2112.02193.
- I’Anson Price R, Dulex N, Vial N, Vincent C, Grüter C. Honeybees forage more successfully without the dance language in challenging environments. Sci Adv 5:eaat0450 (2019). doi:10.1126/sciadv.aat0450.
- Ma P, Woelfle MA, Johnson CH. An evolutionary fitness enhancement conferred by the circadian system in cyanobacteria. Chaos Solitons Fractals 50:65–74 (2012). PMC3633149.
- Stocker R, Seymour JR, Samadani A, Hunt DE, Polz MF. Rapid chemotactic response enables marine bacteria to exploit ephemeral microscale nutrient patches. Proc Natl Acad Sci USA 105:4209–4214 (2008). doi:10.1073/pnas.0709765105.
- Mattingly HH and colleagues. E. coli chemosensing accuracy is not limited by stochastic molecule arrivals. Nat Phys (2026). doi:10.1038/s41567-025-03111-4.

Not read, or abstract only:

- Mitchell A and colleagues. Adaptive prediction of environmental changes by microorganisms. Nature 460:220–224 (2009). doi:10.1038/nature08112. Abstract only.
- Kussell E, Leibler S. Phenotypic diversity, population growth, and information in fluctuating environments. Science 309:2075–2078 (2005). doi:10.1126/science.1114383. Read in part.
- Woelfle 2004, Dornhaus and Chittka 2004, and Liu et al. 2019. Not opened; named from recall or from reviews.

## Appendix: technical detail

**Units.** Front speed is in mm/h. Speed sets the area reached, area sets the glycerol reached, and glycerol sets the population. Population at a fixed time is the last quantity the paper measures. Gross power needs the yield and the cell mass, which I could not check. Using 0.3 pg dry mass per cell and a yield of 0.45 g per g glycerol, both my assumptions, the plate-wide rates at 15 h are roughly 0.2 mW guided against 0.03 mW unguided. The ratio of about 8 comes from slopes I read off Fig. 4c and is rough.

**Setup, from the paper.** Strain HE206, a motile variant of E. coli K-12 NCM3722. Agar 0.25%, 37 °C, 40 mM glycerol with 100 µM aspartate. The receptor mutants are HE213 and HE505. The unguided expansion in Ext. Data Fig. 5 was run once, at 1 mM glycerol.

**Diffusivities, from Ext. Data Fig. 3 and 5.** In agar: 41.5 and 51.1 µm²/s. In liquid: 260 to 320 µm²/s. The gel lowers diffusivity about sixfold.

**Ceilings, my calculations, for λ = 0.59 to 0.69 per hour.**

| Assumed diffusivity | Value in µm²/s | Front speed in mm/h |
| --- | --- | --- |
| Measured in gel | 41.5 to 51.1 | 0.59 to 0.71 |
| Liquid value, same cells | 260 to 320 | 1.5 to 1.8 |
| No gel and no tumbling, D = v²/(6 Dr) | 1,900 to 2,400 | 4.0 to 4.8 |
| Needed to match 3.2 mm/h | 1,030 to 1,200 | 3.2 |

The last free-swimming row uses a run speed of 22.6 to 25 µm/s and rotational diffusion of 0.0441 rad²/s from Mattingly 2021. Croze et al. fitted 5.7 mm²/h, about 1,580 µm²/s, for cells without agar, which is of the same order.

**Why the gel value is hard to raise, my estimate.** Wolfe and Berg saw runs in agar of less than one to several micrometres (p. 6976). With D ≈ vℓ/3 and ℓ = 5 µm, D is about 40 µm²/s, which matches the measured values. Reaching 1,000 µm²/s would need free runs of about 130 µm in a gel whose pores are about 1 µm.

**Reacting to the current cue level without comparing over time, my estimate.** Motility that depends on local concentration produces a drift of at most D divided by the gradient length. With 51 µm²/s over 1.5 mm that is 0.03 µm/s, against 0.9 µm/s measured for guided cells.

**Smaller information budgets, my extrapolation.** In the model, front speed rises roughly linearly with the chemotactic coefficient (Fig. 3b). Mattingly’s bound makes drift scale with the square root of the information rate. Half the information would then give about 2.5 mm/h and one tenth about 1.4 mm/h. Cells reach 0.65 of the bound, so an ideal transducer would need 0.65² = 0.42 of the information for the same drift.

**Bits, my extrapolation.** Inverting Eq. 1 of Mattingly 2021 with f = 0.531, v₀ = 22.6 µm/s and Dr = 0.0441 rad²/s:

- Measured front drift of 0.9 µm/s needs at least 0.004 bits/s, or 0.010 bits/s at the observed efficiency. That is roughly 18 to 43 bits per cell per generation.
- The model’s peak drift of 3.8 µm/s needs at least 0.08 bits/s.
- At body temperature the Landauer cost of 0.01 bits/s is about 3 × 10⁻²³ W, against about 2 × 10⁻¹² W of glycerol throughput per cell.

The transfer is weak. Mattingly measured strain RP437 in liquid at 22 °C in gradients of 0.1 to 0.4 mm⁻¹. The front gradient here is about 4.6 mm⁻¹ by my reading of Fig. 4a, in gel at 37 °C, and the authors state their theory holds only in shallow gradients.

**Forecasts hidden in the setup.**

- The receptor’s specificity for aspartate is inherited, and so is the tumbling pattern that suits the gel.
- The gradient is a shared signal, written by the population’s own uptake. The action creates the event it predicts.
- The receptor mutant keeps its other sensors, so the unguided control is not a strictly zero-information cell.
- The unguided fronts in Ext. Data Fig. 1d run about 30% above the simple prediction, so some residual guidance may remain.

**Other figure readings, mine.** Wolfe and Berg Fig. 4: wild-type radius at 20 h about 1 cm without aspartate and about 4 cm at 10 µM. Fig. 5: best sensor-free tumbling strain about 0.65 mm/h against about 8 mm/h for the wild-type first band on tryptone.

**Final check.** A sceptical reader can reproduce the decisive comparison from Ext. Data Fig. 5 with one line of arithmetic. They cannot reproduce the bit estimates without accepting the transfer between systems.
