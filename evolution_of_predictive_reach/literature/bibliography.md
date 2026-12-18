# Bibliography: index of the reference guide

Built for literature request L003 on 2026-12-17 from
`sources/predictive_reach_reference_guide_v2.0_2026-12-17.pdf` (version 2.0,
28 pages). One row per external work in the guide: 101 rows, in the guide's
own order and under its own page headings.

## How to read this file

- **Key** is the citation key as the guide gives it. To find a work, search
  this file for its key, an author name or a word from the title.
- **Reference** and **DOI or link** are the guide's details, taken as
  given. They were not checked against the papers. The 92 DOIs the guide
  prints were resolved once against Crossref's records; the outcome is
  under "Citation details" below.
- **Guide's tag** is the label the guide prints beside the entry (core,
  model, bound, and so on, with "supplied", "added", "matched", "preprint"
  or "notes" where the guide adds one).
- **Use** and **Check** are our short paraphrases of the guide's two lines
  for the work. For the guide's own wording, and its page and figure
  pointers, open the guide.
- **Bears on** is given once per heading. The guide files each page under
  a numbered section of the programme owner's charter (for example
  "charter 03 · mechanism"); we give that as printed. The mapping to parts
  of the root question, and to leaves, is ours. Leaf numbers are used only
  in the senses in which `map.md`, `alerts.md` and the L003 brief already
  use them, because the question tree itself is not in this repository.
  Treat the mapping as a first sorting, not a reading of each paper.
- **Note or map** says where the work already appears in this folder:
  a note in `notes/`, a linked citation in `map.md`, an entry in
  `alerts.md`, or a row in `leads.md`. "neither" means no note and not in
  the map.

## Counts

| | Works |
| --- | --- |
| External works in the guide | 101 |
| With a DOI printed in the guide | 92 |
| Cited in the L001 map (13 linked, plus Still et al. 2012 named without a link) | 14 |
| Not cited in the L001 map | 87 |
| With a note in `notes/` before L003 (`pinero2026`, `kolchinsky2018`, `sowinski2023`) | 3 |
| With a note after L003 (adds `still2012`, `still2020`, `still2022`, `ehrich2023`) | 7 |
| In neither a note nor the map, after L003 | 86 |
| of which listed in L001's `leads.md` (`lan2012`, `ueltzhoeffer2021`, `biehl2021`) | 3 |
| Works linked in the L001 map that the guide lacks | 88 |

## The guide's works

### Work from prediction

