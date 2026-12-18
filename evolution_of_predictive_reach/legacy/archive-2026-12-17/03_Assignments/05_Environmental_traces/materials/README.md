# marks and memory · assignment 05

*17 december 2026 · for joint review by jared and astra*

can a harvest change the shared medium so that a longer memory pays, and then pays again? this is one replacement of the return rule in the priced relay. the analysis below belongs to a private theoretical model. the publications at the end motivate ingredients. none supplies the parameter choices or predicts these results.

## reproduce the evidence

unzip into a fresh directory. from the directory containing this file run

```sh
python3 -B test_trace.py --full --workers 4
```

python 3.10 or later with numpy and scipy suffices. the recorded run used python 3.12.16, numpy 2.3.5 and scipy 1.17.0. no network, external datasets or random draws are needed. the command runs eight tests, regenerates both archives of numerical results in memory and compares every entry. allow about half a minute on four comparable cpu cores. omit the workers option for serial computation. use normal python without optimization. the quick command takes a few seconds.

```sh
python3 -B test_trace.py
python3 -B independent.py
```

to write new result files with a different name, use

```sh
python3 -B study.py --output replay.json --workers 4
python3 -B sweep.py --output replay.csv --workers 4
```

the writers refuse to overwrite existing files. the ordinary comparison tolerance is 3e-7 times one plus absolute magnitude. several checks are much tighter. very small declining densities may round to zero. a density expressed in logs continues to be integrated. for a fresh run, keep these scripts and the source directory together. the local module trace.py is imported by the commands above.

## short reading guide

- **reference** in results.json is the earlier supply A = 320 at s = 0.50. one half of the marker present after deposition leaves before the next choice. this is a dimensionless example with short and long contributions. the full scan matters more than the example.
- **scan_hit** is A = 5000 at s = 0.89, picked after exploration to examine the strongest challenge to a negative conclusion. see sweep.csv for all 400 pairs of s and the four original supplies. this grid counts outcomes on a chosen mesh. it does not estimate their frequency in nature.
- **single** contains the four successive stages for each named arm. live uses one fresh mark contact per forecast. donor substitutes independent returns. pristine fixes the untouched signal. freeze1 and freeze2 hold the full signal law after the indicated introduction. follow reverses only the response sign. blind, identical_charge_no_cue and eight give each depth zero, zero with the original contact bill still charged, or eight contacts. bypass changes the order to 1,3,2,4. relay and relay_charge use the old delay law with its original zero overhead or the same flat 0.10 bill as the new one-contact test. the latter provides a cost check without a new sensor.
- **price** gives competing sensor choices j = 0 through 8 at each contact price, with live and frozen histories. donor histories accompany the lowest and highest price. **cost** varies total overhead on the one-contact family. **edge** repeats the area around the exceptional reversal in increments of 0.001. **parameters** holds constants, input hashes and a local threshold.
- entries in **single** and **price** record the new probe, pre-introduction growth of the newly offered variants (prior), final densities x and N, resource R, information W, per capita growth g, gross model power, operating bill ops, slot burden slots, and dR/dt (resource_slack). min_x and max_x cover the 100 sampled times. sustained pairs are [buffer depth, current contacts]. frontier is the highest endpoint W among them. min_bits and max_bits follow that chosen type through the window. the single-contact depths run from 1 to 4. arrays in price run through all nine contact counts at each depth before increasing depth.
- **common** scores all combinations on each live endpoint. contact_bits, donor_bits, live_g and donor_g are four rows of increasing depth and nine columns of increasing contact count. donor_g here keeps N and R from the live history. residuals are the information increments less their threshold at resident break-even for j = 1. log_transfer gives two supplementary expected scores over a fair guess at each depth. the first uses the donor conditional table unchanged on live data, the second the reverse. they are diagnostic and play no role in growth. **expanded_reader** applies the same calculations to each final population from the price test. fields max_per_contact and max_sensor_bill_lower test a rare eight-contact or comparator reader at that given N and R. the former is a price for each of eight samples. the latter allows a total comparator cost in addition to the common base cost.
- **decomposition** changes the memory on the old task before changing the task. it uses each stage's actual endpoint, including the small residual depth 2 at the high-supply third offer. the fourth offer allows further settling. scores of the third depth at the third and fourth endpoints differ by about 1e-7 bits here.
- **sweep.csv** records N1 after the first offer, g2 and g3_early there, N2 and g3 after the second offer, and minimum densities min1 and min2. freeze_g3 is the analytic growth of 3 against a pure depth-2 equilibrium on the first fixed law. away from a successful 2 this is only a formal comparison. min3, end3 and g4 are populated only where 1 and 2 each sustain in their own window and both g2 and g3 are positive. sequence additionally requires 3 to sustain. new_advantage also requires negative freeze_g3. zero min3 tests are distinguishable from blank untested cells. direct checks of actual frozen histories are in results.json.
- **source** contains an unchanged copy of the supplied priced_relay.py and the branches and relay keys of assignment 04's results.json. study.checks verifies their hashes. the corresponding private notes are ladder_audit_04.pdf pp. 1 and 4-7, priced_ladder_review.pdf pp. 2-4 and the_evolution_of_predictive_reach.pdf sections 1.3, 3 and 6.2 to 6.4. they are unnecessary for replication. do not redistribute those private materials as published evidence.

