---
id: M01
name: rd-spots
created: 2026-12-17
language: C (integrator), Python (readers and tests)
---

# Model specification: rd-spots

A one-dimensional Gray-Scott-type reaction-diffusion system on a ring, with a
feed rate that varies in space and time. In part of its parameter range the
autocatalyst forms localised pulses that persist, divide and die. Nothing in
the model names them: the program integrates two fields and writes them out.

## Physics

- Sources of free energy and how they are renewed: substrate U is supplied
  everywhere at rate F(x, t) (1 - u), relaxation towards a reservoir held at
  u = 1. F(x, t) is the drive. It takes two levels, F_lo and F_hi, on regions
  of fixed length. The reservoir is never depleted.
- State variables: two concentration fields u(x, t) >= 0 (substrate) and
  v(x, t) >= 0 (autocatalyst) on N cells of width dx, periodic.
- Local interactions: U + 2V -> 3V at rate u v^2; V -> inert product at rate
  kappa v; diffusion of both species.

      du/dt = Du u_xx - u v^2 + F(x, t) (1 - u) + sigma_u xi_u
      dv/dt = Dv v_xx + u v^2 - kappa v         + sigma_v v xi_v

  xi_u, xi_v are independent Gaussian white noises, independent in every cell
  and time step (Euler-Maruyama; amplitude sigma sqrt(dt) per step per cell,
  so the noise is tied to the grid). The noise on v is multiplicative, so
  v = 0 stays absorbing: autocatalyst cannot appear from nothing.
- Rates and timescales (defaults): substrate refill 1/F = 20 to 100;
  autocatalyst decay 1/kappa = 11; substrate diffusion length
  sqrt(Du/F) = 4.5 to 10 (5.8 at the mean feed); autocatalyst diffusion length
  sqrt(Dv/kappa) = 0.33; drive switch interval 100.
- Constraints and conservation laws: with F = 0 and kappa = 0 the reaction
  and diffusion conserve the integral of u + v (tested). In a statistically
  steady state the mean feed inflow equals the mean consumption of substrate,
  integral of F (1 - u) = integral of u v^2 (checked in each run).

### Drives

| Label | `drive` | Definition |
| --- | --- | --- |
| D0 constant | 0 | F = (F_lo + F_hi)/2 everywhere |
| D1 local switching | 1, p_stay = 0.9 | every t_switch each region of Lr cells keeps its level with probability p_stay, else flips; regions independent; fair two-state Markov chain |
| D3 unstructured | 1, p_stay = 0.5 | as D1, but the level is redrawn independently at each switch |
| D2 travelling | 2 | F(x, t) = g(floor((x - c t)/(Lr dx))), g an i.i.d. fair binary sequence, c = Lr dx / t_switch. At a fixed point the feed is redrawn independently every t_switch, exactly as in D3; the difference is that the level that will arrive is already present upstream. The pattern is not periodic: new random regions enter at x = 0, so F(x, t + tau) = F(x - c tau, t) holds only for x >= c tau. The ring therefore has a seam at x = 0 across which the feed is unrelated, a stationary boundary that the rest of the pattern lacks; pulse numbers next to it are higher than elsewhere (I002). D2 and D3 are also not matched in spatial structure: D3 has a stationary boundary at every region edge and holds about a quarter more pulses than D2 (I001 and I002 base counts). |

| D4 jump rotation (I008) | 3, `jump_s` = s | Regions of Lr cells with fixed boundaries, as in D1 and D3. A binary pattern g on the nreg regions, drawn once at the start. At every switch the whole pattern is rotated by s regions: the level of region j in interval k is g[(j - s k) mod nreg]. An intervention on the environment, built to pose one question (below). |

#### The jump rotation (drive 3), an intervention on the environment

Added in I008 to the design of I002's reviewer (I002 `review.md`, "A clean
test of advance information"). It is a property of the environment chosen by
hand to pose a question. It is not a rule acting on subsystems, and it adds
nothing to the dynamics: the equations, the update loop and every other
drive are unchanged (tested bit for bit against the source before the
change).

