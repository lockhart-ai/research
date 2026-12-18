---
id: I003
date: 2026-12-18
question: Q3.3 (with Q5 and Q3.1)
scope: both, stated per result
standard: explanation
models: []
seeds: [0, 1, 7, 20261218]
status: run
verdict: pending
---

# Report: the ceiling on prediction where a subsystem alters its environment

The derivation is `theory/I003-ceiling-with-feedback.md` (sections cited as
T1 to T8). Every number below comes from a script in `checks/` whose output
is the `out_*.txt` file of the same name. This is a derivation with checks:
"result" means a statement with its status, not a measurement.

Setting in one paragraph. One well-mixed stock in discrete steps. A feed with
adjustable autocorrelation a that nothing acts on. A stock that keeps a
fraction r of what is left after each harvest; what is left is the public
record of use, with lifetime -1/ln r. Consumers who commit, one step ahead,
a harvest proportional (strength g) to their forecast of the stock. Linear
and Gaussian, so there is no entropy cap and every information is a closed
form. Three quantities are kept apart: the information **available** about
the next stock, the part a consumer **holds**, and the part that is
**valued** (removing it, with variance, activity and cost matched, changes
what the consumer secures). One temperature throughout: "return" means effort
cost avoided or substrate taken before it decays, out of a supply fixed from
outside (D015, KL07).

## Result

Against the five conjectures of `prereg.md`.

| # | Statement | Status and scope | Against prereg | Check |
| --- | --- | --- | --- | --- |
| 1 | For a consumer state S, environment state E and any later part Y of the environment: I(S_t; Y_{t+1}) <= min{I(S_t; E_t), I(E_t; Y_{t+1})} + T, with T = I(S_t; Y_{t+1} given E_t), the information the consumer's state carries about the next value that the present environment does not. T is at most the entropy of the consumer's state given the environment. T = 0 returns K01. | Proved; needs no model assumption; physics alone | C1 holds | `check_T1_bound.py`: 4,000 random chains with feedback, bound never violated, K01's form violated in 2,797 (by up to 0.43 nats); without feedback T = 0 and K01 holds in all 4,000 |
| 1b | T has no value by itself: a private random component in the harvest raises T and lowers what is secured. | Derived under assumptions 3, 6, 7 | C1 holds | same script; `check_T4_value.py` (T = 0, 0.15, 0.76 nats with return +0.225, +0.100, -1.025) |
| 2 | Information available about the next stock, A(g), in closed form in a, r, g. It falls as activity g rises from 0 to 1; at g = 1 it no longer grows with the record's lifetime; A(g) <= A(0) for g up to 2. Above g = 1 the harvest overshoots, writes the pattern back with its sign reversed, and A rises, diverging at g = 1 + 1/r. | Derived under assumptions 1 to 5; the two inequalities proved for a >= 0; physics alone | C2 holds | `check_T2_available.py`: formula against a Lyapunov solve to 3e-15; 625 (a, r) pairs, no exception. At a = 0.5, r = 0.9: 1.459, 0.709, 0.556, 0.582, 1.109 nats at g = 0, 0.5, 1, 1.5, 2 |
| 3 | At g = 1 the residual is uncorrelated with everything its maker held. If the maker holds k symbols of the record and the feed is hidden, the residual obeys x_t = a^(k+1) x_{t-k-1} + noise: structure at lag k + 1 and nowhere nearer. What is left for more memory is -(1/2) ln(1 - a^(2k+2)) nats. The whole sequence carries no more predictable variance than the untouched stock. With the feed observed, or a = 0, one symbol suffices and nothing is left. | Proved in the linear setting under assumptions 1 to 5 (independence needs Gaussian noise); physics alone | C3 holds, with one thing not anticipated (below) | `check_T3_whitening.py`: exact to 1e-15 for twelve (a, r, k); simulated autocorrelations -0.0004, +0.0011, +0.5115 at lags 1 to 3 for a = 0.8, k = 2 (a^3 = 0.512, s.e. 0.0016) |
| 4 | The valued part of a consumer's uptake is proportional to (1 - theta g) times the forecast's variance. theta = 1/Ebar - 1/(e^Ebar - 1) follows from mass-action uptake over a harvest window with mean total effort Ebar; it is 1/2 for small effort. The valued part is zero at g = 1/theta while available and held information are positive. | Derived under assumptions 3, 6, 7, to first order in the fluctuations; physics alone | C4 holds | `check_T4_value.py`: exact nonlinear uptake by quadrature, agreement to 5e-4 (value) and 1.4e-3 (residual covariance) |
| 5 | K09's law with its return coefficient and ceiling replaced by the functions of activity from 2 and 4. Threshold unchanged. With mass-action crowding the loop has a finite fixed point q* = Q(g*)(1 - 1/R(g*)), below K09's value whenever g* <= 2. With crowding switched off (hypothetical) the ceiling, return coefficient and trait rise together to the edge of the linear model. With N readers of one stock the fixed point moves to K09's threshold, each reader's trait falling as 1/N. | Derived under assumptions 1 to 9; the law itself and "activity proportional to trait" are assumed. Physics alone for fixed N; free entry assumes heredity | C5 holds in the main, fails in two details (below) | `check_T5_law.py`, `check_T5b_range.py` |
| 6 | Mean uptake = feed x h/(1 - r0(1 - h)), h the stock-weighted mean harvested fraction; it never exceeds the feed, and a forecast changes it only through the covariance of the harvested fraction with the stock. | Proved for the nonlinear model; physics alone | The K14 control | `sim_K14_nonlinear.py` |