## the physical replacement

Y is the side of a common delivery, coded -1 or +1. one independent carrier chooses the side for each tick. consumers make harvesting contact there, leaving a marker proportional to their number whatever the success of their forecast. they can use the forecast in preparing to receive the next pulse. the model credits success using the previous pricing convention. it does not simulate the conversion device. the carrier's choice is an action separate from the consumers' contact. keeping the most recent side as a background tendency preserves the lag-1 channel even in the absence of consumers.

two separate, well-mixed local volumes store the marks. at a frozen total density N, add N units to the current side in one pulse. let M_i(t) be stock just after that deposit. uniform mixing in a volume V with steady flow Q gives dM/dt = -Q M/V between pulses. integration over the interval T gives s = exp(-Q T/V). equivalently one can postulate a constant hazard of loss from the accessible state. s = 0 is the limit of full clearance. each outlet discharges (1-s) M_i in the interval. outgoing material carries its side by location. it is disposed of and never recirculated. a non-depleting detector can sample this outgoing mixture before the next carrier chooses. there is no delay queue. stationarity at frozen N gives total stock N/(1-s), release N and surviving stock sN/(1-s).

the signed imbalance Z = (1-s)(M_plus - M_minus)/N obeys Z_t = s Z_(t-1) + (1-s) Y_t. the fraction on the plus side is (1+Z_t)/2. tracing a unit deposit forward gives output fraction (1-s)s^(h-1) at age h = 1,2,... . the fractions sum to one and have mean age 1/(1-s). neither expression uses memory length. at N=0 only the background matters. a formal continuation of Z there has zero effect on the conditional next law.

with probability 0.2 the next carrier chooses fairly. otherwise, give unit weight to repeating the last side and weight N to avoiding the side of one randomly sampled unit of outflow. the marker is thus a repellent in this model. with a = 0.8/(1+N) and b = -aN,

    E[Y_(t+1) | Y_t,Z_t] = a Y_t + b Z_t.

the coefficient for the current observation is a+b(1-s), and for lag h >= 2 it is b(1-s)s^(h-1). no list of lags is an input. the signs compete at the most recent observation. all earlier effects fade geometrically, even as N changes. the follow arm uses b = +aN. changing only the side of the age-2 deposit from minus to plus while fixing the rest changes the probability of a plus action by b(1-s)s. this is a controlled change to a residue. it holds the latest action fixed, unlike a change to the entire past. the response closes the loop by moving the next harvest contact. this qualifies as indirect coordination under a broad definition. no group benefit or evolutionary origin of avoidance follows. an aggregate time series alone would also fit a signed mixture of lags.