- The pattern. g has nreg/2 high and nreg/2 low regions. A uniformly random
  arrangement is redrawn from the drive stream until the number of unequal
  cyclic pairs, #{j : g[j] != g[j + d]}, equals nreg/2 at every separation
  d = |s m| mod nreg (the shorter way round) for s in the set `jump_set`
  (default 1,3,5; up to four jumps) and m = 1, ..., `jump_lags` (default 3;
  for 32 regions and the default set the separations are 1, 2, 3, 5, 6, 9,
  10 and 15; for the set 1,3,7 they are 1, 2, 3, 6, 7, 9, 11 and 14). nreg
  must be a multiple of 4.
- What that gives. With m = 1: for a jump of 1, 3 or 5 regions in either
  direction, exactly half of the regions change level at every switch, so a
  region's next level is unrelated to its present one, as under D3. With
  m = 2 and 3 the same holds between a region's level and the one it had two
  and three switches earlier, whatever the jump. Between arms restarted
  from one state this holds from the fork on and not across it (see the
  second limit below). `jump_lags=1` gives the
  condition as the reviewer wrote it (separations 1, 3 and 5 only); under
  that condition the number of unequal pairs at separations 2, 6 and 10 is
  free and differs between them by 4 regions (standard deviation over
  patterns), so arms with different jumps would differ in how often a region
  keeps the level it had two switches before. Beyond `jump_lags` switches
  the levels at a point are not matched between jumps, and the pattern
  returns to its starting arrangement after nreg/gcd(nreg, s) switches.
- What is the same for every s, at every instant: the levels on the ring and
  their cyclic order (the ring holds a rotation of g), the positions of all
  boundaries (fixed), the number of regions that change at a switch, and the
  switch instants. What differs: where on the ring the level that a region
  will have next is found now. For s = +1 it is in the neighbouring region
  on the low-x side, for s = -1 on the high-x side, for s = +3, -3 or +5 it
  is 3 or 5 regions away.
- The feed at a step is a function of g, s and the number of steps taken,
  and of nothing else. The drive stream is used once, to draw g; the fields
  and the noise stream are never consulted (tested: the logged levels equal
  g[(j - s k) mod nreg]; the same log results whatever the fields, the noise
  and the reaction parameters; on passive medium the feed that acts, measured
  cell by cell at every step, is the logged one).
- On restart `jump_s` may differ from the value of the run that wrote the
  state: the levels in force are kept and are rotated by the new value from
  the next switch on. This is how the arms of I008 are made. A restart with
  the same value is bit-identical to the uninterrupted run. The state file
  holds the levels in force, as for drive 1; `jump_s`, `jump_lags` and `jump_set` are not
  stored in it and must be given again (the last two matter only when the
  pattern is drawn, at the start of a run). `reseed_drive` has no effect
  under this drive, because the stream is not used after the pattern is
  drawn.
- Log: `.drive` holds the level of every region in every interval, as for
  drive 1, and `m01io.Feed` reads it the same way. The meta file adds
  `jump_s`, `jump_lags` and `jump_draws` (the number of arrangements drawn
  before one was accepted).

A second limit, found in I008 and corrected after its review: **the law
of the feed in time at a point is the same between arms only after a
fork.** Across the fork the sequence of levels at a point mixes the jump of
the history with the jump of the arm, and it differs between arms. Arms that
differ in the sign of the jump are mirror images in the feed they receive
after the fork and not in the fields they start from. In a history under a
jump of b, the level a region held m intervals earlier lies b m regions to
one side. A restart with jump s gives a region, in its i-th interval, the
level that stood s i regions away, so it returns the region to a level it
held before whenever -s i = b m (mod nreg). With s = -b that happens in
every interval, in reverse order of time, and the sequence at every point
becomes a palindrome about the fork. On a ring of 32 regions the wrap adds
further returns. Interval after the fork in which each arm returns every
region to an earlier level, with the time since that level was held
(I008 `analysis/out_stage2/posthoc.md`; earlier holdings up to 12 intervals
back):

