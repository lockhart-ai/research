---
id: I003
date: 2026-12-18
question: Q3.3 (with Q5 and Q3.1)
scope: both, stated per result
standard: explanation
models: []
seeds: []
status: preregistered
verdict: pending
---

# Pre-registration: the ceiling on prediction where a subsystem alters its environment

Committed before any numerical calculation. This iteration is a derivation
with numerical checks and has no simulation campaign, so the template's
headings are used for the setting, the quantities to be derived and the
meaning of each possible outcome.

Honest note on order. While choosing the setting I did algebra in my head
(no script was run, nothing was computed numerically). The expectations
below come from that sketch. They are conjectures until derived in
`theory/I003-ceiling-with-feedback.md` and checked in `checks/`.

## System

The smallest setting in which the brief's two questions can be posed
exactly: one well-mixed stock in discrete time, linear and Gaussian.

- **Feed (unaltered part).** F_t = phi + f_t with f_{t+1} = a f_t + eps_{t+1},
  0 <= a < 1, eps white with variance sigma^2. The mean supply phi is an
  external constant. Nothing acts on the feed.
- **Substrate (altered part).** Stock before harvest u_t, residual after
  harvest x_t = u_t - c_t, next stock u_{t+1} = r x_t + f_{t+1} with
  retention 0 <= r < 1 (deviations from the mean). The residual is the
  record of use: a harvest lowers it and the mark decays as r^h, so the
  record's lifetime is -1/ln r. It is public: it is the stock itself.
- **Consumers.** Commit, one step ahead, an effort that is linear in a
  forecast of the stock: aggregate harvest deviation c_t = g * uhat_t with
  uhat_t = E[u_t | what the consumer holds at t-1]. g >= 0 is the strength of
  the feedback. Classes of consumer by what they hold: nothing; the last k
  values of the public record; the full state; a private noisy signal.
- **What a consumer secures.** Mass-action uptake with a convex cost of
  effort. The part of the uptake that depends on the forecast is, per
  consumer, gamma * Cov(uhat_t, stock met) - (k/2) gamma^2 Var(uhat_t). The
  stock a consumer meets is u_t - theta * g * uhat_t, with theta fixed by the
  geometry of the harvest (to be derived for mass action within a step; my
  sketch gives theta = 1/2). theta is kept general so that the assumption it
  encodes can be switched off.
- **Heredity, reproduction, variation.** None in results 1 to 4. The
  reinvestment law of K09 is taken as the manuscript states it (its
  Assumption 5); free entry of readers, where used, assumes numbers that
  grow with return and is declared as heredity assumed.
- **Thermodynamic wording (D015, KL07).** One temperature. The fuel is the
  feed, the load is whatever the consumer maintains with what it takes up.
  Total uptake cannot exceed phi. "Return" to a forecast therefore means
  effort cost avoided, or substrate taken before it decays (loss avoided),
  out of a supply fixed from outside. No net gain is claimed anywhere.

Why this is enough: the feed has adjustable predictability (a), the record
has adjustable lifetime (r), the feedback has adjustable strength (g), there
is no entropy cap on a Gaussian variable (so saturation, if found, is not the
finite-alphabet cap of alert C7), and every mutual information is a closed
form of variances.

## Observation: the quantities to be derived

Three quantities, kept apart throughout.

1. **Available.** A(g) = I(u_{t+1}; everything up to t): the information
   about the next stock that exists at all, as a function of a, r, g.