Guide heading: charter 03 · mechanism. Bears on (our assignment): Function; cost (Q1.2, Q1.3).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `still2012` | Still et al. (2012). Thermodynamics of prediction. Physical Review Letters, 109 (12), 120604. | [10.1103/PhysRevLett.109.120604](https://doi.org/10.1103/PhysRevLett.109.120604) | core | Ties the loss in each work step to stored information that does not predict the next drive value. | Preprint Eqs. 14 and 18; the total has only a lower bound; turning the saving into work needs a mechanism. | note: `still2012-prediction`; map (named, no link) |
| `still2020` | Still (2020). Thermodynamic Cost and Benefit of Memory. Physical Review Letters, 124, 050601. | [10.1103/PhysRevLett.124.050601](https://doi.org/10.1103/PhysRevLett.124.050601) | core | Sets the cost of storing an observation against the work its relevant part can return. | Say what the device sees and which variable the work depends on. | note: `still2020-memory`; map |
| `boyd2017` | Boyd et al. (2017). Leveraging environmental correlations: the thermodynamics of requisite variety. Journal of Statistical Physics, 167 (6), 1555–1585. | [10.1007/s10955-017-1776-0](https://doi.org/10.1007/s10955-017-1776-0) | core, supplied | How a ratchet's memory limits the work it can draw from correlated input. | Say which inputs and designs need memory; a bound may not be reachable. | neither |
| `boyd2017engines` | Boyd et al. (2017). Correlation-powered information engines and the thermodynamics of self-correction. Physical Review E, 95, 012152. | [10.1103/PhysRevE.95.012152](https://doi.org/10.1103/PhysRevE.95.012152) | model | Engines built to use temporal patterns where single symbols are unbiased. | A test case for a gate; gives no general price for an extra memory state. | neither |
| `mandal2012` | Mandal & Jarzynski (2012). Work and information processing in a solvable model of Maxwell's demon. Proceedings of the National Academy of Sciences, 109 (29), 11641–11645. | [10.1073/pnas.1204263109](https://doi.org/10.1073/pnas.1204263109) | model | Solvable autonomous demon with a full account of work and of changes to a bit tape. | Count the outgoing tape when costing fresh input. | neither |
| `still2022` | Still & Daimer (2022). Partially observable Szilárd engines. New Journal of Physics, 24, 073031. | [10.1088/1367-2630/ac6b30](https://doi.org/10.1088/1367-2630/ac6b30) | model | Partial observation and the choice of what an engine should store. | Match its observations and allowed actions to those of the engine proposed. | note: `still2022-szilard` |

### Physical accounting

Guide heading: charter 03 · mechanism. Bears on (our assignment): Cost (Q1.3).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `landauer1961` | Landauer (1961). Irreversibility and heat generation in the computing process. IBM Journal of Research and Development, 5 (3), 183–191. | [10.1147/rd.53.0183](https://doi.org/10.1147/rd.53.0183) | bound | Heat cost of logically irreversible operations, under physical assumptions. | A cost per erasure is not an upkeep charge per bit per second. | neither |
| `bennett1982` | Bennett (1982). The thermodynamics of computation—a review. International Journal of Theoretical Physics, 21 (12), 905–940. | [10.1007/BF02084158](https://doi.org/10.1007/BF02084158) | review | Reversible computation and where information has to be thrown away. | Follow initialisation, kept intermediate records and the final reset. | neither |
| `parrondo2015` | Parrondo et al. (2015). Thermodynamics of information. Nature Physics, 11 (2), 131–139. | [10.1038/nphys3230](https://doi.org/10.1038/nphys3230) | review | Review: measurement, feedback and information as a thermodynamic resource. | State whose memory is counted and how the cycle closes. | neither |
| `friis2016` | Friis et al. (2016). Energetics of correlations in interacting systems. Physical Review E, 93, 042135. | [10.1103/PhysRevE.93.042135](https://doi.org/10.1103/PhysRevE.93.042135) | bound | Energy cost of creating correlations between interacting subsystems. | Interaction energy can alter an account based on mutual information alone. | neither |
| `seifert2012` | Seifert (2012). Stochastic thermodynamics, fluctuation theorems and molecular machines. Reports on Progress in Physics, 75, 126001. | [10.1088/0034-4885/75/12/126001](https://doi.org/10.1088/0034-4885/75/12/126001) | review | Review: trajectories, entropy production and driven molecular machines. | A second-law inequality gives no rate of evolutionary change. | neither |
| `wolpert2019` | Wolpert (2019). The stochastic thermodynamics of computation. Journal of Physics A: Mathematical and Theoretical, 52, 193001. | [10.1088/1751-8121/ab0850](https://doi.org/10.1088/1751-8121/ab0850) | review | Review: cost of computation as a function of input distribution and implementation. | Compare implementations of one task before calling a cost unavoidable. | neither |

### Autonomous systems

Guide heading: charter 03 · mechanism. Bears on (our assignment): Function without an external controller (Q1.2).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `horowitz2014` | Horowitz & Esposito (2014). Thermodynamics with continuous information flow. Physical Review X, 4, 031015. | [10.1103/PhysRevX.4.031015](https://doi.org/10.1103/PhysRevX.4.031015) | method | Entropy balances for coupled stochastic systems exchanging information continuously. | Check the assumed transition structure before splitting flows between parts. | map |
| `hartich2014` | Hartich et al. (2014). Stochastic thermodynamics of bipartite systems: transfer entropy inequalities and a Maxwell's demon interpretation. Journal of Statistical Mechanics: Theory and Experiment, 2014 (02), P02016. | [10.1088/1742-5468/2014/02/P02016](https://doi.org/10.1088/1742-5468/2014/02/P02016) | bound | Information transfer and thermodynamic inequalities in bipartite systems. | Transfer entropy, change in mutual information and power are different quantities. | neither |
| `ehrich2023` | Ehrich & Sivak (2023). Energy and information flows in autonomous systems. Frontiers in Physics, 11, 1108357. | [10.3389/fphy.2023.1108357](https://doi.org/10.3389/fphy.2023.1108357) | review | Review: energy and information flows between autonomous subsystems. | Find the reservoir that finally pays for each current. | note: `ehrich2023-autonomous-flows`; map |
| `grelier2024` | Grelier et al. (2024). Unlocking the potential of information flow: maximizing free-energy transduction in a model of an autonomous rotary molecular motor. Physical Review E, 109, 034115. | [10.1103/PhysRevE.109.034115](https://doi.org/10.1103/PhysRevE.109.034115) | model | Coupling and information flow in free-energy transduction by a model rotary motor. | A good operating point does not explain where the coupling came from or what it costs to keep. | neither |
| `penocchio2022` | Penocchio et al. (2022). Information thermodynamics for deterministic chemical reaction networks. The Journal of Chemical Physics, 157 (3), 034110. | [10.1063/5.0094849](https://doi.org/10.1063/5.0094849) | method | Information thermodynamics for deterministic chemical reaction networks. | Fix the chemical partition and the driving before using a subsystem balance. | map; leads |
| `boyd2018` | Boyd et al. (2018). Thermodynamics of Modularity: Structural Costs Beyond the Landauer Bound. Physical Review X, 8, 031036. | [10.1103/PhysRevX.8.031036](https://doi.org/10.1103/PhysRevX.8.031036) | bound | Local processing can dissipate correlations that lie outside a module's own inputs. | Count correlations lost at the joins between separately designed parts. | neither |

### Sensing and implementation

Guide heading: charter 03 · mechanism. Bears on (our assignment): Cost (Q1.3).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `lan2012` | Lan et al. (2012). The energy-speed-accuracy tradeoff in sensory adaptation. Nature Physics, 8, 422–428. | [10.1038/nphys2276](https://doi.org/10.1038/nphys2276) | trade-off | Speed, accuracy and energy use in sensory adaptation. | Carry the trade-off over only after matching the adaptation task. | leads |
| `barato2013` | Barato et al. (2013). Information-theoretic versus thermodynamic entropy production in autonomous sensory networks. Physical Review E, 87, 042104. | [10.1103/PhysRevE.87.042104](https://doi.org/10.1103/PhysRevE.87.042104) | model | Information gain against entropy production in autonomous sensors. | An information rate is not a power bill. | neither |
| `hartich2016` | Hartich et al. (2016). Sensory capacity: an information theoretical measure of the performance of a sensor. Physical Review E, 93, 022116. | [10.1103/PhysRevE.93.022116](https://doi.org/10.1103/PhysRevE.93.022116) | method | How much of the information in a sensor's history its present state holds. | What the state says about the future needs its own test. | map |
| `goldt2017` | Goldt & Seifert (2017). Stochastic thermodynamics of learning. Physical Review Letters, 118 (1), 010601. | [10.1103/PhysRevLett.118.010601](https://doi.org/10.1103/PhysRevLett.118.010601) | bound | Information learned by a physical learner against thermodynamic cost, in one model. | Depends on how learner and environment interact. | map |
| `owen2019` | Owen et al. (2019). Number of hidden states needed to physically implement a given conditional distribution. New Journal of Physics, 21, 013022. | [10.1088/1367-2630/aaf81d](https://doi.org/10.1088/1367-2630/aaf81d) | bound | Number of hidden states needed to realise a given stochastic operation. | An input-output table can hide machinery; a state count does not price running it. | neither |

### Cues, growth and production

Guide heading: charter 03 · mechanism. Bears on (our assignment): Function (Q1.1).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `kelly1956` | Kelly (1956). A new interpretation of information rate. Bell System Technical Journal, 35 (4), 917–926. | [10.1002/j.1538-7305.1956.tb03809.x](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x) | core | Side information and optimal log growth in a betting problem. | The equality holds only for suitable bets and payoffs. | neither |
| `donaldson2010` | Donaldson-Matasci et al. (2010). The fitness value of information. Oikos, 119 (2), 219–230. | [10.1111/j.1600-0706.2009.17781.x](https://doi.org/10.1111/j.1600-0706.2009.17781.x) | bridge | How environmental information becomes long-run fitness under given biological choices. | The set of available actions fixes what a cue is worth. | neither |
| `rivoire2011` | Rivoire & Leibler (2011). The value of information for populations in varying environments. Journal of Statistical Physics, 142 (6), 1124–1166. | [10.1007/s10955-011-0166-2](https://doi.org/10.1007/s10955-011-0166-2) | core | Value of information across population models in varying environments. | Private or shared signals, inheritance and reproductive limits change the answer. | map |
| `moffett2022` | Moffett & Eckford (2022). Minimal informational requirements for fitness. Physical Review E, 105, 014403. | [10.1103/PhysRevE.105.014403](https://doi.org/10.1103/PhysRevE.105.014403) | core | Rate-distortion view of how much information a target fitness needs. | Define payoff, environment and feasible responses before claiming necessity. | neither |
| `marzen2018` | Marzen & Crutchfield (2018). Optimized bacteria are environmental prediction engines. Physical Review E, 98 (1), 012408. | [10.1103/PhysRevE.98.012408](https://doi.org/10.1103/PhysRevE.98.012408) | model | Delayed phenotype choice in bacteria linked to predictive information and growth. | Theoretical; the assumed delay and growth law need empirical test. | map |
| `pinero2026` | Piñero et al. (2026). Information bounds production in replicator systems. Communications Physics, 9, 120. | [10.1038/s42005-026-02527-5](https://doi.org/10.1038/s42005-026-02527-5) | bound | Bound on productivity gains of replicators from information about the environment. | Keep the system-specific conversion factor; productivity is not predictive reach. | note: `pinero2026-information-production`; map; alerts |

### Compression and payoff

Guide heading: charter 02 · measurement. Bears on (our assignment): Generalisation (Q4.2); Q3.1.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `shannon1959` | Shannon (1959). Coding theorems for a discrete source with a fidelity criterion. IRE National Convention Record, Part 4, 7, 142–163. | none given | method, added | Lossy coding for a source under a fidelity criterion. | A rate bound for coding does not fix an individual's physical memory. | neither |
| `weissman2016` | Weissman (2016). EE 376A: Information Theory, Lecture Notes. Stanford University. | none given | guide, notes | Lecture notes leading to the rate-distortion function and its convexity. | Check allowed channels and mixing before inferring diminishing returns. | neither |
| `weissman2015` | Weissman (2015). EE376A Information Theory, Lecture 19: Joint Source-Channel Coding Examples. Stanford University. | none given | guide, notes | Worked examples of joint source-channel coding, including binary distortion. | An example sheet; the general theory is in the full notes. | neither |
| `taylor2007` | Taylor et al. (2007). Information and fitness. arXiv, 0712.4382. | arXiv:0712.4382 (no link in the guide) | bridge, preprint | Information cost of reaching a fitness target in a biological decision problem. | A preprint; check the task before comparing optima. | neither |
| `tishby1999` | Tishby et al. (1999). The information bottleneck method. Proceedings of the 37th Annual Allerton Conference on Communication, Control, and Computing, 368–377. | none given | method, added | Compression that keeps information about a chosen relevant variable. | The choice of relevant variable still needs a biological reason. | neither |
| `chechik2005` | Chechik et al. (2005). Information Bottleneck for Gaussian Variables. Journal of Machine Learning Research, 6, 165–188. | none given | model | Gaussian bottleneck solved, with switches in which modes are kept. | Such switches happen within a fixed task and need not open a new energy source. | neither |

### Prediction and reach

Guide heading: charter 02 · measurement. Bears on (our assignment): Generalisation (Q4).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `bialek2001` | Bialek et al. (2001). Predictability, complexity, and learning. Neural Computation, 13 (11), 2409–2463. | [10.1162/089976601753195969](https://doi.org/10.1162/089976601753195969) | core | Past-future information and learning; logarithmic scaling in regular parametric cases. | Sample length and guaranteed forecast horizon are different variables. | map |
| `shalizi2001` | Shalizi & Crutchfield (2001). Computational mechanics: pattern and prediction, structure and simplicity. Journal of Statistical Physics, 104 (3–4), 817–879. | [10.1023/A:1010388907793](https://doi.org/10.1023/A:1010388907793) | core | Causal states: histories grouped by the predictions they imply. | State complexity and predictive information can differ for the same source. | neither |
| `crutchfield2003` | Crutchfield & Feldman (2003). Regularities unseen, randomness observed: Levels of entropy convergence. Chaos, 13 (1), 25–54. | [10.1063/1.1530990](https://doi.org/10.1063/1.1530990) | method | Entropy convergence and structure hidden at short history lengths. | Use Propositions 8 and 11 to check the priced ladder's accounting. | neither |
| `marzen2016` | Marzen & Crutchfield (2016). Predictive Rate-Distortion for Infinite-Order Markov Processes. Journal of Statistical Physics, 163, 1312–1338. | [10.1007/s10955-016-1520-1](https://doi.org/10.1007/s10955-016-1520-1) | method | Causal states used for compressed prediction when long histories matter. | A short observed suffix can miss structure held in a finite internal state. | neither |
| `kawan2018` | Kawan (2018). Exponential state estimation, entropy and Lyapunov exponents. Systems & Control Letters, 113, 78–85. | [10.1016/j.sysconle.2018.01.011](https://doi.org/10.1016/j.sysconle.2018.01.011) | bound | Information rate for increasingly accurate state estimation, tied to dynamical expansion. | Match error criterion and time horizon before carrying over a scaling law. | neither |

### Selection and complexity

Guide heading: charter 07 · standards. Bears on (our assignment): Self-reinforcement: standards of evidence (K07, K08).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `price1970` | Price (1970). Selection and covariance. Nature, 227 (5257), 520–521. | [10.1038/227520a0](https://doi.org/10.1038/227520a0) | method | Change in a mean trait split into selection and transmission. | A covariance with fitness says nothing about the maximum. | neither |
| `gardner2020` | Gardner (2020). Price's equation made clear. Philosophical Transactions of the Royal Society B, 375 (1797), 20190361. | [10.1098/rstb.2019.0361](https://doi.org/10.1098/rstb.2019.0361) | guide | How to choose entities, traits and descendants in the Price equation. | Record the population unit before reading a selection term. | neither |
| `frank2012` | Frank (2012). Natural selection. IV. The Price equation. Journal of Evolutionary Biology, 25 (6), 1002–1019. | [10.1111/j.1420-9101.2012.02498.x](https://doi.org/10.1111/j.1420-9101.2012.02498.x) | review | How different partitions of evolutionary change alter its interpretation. | An identity needs a causal model of where the advantage comes from. | neither |
| `grafen2021` | Grafen (2021). A simple completion of Fisher's fundamental theorem of natural selection. Ecology and Evolution, 11 (2), 735–742. | [10.1002/ece3.6918](https://doi.org/10.1002/ece3.6918) | method | The selection part of fitness change in Fisher's theorem. | Environmental change can move total fitness while the selection part is positive. | neither |
| `schneider2000` | Schneider (2000). Evolution of biological information. Nucleic Acids Research, 28 (14), 2794–2799. | [10.1093/nar/28.14.2794](https://doi.org/10.1093/nar/28.14.2794) | model | Model of evolving binding sites that tracks information gain. | Sequence specificity is a narrower question than forecasting across tasks. | neither |
| `adami2000` | Adami & Cerf (2000). Physical complexity of symbolic sequences. Physica D: Nonlinear Phenomena, 137 (1–2), 62–69. | [10.1016/S0167-2789(99)00179-7](https://doi.org/10.1016/S0167-2789%2899%2900179-7) | method | Physical complexity: information in a sequence relative to an environment. | Say what the sequence is informative about before comparing with a predictor. | neither |

### Entry and heredity

Guide heading: charter 04 · emergence. Bears on (our assignment): Acquisition; scope (physics alone or heredity assumed).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `kauffman1986` | Kauffman (1986). Autocatalytic sets of proteins. Journal of Theoretical Biology, 119 (1), 1–24. | [10.1016/S0022-5193(86)80047-9](https://doi.org/10.1016/S0022-5193%2886%2980047-9) | model | When a set of polymers could collectively catalyse its own production. | Check whether the organisation can pass on distinct variants. | neither |
| `eigen1971` | Eigen (1971). Selforganization of matter and the evolution of biological macromolecules. Naturwissenschaften, 58 (10), 465–523. | [10.1007/BF00623322](https://doi.org/10.1007/BF00623322) | model | Replication fidelity, variation and selection of macromolecular sequences. | Assumes a copying mechanism and leaves its origin open. | neither |
| `vasas2010` | Vasas et al. (2010). Lack of evolvability in self-sustaining autocatalytic networks constraints metabolism-first scenarios for the origin of life. Proceedings of the National Academy of Sciences, 107 (4), 1470–1475. | [10.1073/pnas.0912628107](https://doi.org/10.1073/pnas.0912628107) | challenge | Limited evolvability in a model of self-sustaining autocatalytic networks. | A test of the step from persistence to heredity; other networks may differ. | neither |
| `england2013` | England (2013). Statistical physics of self-replication. The Journal of Chemical Physics, 139 (12), 121923. | [10.1063/1.4818538](https://doi.org/10.1063/1.4818538) | bound | Heat dissipation related to the probability and durability of self-replication. | Presupposes replication; gives no rate for its first appearance. | neither |
| `ueltzhoeffer2021` | Ueltzhöffer et al. (2021). A Drive towards Thermodynamic Efficiency for Dissipative Structures in Chemical Reaction Networks. Entropy, 23 (9), 1115. | [10.3390/e23091115](https://doi.org/10.3390/e23091115) | model | Emergence of thermodynamically efficient dissipative structures in reaction networks. | Ask separately whether they inherit a record or use one to anticipate. | leads |

### Uses of a record

Guide heading: charter 04 · emergence. Bears on (our assignment): Function (Q1); Q0.1.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `kolchinsky2018` | Kolchinsky & Wolpert (2018). Semantic information, autonomous agency and non-equilibrium statistical physics. Interface Focus, 8 (6), 20180041. | [10.1098/rsfs.2018.0041](https://doi.org/10.1098/rsfs.2018.0041) | core | Value of correlations for viability, defined by interventions that degrade them. | Choose viability measure, horizon and intervention; relevance may concern the present. | note: `kolchinsky2018-semantic`; map; alerts |
| `sowinski2023` | Sowinski et al. (2023). Semantic information in a model of resource gathering agents. PRX Life, 1 (2), 023003. | [10.1103/PRXLife.1.023003](https://doi.org/10.1103/PRXLife.1.023003) | model | The viability-based measure applied to resource-gathering agents. | Test whether the indispensable information is predictive and how it reaches action. | note: `sowinski2023-semantic-forager`; map; alerts |
| `woelfle2004` | Woelfle et al. (2004). The adaptive value of circadian clocks: An experimental assessment in cyanobacteria. Current Biology, 14 (16), 1481–1486. | [10.1016/j.cub.2004.08.023](https://doi.org/10.1016/j.cub.2004.08.023) | experiment | Cyanobacterial clock variants competed under different light schedules. | The advantage depends on the schedule; one capability is tested. | neither |
| `tottori2025` | Tottori & Kobayashi (2025). Resource limitations induce phase transitions in biological information processing. Physical Review Research, 7, L042012. | [10.1103/nz4j-tyv1](https://doi.org/10.1103/nz4j-tyv1) | model, matched | Abrupt switches between memoryless and memory-based estimation as resources change. | The optimum may jump; how evolution finds it is another question. | neither |
| `chen2026` | Chen (2026). Information-driven evolution in energy-constrained cellular automata. The European Physical Journal Special Topics, 235 (30), 7891–7904. | [10.1140/epjs/s11734-026-02382-z](https://doi.org/10.1140/epjs/s11734-026-02382-z) | challenge, matched | Simulation charging for internal variability selects stable, low-entropy controllers. | Controller entropy is not reach; compare with and without prediction-dependent access. | neither |

### Competition and new opportunities

Guide heading: charter 05 · progression. Bears on (our assignment): Self-reinforcement (Q3).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `seoane2018` | Seoane & Solé (2018). Information theory, predictability and the emergence of complex life. Royal Society Open Science, 5 (2), 172221. | [10.1098/rsos.172221](https://doi.org/10.1098/rsos.172221) | core, supplied | Agents rewarded for predicting environmental sequences; Figure 8 treats finite rewards. | Compare with the ladder; find which conclusions rest on the rule for sharing a depleted source. | neither |
| `seoane2023` | Seoane & Solé (2023). How Turing parasites expand the computational landscape of digital life. Physical Review E, 108, 044407. | [10.1103/PhysRevE.108.044407](https://doi.org/10.1103/PhysRevE.108.044407) | core, supplied | Parasites that predict hosts and change which computational strategies survive. | Check Figure 7 and the host's options; a host free to randomise may escape. | neither |
| `komarova2010` | Komarova & Levin (2010). Eavesdropping and language dynamics. Journal of Theoretical Biology, 264 (1), 104–118. | [10.1016/j.jtbi.2010.01.010](https://doi.org/10.1016/j.jtbi.2010.01.010) | model | Eavesdropping and language dynamics when observers share a signal with intended receivers. | For coordination under interception; keep protecting income apart from finding fuel. | neither |
| `macarthur1970` | MacArthur (1970). Species packing and competitive equilibrium for many species. Theoretical Population Biology, 1 (1), 1–11. | [10.1016/0040-5809(70)90039-0](https://doi.org/10.1016/0040-5809%2870%2990039-0) | method, added | Competitive equilibrium and species packing in an explicit resource model. | Derive each predictor's resource overlap; do not impose a universal break-even rule. | neither |
| `tilman1982` | Tilman (1982). Resource Competition and Community Structure. Princeton University Press. | none given | guide, added | Resource competition theory and conditions for coexistence of consumers. | Name limiting resources, supply and trade-offs before predicting that simple types persist. | neither |

### Frontiers and historical evidence

Guide heading: charter 05 · progression. Bears on (our assignment): Self-reinforcement: growth-law controls (K08); motivating observation.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `roberts2013` | Roberts (2013). A simple path to asymptotics for the frontier of a branching Brownian motion. The Annals of Probability, 41 (5), 3518–3541. | [10.1214/12-AOP753](https://doi.org/10.1214/12-AOP753) | challenge | Reports Bramson's result for the median position of the leading particle in branching Brownian motion. | Preprint Theorem 1; a linear frontier can come from branching alone, so match population histories. | neither |
| `steele2002` | Steele (2002). The Bohnenblust–Spitzer algorithm and its applications. Journal of Computational and Applied Mathematics, 142 (1), 235–249. | [10.1016/S0377-0427(01)00472-1](https://doi.org/10.1016/S0377-0427%2801%2900472-1) | method | Combinatorics of random walks and their concave majorants (Section 7, Eq. 11). | Applies to a given order of resource increments; does not derive the order. | neither |
| `chhajed2026` | Chhajed & Mohanty (2026). Absorbing phase transitions with memory in critical scaling. Physical Review Research, 8, 023156. | [10.1103/jcby-h3pw](https://doi.org/10.1103/jcby-h3pw) | contrast, supplied | Initial preparation of an absorbing system can affect its critical behaviour. | Memory here means initial conditions; no forecasting controller is priced. | neither |
| `knoll2000` | Knoll & Bambach (2000). Directionality in the history of life: Diffusion from the left wall or repeated scaling of the right? Paleobiology, 26 (S4), 1–14. | [10.1666/0094-8373(2000)26[1:DITHOL]2.0.CO;2](https://doi.org/10.1666/0094-8373%282000%2926%5B1:DITHOL%5D2.0.CO%3B2) | precedent | History of life arranged as six large trajectories, with rival accounts of direction. | Look for independent measures of change in prediction and access before reading a transition. | neither |
| `vermeij2019` | Vermeij (2019). Power, competition, and the nature of history. Paleobiology, 45 (4), 517–530. | [10.1017/pab.2019.34](https://doi.org/10.1017/pab.2019.34) | precedent, likely match | Argues for stepwise historical rises in power through competition and ecological interaction. | Test whether each gain needed more prediction; scale alone can raise power. | neither |
| `wong2023` | Wong et al. (2023). On the roles of function and selection in evolving systems. Proceedings of the National Academy of Sciences, 120 (43), e2310223120. | [10.1073/pnas.2310223120](https://doi.org/10.1073/pnas.2310223120) | contrast, supplied | Proposes a broad role for selection and rising functional information in evolving systems. | A fraction of configurations passing a function threshold is not forecast reach. | neither |

### Entropy and recovery

Guide heading: charter 06 · limits. Bears on (our assignment): Implications: limits.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `bekenstein1973` | Bekenstein (1973). Black holes and entropy. Physical Review D, 7, 2333–2346. | [10.1103/PhysRevD.7.2333](https://doi.org/10.1103/PhysRevD.7.2333) | precedent, added | Connection between black-hole area and entropy. | Historical proposal; keep observer and decoding problem explicit. | neither |
| `bekenstein2005` | Bekenstein (2005). How does the Entropy/Information Bound Work? Foundations of Physics, 35 (11), 1805–1823. | [10.1007/s10701-005-7350-7](https://doi.org/10.1007/s10701-005-7350-7) | bound | How entropy and information bounds depend on energy and size. | Check the complete system and the definition of radius before applying to a device. | neither |
| `bousso2002` | Bousso (2002). The holographic principle. Reviews of Modern Physics, 74, 825–874. | [10.1103/RevModPhys.74.825](https://doi.org/10.1103/RevModPhys.74.825) | review | Review of the holographic principle and the geometry behind entropy bounds. | An area bound gives no procedure for reading a forecast. | neither |
| `bousso2010` | Bousso et al. (2010). Saturating the holographic entropy bound. Physical Review D, 82, 084024. | [10.1103/PhysRevD.82.084024](https://doi.org/10.1103/PhysRevD.82.084024) | challenge | Settings where stronger restrictions proposed for ordinary matter fail. | State spacetime and matter assumptions behind any density scaling. | neither |
| `almheiri2021` | Almheiri et al. (2021). The entropy of Hawking radiation. Reviews of Modern Physics, 93, 035002. | [10.1103/RevModPhys.93.035002](https://doi.org/10.1103/RevModPhys.93.035002) | review | Review of entropy calculations for Hawking radiation and the information problem. | An entropy curve gives no practical decoding algorithm. | neither |
| `hayden2007` | Hayden & Preskill (2007). Black holes as mirrors: Quantum information in random subsystems. Journal of High Energy Physics, 2007 (09), 120. | [10.1088/1126-6708/2007/09/120](https://doi.org/10.1088/1126-6708/2007/09/120) | model | Information recovery from an idealised, rapidly mixing, evaporating black hole. | Specify access to early radiation, the dynamics and the decoder's abilities. | neither |

### Representation and scale

Guide heading: charter 09 · implications. Bears on (our assignment): Generalisation; implications.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `preskill2025` | Preskill (2025). Quantum Information, Chapter 10: Quantum Shannon Theory. California Institute of Technology. | none given | guide, notes | Lecture notes on accessible classical information and measurement in decoding. | Fix encoding ensemble and allowed measurements before counting readable bits. | neither |
| `pastawski2015` | Pastawski et al. (2015). Holographic quantum error-correcting codes: Toy models for the bulk/boundary correspondence. Journal of High Energy Physics, 2015 (06), 149. | [10.1007/JHEP06(2015)149](https://doi.org/10.1007/JHEP06%282015%29149) | analogy | Toy codes where a boundary representation allows recovery of bulk information. | A comparison case for distributed storage, given explicit encoding and recovery assumptions. | neither |
| `wolf2008` | Wolf et al. (2008). Area laws in quantum systems: Mutual information and correlations. Physical Review Letters, 100, 070502. | [10.1103/PhysRevLett.100.070502](https://doi.org/10.1103/PhysRevLett.100.070502) | analogy | Mutual information across regions related to boundary size in certain lattice systems. | Spatial correlation need not predict a future variable; name target and time direction. | neither |
| `koch2018` | Koch-Janusz & Ringel (2018). Mutual information, neural networks and the renormalization group. Nature Physics, 14 (6), 578–582. | [10.1038/s41567-018-0081-4](https://doi.org/10.1038/s41567-018-0081-4) | analogy | Mutual information used to pick coarse descriptions that keep long-range structure. | Ask what would train or select such a representation in a living system. | neither |

### Storage, power and waste heat

Guide heading: charter 06 · limits. Bears on (our assignment): Implications: limits.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `lloyd2000` | Lloyd (2000). Ultimate physical limits to computation. Nature, 406, 1047–1054. | [10.1038/35023282](https://doi.org/10.1038/35023282) | bound | Bounds on computation and memory under energy and size constraints. | A limiting configuration may be hard to prepare, cool or stabilise. | neither |
| `garg2025` | Garg et al. (2025). Ferrimagnetic Heusler tunnel junctions with fast spin-transfer torque switching enabled by low magnetization. Nature Nanotechnology, 20, 360–365. | [10.1038/s41565-024-01827-7](https://doi.org/10.1038/s41565-024-01827-7) | experiment | Switching and thermal stability of one magnetic memory technology. | A barrier that sets retention time is not power drawn during storage. | neither |
| `hilbert2011` | Hilbert & López (2011). The world's technological capacity to store, communicate, and compute information. Science, 332 (6025), 60–65. | [10.1126/science.1200970](https://doi.org/10.1126/science.1200970) | measurement | Estimates of the world's technological capacity to store, communicate and compute over time. | Hardware capacity does not measure accuracy or scope of stored predictions. | neither |
| `wright2023` | Wright (2023). Application of the Thermodynamics of Radiation to Dyson Spheres as Work Extractors and Computational Engines and Their Observational Consequences. The Astrophysical Journal, 956, 34. | [10.3847/1538-4357/acf44f](https://doi.org/10.3847/1538-4357/acf44f) | bound | Stellar radiation as a resource for work and computation by surrounding collectors. | Separate an installed collector's operating limit from the cost of building and expanding it. | neither |
| `balbi2025` | Balbi & Lingam (2025). Waste Heat and Habitability: Constraints from Technological Energy Consumption. Astrobiology, 25 (1), 1–21. | [10.1089/ast.2024.0082](https://doi.org/10.1089/ast.2024.0082) | model | Waste heat from technological power use as a constraint on habitability. | Depends on growth, heat disposal and the planetary setting assumed. | neither |

### Earth and other worlds

Guide heading: charter 09 · implications. Bears on (our assignment): Implications: prevalence, intelligence.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `mills2025` | Mills et al. (2025). A reassessment of the “hard-steps” model for the evolution of intelligent life. Science Advances, 11 (7), eads5698. | [10.1126/sciadv.ads5698](https://doi.org/10.1126/sciadv.ads5698) | challenge | Whether long evolutionary delays reflect rare transitions or the timing of suitable conditions. | Estimate how long each transition was possible before inferring its intrinsic rate. | neither |
| `kipping2020` | Kipping (2020). An objective Bayesian analysis of life's early start and our late arrival. Proceedings of the National Academy of Sciences, 117 (22), 11995–12003. | [10.1073/pnas.1921655117](https://doi.org/10.1073/pnas.1921655117) | method | Bayesian model of the timing of life and intelligence, conditioned on our observing it. | State prior and selection assumptions; one history constrains only particular models. | neither |
| `kardashev1964` | Kardashev (1964). Transmission of information by extraterrestrial civilizations. Soviet Astronomy, 8 (2), 217–221. | none given | contrast, added | Source of the power classification used in discussions of extraterrestrial communication. | Context only; our stages would have to follow from attainable work and predictive needs. | neither |

### Free energy principle

Guide heading: charter 09 · implications. Bears on (our assignment): Neighbouring framework; Q0.1.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `friston2013` | Friston (2013). Life as we know it. Journal of the Royal Society Interface, 10 (86), 20130475. | [10.1098/rsif.2013.0475](https://doi.org/10.1098/rsif.2013.0475) | neighbour, added | Argument linking a statistical boundary and persistent organisation to an inference reading. | The variational objective gives no measure of power, investment rate or growth of reach. | neither |
| `dacosta2021` | Da Costa et al. (2021). Bayesian mechanics for stationary processes. Proceedings of the Royal Society A, 477 (2256), 20210518. | [10.1098/rspa.2021.0518](https://doi.org/10.1098/rspa.2021.0518) | formalism, added | Conditions for reading expected internal states as estimates of external states at stationarity. | Check the synchronisation map; representing present external states is not predicting a future. | neither |
| `biehl2021` | Biehl et al. (2021). A Technical Critique of Some Parts of the Free Energy Principle. Entropy, 23 (3), 293. | [10.3390/e23030293](https://doi.org/10.3390/e23030293) | challenge, added | Finds missing assumptions in parts of the original free energy argument; separates definitions of a blanket. | Say which version is used; the critique targets specific deductions. | leads |
| `auletta2013` | Auletta (2013). Information and Metabolism in Bacterial Chemotaxis. Entropy, 15 (1), 311–326. | [10.3390/e15010311](https://doi.org/10.3390/e15010311) | neighbour, added | Free energy perspective applied to chemotactic control and metabolism. | A proposed mechanism needs a separate measurement of the usable work secured. | neither |

### Major transitions and niches

Guide heading: charter 05 · progression. Bears on (our assignment): Self-reinforcement (Q3); records in the environment.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `szathmary1995` | Szathmáry & Maynard Smith (1995). The major evolutionary transitions. Nature, 374 (6519), 227–232. | [10.1038/374227a0](https://doi.org/10.1038/374227a0) | neighbour, added | Major changes in organisation related to changes in storage and transmission of information. | A new medium may cut transmission cost without opening a new energy source. | neither |
| `west2015` | West et al. (2015). Major evolutionary transitions in individuality. Proceedings of the National Academy of Sciences, 112 (33), 10112–10119. | [10.1073/pnas.1421402112](https://doi.org/10.1073/pnas.1421402112) | neighbour, added | Cooperative groups against integrated individuals; communication, dependence and conflict. | Say who collects the benefit and who pays; joint access can rise without a new individual. | neither |
| `laland2016` | Laland et al. (2016). An introduction to niche construction theory. Evolutionary Ecology, 30, 191–202. | [10.1007/s10682-016-9821-z](https://doi.org/10.1007/s10682-016-9821-z) | neighbour, added | Organisms change selection on themselves and descendants by changing the environment. | At matched external supply, test whether the change raises the return to a predictive distinction. | neither |

### Energy return on investment

Guide heading: charter 06 · limits. Bears on (our assignment): Self-reinforcement; self-financing condition (Q1.4, K09).

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `murphy2011` | Murphy et al. (2011). Order from Chaos: A Preliminary Protocol for Determining the EROI of Fuels. Sustainability, 3 (10), 1888–1907. | [10.3390/su3101888](https://doi.org/10.3390/su3101888) | accounting, added | How boundaries and energy quality affect estimates of energy return on investment. | Same basis for output and input; count operating costs once; name any external subsidy. | neither |
| `gutowski2010` | Gutowski et al. (2010). Energy Payback for Energy Systems Ensembles During Growth. IEEE International Symposium on Sustainable Systems and Technology, 1–5. | [10.1109/ISSST.2010.5507729](https://doi.org/10.1109/ISSST.2010.5507729) | derivation, added | Lifetime against payback time for one installation, and the energy demand of a growing fleet. | Lifetime ratio times reinvested fraction gives the plan's replacement test, under the stated assumptions. | neither |
| `carbajales2019` | Carbajales-Dale (2019). When is EROI Not EROI? Biophysical Economics and Resource Quality, 4 (4), 16. | [10.1007/s41247-019-0065-8](https://doi.org/10.1007/s41247-019-0065-8) | qualification, added | A facility's lifetime energy ratio against an industry's ratio of annual flows. | A profitable mature installation need not make the building programme affordable on schedule. | neither |

### Chemotaxis and anticipation

Guide heading: charter 04 · emergence. Bears on (our assignment): Function, measured (Q1.1); acquisition with heredity.

| Key | Reference | DOI or link | Guide's tag | Use (paraphrased) | Check (paraphrased) | Note or map |
| --- | --- | --- | --- | --- | --- | --- |
| `mattingly2021` | Mattingly et al. (2021). Escherichia coli chemotaxis is information limited. Nature Physics, 17, 1426–1431. | [10.1038/s41567-021-01380-3](https://doi.org/10.1038/s41567-021-01380-3) | measurement, added | Figure 3 relates an estimated information rate to measured uphill drift in shallow gradients. | Gradient steepness varies; axes are bits per second and speed; the fixed-environment power bound stays open. | map |
| `mattingly2026` | Mattingly et al. (2026). E. coli chemosensing accuracy is not limited by stochastic molecule arrivals. Nature Physics, 22, 123–130. | [10.1038/s41567-025-03111-4](https://doi.org/10.1038/s41567-025-03111-4) | measurement, added | Large information loss between molecule arrivals and intracellular signalling. | Environmental limit, sensory encoding and performance given the encoding are separate constraints. | neither |
| `ni2020` | Ni et al. (2020). Growth-rate dependent resource investment in bacterial motile behavior quantitatively follows potential benefit of chemotaxis. Proceedings of the National Academy of Sciences, 117 (1), 595–601. | [10.1073/pnas.1910849117](https://doi.org/10.1073/pnas.1910849117) | measurement, added | Investment in motility tracks the competitive benefit of chemotaxis across growth conditions. | The return is in fitness; the work the information secures is a separate question. | neither |
| `mitchell2009` | Mitchell et al. (2009). Adaptive prediction of environmental changes by microorganisms. Nature, 460 (7252), 220–224. | [10.1038/nature08112](https://doi.org/10.1038/nature08112) | evidence, added | Benefits of early cues, and loss of an anticipatory response once the association stopped holding. | An advantageous response can disappear; any claim of irreversible dependence needs its own measure. | neither |
| `lomana2017` | López García de Lomana et al. (2017). Adaptive Prediction Emerges Over Short Evolutionary Time Scales. Genome Biology and Evolution, 9 (6), 1616–1623. | [10.1093/gbe/evx116](https://doi.org/10.1093/gbe/evx116) | evidence, added | Evolution of a new cue-dependent anticipatory response in yeast. | One learned regularity does not show transfer to unrelated future demands. | neither |
| `mahilkar2022` | Mahilkar et al. (2022). Experimental Evolution of Anticipatory Regulation in Escherichia coli. Frontiers in Microbiology, 12, 796228. | [10.3389/fmicb.2021.796228](https://doi.org/10.3389/fmicb.2021.796228) | evidence, added | Evolved anticipatory regulation in E. coli with a later fitness benefit. | The sequence was supplied from outside; does a first capacity make a second opportunity more likely? | neither |

## Citation details

The brief asked us to take the guide's citation details as given and to
flag anything that looks wrong. Nothing looked wrong. What follows is
what a reader should know before relying on an entry.

- **DOIs.** All 92 DOIs printed in the guide resolve in Crossref to a
  record whose title, year, journal, volume and first page agree with the
  guide. (For `woelfle2004` Crossref holds the title without its subtitle.)
  None is marked as retracted. This checks that each DOI points at the
  work named. It does not check the guide's "use" and "check" lines
  against the papers.
- **Corrections on record.** Crossref lists a published correction or
  erratum for three works: `owen2019`, `marzen2016` and `price1970`. The
  guide does not mention them and we did not open them. Anyone taking a
  number or an equation from these three should look at the correction
  first.
- **Works with no DOI in the guide** (nine): `shannon1959`, `weissman2016`,
  `weissman2015`, `taylor2007` (an arXiv number is given), `tishby1999`,
  `chechik2005`, `tilman1982`, `preskill2025`, `kardashev1964`. Their
  details were not checked in any way.
- **Identifications the guide itself marks as inferred.** `vermeij2019` is
  tagged "likely match": the guide says an earlier argument named Vermeij
  without a title. `tottori2025` and `chen2026` are tagged "matched": the
  guide says they were identified from descriptions. These three should
  be confirmed with the programme owner before they are cited as the
  works that were meant.
- **Two papers about "memory".** The guide notes that the supplied
  Physical Review Research paper (`chhajed2026`) concerns initial
  conditions in absorbing systems, and that the paper on switches between
  memoryless and memory-based estimation is `tottori2025`. Both are
  indexed above.
- **Preprints and notes.** `taylor2007` is an arXiv preprint.
  `weissman2015`, `weissman2016` and `preskill2025` are lecture notes.
- **Read status.** Being in this index does not mean a work has been
  read. As far as this folder records, only the seven works with notes
  have been read by a literature reviewer, and of those `ehrich2023` only
  in part. The notes say what was read in each case.

## Works linked in the L001 map that the guide lacks

88 works. Labels and links are as written in `map.md`; "preprint" is the
map's label. The map also names Tweedy et al. and Cremer et al.
(self-generated gradients) without links; neither is in the guide.

- [Rivoire and Bunin 2025, preprint](https://arxiv.org/abs/2512.01007)
- [Bunin and Rivoire 2025](https://doi.org/10.1073/pnas.2425753122)
- [Bartlett and Louapre 2022](https://doi.org/10.1103/PhysRevE.106.034401)
- [Ueltzhöffer 2020, preprint](https://arxiv.org/abs/2009.04006)
- [Bartlett et al. 2025](https://doi.org/10.1103/rsx4-8x5f)
- [Lindgren 2015](https://doi.org/10.3390/e17053332)
- [Har-Shemesh et al. 2016](https://doi.org/10.1088/1742-5468/2016/04/043301)
- [Adamatzky 2016, preprint](https://arxiv.org/abs/1610.09097)
- [Brückner and Tkačik 2023, preprint](https://arxiv.org/abs/2312.05895)
- [Romeo et al. 2025, preprint](https://arxiv.org/abs/2511.01682)
- [Stich et al. 2013](https://doi.org/10.1371/journal.pone.0077337)
- [Wong and Ward 2020, preprint](https://arxiv.org/abs/2009.07882)
- [Froese et al. 2014](https://doi.org/10.1162/ARTL_a_00096)
- [Bartlett and Bullock 2015](https://doi.org/10.7551/978-0-262-33027-5-ch074)
- [Takagi and Kaneko 2001](https://doi.org/10.1209/epl/i2001-00500-3)
- [Keim et al. 2019](https://doi.org/10.1103/RevModPhys.91.035002)
- [Mungan et al. 2026](https://doi.org/10.1146/annurev-conmatphys-082225-051908)
- [Shohat and Lahini 2023](https://doi.org/10.1103/PhysRevLett.130.048202)
- [Stern and Murugan 2023](https://doi.org/10.1146/annurev-conmatphys-040821-113439)
- [Stern et al. 2021](https://doi.org/10.1103/PhysRevX.11.021045)
- [Pashine et al. 2019](https://doi.org/10.1126/sciadv.aax4215)
- [Evans et al. 2024](https://doi.org/10.1038/s41586-023-06890-z)
- [Gold and England 2019, preprint](https://arxiv.org/abs/1911.07216)
- [Buckley et al. 2024](https://doi.org/10.3390/e26090765)
- [Landmann et al. 2021](https://doi.org/10.7554/eLife.67455)
- [Perunov et al. 2016](https://doi.org/10.1103/PhysRevX.6.021036)
- [Kachman et al. 2017](https://doi.org/10.1103/PhysRevLett.119.038001)
- [Horowitz and England 2017](https://doi.org/10.1073/pnas.1700617114)
- [Baiesi and Maes 2018](https://doi.org/10.1088/2399-6528/aab654)
- [Kondepudi et al. 2015](https://doi.org/10.1103/PhysRevE.91.050902)
- [Kondepudi et al. 2020](https://doi.org/10.3390/e22111305)
- [Brand et al. 2024, preprint](https://arxiv.org/abs/2402.18465)
- [Sowinski et al. 2025](https://doi.org/10.3847/PSJ/ade310)
- [Bergstrom and Lachmann 2005, preprint](https://arxiv.org/abs/q-bio/0510007)
- [Kobayashi and Sughiyama 2015](https://doi.org/10.1103/PhysRevLett.115.238102)
- [Leighton et al. 2024](https://doi.org/10.1103/PhysRevX.14.041038)
- [Stopnitzky et al. 2019](https://doi.org/10.1103/PhysRevE.99.042115)
- [McGrath et al. 2017](https://doi.org/10.1103/PhysRevLett.118.028101)
- [du Buisson et al. 2025, preprint](https://arxiv.org/abs/2504.11329)
- [Mehta and Schwab 2012](https://doi.org/10.1073/pnas.1207814109)
- [Lang et al. 2014](https://doi.org/10.1103/PhysRevLett.113.148103)
- [Barato et al. 2014](https://doi.org/10.1088/1367-2630/16/10/103024)
- [Brittain et al. 2017](https://doi.org/10.1088/1742-5468/aa71d4)
- [Sartori et al. 2014](https://doi.org/10.1371/journal.pcbi.1003974)
- [Govern and ten Wolde 2013, preprint](https://arxiv.org/abs/1308.1449)
- [Bryant and Machta 2023](https://doi.org/10.1103/PhysRevLett.131.068401)
- [Lahiri et al. 2016, preprint](https://arxiv.org/abs/1603.07758)
- [Becker et al. 2015](https://doi.org/10.1103/PhysRevLett.115.258103)
- [Tjalma et al. 2023, preprint](https://arxiv.org/abs/2301.03964)
- [Quenneville and Sivak 2018](https://doi.org/10.3390/e20090707)
- [Marzen and Crutchfield 2017, preprint](https://arxiv.org/abs/1707.03962)
- [Adams et al. 2017](https://doi.org/10.1038/s41598-017-00810-8)
- [Hernández-Orozco et al. 2018](https://doi.org/10.1162/artl_a_00254)
- [Corominas-Murtra et al. 2018](https://doi.org/10.1098/rsif.2018.0395)
- [Kolchinsky 2025](https://doi.org/10.1098/rstb.2024.0436)
- [Vanchurin et al. 2022a](https://doi.org/10.1073/pnas.2120037119)
- [Vanchurin et al. 2022b](https://doi.org/10.1073/pnas.2120042119)
- [Root-Bernstein 2024](https://doi.org/10.1073/pnas.2318689121)
- [Wong et al. 2024](https://doi.org/10.1073/pnas.2406598121)
- [Tzelios and Bishop 2021, preprint](https://arxiv.org/abs/2101.01469)
- [Reid et al. 2012](https://doi.org/10.1073/pnas.1215037109)
- [Hokmabad et al. 2022](https://doi.org/10.1073/pnas.2122269119)
- [Dias et al. 2023](https://doi.org/10.1038/s41467-023-43099-0)
- [Pineau et al. 2026](https://doi.org/10.1103/1rfx-w3rw)
- [Wysocki et al. 2026](https://doi.org/10.1103/qdlc-249z)
- [Lee et al. 2022, preprint](https://arxiv.org/abs/2209.00476)
- [Palmer et al. 2015](https://doi.org/10.1073/pnas.1506855112)
- [Marzen and DeDeo 2017](https://doi.org/10.1098/rsif.2017.0166)
- [Kouvaris et al. 2017](https://doi.org/10.1371/journal.pcbi.1005358)
- [Falk et al. 2023](https://doi.org/10.1073/pnas.2219558120)
- [Yang et al. 2025, preprint](https://arxiv.org/abs/2506.19018)
- [Rao and Esposito 2016](https://doi.org/10.1103/PhysRevX.6.041064)
- [Falasco et al. 2018](https://doi.org/10.1103/PhysRevLett.121.108301)
- [Avanzini et al. 2019](https://doi.org/10.1063/1.5126528)
- [Rana and Barato 2020](https://doi.org/10.1103/PhysRevE.102.032135)
- [Liang et al. 2024](https://doi.org/10.1103/PhysRevLett.132.228402)
- [Nagayama et al. 2025](https://doi.org/10.1103/PhysRevResearch.7.033011)
- [Mahara and Yamaguchi 2010](https://doi.org/10.3390/e12122436)
- [Thomsen et al. 2024, preprint](https://arxiv.org/abs/2405.04654)
- [Krakauer et al. 2020](https://doi.org/10.1007/s12064-020-00313-7)
- [Biehl et al. 2016](https://doi.org/10.7551/978-0-262-33936-0-ch115)
- [Rupe and Crutchfield 2018](https://doi.org/10.1063/1.5021130)
- [Lizier et al. 2008](https://doi.org/10.1103/PhysRevE.77.026110)
- [Egbert et al. 2010](https://doi.org/10.1371/journal.pcbi.1001004)
- [Hamon et al. 2025](https://doi.org/10.1126/sciadv.adp0834)
- [Aguilera et al. 2022](https://doi.org/10.1016/j.plrev.2021.11.001)
- [Virgo et al. 2021, preprint](https://arxiv.org/abs/2112.13523)
- [Koopmans et al. 2026](https://doi.org/10.1038/s41467-026-77737-0)

## Works read for L003 that the guide lacks

These have notes in `notes/` and are not in the guide. Three of them
(marked) were already linked in the L001 map.

| Note | Work | In L001 map |
| --- | --- | --- |
| `still2009-interactive` | Still (2009), EPL 85, 28005 | no (named in the L001 brief) |
| `stopnitzky2019-free-running` | Stopnitzky, Still, Ouldridge and Altenberg (2019), Phys. Rev. E 99, 042115 | yes |
| `daimer2023-uncertainty` | Daimer and Still (2023), arXiv:2309.10476 and arXiv:2309.10580, preprints | no |
| `daimer2025-observers` | Daimer and Still (2025), arXiv:2506.01561, preprint | no |
| `ehrichstill2023-feedback-cost` | Ehrich, Still and Sivak (2023), Phys. Rev. Research 5, 023080 | no |
| `crooks2019-local-second-laws` | Crooks and Still (2019), EPL 125, 40005 | no |
| `saha2023-nonequilibrium-bath` | Saha, Ehrich, Gavrilov, Still, Sivak and Bechhoefer (2023), Phys. Rev. Lett. 131, 057101 | no |
| `quenneville2018-nostalgia-dissipation` | Quenneville and Sivak (2018), Entropy 20, 707 | yes |
| `leighton2024-information-arbitrage` | Leighton, Ehrich and Sivak (2024), Phys. Rev. X 14, 041038 | yes |
| `garner2021-finite-models` | Garner (2021), Chaos 31, 063131 | no |