| History under | Arm +1 | Arm -1 | Arm +3 | Arm -3 | Arm +5 or +7 |
| --- | --- | --- | --- | --- | --- |
| +3 | 2nd: 1100; 5th: 1300; 8th: 1500 | 1st: 1100; 3rd: 300; 4th: 1500; 6th: 700 | none | every interval: 100, 300, 500, ... | +5: 1st: 900; 4th: 700; 8th: 1500 |
| +1 | none | every interval: 100, 300, 500, ... | 7th: 1700; 8th: 1500 | 1st: 300; 2nd: 700; 3rd: 1100; 4th: 1500 | +5: 4th: 1500; 5th: 1100; 6th: 700 |
| +7 | 1st: 900; 4th: 700; 8th: 1500 | 3rd: 700; 6th: 1500; 7th: 700 | 4th: 1500; 5th: 1100; 6th: 700 | 1st: 500; 2nd: 1100; 7th: 900; 8th: 1500 | +7: none |

This matters because the number of pulses a region carries depends on the
sequence of levels it has held over several intervals (I008: a region high
for 1 to 6 or more intervals holds 0.85 to 3.25 pulses). In I008 a reversed
arm held 3% more pulses than a continuing one over 700 time units, and 6 to
12% more in the first 300; a return after 300 time units cost about 3% in
that interval and one after 700 was not visible. Calibrations that take two
arms as mirror images are valid only where neither arm makes an early
return.

A third limit, from the same review: **the pattern law leaves the
separations it does not name unbalanced.** With pair counts fixed at 16 for
the separations reached in one to three switches, the number of unequal
pairs at separation 4 averages about 19 of 32 (and about 19.5 at separation
12, 15 at separation 8). Under a jump of 3 or 5, separation 4 relates a
region's level to its neighbour's one interval earlier or later, weakly and
with a sign that depends on the pattern. In I008 the difference between the
two edge zones of regions in arms +3 and -3, which was meant as a zero for
the edge contrast, followed each pattern's pair count at separation 4
(r = +0.77 in both stages, +1.3 to +1.7% of the edge count per pair). A far
arm is therefore not neutral for measures of position within a region.

A known limit, stated by the reviewer who designed it: a neighbouring
region that holds a region's next level also supplies substrate across the
boundary before that level arrives. In this model the cue is the supply, so
a difference between jumps cannot separate "information about the next
level" from "an ordering of supply in time".

### Thermodynamic status (known limitation)

Both reactions are irreversible and the feed is a relaxation to an ideal
reservoir, so chemical potentials, free energy and entropy production are not
defined. The model has a material budget, not an energy budget. "Supply
captured" by a subsystem is therefore measured as its rate of substrate
consumption, the integral of u v^2 over the subsystem. A thermodynamically
consistent variant would need: reversible reactions U + 2V <-> 3V and V <-> P
with rate constants obeying local detailed balance; an explicit product
species P and chemostats for U and P defining the affinity that drives the
system; noise derived from the reaction and diffusion fluxes (chemical
Langevin or reaction-diffusion master equation) in place of the ad hoc terms
above. Dissipation would then be flux times affinity, and the drive would be
a modulation of a chemostat's chemical potential.

## Assumptions declared

- Memory: none supplied. Whatever a pulse retains about past feed is in the
  fields u and v.
- Reproduction: none supplied. Pulses divide as a consequence of the
  reaction-diffusion dynamics (pulse self-replication).
- Variation: none supplied beyond the two noise terms and the drive.
- Anything else supplied by hand: every number in the parameter table; the
  form and the statistics of the drive; the decision that the feed modulates
  only the supply term of U and not the removal of V (in the standard
  Gray-Scott model, derived for a stirred flow reactor, V is removed at rate
  F + k; here the removal rate kappa is constant so that the drive acts on the
  supply alone); the form of the noise; the initial condition (n_init pulses
  seeded at equal spacing).

## What is not in the model

No rule refers to prediction or rewards it. No quantity computed from the
future of the drive enters the dynamics: the feed at step n is a function of
the drive's random stream up to step n only (for D2 the whole sequence g is
drawn in advance, but only the part inside the domain acts on the fields).
There are no agents, no heredity, no selection rule, no fitness and no
objective. Subsystems are identified afterwards, from written frames, by
`lib/subsystems.py`; the integrator does not know they exist. A test confirms
that turning frame output off leaves the final state bit-identical.

What comes closest: the travelling drive D2 and the jump rotation (drive 3)
are constructed so that information about a point's future feed exists
elsewhere on the ring. That is a property of the environment chosen by hand
to pose the question, not a rule acting on subsystems. Under the jump
rotation the whole future of the feed is fixed by the pattern and the jump,
as under D2 it is fixed by the sequence; the feed applied at a step is
computed from the pattern and the step count alone, and nothing that acts on
the fields reads any later level.