**The bound that replaces K01** is row 1: K01 plus one term, T, on both of
its ceilings. For the altered substrate the second ceiling, I(E_t; Y_{t+1}),
is no longer a property of the environment alone: with the consumers of row 2
it is A(g).

**What the reinvestment law does when consumers produce its ceiling.**
Privately (one consumer class on its own stock): a finite fixed point below
K09's. At a = 0.5, r = 0.9 and return number 20 the trait settles at 0.637,
0.309 and 0.084 nats for activity per nat chi = 0.5, 2, 10, against K09's
1.386. K10's best reinvested fraction at return number 4 moves from 0.500 to
0.485 and the net return there falls from 0.365 to 0.042 (chi = 0.5).
Publicly (N readers of one stock): the readers lower the return coefficient
to K09's threshold; at return number 20 the per-reader trait is 0.637, 0.155,
0.018, 0.0018 nats for N = 1, 10, 100, 1,000 while total activity tends to
0.911.

**Which assumption is responsible for saturation.** Assumption 6: uptake by
mass action, so that a consumer harvests from a stock that the others
exploiting the same forecast are depleting during the same window (theta
above r/(1 + r), which mass action always gives). It removes the value of a
forecast before activity can reach the point where the consumers' own imprint
dominates what there is to know. Without it the linear loop does not
saturate; the fixed supply then bounds what is secured but not what is known
(row 6 and the ablation).

**Constraint 4.** True with conditions. In the linear setting, at g = 1, what
is left is unpredictable to the capability that produced it. Structure
survives for a greater memory only if the feed has hidden state; depletion
then places it at lag k + 1, which is the rule the archive's relay assigned
by hand. The amount falls geometrically (a = 0.9: 0.534, 0.379, 0.281 nats
left after k = 1, 2, 3), and the sequence as a whole carries no more than the
untouched stock.

## Ablation

- **No feedback (g = 0).** A(0) equals the undisturbed stock's value to
  4e-16 and K01 holds.
- **Fixed supply (K14).** In the law: with the lineage's return held at a
  matched constant, net return is greatest at zero reinvestment for every
  chi. In a nonlinear, mass-conserving simulation of the branch that grows
  (instantaneous split, g = 3, above the instability at 2.29): information
  about the next stock 2.61 nats against 1.01; a consumer's return per unit
  of modulation 28 times its undisturbed value; total uptake 0.909 of the
  feed against 0.816, of which 0.017 is attributable to forecasts and the
  rest to a higher mean harvest that needs none. Uptake never exceeded the
  feed.
