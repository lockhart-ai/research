# What we already know

Results established before the current line of iterations. Every brief names
the entries it builds on, and every review checks a new finding against this
file and against `literature/alerts.md` before it is called new.

Three sources:

1. The July 2026 manuscript, "Self-financing predictive information in driven
   systems" (`legacy/july-2026-manuscript/`). Entries K01 to K13 below.
2. The legacy ladder, arms-race and coordination models (`legacy/`). Their
   findings are P01 to P04 in `principles.md`, with dead ends X01 to X06.
3. The literature. See `literature/map.md`, `literature/alerts.md`, and the
   reference guide in `literature/sources/` (101 works, each with a use and a check).

Notation from the manuscript: S is the system's state, X the environment.
m = I(S_t; X_t) is memory, q = I(S_t; X_{t+1}) is predictive information, and
m - q is the non-predictive remainder.

## From the July 2026 manuscript

| ID | Result | Conditions | What it means for the programme |
| --- | --- | --- | --- |
| K01 | Predictive ceilings: q is at most the smaller of m and the environment's own one-step predictability I(X_t; X_{t+1}). (Proposition 1) | The environment evolves without feedback from the system and without shared noise. | A system built from the past cannot out-predict the environment's own statistics. Any iteration that finds this has rediscovered it. |
| K02 | Future-block degeneracy: predicting a longer stretch of the future adds nothing beyond the next step. (Proposition 2) | First-order Markov environment, no feedback. | A richer horizon needs an environment with hidden state, spatial structure, or feedback from the system. Results in plain Markov drives cannot show growth of reach. |
| K03 | Generic response channels are predictive: when the drive is temporally correlated, the channels with q = 0 form a lower-dimensional set. (Proposition 3) | Unconstrained channel geometry. Not a statement about physical dynamics. Seeds are second order in the perturbation, so they may be very weak. | Acquisition should be expected almost everywhere. The open part is whether physical dynamics retain and use it. |
| K04 | Still's relation: the work dissipated in the work step, in units of kT, equals m - q. Over a full protocol, m - q is a lower bound on total dissipation. (Lemma 1; Still et al. 2012) | A system driven by an external signal in contact with a heat bath. The signal is not affected by the system. Dissipation is defined against free energy conditional on the signal. Checked against the paper by L003. | The thermodynamic cost of memory that does not predict. Basis of leaf 1.3. |
| K05 | Fixed-memory gradient: at fixed memory and protocol, one more predictive nat lowers dissipated power by one kT per update. Only a fraction, the recoverability, becomes usable power, and that fraction has to be realised separately. (Corollary 1) | Fixed total memory, no change in harvesting, residual loss or operating cost. | Lower dissipation is not usable work until a mechanism makes it so. |
| K06 | Capacity expansion gets no direct benefit from Still's relation: when memory grows along with prediction, the Still term vanishes. Prediction then pays only through additional harvesting, lower residual loss or lower operating cost. (Sections 3 and 7.4) | Path along which added memory is fully predictive. | Efficiency can finance refinement within fixed capacity. It cannot finance open-ended growth. That needs access to further supply, which is why the programme's claim rests on access. |
| K07 | Selection and construction separate exactly: the change in mean predictive information is its covariance with persistence rate plus the mean within-lineage change. Selection cannot create values beyond those variation already supplies. (Theorems 1 and 2) | Normalised population model with fast response relative to design change. | A rising mean under selection does not show that prediction builds more prediction. |
| K08 | Acceleration is not self-amplification: under pure selection with linear fitness the mean can accelerate, in proportion to the third central moment. (Section 4.1) | Pure selection, fixed fitness function. | Growth laws of a mean or a frontier cannot by themselves identify self-reinforcement. Compare dead end X01. |
| K09 | Threshold: with reinvestment at fraction eta, return alpha per nat, construction cost l per nat, loss rate lambda and a ceiling Q, predictive information persists exactly when eta * alpha / (l * lambda) exceeds one, and then settles at Q(1 - 1/R). (Theorem 3) | The stated logistic reinvestment law. Not derived from Still's relation alone. | The self-financing condition of leaf 1.4. Same as P05. |
| K10 | Best reinvestment: when returns are delayed and stay with the investing lineage, long-run growth is greatest at eta equal to the inverse square root of the return number. At any instant, less reinvestment grows faster. (Theorem 4) | Private, vertically inherited returns. Sharing or resetting each generation can move or remove the optimum. | Reinvestment needs the return to stay with whoever paid. Bears on leaf 3.3. |
| K11 | A physical realisation exists: matched predictive and nuisance memory slots with identical sensing energetics, an exact Still work step with recovery, and a 402-state resource network that converts nuisance slots to predictive ones. All energy and current balances close with positive entropy production, and the best measured allocation is 0.504 against a predicted 0.5. (Section 6) | Mean-power level, not pathwise. Externally clocked. Fixed number of slots. Every slot is given the same fixed external work account, so the saving is a smaller loss out of a supply provided from outside. | Existence of a bounded self-financing loop driven by the Still saving alone. See KL01 for why the external account matters. |
| K12 | A matched intervention tests function: switch which feature a slot tracks, from persistent to refreshed, while holding the sensing energetics and present memory fixed. Predictive information and the work account change by the Still amount. (Section 8) | The matched-slot construction, with the recovery protocol. Without recovery the two kinds of slot differ by the full difference in quench work, 1.192 kT at the manuscript's parameters, against a Still amount of 0.379 kT. | A template for the function step: remove the predictive content, hold everything else fixed, and measure the change. The size of the change depends on what happens to the post-quench free energy. |
| K13 | What the manuscript says it does not show: spontaneous seeding (the predictive direction was designed in), an autonomous clock, open-ended capacity, a population of inherited copies, and the effect of shared returns. (Sections 6.7, 9, 10) | | These are the gaps the current programme addresses: seeding is acquisition and function under self-organisation, and open-ended capacity is self-reinforcement. |