The restart facility (below) is an experimenter's intervention on a forked
copy of a run. It sets the initial condition of a continuation, or the
realisation of the drive from that moment. It does not change the equations,
and none of its options looks at the fields: which cells are replaced is
given by a mask file written by the observer before the continuation starts.
The comb option of the travelling drive does remove, on purpose, the relation
between the feed in one stretch of the ring and the future feed of the
stretch downstream of it. That is the intervention of I002, declared here so
that it is not mistaken for part of the model.

The comb option does a second thing, which I002's design did not intend and
its review brought out. Each edge of a comb stretch becomes a stationary
boundary between two stretches whose feed levels are independent of each
other at all times. The unbroken travelling pattern has no such boundary
except at the ring's own seam at x = 0, where the pattern enters. In the
untouched runs the windows next to that seam hold 25 to 32% more pulses than
interior windows, and about half as many again in the 10 length units next
to it (I002 report, result 4). The option therefore changes the present
spatial structure of the feed as well as the relation between a stretch and
its neighbour's future, and it cannot be used to isolate advance
information.

## Parameters

| Parameter | Meaning | Default (I001) | Physical justification |
| --- | --- | --- | --- |
| Du, Dv | diffusion coefficients | 1.0, 0.01 | Ratio 100 puts the system in the regime of narrow pulses with wide depletion zones, where one-dimensional pulses are known to self-replicate. Set by hand. |
| kappa | removal rate of V | 0.09 | From an exploratory scan (I001 `exploratory/`): pulses persist over a wide range of F. Set by hand. |
| F_lo, F_hi | the two feed levels | 0.01, 0.05 | F_lo: the lowest scanned feed at which an isolated pulse persists without dividing. F_hi: a feed at which pulses divide until they fill space. Set by hand from the scan. |
| Lr | region length, cells | 125 (25 length units) | A few pulse spacings (spacing about 7 at F_hi) and about four substrate diffusion lengths. Set by hand. |
| t_switch | interval between switches | 100 | Longer than the response of a pulse's amplitude (about 1/kappa) and of the substrate (1/F), shorter than the time for the number of pulses to adjust by division (several hundred). Set by hand. |
| p_stay | persistence of D1 | 0.9 (0.5 for D3) | Set by hand; gives the drive a self-information of 0.53 bits at one interval. |
| sigma_u, sigma_v | noise amplitudes | 0.002, 0.02 | Weak: substrate fluctuations of order 1% and smaller. Set by hand. |
| N, dx, dt | grid | 4000, 0.2, 0.1 | Coarsest grid that reproduced pulse counts, sizes and turnover of dx = 0.1, dt = 0.05 in the exploratory comparison. Numerical, not physical. |
| T, t_burn, t_out | run length, discarded start, frame interval | 24000, 2000, 10 | Budget. |
| n_init | initial pulses | 16 | Arbitrary; the burn-in removes the dependence. |
| seed, seed_drive | noise and drive random streams | per run | Separate streams, so the same drive can be replayed with different noise or without V. |
| jump_s | drive 3: regions the pattern moves at each switch (negative: towards low x) | 1 | Set by the experiment: 1 puts a region's next level in its neighbour, 3 and 5 put it 75 and 125 length units away, 7 to 28 substrate diffusion lengths. |
| jump_set | drive 3: the jumps for which the pattern's pair counts are balanced | 1,3,5 | Set by the experiment: the jumps its arms and base histories use. I008's second stage uses 1,3,7. |
| jump_lags | drive 3: number of switch lags over which the pattern's pair counts are balanced | 3 | Set by hand: the adjustment of pulse numbers takes a few switch intervals, so the levels at a point are matched between jumps over three. 1 gives the reviewer's condition as written. |

## How to run

    cd models/M01-rd-spots && make          # gcc -O3 -march=native -o rd1d rd1d.c -lm
    ./rd1d N=4000 dx=0.2 dt=0.1 kappa=0.09 F_lo=0.01 F_hi=0.05 drive=1 p_stay=0.9 \
           Lr=125 t_switch=100 sigma_u=0.002 sigma_v=0.02 T=24000 t_burn=2000 t_out=10 \
           n_init=16 seed=1 seed_drive=1 out=/tmp/run1

