# Exploratory work for I001 (before pre-registration)

Everything in this folder was done BEFORE `prereg.md` was committed. It was
used to find a regime in which subsystems persist under a varying feed, to
choose the grid, and to check that the measurement pipeline runs. It is not
evidence for any claim in the report. Seeds 901 to 906 are used here and
nowhere in production.

What was done, in order:

1. `scan1.py`: single pulse, constant feed, no noise, N = 1000, dx = 0.1,
   kappa in {0.06 .. 0.10} x F in {0.01 .. 0.06}. Pulses persist and divide
   over most of the range. kappa = 0.09 chosen: one pulse persists without
   dividing at F = 0.01, pulses fill space at F >= 0.03.
2. `scan2.py`: the four drives with noise at F_lo, F_hi = 0.02, 0.04
   (N = 4000, dx = 0.1). Subsystems persist under all drives. Turnover was
   low (about 20 extinctions in 10^4 time units under D1).
3. Wider contrast F_lo, F_hi = 0.01, 0.05: about 190 extinctions and 190
   divisions in 10^4 time units under D1 on L = 400. Adopted.
4. Grid: dx = 0.2, dt = 0.1 against dx = 0.1, dt = 0.05 under D1 (F = 0.02,
   0.04): mean subsystem count 47.5 vs 48.1, extinctions 21 vs 23, divisions
   36 vs 33, mean extent 3.18 vs 3.15. Coarse grid adopted; the fine grid is a
   pre-registered robustness run.
5. `configs.json`: pilot runs at the production parameters (L = 800), seeds
   901 to 906, some with passive twins. Used to debug `analysis/extract.py`,
   `analysis/analyse_mi.py` and `analysis/analyse_records.py`.

What the pilot showed (seen before pre-registration; the pre-registered
expectations are informed by it and say so):

- D0: static lattice of about 74 pulses, no turnover after the transient.
- D1: about 56 to 62 subsystems, median completed lifetime about 400.
- D3: about 40 subsystems, median lifetime about 220.
- D2: about 22 to 32 subsystems with large excursions (minimum 5 in one run
  of 24000): the population can come close to extinction under the travelling
  drive.
- Mutual information, two short runs per drive (rough values, bits):
  subsystem descriptors vs feed at lag 0: D1 0.49, D3 0.82, D2 0.89;
  D3 at lead +1: indistinguishable from floor; D1 at lead +1: 0.24, close to
  what the present feed level alone gives at the subsystems' positions (0.26);
  passive patch at least as high as subsystems at lag 0; no-V medium 0.03 to
  0.06 at lag 0 and floor elsewhere.
- The cross-realisation surrogate floor under D2 was large (about 0.1 bits in
  runs of 12000) although the permutation floor was near zero: under D2 a run
  contains only a few hundred independent feed values, and the permutation
  surrogate does not see that. This is why the decision rule in the
  pre-registration uses the cross-realisation surrogate.
- Record: depletion profile at unoccupied probes vs occupation a time s
  earlier, D3: 0.28 bits at s = 80, 0.13 at s = 320, 0.045 at s = 640.

A bug found here: the first version of `lib/mi.py` subtracted one from the
neighbour count and overestimated every mutual information by about 0.24 bits.
The known-answer test caught it before any model data was analysed.

The scan scripts are kept as they were run; they write to /tmp and expect the
model binary to be built.