the system is deliberately schematic. washout in a local volume and sampling of outflow are assumptions motivated by transport and conservation. the marker's decay is not a measurement of evaporation from a living surface. the concentrations, choice law, time scales and prices do not represent a particular animal. the physical unit of a stored symbol, the prompt delivery of a cue before the decision, and the marker output per harvesting member remain assumptions. members with different memories write identically at equal density. access at a fixed N cannot depend on the community's composition in this replacement.

## matched interventions

in the donor arm every actual outgoing packet at an update has its side replaced by that of the same-age packet in one fresh independent history generated by the live law at the current N and s. its total mass, age mix, handling and cost are unchanged. all packets of that update share a donor history. choose another history at the next update. this preserves the entire instantaneous field distribution at fixed N, including its dispersion. it cuts the local action-to-future-field link as well as cross-tick correlations of the returned field. it preserves the lag-1 background. a single donor process reused across time would leave a forecastable external signal. swapping labels by a single random sign would preserve locally predictable magnitudes.

the carrier and reader still access the same donor field each tick, with independent draws given that field. let D be the donor imbalance, S the reader's single observed sign. symmetry gives E[D|S] = S E[D^2]. the next signed mean conditional on the reader's observations is aY+b S E[D^2]. hence the current sample can help, while symbols older than Y give exactly zero extra information for every j. the local mark flip now has zero influence. the switch changes total predictability and can change absolute growth at the old R. it isolates the extra value of the older observation. a fresh donor is an external intervention, never a credited power source or an independently costed physical supplier. after allowing populations to change, throughputs need no longer match. the snapshot comparisons separately fix N, R and all bills.

a freeze holds the joint choice and readout law at the cut while continuing the same consumption, writes, disposal, payments and introductions. mathematically the weight of returned evidence in choice is fixed at N_cut. the normalized live mixture still updates. each sequence is drawn from that fixed stationary law. the pristine arm switches off marker influence and still charges the service. conditional on Y it has only the background. the dummy sensor then has no incremental value.

## prediction, accounting and selection

each type stores the last k sides and can read j simultaneous independent units of current discharge. it cannot keep old sample counts. the next carrier samples separately. conditional on Z the plus count is binomial with parameters j and (1+Z)/2. the reader gets that count before the choice. the original forecast objective is unchanged. the new current observation is available to every k. j=0 recovers the old information set. j=1 gives each depth the same single sample opportunity as the avoidance response. eight is an illustrative finite limit, not an inferred constraint.

the signal is stationary on the fast time scale at each frozen population. reflection of both signs is a symmetry. uniqueness can also be seen by driving two processes with the same uniforms. their conditional chance to disagree in the next symbol is bounded by 0.8 times the weighted sum of present and past disagreements with weights summing to one. for stationary copies driven jointly from the past this contracts. more explicitly, the update can follow one randomly chosen parent, with a sign flip for a mark, or use a fresh fair innovation. backwards each ancestry ends at an innovation almost surely since continuation has probability 0.8. this also shows the fair marginal. no stationary truncation of history is used.

write W(k,j) = 1 minus the expected binary entropy of the next-symbol conditional distribution given the last k symbols and the current count. units are bits per symbol. S_k below denotes density of a variant, not a mark. with overhead f_j = f_base + p j the model has

    dR/dt = 1 - R(1+N),     N = sum S_k,
    g(k,j) = d log S_k/dt = (A R W(k,j) - f_j)/k - 1,
    gross = A R sum S_k W(k,j),   ops = sum S_k f_j,   slots = sum S_k k.

gross - ops - slots equals the change in total slot density. at a positive equilibrium gross pays both bills. A R W is a stipulated per-head yield at the information bound. copying and upkeep retain assignment 04's unit price per slot and size-dependent copy cost. converting correlations reversibly, supplying the variants, maintaining a shared clock, and supporting carriers and the information-bearing gradient are assumed. there is one depleted stream and no credit for energy contained in the mark. the carrier, protocol and incoming gradient have no independently measured budget. the model is not a closed thermodynamic engine.

