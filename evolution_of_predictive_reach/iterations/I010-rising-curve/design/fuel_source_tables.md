# Fuel source tables for I010

Written by `write_fuel_source_tables.py` from `fuel_source_characterisation.json`, which `characterise_fuel_sources.py` computes by exact Markov-chain algebra. No population was run and nothing here is typed by hand.

The four fuel sources proposed:

- `no_structure`: independent fair fuel forms
- `one_step`: form repeats the previous form with probability 0.6200
- `two_step_delay`: form repeats the form of two epochs earlier with probability 0.8
- `hidden_regime`: regime switches with probability 0.02 per epoch; a delivery differs from the regime's usual form with probability 0.25

## How much there is to know

Bits that the last k fuel forms carry about the next one.

| Source | k=0 | k=1 | k=2 | k=3 | k=4 | k=6 | k=8 | k=12 | k=18 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `no_structure` | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `one_step` | 0.0000 | 0.0420 | 0.0420 | 0.0420 | 0.0420 | 0.0420 | 0.0420 | 0.0420 | 0.0420 |
| `two_step_delay` | 0.0000 | 0.0000 | 0.2781 | 0.2781 | 0.2781 | 0.2781 | 0.2781 | 0.2781 | 0.2781 |
| `hidden_regime` | 0.0000 | 0.0420 | 0.0660 | 0.0828 | 0.0940 | 0.1074 | 0.1139 | 0.1186 | 0.1199 |

## Bounds on what the whole past says about the next form

The last 18 forms give a lower bound. Revealing the source's hidden state just before those 18 forms gives an upper bound, because that state screens off everything earlier. "Beyond the last form" is the bound minus what the last form alone holds.

| Source | Lower bound | Upper bound | Last form alone | Beyond the last form, at most |
| --- | --- | --- | --- | --- |
| `no_structure` | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| `one_step` | 0.041958 | 0.041958 | 0.041958 | 0.000000 |
| `two_step_delay` | 0.278072 | 0.278072 | 0.000000 | 0.278072 |
| `hidden_regime` | 0.119884 | 0.120178 | 0.041958 | 0.078220 |

## What a structure with a given number of internal states can hold

Every transition table was examined for one to four states, each scored for a structure started in internal state 0 and with the better prepared form assigned to each state (the convention of the design calculation; the registered measurement differs, see `prereg.md`). Each cell gives the largest fraction of arrivals a structure with that many states can be prepared for and, in brackets, the predictive information in bits of the table that achieves it, then the part of it that goes beyond what the last form alone would give. In every cell that table also holds the most predictive information of any table with that many states (checked when this file is written).

| Source | 1 state | 2 states | 3 states | 4 states |
| --- | --- | --- | --- | --- |
| `no_structure` | 0.5000 (0.0000; 0.0000) | 0.5000 (0.0000; 0.0000) | 0.5000 (0.0000; 0.0000) | 0.5000 (0.0000; 0.0000) |
| `one_step` | 0.5000 (0.0000; 0.0000) | 0.6200 (0.0420; 0.0000) | 0.6200 (0.0420; 0.0000) | 0.6200 (0.0420; 0.0000) |
| `two_step_delay` | 0.5000 (0.0000; 0.0000) | 0.5833 (0.0219; 0.0526) | 0.7167 (0.1625; 0.1625) | 0.8000 (0.2781; 0.2781) |
| `hidden_regime` | 0.5000 (0.0000; 0.0000) | 0.6200 (0.0420; 0.0000) | 0.6429 (0.0792; 0.0436) | 0.6784 (0.1029; 0.0644) |

Saturating counters (one state up for form 1, one state down for form 0, stopping at the ends) give a lower bound for more states. Same layout: prepared fraction (bits; bits beyond the last form). In `hidden_regime` the counter equals the best of all tables for one to four states.

