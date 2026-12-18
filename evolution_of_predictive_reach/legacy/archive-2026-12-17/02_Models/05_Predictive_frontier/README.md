# when prediction pays for more prediction

research files for jared lockhart, 17 december 2026

start with `predictive_frontier.pdf`. pages 1, 5 and 7 give the main results. page 4 derives the entry rule. page 6 tests reversal, and page 8 proves persistence for the continuous matched system. page 9 supplies the equilibrium recipe. these are theoretical examples and synthetic data.

## how to find a result

`all_cases.csv` has one row per condition. the folders below each contain a per-run table named `runs.csv`, a table named `summary.csv`, and one time series per case and seed. seed indices restart at one in each case. the 356 runs cover 46 conditions and include preliminary variants. only 16 runs use the main parameters.

| folder | runs | role |
| --- | ---: | --- |
| parts_runs | 110 | separately purchased signal and receiver components. the case named parts is the main model |
| controls | 22 | the low supply comparison at the same numerical step as high supply, and two general funding controls |
| runs | 224 | preliminary cases with variation at birth, or with simultaneous changes to both parts |
| original | separate | the two supplied coordination files, unchanged, and the output from running their original sweep |

| result | case names |
| --- | --- |
| page 1 trajectory | parts and parts_off |
| page 5 supply series | parts_low_fine, parts, parts_supply, parts_abundant |
| page 6 descendants | retention.csv from retention.py |
| page 7 first section | parts, parts_off, parts_one_cap, parts_blind, parts_exposed, parts_alone, parts_fixed, parts_mixed |
| page 7 funding change | parts_general, parts_origin |
| page 7 numerical and rate checks | parts_half_step, parts_half_size, parts_large_cap, parts_slow |

## reproduce

run commands from the extracted folder. the simulations need python 3.10 or newer and g++ with c++17 support. analysis and figures additionally use numpy, scipy and matplotlib. the environment used python 3.12.16, g++ 14.2.0, numpy 2.3.5, scipy 1.17.0 and matplotlib 3.10.8. different implementations of standard library binomial draws may give different paths for a seed.

check all the supplied histories and regenerate the analytic and numerical summaries with the following commands.

```sh
python -B check_traces.py
python -B summary.py > comparison.csv
python -B analysis.py
python -B coexistence.py
python -B retention.py > descendant_check.csv
python -B figures.py
```

`audit.txt`, `equilibrium.txt`, `coexistence.txt`, `retention.csv` and the figures folder contain the corresponding outputs. the audit tests accounting and summary consistency. the derivative comparison is a numerical check on the calculation in the proof.

for a short run, use one seed per selected case. output directories must be new. the driver builds the simulator in a temporary directory.

```sh
python -B experiments.py --quick --jobs 3 --out short --traces --cases parts parts_off parts_alone parts_origin
python -B check_traces.py short
```

to repeat all 356 trials in a single folder, run the commands below. the last command makes the table comparable with all_cases.csv.

```sh
python -B experiments.py --jobs 4 --out full --traces
python -B check_traces.py full
python -B summary.py full > repeat.csv
```

the plotting script reads the supplied parts_runs histories by default. to use the fresh runs, change its series function's folder default to full. the report source uses xelatex and the supplied figure pdfs. the original fonts are ibm plex sans, lora and dm mono. the source provides fallback fonts. layout and page breaks may vary with fonts.

```sh
xelatex predictive_frontier.tex
xelatex predictive_frontier.tex
```

to reproduce the older coordination sweep, run `python original/coord_sweep.py` with gcc and numpy installed. this compiles a local executable named coord in that directory. the older sweep uses different dimensions and prices.

## interpretation and units

- the main variant uses a single finite flow, signal and receiver costs of half a structural unit per component, and a public word that is replaced at each encounter. its ability to generate a larger alphabet is assumed. the prediction task has an analytical success probability. the simulation samples payoffs directly from this rule, without simulating a memory circuit.
- structural accounts use integer tickets worth 0.25 units. each time increment allocates supply, samples natural losses and interceptions, modifies surviving pairs and builds new assemblies. no pair changes two parts in one tick. a type pools unspent balances even while it has no members. building an inherited copy still costs its full price.
- the defaults and case overrides in experiments.py specify every run. the primary case uses 40 steps per time unit, eta 0.0006 and loss rate 0.009 per nonempty side. slower changes use eta 0.00015 and loss rate 0.0005. the funded variants give a share of the incremental work to additions. the general controls use the same fraction of every pair's earnings, calibrated at six matched bits. parts_origin starts with zero-bit pairs only plus solitaries and observers.
- a class reaches the active threshold at density 0.5. x0, x1 and subsequent fields group pairs by predictive bits. zero_pairs counts pairs with neither part present. mean_q includes solitary hosts with zero bits. pair_q excludes them. neither average includes observers.
- front is the greatest active depth at a sample, with zero also the fallback for no active class. h90 counts each class separately and takes the highest class above the density threshold in at least 540 of the 600 late samples. a value of -1 means none qualifies. hit12 is the first sample with front at least 12, or -1 when never reached. all_cases.csv reports its median among runs hitting 12. the 90 percent cutoff is a descriptive choice. the runs.csv files also report h50 and h99.
- input and captured record the 80 percent construction share in tickets. stock includes standing assemblies, balances and reserves. natural includes removed components. heat is lost during interception. the other half of an intercepted host is transferred internally. captured divided by 32, population scale and elapsed time gives mean realized useful power over an interval, using the change in the cumulative counter. the model assigns 10 percent of captured gross power to load. useful power therefore tracks capture by assumption.
- up and down count changes to existing pairs across the whole run. additions and losses each move one component in the primary case. births, deaths and the integer work in inherited copies are separate. a loss of a component need not remove a bit of mutual information.
- the lineage calculation uses a frozen continuous environment. it follows expected numbers with a separate linear generator and a first-passage filter. pooled tickets in the finite simulator do not furnish individual genealogies.
- the initial choices, transfer fractions, mixed encounter rule and sensory prices are model assumptions. the parameter sets are exploratory. the model gives no estimate of how common this ecology is in nature.