## From the literature, load-bearing for the next steps

Each of these was read by a literature request, at the level stated in its
note. They are listed here because a model or derivation that ignored them
would repeat known ground or contradict it.

| ID | Result | Source and reading | What it means for the programme |
| --- | --- | --- | --- |
| KL01 | At a single temperature, information cannot return more work than it costs: the best case is break-even, and with partial observation the optimum is to store nothing. Net gain needs a second source of fluctuations out of equilibrium with the first. | Still 2020 (full text); Still and Daimer 2022 (main text); Leighton, Ehrich and Sivak 2024 for autonomous systems (read in part). Alerts C2 and C10. | Any claim that a subsystem gains by predicting has to name the two sources in the model. A saving from prediction is a smaller loss out of a supply that something else provides. |
| KL02 | Retaining only the relevant part of an observation is the minimiser of a dissipation bound, with the trade-off set by a ratio of temperatures. That a system adopts this map is assumed, not derived. | Still 2020 (full text). Alert C13. | Compression follows from thermodynamics only as an optimum. Why a self-organised system would reach it is open. Bears on leaf 4.2. |
| KL03 | Optimal memory duration grows sublinearly, as the square root in the agent's reading, with environmental persistence. When the organism can change that persistence, memory lengthens if the return is private and shortens if it is shared. | Lee, Flack and Krakauer 2024 (published text read in full). Alert A6. Assumes a one-parameter filter and no cost of memory. | The nearest existing model of feedback between a system and the predictability of its environment. Agrees with K10 that the return must stay with whoever paid. It settles or unwinds; it does not show open-ended growth. |
| KL04 | Persistence that depends on a record of the environment has been shown in Gray-Scott spots with designed memory chemistry, and in an undesigned multistable reaction network where success is spread at a competitor's expense. Neither measures information, ablates the record at fixed cost, or accounts for energy. Both saturate. | Bartlett and Louapre 2022 (full text with supplement); Rivoire and Bunin 2026 and Bunin and Rivoire 2025 (preprint versions in full). Alerts A1, A2, C7. | Function is not untouched ground. What remains is the measured version: bits, a curve of advantage against bits, an ablation at fixed cost, supply converted and dissipation, a self-bounded subsystem. |
| KL05 | For replicators with no sensors in a fluctuating environment, the bound on production rises in proportion to the mutual information between a chemical trace and the next environment, and only for positively correlated environments. | Pinero et al. 2026 (through a tool's account of the preprint). Alert A3. | A derived curve of return against bits for one physical setting. Bears on leaf 1.1. Silent on cost and on accumulation. |
| KL06 | Still's equality between dissipation and non-predictive memory holds for a free-running system, but only for the work step, and free-running relaxation cannot follow a changing input. | Still et al. 2012 (full text); alert C14. | The equality itself needs no experimenter. Recovering the saving does. |

## What iteration I001 adds to these

I001 gives a physical instance of K01 to K03 in a self-organised
reaction-diffusion system and verifies the bound of K01 under every variation
tried. It also locates where their shared assumption fails: the feed has no
feedback from the subsystems, but the substrate does, because the subsystems
deplete it. The substrate is therefore the part of the environment where the
ceilings of K01 and K02 need not hold.

## How the legacy models fit

They showed how a population moves through a sequence of opportunities that
was arranged by hand (P01 to P04). Together with K06 they are why the
programme's central problem is where further opportunities come from.
