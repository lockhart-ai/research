# Design calculation for I010

Done for the proposal, before any population is run. It characterises the
fuel sources and what finite tables can hold. Nothing here involves copying,
variation or selection.

| File | What it is |
| --- | --- |
| `characterise_fuel_sources.py` | Exact calculation: information in recent forms, every transition table with one to four states, saturating counters to eight states, tables drawn at random. Four candidate settings of `hidden_regime` are compared; the proposal uses the second. |
| `fuel_source_characterisation.json` | Its full output. |
| `fuel_source_characterisation.txt` | The same, as printed. |
| `write_fuel_source_tables.py` | Formats the tables the proposal quotes, so no number is typed by hand. |
| `fuel_source_tables.md` | The tables. |

To regenerate: `python3 characterise_fuel_sources.py` (about ten seconds),
then `python3 write_fuel_source_tables.py`. Needs numpy.

Quantities, all for a table started in internal state 0 (a convention of
this calculation, not the registered measurement; see `prereg.md`):
predictive information; information beyond the last form (conditional on
the previous form); the largest prepared fraction over prepared forms.
Bounds on what the whole past says about the next form: a lower bound from
the last 18 forms and an upper bound with the source's hidden state before
them revealed. The independent review computed the same two bounds for
`hidden_regime` separately (0.119884 and 0.120178 bits).

Known answers the calculation reproduces: under `one_step` the information
beyond the last form is zero for every table; `one_step` with two states gives
1 - H(0.62) = 0.0420 bits; `two_step_delay` with four states gives
1 - H(0.8) = 0.2781 bits; `no_structure` gives zero for every table; the
one-form reader in `hidden_regime` is prepared for 0.98 x (0.75^2 + 0.25^2)
+ 0.02 x 2 x 0.75 x 0.25 = 0.62 of arrivals.

One error was found and fixed while writing it: raising a transition matrix
to a high power by repeated squaring let rounding error in the row sums
grow, which showed as about 0.0001 bits of spurious information for a
one-state structure. Rows are now renormalised at each squaring, and a
one-state structure gives exactly zero.