Inputs: `key=value` arguments only (see `usage()` in `rd1d.c`). Passive runs
(no V at all) use `noV=1 n_init=0`.

Outputs, all with prefix `out`:

- `.fields`: float32 frames, u then v, every t_out after t_burn (large; never committed)
- `.drive`: the drive log (int8). D1/D3 and the jump rotation: the level of every region in every interval. D2: the sequence g.
- `.ts`: per frame interval, mean u, mean v, total consumption rate, total feed inflow
- `.meta.json`: every parameter and a checksum of the final state

`m01io.py` reads these and rebuilds F(x, t) from the drive log.

### Restart facility (added in I002)

Writing the state. `save_times=t1,t2,...` writes `<out>.s<step>.state` after
the step that ends at each listed time (`<step>` is the number of steps
completed). The file holds everything the next step depends on: a header with
the grid and physical parameters, the step counter, the index of the current
switch interval, the state of both random streams (including the cached
second Gaussian deviate) and the running sums of the time series; then u and
v as float64; then the drive's state (drives 1 and 3: the level of every
region; drive 2: the whole sequence g with its index range). Layout: `state_hdr_t` in
`rd1d.c`, mirrored by `STATE_HDR` in `m01io.py` (`read_state`,
`write_state`). Saving does not change the run that saves.

