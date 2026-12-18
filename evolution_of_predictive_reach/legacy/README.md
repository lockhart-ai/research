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
| `priced_ladder.py`, `priced.json` | Sources whose value comes from the entropy convergence of binary signals | Rival sources: winner maximises harvest per unit depth. Separable sources: survivors are the corners of the least concave majorant. All 8 predictions matched integration. | Existence, sequence prescribed. Returns come from a physical bound on correlated signals, with the signals chosen by hand. The model credits that bound as income, so the information score enters growth directly and removing the observer's calculation would change the dynamics (the archive's audit, `archive-2026-12-17/03_Assignments/04_Ladder_audit/ladder_audit_04.pdf` p. 3). The relay model in `notes/` shares this. |
| `core_ladder.c`, `core_result.py` | Core model: K distinct renewable sources, type k taps sources 1 to k | Exact pooling solution over 500 random landscapes. Source of P01, P02, P03. Simulation survivors were a subset of exact survivors in 12 of 12 landscapes. | Existence, sequence prescribed |
| `weighted_check.py` | Core model with a different number of units needed per source | Pooling solution matches integration to 2.3e-5 over 40 cases. Invasion condition holds. | Same |
| `coevolve.c`, `sweep.py` | Host and parasite arms race over a shallow signal | Host depth grows as the square root of supply, from 2.26 to 74.45 as supply rises from 20 to 20480. Hosts alone stay at depth 1. | Loss avoidance over a fixed prize. See X03. |
| `trace_and_match.py` | What a harvester leaves behind in a signal, and how well depth must match | Feedback registers leak nothing below their length. Random 6-bit rules leak about 70% one bit short. | Supporting calculation |
| `coord.c`, `coord_sweep.py` | Coordination among coders under eavesdropping | Sustained depth is the least of a power, a coordination and an opacity ceiling, within 2% in 23 of 25 settings. Source of P04. | Loss avoidance over a fixed prize. See X04. |
| `side_info.py` | Value of a partner's information in a two-channel environment | Coordination ceiling derived from the environment's statistics and matched by simulation. | Supporting calculation |

Final outputs of each script are in `results/`. Each script regenerates its own.

To build the C programs: `gcc -O3 -march=native -o core_ladder core_ladder.c -lm`,
and likewise for `coevolve.c` and `coord.c`.

## Notes and independent checks from the same sessions

Written by the programme owner while these models were being built. The
project IDs are those used in the reference guide
(`literature/sources/`).

| Files in `notes/` | Guide ID | What it establishes |
| --- | --- | --- |
| `ladder_of_gradients.pdf`, `ladder_checks.py` | p04 | An independent exact solution of the nested ladder by pooling. Derives invasion and coexistence. All checks in the script pass. Agrees with P01 to P03. |
| `priced_ladder_review.pdf`, `priced_relay.py`, `probe_relay.py` | p05 | A relay model that prices added history by conditional entropy. Reproduces its stated thresholds. The probe shows the relay model caps at depth 3. That holds for the original relay rule and prices, at the settings tested: with a flat charge of 0.10 per head added, stored results in the archive show the same relay sustaining depth 4 at supply 5,000 (`archive-2026-12-17/03_Assignments/05_Environmental_traces/materials/results.json`, `scan_hit.single.relay_charge`), and an unreviewed script with a different relay rule also reaches depth 4 (`archive-2026-12-17/05_Exploratory/Relay_variants/dyn_tmp.py`). |
| `coevolution_review.pdf`, `coevolution_checks.py`, `coevolution_runs.csv` | p06 | Exact equilibrium of the host and parasite model, and a leak floor that caps depth at one plus the inverse of the leak. Per-seed values match the simulation in `coevolve.c`. |
| `predictive_information_thesis.pdf` | | A two-page statement of the thesis from the morning of 17 December, before the programme was restructured. |

These notes are also the source of the corrections recorded as X01 and X02 in
`log/dead-ends.md`.

The 27-page research plan that the current programme replaced is in
`programme/history/`.

Not in this repository: the earlier drafts of the July manuscript and its code
archive (guide IDs p03 and p11 to p17), and the documents the guide lists as
p08 to p10.

## The archive of the earlier workstream

`archive-2026-12-17/` holds a separate, earlier line of work on the same
question: its programme editions, seven model packages, six assignments with
reviews, and exploratory variants. Read `archive-2026-12-17/QUARANTINE.md`
first. Several of the notes above also appear there, sometimes in a later
version: the ladder, priced-ladder and coevolution notes have identical text
in both places; the thesis note in the archive is a longer, four-page
version; and the `coord.c` kept in the archive is an earlier version without
the leak parameter.

What the archive's work found is in the ledgers: K14 to K34 in
`log/known-results.md`, P09 to P19 in `log/principles.md` and X10 to X18 in
`log/dead-ends.md`. Each was checked against the archive's files in
`archive-2026-12-17/VERIFICATION.md`.