the common per-member charge 0.05 pools contact, writing, washout and delivery of the cue, carrier's response and disposal, inclusive of reset. each current read and its reset costs 0.05 unless varied. these are accounting examples, in model power units per member, not physical estimates. charges incorporate the assumed fixed cadence. no passive survival bonus, second use of discharged material or extra power source is counted. a positive operation charge at zero net informational yield is still due. a fresh donor intervention changes the side labels only, with no extra resource injection. its implementation outside the experiment is open. if turnover requires different prices, use cost and price results or the threshold calculations. fixing common N fixes all material throughput. no such equality is asserted between different equilibria.

for one common sensor at an equilibrium supported by k, a longer memory pays if

    W(k+1) - W(k) > W(k)/(k+f).

a positive g3 while only depth 1 is present need not indicate an advantage over depth 2. assess that by holding the entire first law fixed, letting 2 settle and then testing 3. its rate is ((2+f)W(3)/W(2) - 3 - f)/3. this formula is used as the formal screening contrast in the scan. it has a resident meaning when 2 can establish and win against 1 on the law in question. at A = 5000, s = 0.89, the low-density one-contact branch gives zero at a total f near 0.35144, solved between 0.30 and 0.50 and checked using the integrations. above it in the tested examples 3 can already outperform 2 on the first law. a common per-head charge can favour a larger buffer by making the first slot relatively expensive.

the original introduction schedule starts at R = 1 with all consumers absent. each supplied depth enters once with total density 0.00001. wait 500 ecological time units each time. for the expanded choice test split that same seed equally across the nine sensor variants. report sustained types only if density is at least 0.5 at each integer time from 401 to 500 of their current segment. the price test can have multiple variants at the cutoff. transient differences near a threshold matter. the scan is a numerical test on specified points, not a proof over the continuum. a history that loses at the floor can still have positive growth when rare. no mutation or financing occurs.

## the calculation and the strongest rival

trace.py evaluates finite-word distributions without simulating traces. define M_i = E[Z^i] and L_i = E[Y Z^i]. reflection kills M_odd and L_even. given a and b, stationarity of Z' = s Z + (1-s) Y' and E[Y'|Y,Z] = aY+bZ gives a two by two linear system at each even degree i for M_i and L_(i-1). expand the binomials and replace any odd power of Y' by Y' and any even power by 1. the two right sides involve only lower moments and M_0 = 1. a separate reduced identity is C = L_1 = (1-s)+s(aC+b M_2) with M_2 = (2C-1+s)/(1+s).

for a word ending in y let P_i be E[Z^i times its indicator]. for the single symbol y this is (M_i+y L_i)/2. appending y' gives old-field moments (P_i + y' (a y P_i + b P_(i+1)))/2. shift to the new field by a binomial transform. for the donor, use the new word probability times fresh M_i. multiply by the polynomial count probabilities. in each cell one obtains its mass p and signed target mass d. sum p times 1-h2((1+d/p)/2) over nonempty cells. roundoff guards ignore cells below 2e-16, and clip the signed conditional mean to the theoretical limit 0.8. the independent check uses exact rational arithmetic prior to the final logs.

with direct observation of the full normalized flow and Y, all older observations are conditionally irrelevant. for this forecast the whole field can be replaced by the one number aY+bZ. the computed information interval sums its even moments divided by i(i-1) ln(2), through degree 80. the omitted tail is bounded by 0.8^82 / (82 times 81 times (1-0.8^2) times ln(2)), below 7e-12 bits apart from numerical rounding. this is the full-past score in a coherent history because the entire past determines Z. precise observation is a bound on performance, not a free physical sensor.