Restarting. `restart=<state file>` continues from the file up to time T
(absolute time, not time since the restart). All grid and physical parameters
must be given again and must equal those in the file, or the program stops.
With no further option the continuation is bit-identical to the uninterrupted
run (tested). Frames are written only for times after the restart;
`init_frame=1` also writes the fields as they stand before the first step,
as the first frame. The drive log of a restarted run under drive 1 starts
with the levels in force after the restart (`first_interval` in the meta file
gives that row's interval index).

Options on restart. Each changes the initial condition of the continuation or
the future realisation of the drive, never the update rule.

| Key | Effect |
| --- | --- |
| `reseed_noise=1` | the noise stream is started afresh from `seed` |
| `reseed_drive=1` | the drive stream is started afresh from `seed_drive`. Drive 1: the levels in force are kept, later switches are drawn from the new stream. Drive 2: the part of the sequence already inside the domain is kept, everything that has not yet entered at x = 0 is redrawn. |
| `sub_u=<state file>`, `sub_v=<state file>` | u and/or v are replaced by the field stored in another state file of the same N |
| `sub_mask=<file>` | N bytes; the replacement is made only on cells whose byte is non-zero. Without it the whole ring is replaced. `n_sub` in the meta file is the number of cells replaced. |
| `alt_seed, alt_W, alt_class, alt_nclass` | drive 2 only. On the cells i with (i / alt_W) mod alt_nclass = alt_class the feed is g'(floor((x - c t)/(Lr dx))) with g' an independent sequence of the same law drawn from `alt_seed`; elsewhere the feed is unchanged. The log then holds g followed by g'. Off when alt_W = 0. Each edge of such a stretch is a stationary boundary between unrelated feeds (see "What is not in the model"). |
| `T_drive` | first run under drive 2: draw the sequence for times up to max(T, T_drive), so that a restart may run beyond the first run's T. |

To continue fields under the drive of another history, restart from that
history's state and substitute both fields.

Two cautions for anyone who uses these options as controls (from I002 and
its review). A run under the same drive realisation with another noise seed
is close to a copy of the original: under D1, 78% of pulse cells coincide
and the substrate fields correlate at 0.85, because all runs start from the
same pulse positions and the noise is weak. It is a sham for the size of a
noise perturbation and for nothing that depends on where pulses are. And a
substitution over a mask that keeps the surroundings of pulses does not keep
the amount of substrate on the ring: cells far from a run's pulses are where
its substrate is high, and a field from an unrelated run is at the ring's
average there (14 to 23% less substrate under D1).

Seeds: the run is a deterministic function of its arguments. The compiled
binary is not committed. `-march=native` means results are bit-reproducible on
one machine but may differ in the last bits across machines; the chaotic
dynamics will then diverge in detail while the statistics should not.

## Tests

`python3 models/M01-rd-spots/test_rd1d.py` (after `make`):

- implicit diffusion solver: mass conserved, variance of a diffusing dip grows by exactly 2 Du t, periodic corner terms checked against the exact two-source solution on a ring;
- reaction conserves the integral of u + v when F = kappa = 0;
- passive relaxation: with no V and no diffusion, 1 - u decays at the feed rebuilt from the drive log, cell by cell and step by step, for D1 and D2; translation property of D2;
- the drive log has the requested persistence;
- same seeds give a bit-identical final state, a different noise seed does not, and switching frame output off changes nothing;
- restart: for D0, D1, D3 and D2, a state written at a switch instant, inside an interval, and at a step that is not a frame time, then restarted, gives the same final-state checksum, the same later frames, the same time series and the same drive log as the uninterrupted run, bit for bit; so does a restart of a restart; saving states does not change the saving run;
- restart options: substituting a state's own fields is the identity; whole-ring and masked substitution put exactly the donor's values on exactly the masked cells; a donor state written from Python is read; a fresh noise stream changes the continuation reproducibly and leaves the drive unchanged; a fresh drive stream keeps the levels in force and changes later ones with the same persistence; a changed physical parameter is refused;
- travelling drive on restart, on passive medium where the decay rate of 1 - u measures the feed cell by cell: plain restart beyond the first run's T; a fresh stream keeps what is inside the domain; the comb option changes the feed only on its cells, to an independent sequence, and the Python reader rebuilds it;
- jump rotation (I008): a binary built from the source before the option (commit 7789632) gives the same frames, time series, drive log, state files and checksum as the present one for D0, D1, D3 and D2, including across a restart with a fresh noise stream and a substituted field, and with the comb; the pattern has nreg/2 high regions and exactly nreg/2 unequal pairs at every required separation, for 32, 28 and 16 regions and for `jump_lags` 1 and 3; the logged level of region j in interval k is g[(j - s k) mod nreg] for s = +1, -1, +3, -3, +5 over more than a full turn, half of the regions change at every switch for every s, and the same holds at lags 2 and 3; on passive medium the feed that acts equals the logged one cell by cell at every step; the log is unchanged by autocatalyst, noise, other feed levels and another noise seed; a restart with the same jump is bit-identical, at a switch instant and inside an interval; restarts with other jumps start from identical fields, keep the levels in force, rotate them by the new jump, and hold a rotation of the same pattern at every instant.
- `jump_set` (I008, second stage): with the default set the run, its state file and a restarted arm are bit-identical to those of the source at commit 837c654, which had no such key; with the set 1,3,7 the pattern has 16 of 32 regions high and exactly 16 unequal pairs at separations 1, 2, 3, 6, 7, 9, 11 and 14, and under a jump of 7 half of the regions differ from their level one, two and three switches earlier.

## Change log

| Date | Iteration | Change |
| --- | --- | --- |
| 2026-12-17 | I001 | Created. |
| 2026-12-18 | I002 | Restart facility: state files, restart, fresh noise or drive stream, field substitution over a mask, initial frame, comb option for the travelling drive, `T_drive`. The equations and every existing code path are unchanged: runs without the new keys give the same checksums as before (I001's stored checksum for a production run is reproduced, see I002 report). |
| 2026-12-18 | I002, after review | No code change. Text added: the comb option also creates stationary boundaries; the ring's seam under D2 and the difference in spatial structure between D2 and D3; two cautions on using a same-drive run and a masked substitution as controls. |
| 2026-12-18 | I008 | Drive 3, the jump rotation: a feed pattern on fixed regions that is rotated by `jump_s` regions at every switch. Keys `jump_s`, `jump_lags`. The equations, the update loop and every existing drive and option are unchanged (tested bit for bit against the source at commit 7789632). `m01io.Feed` reads the new log. |
| 2026-12-18 | I008, second stage | Key `jump_set`: the set of jumps for which the pattern of drive 3 is balanced (default 1,3,5, bit-identical to the first version of the drive). Nothing else changed. |
| 2026-12-18 | I008, after review | No code change. Text corrected and added: the law of the feed at a point is the same between arms only after a fork, with the table of returns to earlier levels for each arm (the earlier text said a reversed jump of another size reaches a held level only after 7 switches, which ignored the wrap of the ring); the unbalanced separation 4 and its effect on edge measures in far arms. |