- **Public record.** Row 5 and the numbers above. With crowding switched off
  a public record does not stop the runaway.
- **Matched removal.** Replacing a consumer's forecast by an independent copy
  of equal variance removes exactly the (1 - theta g) term (row 4).
- **Crowding geometry.** With mass action at g = 3 the return per unit of
  modulation is negative (-0.9 of its undisturbed value), where the split
  gives +28.

## Deviations

- The coordinating session sent a pointer to information ratchets (Boyd,
  Mandal and Crutchfield 2017) before the pre-registration was committed; it
  is recorded there. The PDF is not in this worktree. I used the repository's
  note and one web retrieval of the preprint's first third through a tool's
  summary (ar5iv rendering of arXiv:1609.05353), found by a search tool. T3
  says what that reading supports.
- The session was interrupted by a server restart after the first two checks
  had run. Nothing was lost; work resumed from the files on disk.
- Pre-registered C5 said A(g) <= A(0) over the whole reachable range. That is
  proved only for g <= 2. Where mean effort is not small, 1/theta exceeds 2,
  and in the sliver between them A(g) exceeds A(0) in 40 of 175 parameter
  sets scanned, by at most 0.20 nats, with the return coefficient near zero.
  This counts against C5 as worded.
- Pre-registered C5 implied one fixed point. At return number 10^6 there are
  two stable ones (the second just below g = 1/theta). 400 random parameter
  sets with return numbers up to about 3,000 had exactly one.
- Not anticipated: with carry-over, a community with shorter memory meets a
  *more* predictable stock (forecast variance 9.42, 8.32, 7.77 for k = 1, 2,
  3 against 6.69 for full information, at a = r = 0.9).
- The matched control first written for the simulation was an identity of
  mass balance and tested nothing. It was replaced by a constant harvest at
  the run's time-averaged fraction.
- The spatial version was not attempted.

## Candidate principle

Stated without the model, as candidates in one derived setting:

1. Where a subsystem alters part of its environment, what it can hold about
   that part's future exceeds the no-feedback ceilings by at most the
   information its own private state transfers to that part. That excess is
   about its own imprint and has no value by itself.
2. Consumers that gain from a forecast of a supply, and take it from a common
   stock, shorten the correlation time of that stock. Complete exploitation
   leaves a residue unpredictable to the capability that produced it, and
   what remains for a greater capability shrinks at each stage and sums to no
   more than the untouched supply offered.
3. A loop from predictive information to more predictive information
   saturates when exploiters of one forecast deplete the stock each other
   meets. Remove that and the information can grow, while what is secured
   stays bounded by the external supply.

## Attempted derivation

