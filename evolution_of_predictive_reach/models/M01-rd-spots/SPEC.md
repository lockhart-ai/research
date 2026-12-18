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

What comes closest: the travelling drive D2 is constructed so that information
about a point's future feed exists upstream. That is a property of the
environment chosen by hand to pose the question, not a rule acting on
subsystems.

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

## How to run

    cd models/M01-rd-spots && make          # gcc -O3 -march=native -o rd1d rd1d.c -lm
    ./rd1d N=4000 dx=0.2 dt=0.1 kappa=0.09 F_lo=0.01 F_hi=0.05 drive=1 p_stay=0.9 \
           Lr=125 t_switch=100 sigma_u=0.002 sigma_v=0.02 T=24000 t_burn=2000 t_out=10 \
           n_init=16 seed=1 seed_drive=1 out=/tmp/run1

Inputs: `key=value` arguments only (see `usage()` in `rd1d.c`). Passive runs
(no V at all) use `noV=1 n_init=0`.

Outputs, all with prefix `out`:

- `.fields`: float32 frames, u then v, every t_out after t_burn (large; never committed)
- `.drive`: the drive log (int8). D1/D3: the level of every region in every interval. D2: the sequence g.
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
v as float64; then the drive's state (drive 1: the level of every region;
drive 2: the whole sequence g with its index range). Layout: `state_hdr_t` in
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
- travelling drive on restart, on passive medium where the decay rate of 1 - u measures the feed cell by cell: plain restart beyond the first run's T; a fresh stream keeps what is inside the domain; the comb option changes the feed only on its cells, to an independent sequence, and the Python reader rebuilds it.

## Change log

| Date | Iteration | Change |
| --- | --- | --- |
| 2026-12-17 | I001 | Created. |
| 2026-12-18 | I002 | Restart facility: state files, restart, fresh noise or drive stream, field substitution over a mask, initial frame, comb option for the travelling drive, `T_drive`. The equations and every existing code path are unchanged: runs without the new keys give the same checksums as before (I001's stored checksum for a production run is reproduced, see I002 report). |
| 2026-12-18 | I002, after review | No code change. Text added: the comb option also creates stationary boundaries; the ring's seam under D2 and the difference in spatial structure between D2 and D3; two cautions on using a same-drive run and a masked substitution as controls. |
