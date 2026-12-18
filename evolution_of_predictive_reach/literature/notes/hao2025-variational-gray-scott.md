---
key: hao2025-variational-gray-scott
citation: Hao W., Liu C., Wang Y., Yang Y. "On pattern formation in the thermodynamically-consistent variational Gray-Scott model." Math. Biosci. 385, 109453 (2025). arXiv:2409.04663 (v2 14 Apr 2025). Covered in the same note, because they concern the same model - Liang J., Jiang N., Liu C., Wang Y., Zhang T.-F. "On a reversible Gray-Scott type system from energetic variational approach and its irreversible limit." J. Differ. Equations 309, 427-454 (2022), arXiv:2107.08237; and Laurençot P., Walker C. "Dynamics of the reversible Gray-Scott model and convergence to its irreversible limit." arXiv:2512.03595 (3 Dec 2025).
link: https://doi.org/10.1016/j.mbs.2025.109453 ; https://doi.org/10.1016/j.jde.2021.11.032 ; https://arxiv.org/abs/2512.03595
type: peer-reviewed (Hao et al.; Liang et al.); preprint (Laurençot and Walker)
read: Hao et al.: arXiv v2 PDF text in part - abstract, introduction, the final model equations and the limit argument of section 2, section 5 and the conclusions; the stability analysis (section 3) and the pattern catalogue (section 4) were not read, and figures only through captions. Laurençot and Walker: abstract, introduction and statement of the model only. Liang et al.: not opened; known here only through what the other two say about it, with its citation resolved in Crossref and arXiv.
checked: 2026-12-17 (L002; new note; found by following item 5 of the brief)
bears_on: [thermodynamically consistent reaction-diffusion, Q1.3, I001, models, Q0.1]
---

## What it asks

What happens to Gray-Scott patterns when the model is completed into a
closed system that obeys the first and second laws?

## What it shows and how

Source reports (Hao et al.):

- **The diagnosis.** The classical model has irreversible reactions and a
  feed with no source, so the authors say it need not satisfy the laws of
  thermodynamics, and that it is then unclear whether its patterns are
  transients or nonequilibrium steady states, or what they cost.
- **The completed model** (from Liang et al. 2022, derived from an
  energy-dissipation law). Four species. Both original reactions get
  reverse steps with a small rate epsilon. The product P is kept. A fourth,
  "virtual" species Y stands for the outside world: substrate and Y
  interconvert, Y starts at a concentration of order feed over epsilon, and
  it is consumed only slowly. Chemical potentials are logarithm of
  concentration plus a constant internal energy per species, and the
  reaction rates follow mass action. The whole is a closed system whose
  free energy can only decrease.
- **Limit.** As epsilon goes to zero, with Y large and nearly constant, the
  equations for substrate and autocatalyst reduce to the classical model:
  the conversion of Y supplies the constant feed term.
- **Patterns are transients.** In one dimension, starting from stationary
  patterns of the classical model: for large epsilon everything relaxes
  quickly to a uniform state; for small epsilon the pattern persists for a
  time of order one over epsilon, and oscillating and travelling-wave-like
  transients also occur. While the pattern in substrate and autocatalyst
  looks stationary, the free energy keeps falling as Y is converted to P.
  The authors conclude that the pattern is maintained by the reservoir
  species and that maintaining it requires continued energy input.
- **Two uniform end states.** One with autocatalyst present, one without
  (the classical trivial state). Which is reached depends on the initial
  condition; patterns occur only on the way to the first.
- **Open questions they list.** Different small parameters for different
  reverse steps; the role of P; general initial conditions. Two dimensions
  and spots are not treated.

Source reports (Laurençot and Walker, introduction): the same four-species
closed model has a family of Lyapunov functionals; every trajectory
converges to one of two spatially uniform steady states, so no pattern
survives in the long run; and convergence to the classical model as the
small parameter goes to zero is proved on any finite time interval.

## What it leaves open

An open, chemostatted version in which patterns are true steady states and
the supply can be varied in time; localised spots in two dimensions;
fluctuations.

## What it means for us

Our reading:

- This states plainly what the feed term of our working model stands for:
  a large reservoir at high chemical potential, slowly run down, with the
  product accumulating. In a consistent model, a spot is a structure that
  speeds the conversion of reservoir to product in its neighbourhood, and
  "free energy captured" has a definition: the rate of that conversion
  times the chemical potential difference, less what is dissipated.
- For a time-varying supply the closed version is awkward (the supply is an
  initial condition). The open version in `falasco2018-turing-information`
  is the natural one: the reservoir species becomes a chemostat whose
  chemical potential is the control.
- Cost in complexity: two more fields than the classical model, one or
  more small parameters, and a separation of scales (reservoir
  concentration of order one over epsilon) that the numerics must handle.
