# assignment 03 · reproducing the investigation

*the evolution of predictive reach · 17 december 2026*

start with [assignment_03_memo.md](assignment_03_memo.md) for the question, assumptions, physical references and interpretation. these are calculated and simulated outcomes for a model radio receiver. its hardware, design costs, trial times and opportunities to change are assumptions. the figures are not experimental measurements.

## run the checks

extract everything to a single folder. use that folder as the working directory. the runs reproduced here used python 3.12.16 with numpy 2.3.5. the first two commands regenerate the supplied result files. copy the folder first if you want to compare with the archived outputs.

```bash
python3 receiver.py
python3 validate.py
python3 coordinator_check.py
```

the independent investigator supplied the memo, receiver.py and validate.py. receiver.py propagates the balance distribution, writes results.json and regenerates six csv tables. validate.py runs a separate simulation of 400,000 histories and writes validation.json. see the calculation record in the memo for a guide to each table.

the coordinator supplied coordinator_check.py. it calculates the first comparison using binomial counts, then propagates selected histories through the second intervention with and without the operating-cost check. it compares its results with results.json and writes its report to standard output. coordinator_check.json contains the archived report.

## interpreting the results

one work unit F is the usable energy received on one hit. the first comparison includes every initial history, with one change per device. the second comparison starts from the same eligible histories on both sides, chosen before diverting any new earnings. its percentages have a different denominator. the 212 packets used to assess incremental payback consist of twelve trial packets and 200 service packets. this calculation credits all overflow and grants sufficient capital for uninterrupted operation.