2. **Held.** q = I(consumer's state at t; u_{t+1}), for a consumer with a
   stated memory (k symbols of the record, or m nats about the present).
3. **Valued.** The change in what the consumer secures when its forecast is
   replaced by an independent copy with the same variance, activity and cost
   (a matched removal, after K12 and P18).

To derive:

- **D1.** A bound on I(S_t; U_{t+1}) that replaces K01 when the consumer
  alters U, in terms of memory I(S_t; E_t), the closed-loop predictability
  I(E_t; U_{t+1}) and a term measuring the consumer's own influence.
- **D2.** A(g) in closed form, and its dependence on a, r and g.
- **D3.** Constraint 4 of the brief. The covariance of the residual with what
  the exploiting consumer held; the residual's structure when the exploiter
  holds k symbols of the record; what a greater capability can still get.
- **D4.** The return per consumer as a function of g and theta, and the
  matched removal.
- **D5.** K09's law with alpha and Q replaced by the functions of activity
  from D2 and D4: fixed points, for a consumer alone with its own stock
  (private) and for many readers of one stock (public); the fixed-supply
  control of K14; the K10 optimum where it can be computed.

## Prediction (conjectures, before derivation)

- **C1.** q <= min{memory, closed-loop predictability} + T, where T is the
  information the consumer's state carries about the next substrate that the
  present environment does not (a one-step transfer entropy). T = 0 returns
  K01. T can be made large with no change, or a fall, in what is secured.
- **C2.** A(g) falls as g rises from 0 to about 1, and at g = 1 no longer
  grows with the record's lifetime. Above g of about 1 it rises again, because
  the harvest overshoots and writes an alternating pattern, and it diverges
  at g = 1 + 1/r in the linear model.
- **C3.** At g = 1 the residual is uncorrelated with everything the
  exploiter held. If the exploiter holds k symbols of the record and the
  feed is hidden, the residual has structure at lag k + 1 with coefficient
  a^(k+1): depletion produces the relay's rule (K22, X11) without it being
  assigned. The information left falls geometrically in k and the total over
  all later stages is bounded by what full information gets from the
  untouched signal. A lower-memory exploiter acting first leaves the
  higher-order structure intact for a later one.
- **C4.** Return per consumer is proportional to (1 - theta g) times the
  predictable variance, so it reaches zero at g = 1/theta while available
  and held information stay positive.
- **C5.** With theta at its mass-action value the law has a finite fixed
  point for every parameter value, below K09's with undisturbed parameters,
  and A(g) <= A(0) over the reachable range. With the crowding term removed
  (theta < r/(1+r)) the linear loop has no fixed point: ceiling and return
  coefficient rise together until the non-negativity of the stock binds, and
  total uptake still cannot exceed phi. With a public record and free entry
  the loop is pinned at K09's threshold.

## A pointer received before this file was committed

The coordinating session sent a pointer, from memory and unverified: the
information ratchets of Boyd, Mandal and Crutchfield 2017 (`boyd2017` in
`literature/bibliography.md`) may give constraint 4 an exact answer: work per
symbol bounded by kT ln 2 times the rise in entropy rate, a memoryless
ratchet leaving temporal correlations in its output, and so a chain of
ratchets of rising memory whose total is bounded by the tape's redundancy.
To be checked against the repository's note
(`literature/notes/boyd2017-requisite-variety.md`) and used only as far as
that reading supports. It does not change D1 to D5. If it holds, C3's bound
on the total is the same statement in a second setting, with the tape's
redundancy as the fixed supply.

## Ablation: controls

- **Fixed supply (K14).** phi is external throughout. In addition: a
  nonlinear, mass-conserving simulation of the case the linear analysis says
  grows, reporting total uptake against phi.
- **Public record.** The same law with activity summed over all readers.
- **No feedback.** g = 0 must return K01 and K02 exactly.
- **Matched removal** for the valued quantity (D4).

## What each outcome would mean

| Outcome | Meaning for the programme |
| --- | --- |
| C1 holds and T has no value | K01's replacement is K01 plus a control term. Information above K01's ceiling exists but is about the consumer's own imprint; reports of predictive information about an altered substrate must subtract it. |
| C2 and C5 hold | The saturation of every model on record has a named cause here: a consumer depletes the pattern it reads out of the stock it meets (mass balance within the harvest), plus a fixed supply. A model worth building must break one of these. |
| C5's no-crowding branch grows in information while uptake stays below phi | A concrete case of "a rising ceiling is not a rising return". Self-reinforcement of information without self-reinforcement of capture. |
| A fixed point gives way to growth with uptake rising above what the undisturbed environment offered | Would contradict P09 in a derived setting. I do not expect it; if it appears it is the headline and must survive the K14 control. |
| C3 holds | Depletion does generate a graded sequence of opportunities, but a shrinking one. The relay's rule is derivable; its conclusion (K22: bounded total yield) is unchanged. |
| C3 fails (structure for greater capability does not shrink, or the residual is predictable to its maker) | The hypothesis of constraint 4 is false in this setting; say where. |
| The derivation stops | Say at which step, and what would be needed. |

## What would count against

- A numerical check that disagrees with a formula beyond rounding (exact
  checks) or beyond three standard errors (simulated checks).
- A(g) > A(0) at some reachable g under the mass-action theta, against C5.
- A residual at g = 1 that is correlated with the exploiter's record.
- Any result that turns out to be K01, K02, K09, K10 or KL03 restated: it is
  then reported as a restatement.

## Check on built-in answers

- The harvest rule is linear in the forecast because that is the first-order
  response of mass-action uptake to a modulated effort, not because it makes
  prediction pay. Whether it pays is an output (D4).
- theta is the one place a dependence could be put in by hand (X11). Its
  mass-action value is to be derived from the harvest kinetics and checked
  against the exact nonlinear expression; other values are labelled
  hypothetical and used only to show what the derived value is responsible
  for.
- K09's law is assumed, as in the manuscript. Only its alpha and Q are
  replaced, and only by functions derived in D2 and D4.
- Set by hand: linearity, Gaussian noise, a one-step commitment, a well-mixed
  stock, an AR(1) feed. Each is a numbered assumption in the theory file.