`theory/I003-ceiling-with-feedback.md`. Where it stops (T8): no spatial
version; the reinvestment law and the link from trait to activity are
assumed; beyond the linear regime there is one simulation and no analysis;
non-Gaussian structure left by a linear exploiter is not analysed; no bound
on held information sharper than row 1 was found (row 1 is tight, so a
sharper one needs an assumption on the consumer's private state); the
ratchet setting was not read in full.

## Relation to what was already known

How each named entry constrained the work, and what is restated.

- **K01, K02, I001 item 6.** Row 1 reduces to K01 when T = 0 and restates
  that K01 holds for the feed. Row 3's "one symbol suffices when the feed is
  observed" is K02 for the closed loop. Not re-derived; used as the limit the
  new bound must return.
- **K09, K10.** Taken as given. chi = 0 reproduces K09's fixed point to 1e-6
  and K10's optimum of 0.500. Row 5 extends them; it does not contradict
  them.
- **K14.** The control was run in the law and in a nonlinear simulation, and
  agrees: an interior optimum of reinvestment reflects a share that grows
  with the trait, not a supply that grows. Row 6 is the same fact as an
  identity.
- **K15.** Row 5 is a seeded deterministic limit. In the public case the loop
  sits at the threshold, where K15 says a finite machine is mostly empty. Not
  computed here.
- **K06, K34(c).** Row 6 is the same kind of bound (capture limited by
  replenished supply) for this stock.
- **K22, X10, X11.** Row 3 derives the relay's assigned rule from depletion,
  under a hidden feed with memory, and reaches K22's conclusions: bounded
  total, and a community frozen at shorter memory meets a more predictable
  stock. The conclusions are restatements; the derivation of the rule is new.
- **P09, K21.** Every gain here is loss avoidance over a fixed supply, as P09
  expects. Row 6 gives the mechanism for this model.
- **P12, P17.** Row 3 derives the sufficiency of the record's balance in a
  well-mixed stock and says what breaks it (a hidden feed with memory),
  which gives one further lag per symbol and a geometrically shrinking
  amount. Consistent with P17's "one step, almost never a second".
- **P08.** The record here is the residual stock with lifetime set by r. A
  longer-lived record raises the undisturbed ceiling without bound, and not
  the ceiling at g = 1.
- **KL01, KL07, D015.** No net gain is claimed. Fuel: the feed. Load: what
  the consumer maintains. Row 6 bounds uptake by the feed.
- **KL03, C19.** T7. Does not reduce to it. Their feedback has a chosen sign;
  here mass balance gives the destabilising sign to any consumer that gains
  from its forecast, so their private ratchet has no counterpart. Public
  returns end with no surplus in both, for opposite reasons.
- **KL08, KL10.** No by-products and no predictor-as-target here. The
  overshoot branch is the nearest thing to consumers creating structure, and
  it is structure about the consumers' own imprint.
- **C12.** Row 1's T is the term that makes "memory minus prediction"
  unsigned with feedback: I(S; Y_{t+1}) can exceed I(S; E_t). Nothing here
  reads memory minus prediction as a dissipation.
- **C13, Still's results (L003).** Not used beyond wording: no claim that
  consumers adopt an optimal memory.
- **Boyd, Mandal and Crutchfield 2017.** By the repository's note and a
  partial reading, their bound implies, by telescoping, that a chain of
  ratchets on one tape extracts at most the tape's redundancy. That is row
  3's bound in a setting where correlation is the fuel. The pointer's claim
  that a memoryless stage leaves higher-order structure intact is not
  supported by what I read (a memoryless channel tends to reduce
  correlations).

## Novelty

Likely new to the programme's ledgers, in decreasing confidence:

- The classification in row 5, with the responsible assumption named and the
  behaviour without it shown.
- The closed form A(g) and its two regimes (row 2).
- The derivation of the lag-(k + 1) rule from depletion (row 3).
- The crowding coefficient theta from mass-action kinetics (row 4).

Not new in substance: row 1 is the chain rule and data processing. I did not
search the literature for it; transfer entropy and directed information are
standard, and a statement of this form very probably exists. Row 3's first
part is the orthogonality of a least-squares residual, and its economic
analogue (prices that leave no predictable profit to those who trade on
them) is well known. The overshoot instability is the textbook delayed
harvest instability. No literature request was made, so "new" here means
"not in `log/` or `literature/` as I read them".

## What it does not show

- Nothing about space, transport or a record that is not a single balance.
- Nothing about growth of reach: one scalar stock.
- Nothing self-organised: consumers, their forecasts and their linear
  response are supplied. The standard is explanation within a stated model,
  not existence in a physical system.
- Result 5 inherits everything assumed in K09 and adds assumption 9.
- The growing branch needs a harvest geometry (theta near zero) that
  mass-action kinetics does not give. It is a statement about which
  assumption matters, not a route to growth.
- Free energy is not computed. Uptake of substrate stands in for supply
  secured, as in M01.

## Suggested next question

In a spatial stock, is the crowding coefficient still above r/(1 + r)? The
well-mixed result makes that the single number to compute: it is set by how
many consumers acting on the same forecast share one transport length within
one commitment time. If transport can make it small while mass is conserved,
the loop of row 5 changes class; if it cannot, saturation survives space.
This sharpens gap 5 of `knowledge/gaps.md`.
