# assignment 04 · the ladder audit

*17 december 2026 · stage 1 · for joint review by jared and astra*

what did the nested ladder, the priced ladder and the relay establish about accumulating environmental predictive information? which assumptions carried the result, and which one warrants a test next? this kit reproduces the models and the audit controls. no replacement mechanism is run.

## reproduce the report

unzip into a fresh directory. run these commands from the folder containing this file. python 3.10 or later with numpy and scipy is required. the recorded run used python 3.12.16, numpy 2.3.5 and scipy 1.17.0. no network access, plotter, compiler or external data are needed to run the checks.

```sh
python3 -B test_audit.py
```

this one command verifies the three source hashes, reruns their original entry points and checks the numerical results against the supplied data. it takes about 20 seconds on the audit machine. to write a second result file, run the following with a fresh output name. the supplied data are never overwritten.

```sh
python3 -B audit.py --output replay.json
```

keep assertions enabled. the scripts use temporary files, a single numerical thread and the original nested random seed of 271828. the unit tests require the discrete results to agree and compare structured numbers to the archived values within absolute and relative tolerances of 5e-8. solver errors printed in the logs can differ. the script also tests the equations directly. small negative scores near zero can be floating point roundoff.

## the data

`results.json` contains the full numeric return. arrays begin at depth 1 unless the original priced script explicitly includes depth 0. growth rates use the model time unit. densities are continuous.

| key | contents |
| --- | --- |
| source | stdout from each original script and their two structured outputs. includes the original control fits, stability checks, supply crossings and extra starting mixtures. |
| nested | independent support enumeration, original ecological integrations, jump and depletion comparisons. |
| fixed | four stationary signal curves, supports and integrated densities by sharing rule, critical scales and the three probes from depth 3. |
| relay | original settled histories at each supply, independently scored. each row records the weights, densities x, resource R, four scores W, four invasion rates g, power P and relevant differences. |
| common | four laws at supply 320. W permits a fresh optimal readout on each test law. native_tables holds expected log scores transferred without changing the three readouts. |
| branches | live and frozen histories. each segment records the introduced depth, settled x, R, W, g and P, and the minimum and maximum sampled densities and frontier scores. |
| bypass | depth 3 introduced before 2, then 2 restored, at supplies 80 and 320. |

## methods and limits

**nested.** instead of pooling, enumerate all candidate sets of occupied types. with the original unit parameters, the load between two occupied endpoints equals the mean untouched supply over that block minus one. after the last endpoint it is zero. take differences to recover densities, discard nonpositive members and reject any unoccupied type with positive growth. compare the unique support, resource balance and integrated values against the source. for the separate mixed sample of six dyadic values in the original script, enumerate all 720 orders independently. the random block counts in the logs come from the original code.

**fixed.** enumerate chronological binary histories up to the last nonzero lag. each transition drops the oldest bit and appends a new one. solve the stationary equations and normalization jointly by linear least squares. aggregate by suffix. for each context length k, compute the expected base-two log probability of the observed next bit relative to a fair coin. the optimum score is W(k) because the marginal is fair. compare to the source's eight-bit power iteration and the relay's square linear solve. use the smallest resource fraction required by a viable type in the rival case and support enumeration in the separable case. integrate both rules at supply 20 for the four signals and at all seven original mixed-signal scales. the source's fixed numerical survivor threshold is 1e-6. rates against a depth-3 resident use R = 3/(A W(3)) or, for a separable challenger j, the return 3 + A [W(j) - W(3)].

**relay.** for densities x, lag weights equal 0.8 times (1,x) divided by 1 + sum(x). the remaining 0.2 is fresh fair noise. solve for a stationary signal at each population state. gross yield per head is A R W(k). growth is this yield divided by k, minus one. dR/dt = 1 - R (1 + sum(x)). total gross yield P equals sum(k x_k) at equilibrium. the audit recomputes all occupied and putative growth rates through depth 4. excess entropy sums W(full) - W(j) from j = 0 through one below the process order, with W(0) = 0. the original pure-lag checks match W(full) by their prescribed root solve. these are the original control settings. no parameters were fitted to improve the audit.

**crossed tests.** use the original background and all three settled relay laws at 320. pad lag weights with zeros to length four for a common sample space. on law i the joint probability table J_i(c,y) is indexed by the last k symbols c and next symbol y. the transferred score at depth k is the sum of J_i(c,y) log2[2 q_k(y|c)], where q_k is the optimal conditional probability on the settled law when depth k first established. this is an observer's test of hypothetical readouts. the model contains neither a learning rule nor a physical decoder. no scores from this test enter the simulation. the native growth law itself uses W.

**freezes.** use A = 320 throughout. begin with R = 1 and no consumers. introduce each of depths 1, 2, 3, 4 once in that order at density 1e-5, allowing 500 model time units per segment. the live arm always uses the population-dependent signal. arm i follows that arm identically through the ith settled stage, then uses the exact lag mixture of that stage within the original fixed rival model. arm 0 uses the untouched lag-1 background. the resource, densities and subsequent introductions remain dynamic. no feedback beyond the cut affects the signal. this holds the law, not the particular random symbols, fixed. the stationary calculations require no simulated symbol draws.

**checks on time and persistence.** an independent backward differentiation formula integration in log densities and log resource uses relative tolerance 2e-9 and absolute tolerance 2e-11. compare to the original LSODA solver and equilibrium roots, then check rates and balance. the source inserts the next probe at its fitted root. the audit carries through the preceding numerical endpoint. never-introduced types are exactly absent. an exponentially declining density can round to zero in a later segment. the audit calls a type sustained if its density is at least 0.5 on every integer sample from 401 to 500 within that segment. the frontier is the highest W among those types, reported at the endpoint. sampled variation is under 2e-7. changing the density floor from 1e-6 to 5 leaves all 320 branch classifications unchanged. the smaller-supply source results refer to positive equilibria, not this sample cutoff. in particular depth 2 at A = 20 has density 0.2983. these are deterministic tests, not finite-population extinction estimates.

**bypass.** begin with the original depth-1 equilibrium. omit depth 2 and introduce depth 3. after 500 units introduce depth 2 and wait another 500. apply the same checks. the intermediate community is vulnerable to absent types. the restricted trajectory only tests whether establishment required the depth-2 predecessor. no lineage, route of mutation or financing rule is added.

## source map

the three files in `source/` are byte-for-byte copies of the supplied programs. their hashes are checked inside `audit.py`. the original root was `/workspace/scratch/3d3b8aed49a1`. paths below are relative to it. the pdfs document the argument and are unnecessary for running the code.

| file | use |
| --- | --- |
| ladder_of_gradients.pdf, pp. 1-5 · ladder_checks.py, lines 23-145 | access, equilibrium, convergence, invasion and the single recall task |
| upload/priced_ladder.py, lines 41-207 · priced_ladder_review.pdf, p. 1 | fixed signals, sharing, prices and supply sweep |
| priced_relay.py, lines 42-230 · priced_ladder_review.pdf, pp. 2-4 | relay law, introduction protocol, native scores, controls and limitations |
| the_evolution_of_predictive_reach.pdf, pp. 1, 4-6, 10-15, 25-27 | claim, alternatives, measurement and stage |
| predictive_frontier.pdf, pp. 1-3 | scope of the separate partner and interception example |

the original scripts' full numerical outputs and these audit controls are in the data file. authoring code for the accompanying report is unnecessary for the calculations. no outside empirical results enter this audit.