an even simpler objection works with one extra binary comparison, if the instrument can compare the two currents against an accurate threshold. subtract the known contribution of the latest harvest and ask which side has more old marks. its answer T = sign(Z-(1-s)Y) = sign(Z_previous) uses one stored side and one current bit of output. ties may be split fairly. for 0<s<=1/2 it recovers the previous side exactly except on null infinite runs, so its score is W(2,0). at higher s it need not identify any particular side in history.

a conservative lower bound for its score uses D = Z-C Y. by symmetry E[Z|Y] = C Y. the fair-reference information function of the signed target mean has second derivative at least 1/ln(2). conditional strong convexity gives a gain over W(1,0) of at least b^2 E[E[D|Y,T]^2]/(2 ln(2)). Cauchy bounds the second factor below by E[D T]^2. since D = s Z_previous + (1-s-C)Y, E[D T] is at least s E|Z| - |1-s-C|. Holder gives E|Z| >= M_2^(3/2)/sqrt(M_4). use the nonnegative part before squaring the resulting lower bound. the comparator outputs one bit but needs reliable aggregate sensing and subtraction. no claim is made that it costs one contact. if the comparator costs less than A R times its guaranteed score less 1 and the common 0.05, it can invade at that state. this is an analytic challenge to the endpoints, separate from the actual paid contact choices. only the contact menu was followed through ecological establishment.

## audit

independent.py uses coordinates x in {0,1}, u in [0,1] for the last side and plus fraction. for every polynomial it pulls an observation back through the two branches. it solves all stationary moment equations together by rational elimination, then multiplies filters backwards to obtain individual probabilities of a complete word, contact count and next side. test_trace.py compares those cells and log scores against the forward calculation at rounded densities, including the decisive frozen and live comparisons. both are calculations of the same proposed process. this is a numerical and algebraic audit, not empirical replication.

logarithmic population and resource integration uses scipy solve_ivp with relative tolerance 3e-9 and absolute tolerance 3e-11. the main one-contact histories use LSODA, cross-checked by BDF. the wider grid, stiff branches and previous relay use BDF. the tests verify the old benchmark, the limits of the signal calculation, donor identity, material and model power budgets, both integrations, counterexamples and the scope of the grid. no arbitrary equilibrium root is used in place of an assembled history. one scalar root appears only in the local fee threshold.

## source checks

1. [di pietro et al. 2022](https://doi.org/10.1038/s41598-022-26324-6), *scientific reports* 12, 21971, [introduction, paragraph beginning “one of the factors”](https://pmc.ncbi.nlm.nih.gov/articles/PMC9768137/). their model uses dropped leaves and retrieval. the relevant point here is the action, modification and later response that constitute indirect coordination.
2. [wilms and eltz 2008](https://doi.org/10.1007/s00114-007-0298-z), *naturwissenschaften* 95, 149-153, [pp. 150-152, figs. 1 and 2](https://homepages.ruhr-uni-bochum.de/thomas.eltz/bilderE/pdfE/cuesnotsignals.pdf). passive footprints could elicit rejection. the choice comparison involved the workers' own footprints. it does not establish the entire inter-individual model.
3. [eltz 2006](https://doi.org/10.1007/s10886-006-9055-6), *journal of chemical ecology* 32, 907-915, [fig. 2 and p. 913](https://www.ruhr-uni-bochum.de/ecoevo/webEltz/bilderE/pdfE/footprints.pdf). measured material accumulated with visits. a two-hour wait did not produce the simple loss one might infer from a fading response.
4. [robinson et al. 2008](https://doi.org/10.1007/s00040-008-0994-5), *insectes sociaux* 55, 246-251, [pp. 248-249, fig. 2](https://eprints.whiterose.ac.uk/id/eprint/46214/1/RobinsonPheromoneDecayInsSoc.pdf). choice at a marked bifurcation changed with time. an exponential fit there concerns behaviour. the repellent analysis selected initially responsive trials. this is a different system from bee footprints.

these are primary studies of separate ingredients. the first is a simulation study. none establishes a specific sensory price, residence time or recurrence in this ladder.
