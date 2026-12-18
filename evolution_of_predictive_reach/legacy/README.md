# Legacy models

Models built on 16 and 17 December 2026, before the programme was fixed. They
are kept for reference and are not part of the current line of work.

A fuller account of these results is in the document "Information ladder models: status and overnight results": https://claude.ai/artifact/E5PbYx3naVgcnGMi3dcvrZ

**Standing.** In every model here the sequence of opportunities was arranged
by hand, so that each further source needed one more unit of memory. They show
how a population moves through a given sequence. They do not show where such a
sequence comes from, and none meets the self-organisation standard.

| Files | What it models | Main result | Standing |
| --- | --- | --- | --- |
| `ladder.py`, `results.json` | First toy ladder: sources gated by memory depth, geometric supply | Frontier reaches depth about 25 by t = 60. Neutral drift reaches 6 by t = 400. | Existence, sequence prescribed. Growth exponent was an artefact (X01). |
| `priced_ladder.py`, `priced.json` | Sources whose value comes from the entropy convergence of binary signals | Rival sources: winner maximises harvest per unit depth. Separable sources: survivors are the corners of the least concave majorant. All 8 predictions matched integration. | Existence, sequence prescribed. Returns come from a physical bound on correlated signals, with the signals chosen by hand. |
| `core_ladder.c`, `core_result.py` | Core model: K distinct renewable sources, type k taps sources 1 to k | Exact pooling solution over 500 random landscapes. Source of P01, P02, P03. Simulation survivors were a subset of exact survivors in 12 of 12 landscapes. | Existence, sequence prescribed |
| `weighted_check.py` | Core model with a different number of units needed per source | Pooling solution matches integration to 2.3e-5 over 40 cases. Invasion condition holds. | Same |
| `coevolve.c`, `sweep.py` | Host and parasite arms race over a shallow signal | Host depth grows as the square root of supply, from 2.26 to 74.45 as supply rises from 20 to 20480. Hosts alone stay at depth 1. | Loss avoidance over a fixed prize. See X03. |
| `trace_and_match.py` | What a harvester leaves behind in a signal, and how well depth must match | Feedback registers leak nothing below their length. Random 6-bit rules leak about 70% one bit short. | Supporting calculation |
| `coord.c`, `coord_sweep.py` | Coordination among coders under eavesdropping | Sustained depth is the least of a power, a coordination and an opacity ceiling, within 2% in 23 of 25 settings. Source of P04. | Loss avoidance over a fixed prize. See X04. |
| `side_info.py` | Value of a partner's information in a two-channel environment | Coordination ceiling derived from the environment's statistics and matched by simulation. | Supporting calculation |

Apart from the two small JSON files, outputs are not stored. Each script regenerates its own.

To build the C programs: `gcc -O3 -march=native -o core_ladder core_ladder.c -lm`,
and likewise for `coevolve.c` and `coord.c`.