| Source \ states | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `hidden_regime` | 0.5000 (0.0000; 0.0000) | 0.6200 (0.0420; 0.0000) | 0.6429 (0.0792; 0.0436) | 0.6784 (0.1029; 0.0644) | 0.6845 (0.1146; 0.0736) | 0.6917 (0.1186; 0.0767) | 0.6896 (0.1183; 0.0766) | 0.6877 (0.1162; 0.0752) |
| `two_step_delay` | 0.5000 (0.0000; 0.0000) | 0.5000 (0.0000; 0.0000) | 0.5833 (0.0280; 0.1052) | 0.6500 (0.0731; 0.0947) | 0.6364 (0.0665; 0.0861) | 0.6250 (0.0609; 0.0789) | 0.6154 (0.0562; 0.0729) | 0.6071 (0.0522; 0.0677) |
| `one_step` | 0.5000 (0.0000; 0.0000) | 0.6200 (0.0420; 0.0000) | 0.5870 (0.0304; 0.0000) | 0.5682 (0.0238; 0.0000) | 0.5561 (0.0196; 0.0000) | 0.5476 (0.0166; 0.0000) | 0.5414 (0.0145; 0.0000) | 0.5366 (0.0128; 0.0000) |

## What variation alone gives

Predictive information in bits of 4,000 transition tables drawn uniformly at random and started in state 0, for each number of states, and the part beyond the last form.

| Source | States | Median | Mean | 99th percentile | Largest | Beyond last form: median | Beyond last form: 99th percentile | Beyond last form: largest |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `one_step` | 2 | 0.0000 | 0.0099 | 0.0420 | 0.0420 | 0.0000 | 0.0000 | 0.0000 |
| `one_step` | 4 | 0.0176 | 0.0160 | 0.0420 | 0.0420 | 0.0000 | 0.0000 | 0.0000 |
| `one_step` | 8 | 0.0208 | 0.0200 | 0.0420 | 0.0420 | 0.0000 | 0.0000 | 0.0000 |
| `one_step` | 16 | 0.0231 | 0.0225 | 0.0385 | 0.0420 | 0.0000 | 0.0000 | 0.0000 |
| `two_step_delay` | 2 | 0.0000 | 0.0056 | 0.0219 | 0.0219 | 0.0000 | 0.0526 | 0.0526 |
| `two_step_delay` | 4 | 0.0219 | 0.0345 | 0.1625 | 0.2781 | 0.0526 | 0.1676 | 0.2781 |
| `two_step_delay` | 8 | 0.0600 | 0.0629 | 0.1829 | 0.2533 | 0.0845 | 0.2008 | 0.2533 |
| `two_step_delay` | 16 | 0.0881 | 0.0870 | 0.1830 | 0.2441 | 0.1146 | 0.1974 | 0.2442 |
| `hidden_regime` | 2 | 0.0000 | 0.0078 | 0.0420 | 0.0420 | 0.0000 | 0.0027 | 0.0027 |
| `hidden_regime` | 4 | 0.0104 | 0.0170 | 0.0782 | 0.1029 | 0.0027 | 0.0436 | 0.0644 |
| `hidden_regime` | 8 | 0.0230 | 0.0262 | 0.0816 | 0.1070 | 0.0069 | 0.0441 | 0.0668 |
| `hidden_regime` | 16 | 0.0329 | 0.0344 | 0.0826 | 0.1049 | 0.0120 | 0.0455 | 0.0654 |

## Predicted copy rate by number of states

Copies per epoch are proportional to (prepared fraction) / (1 + cost per state × number of states). Shown relative to a one-state structure, using the best known table for each number of states: all tables up to four states, counters beyond that for `hidden_regime`.

| Source | Cost per state | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `hidden_regime` | 0.01 | 1.0000 | 1.2278 | 1.2607 | 1.3177 | 1.3168 | 1.3182 | 1.3018 | 1.2863 |
| `hidden_regime` | 0.08 | 1.0000 | 1.1545 | 1.1198 | 1.1101 | 1.0560 | 1.0095 | 0.9548 | 0.9058 |
| `two_step_delay` | 0.01 | 1.0000 | 1.1552 | 1.4055 | 1.5538 |  |  |  |  |
| `two_step_delay` | 0.08 | 1.0000 | 1.0862 | 1.2484 | 1.3091 |  |  |  |  |
| `one_step` | 0.01 | 1.0000 | 1.2278 | 1.2159 | 1.2042 |  |  |  |  |
| `one_step` | 0.08 | 1.0000 | 1.1545 | 1.0800 | 1.0145 |  |  |  |  |

For `two_step_delay` and `one_step` the first table shows that four and two states respectively already hold all there is to know, so every further state lowers the copy rate.

