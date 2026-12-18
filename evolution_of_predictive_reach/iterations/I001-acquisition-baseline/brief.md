---
id: I001
date: 2026-12-17
question: Q2.1
scope: physics-alone
standard: existence
models: [M01]
seeds: []
status: planned
verdict: pending
---

# Brief: acquisition baseline

## Question

In a driven system whose persistent subsystems form by themselves, with no
designed agents:

1. How much information does a subsystem hold about the past and about the
   future of its environment?
2. Is that more than a passive part of the same medium holds?
3. What record does the subsystem's activity leave in its environment, how long
   does the record last, and what does it say about the supply that remains?

This is step 2 of the order of inquiry ("reproduce acquisition") and leaf 2.1
of the question tree ("what can exist before a predictor?").

## Why this one now

The root question has four parts: acquisition, function, self-reinforcement
and generalisation. Acquisition has precedents in driven matter, so it is the
baseline everything else is measured against. Two outcomes are both useful.

- If subsystems hold no more predictive information than passive medium, then
  acquisition by itself is generic and uninteresting, and the programme's first
  real claim is function.
- If they hold more, we need to know why before building on it.

Either way this iteration produces the working model, the measurement code and
the null comparisons that later iterations reuse.

## Context given

- `evolution_of_predictive_reach/README.md`: layout, loop, rules. Follow the rules.
- `programme/README.md`, and the programme snapshot once exported (see Setup).
- `log/principles.md`, `log/dead-ends.md`, `log/decisions.md`.
- `legacy/README.md`, for what earlier models did and why they do not count here.
- `templates/`: blank records. Use them.

## Setup, before anything else

Export the programme document to
`programme/2026-12-17-programme.md` and commit it. The document is a Claude
Doc: container `{"kind":"project","id":"e17baab3-9665-4c74-a8f7-ee72e0a2d369"}`,
tab (file) id `47bd3066-48c9`, body node `05953fc5-14b7`. Use the Docs export
tool with format `markdown` (it returns base64), or read the body node and
write it out as markdown. If neither is available, say so in the report and
work from this brief and `programme/README.md`.

## Model: M01, reaction-diffusion spots under a structured feed

Use a Gray-Scott type reaction-diffusion system: substrate U is fed in,
autocatalyst V converts U and decays. In the right regime it forms localised
spots or pulses that persist, move, replicate and die. Nothing in the rules
names them.

Why this system:

- the subsystems are self-organised and their persistence is physical, not a rule we add;
- they capture the supply by consuming substrate;
- they deplete their surroundings, which is a record left in the environment;
- it is cheap to simulate.

Requirements:

- Start in one dimension (self-replicating pulses), where tracking is simple.
  Add a two-dimensional check only if time allows.
- Add weak noise so that outcomes are distributions, not single trajectories.
- The drive is the feed rate, varied in space and time. Use at least:
  - **D0, constant feed**: control.
  - **D1, local switching**: each region's feed switches between two levels as
    a two-state Markov chain with a set persistence time. The best predictor of
    the future local feed is its present value.
  - **D2, travelling pattern**: a feed pattern that moves at constant speed, so
    the future feed at a point is already present upstream. Here information
    about the local future exists in the environment but not locally.
  - **D3, unstructured**: same marginal distribution as D1 but independent at
    each switch, so the future cannot be predicted.
- Write `models/M01-rd-spots/SPEC.md` from the template. List every quantity set
  by hand and why.

Known limitation to record: the standard Gray-Scott reactions are irreversible,
so free energy and dissipation are not strictly defined. For this iteration use
the rate at which a subsystem consumes substrate as the measure of supply
captured, say so plainly, and note in the report what a thermodynamically
consistent variant would need.

Literature to check and cite correctly (verify each before citing; do not cite
from memory): Pearson (1993) on Gray-Scott patterns; Virgo (2011) and Froese,
Virgo and Ikegami (2014) on reaction-diffusion spots as minimal individuals;
Bartlett and Bullock (2015, 2016) on competition and homeostasis in
dissipative structures; Still et al. (2012) for memory and predictive
information; Zhong et al. (2021) for driven matter that learns its drive. If
the literature shows this baseline has already been measured, report that
first.

## Observation, to be fixed in the pre-registration

- **Subsystem**: a connected region where V exceeds a threshold, tracked through
  time. Fix the threshold and the tracking rule before running.
- **Descriptors of a subsystem**: a small fixed set, for example mass, width,
  velocity, asymmetry.
- **Environment**: the feed and the substrate field outside the subsystem.
- **Memory**: information between the descriptors now and the past feed at the
  subsystem's location.
- **Predictive information**: information between the descriptors now and the
  future feed at the subsystem's location, as a function of lead time.
- **Passive comparisons**: the same two quantities for (a) the substrate field
  at a point in a run with no V at all, and (b) a patch of medium of the same
  size away from any subsystem.
- **Bound**: the predictive information the drive holds about itself. Nothing
  built from the past can exceed it.
- **Record in the environment**: information between the depletion profile
  around a location and (i) whether and when a subsystem was there, and (ii) the
  substrate available there later. Measure how long the record lasts after the
  subsystem has left or died.
- **Persistence**: lifetimes of subsystems under each drive. Record them. Do not
  claim that information causes persistence. That is the next iteration.

## Measurement code

Put estimators in `lib/` with tests. Mutual information estimates are biased
upward at small sample sizes. For every estimate report a shuffled-surrogate
floor at the same sample size, and test the estimator on a case with a known
answer at that sample size.

## Pre-registration

Write `prereg.md` from the template and commit it before any production run.
Exploratory runs to find a regime where subsystems persist are allowed first,
and must be described as exploratory. State numerical expectations where you
can, the ablations, and what would count against each expectation.

## What to deliver

On branch `I001-acquisition-baseline`, pushed, not merged:

1. `programme/2026-12-17-programme.md`
2. `iterations/I001-acquisition-baseline/prereg.md`, in its own commit before production runs
3. `models/M01-rd-spots/` with `SPEC.md`, source and a build command
4. `lib/` estimators with tests
5. `iterations/I001-acquisition-baseline/runs/` and `analysis/`
6. `iterations/I001-acquisition-baseline/report.md` from the template, including
   the finding stated without reference to this model, and an attempted derivation

Do not edit `log/`. That happens at assessment.

## Budget and stop rule

- Two CPU cores, no GPU. Hot loops in C (`gcc -O3 -march=native`). Each run
  under about five minutes.
- Aim to finish in one sitting.
- If no regime gives persistent subsystems under a varying feed after a
  reasonable search, stop and report what was tried.
- Do not widen the question. Do not add selection, heredity, agents or any rule
  that refers to prediction. Suggestions for later iterations go in the report.
- Report failures and surprises in the same detail as successes.
