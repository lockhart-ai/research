# Predictive information as relayed memory

Bears on: the candidate principle proposed in I001 (no principle ID yet; IDs
are assigned at assessment). Written on 2026-12-17 after the pre-registration
of I001 (ad97b8a) and while its production runs were in progress, before any
production result had been looked at. Section 2 contains numerical predictions
that go beyond the pre-registration; they are marked as such in the report.

Status of each step is given as proved, argued or assumed.

## 1. Drive with temporal structure only

Setting. An environment variable Y_t (here: the feed level at a place) evolves
as a stationary Markov chain. X_t is any observable of the physical system at
time t: descriptors of a subsystem, statistics of a patch of medium, anything.

Assumed (causality): the system is driven by Y and not the reverse, and it has
no access to the randomness that generates future values of Y. Then X_t is a
function of the history of Y up to t and of noise independent of the future
innovations of Y. Whether a row is sampled (a subsystem exists there) is also
a function of the past only.

Proved, given the assumption: Y_{t+l} - Y_t - X_t is a Markov chain. Hence

1. I(X_t; Y_{t+l}) <= I(Y_t; Y_{t+l}): no system holds more about the future
   than the drive's present does (data-processing inequality).
2. I(X_t; Y_{t+l}) <= eta_l I(X_t; Y_t), where eta_l < 1 is the contraction
   coefficient of the l-step transition kernel (strong data-processing
   inequality, Ahlswede and Gacs 1976, as given by Polyanskiy and Wu,
   arXiv:1508.06025). For a
   symmetric two-state chain with correlation lambda per step,
   eta_l = lambda^(2l).
3. For a binary chain, with e_l = (1 - lambda^l)/2 and h the binary entropy,
   H(Y_l) - h(e_l) - (1 - h(e_l)) H(Y_0 | X)  <=  I(X; Y_l)  <=
   H(Y_l) - h( h^-1(H(Y_0 | X)) * e_l ).
   The upper side is Mrs Gerber's lemma (Wyner and Ziv 1973) and is reached
   when X leaves a uniformly noisy estimate of Y_0. The lower side follows
   from the convexity of s -> h(h^-1(s) * e) and is reached when X either
   knows Y_0 exactly or not at all.

Consequences (proved, same assumption):

- Predictive information is a function of the memory of the present and of
  the drive's statistics. Two systems with the same memory of the present
  value of a Markov drive differ in predictive information only within the
  band of item 3, whatever they are made of.
- Memory of the drive's past beyond its present value adds nothing to
  prediction of a Markov drive. In the terms of Still et al. (2012) it is
  non-predictive information: at least a fraction 1 - eta_1 of the memory of
  the present, plus all memory of earlier values that is not also memory of
  the present.
- For a drive that is not Markov in the observed variable, replace Y_t by a
  sufficient statistic of the drive's past for its future (its causal state).
  A system can then gain predictive information by remembering more of the
  past, up to the information in that statistic. This is the only route by
  which deeper memory can pay in prediction. (Argued; not tested in I001,
  whose temporal drives are Markov.)

## 2. Drive with spatial structure: the future is present elsewhere

Setting. The drive is a pattern moving at speed c, Y(x, t + tau) = Y(x - c tau, t).
Its values in different regions are independent, so the local past says
nothing about the local future beyond the current region.

Proved: predictive information about the local future at lead tau equals
present-time information about the drive at distance d = c tau upstream,
I(X_t; Y(x, t + tau)) = I(X_t; Y(x - c tau, t)). Prediction in time is
remote sensing in space.

Argued: a system at x senses the drive at distance d only through fields that
carry the influence of the drive over that distance within the time the
pattern takes to arrive. In M01 the carrier is the substrate. A stationary
perturbation of the feed at distance d changes the substrate at x by a factor
of order exp(-d/l_s), with screening length l_s <= sqrt(Du/F) (5.8 at the mean
feed; shorter where subsystems stand in between, since each is a strong sink).
For a weak signal the mutual information is proportional to the square of the
signal, so

    I_beyond-local(d) ~ A exp(-2 d / l_s),

and the horizon in time is tau* ~ l_s / (2 c): set by a transport length of
the medium divided by the speed of the pattern, not by anything the subsystem
does.

Numerical predictions for I001, made before the production results were seen
and not part of the pre-registration. With regions of length R, a system at a
uniformly distributed position within its region, and lead tau = k t_s (the
region that will arrive is the k-th upstream; its near edge is at distance
phi R + (k-1) R, phi uniform on [0, 1)):

    I(k) ~ A (l_s / 2R) (1 - exp(-2R/l_s)) exp(-2 (k-1) R / l_s).

Taking l_s = 5.8 as an upper estimate:

- D2 (R = 25): I(1) ~ 0.12 A, I(2)/I(1) ~ exp(-8.6) ~ 2e-4.
- D2h (R = 10): I(1) ~ 0.28 A, I(2)/I(1) ~ exp(-3.4) ~ 0.03.
- Ratio of the excess at k = 1, D2h to D2: about 2.4, if A is the same in the
  two (A is the information a system holds about the feed immediately
  adjacent to it, which need not be equal when the regions differ in size).
- If l_s is shorter than 5.8 because neighbouring subsystems screen the
  substrate, both I(1) values fall and I(2)/I(1) falls further.

Where this can break: (i) the influence may travel through the subsystems
themselves (a neighbour's size and position change with its own feed and are
felt through the shared substrate), which would lengthen the reach beyond
l_s; (ii) the weak-signal form fails close to the edge, where the signal is
not weak; (iii) the response is not stationary on the time c/R.

## 3. The record in the environment

Argued: the substrate relaxes quickly (rates F + v^2 >= F) compared with the
time over which the arrangement of subsystems changes (division and
extinction, hundreds of time units). The depletion profile at an unoccupied
place is then close to a function of the present arrangement of the
neighbouring sinks and of the present feed. A record R_t of that profile
satisfies, approximately, I(R_t; past occupation) <= I(arrangement_t; past
occupation). The record of a departed subsystem therefore lasts as long as
the arrangement around the vacated place remembers the departure, that is
until neighbours divide into the gap or move, and not merely as long as the
substrate takes to refill (1/F). Only for lags shorter than about 1/F does
the profile also carry the direct, transient trace of the departed sink.

Not tested in I001: the extraction does not store the distance from a probe
to the nearest subsystems, so the profile's information cannot be compared
with that of the arrangement alone. This is a suggested measurement.

## References (each verified by search on 2026-12-17)

- R. Ahlswede and P. Gacs (1976), as cited for the contraction coefficient of
  the binary symmetric channel, eta_KL = (1 - 2 delta)^2, in Y. Polyanskiy and
  Y. Wu, "Strong data-processing inequalities for channels and Bayesian
  networks", arXiv:1508.06025.
- A. D. Wyner and J. Ziv (1973), "A theorem on the entropy of certain binary
  sequences and applications (Part I)", IEEE Trans. Inform. Theory 19(6),
  769-772 (Mrs Gerber's lemma), as cited and restated in arXiv:1409.1668.
- S. Still, D. A. Sivak, A. J. Bell and G. E. Crooks (2012), "Thermodynamics
  of prediction", Phys. Rev. Lett. 109, 120604.
