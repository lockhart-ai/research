# Exploratory work for I002 (before pre-registration)

Everything here was done before `prereg.md` was committed. It is not evidence
for any claim in the report.

To respect dead end X09 the pilot was run at parameters that differ from
production in every respect that sets the regime: ring of 400 length units
(production 800), feed levels 0.015 and 0.045 (0.01 and 0.05), switch
interval 80 (100), regions of 20 length units (25), 8 initial pulses, seeds
in the 90000s. No run at the production parameters was made before the
pre-registration, with or without an intervention.

`configs_pilot.json` is the configuration; it is run by `runs/run.py` and
analysed by `analysis/analyse.py`, the same code as production. Outputs went
to `/tmp` and are not kept.

What it was for: debugging the fork driver, the extraction and the analysis;
timing (about 110 seconds for 266 arms on two cores); the size of
fork-to-fork scatter, to size the campaign.

What it showed (seen before pre-registration; pilot parameters, two to four
histories, one or two forks each, so every interval is wide):

- Constant feed: a static lattice. Independent minus twin is zero to within
  0.3% for every measure.
- Markov drive (persistence 0.9), fork inside an interval. Share of pulses in
  regions whose feed is currently high: 0.65 with the twin's fields, 0.50
  with fields from an independent history, 0.62 after level-matched
  transplant. Pulse count over the first 160 time units, independent minus
  twin: -10.5% (95% interval -37 to +16 with four histories).
  Level-matched minus twin: +2%. Lineage survival to 160: 0.80 against 0.92.
  Fork-to-fork standard deviation of the contrast: 5.8 pulses of 33.
- Unstructured drive: fork at a switch instant -6% (interval -18 to +6);
  fork inside an interval +3% (interval -2 to +9). Not distinguishable from
  zero at this size.
- Record substitution, both drives: independent minus twin between 0 and
  -1.2% of the pulse count at every radius, every interval including zero;
  fork-to-fork standard deviation 0.03 to 0.3 pulses. Lineage survival
  identical to three digits in most arms. The substitution does act: mean
  substrate falls from 0.333 to 0.296 at the fork and recovers within about
  40 time units. At these parameters the ring is nearly filled with pulses
  (mean substrate 0.33), and cells farther than 8 length units from any
  pulse are 5 to 7% of the ring, farther than 16 are 0.3%. This is why the
  production radii stop at 8 and include a whole-ring substitution.
- Travelling drive, comb arms: upstream-scrambled minus downstream-scrambled
  -0.2% of the pulse count (interval about +-4%).

The theory note `theory/I002-value-of-a-relationship.md` says which of its
estimates were formed before these values were seen and which after.
