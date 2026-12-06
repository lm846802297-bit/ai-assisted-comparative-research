# CASE-002 — Path-Space Entropy, Stochastic Action, and Euclidean Path Integrals

**Date:** 2026-12-07  
**Status:** Source-grounded mathematical case study; rough-path OM/KL theorem derived under explicit assumptions; constant-drift Monte Carlo validation completed; comparative AI benchmark not run.  
**Question:** Under what assumptions can action-like functionals on stochastic paths be identified with relative entropy or Gibbs variational objectives?

## Executive result

This comparison identifies a reference-measure architecture linking path-space probability, stochastic control, Schrödinger bridges, and Euclidean Feynman–Kac measures. It also distinguishes the Onsager–Machlup (OM) small-ball functional from the Girsanov log-likelihood ratio.

The main results are:

1. **Girsanov path-KL identity:** changing a diffusion drift has a path-space KL cost equal to one-half the expected squared normalized drift change.
2. **Path-space Gibbs variational identity:** exponential tilting of a reference path measure gives an exact free-energy/KL decomposition.
3. **Feynman–Kac interpretation:** Euclidean Schrödinger semigroups admit a Wiener-measure representation.
4. **Relative OM/KL bridge:** under the OM measure-reweighting theorem, the relative OM contrast equals the negative log Radon–Nikodym density, when the latter has the required regularity.
5. **Enhanced rough-path OM/KL theorem:** for bounded C^3 drift and additive isotropic Brownian diffusion, the step-2 Stratonovich rough-path lift yields a continuous Girsanov density, an explicit drifted OM action, and a relative OM/KL identity that includes non-gradient drifts.

## Rough-path theorem

For a smooth Cameron–Martin path h, the reference Brownian rough-path measure satisfies
\[
\lim_{\varepsilon\downarrow0}
\frac{\widetilde R(B_\alpha(S_2(h),\varepsilon))}
{\widetilde R(B_\alpha(\mathbf 0,\varepsilon))}
=
\exp\left[-\frac{1}{4D}\int_0^T|\dot h_t|^2dt\right].
\]

For a bounded C^3 drift b, the Girsanov log-density is the locally Lipschitz rough-path functional
\[
F_b(\mathbf x)=
\frac{1}{2D}\int_0^T b(x_t)\cdot d\mathbf x_t
-\frac12\int_0^T\nabla\cdot b(x_t)dt
-\frac{1}{4D}\int_0^T|b(x_t)|^2dt.
\]

The resulting OM functional on smooth Cameron–Martin lifts is
\[
OM_{\widetilde P}(S_2(h))
=
\frac{1}{4D}\int_0^T|\dot h_t-b(h_t)|^2dt
+\frac12\int_0^T\nabla\cdot b(h_t)dt+C.
\]

The relative OM contrast extends continuously to all enhanced paths as \(-F_b\), and
\[
D_{\mathrm{KL}}(\widetilde P\Vert\widetilde R)
=
-\mathbb E_{\widetilde P}[\overline{\Delta OM}]
=
\frac{1}{4D}\mathbb E_P\int_0^T|b(X_t)|^2dt.
\]

See **rough_path_om_kl_theorem.md** for the assumptions and proofs.

## Uniform versus enhanced path topology

The earlier exactness criterion remains useful:

- In the ordinary uniform path topology, a gradient drift one-form gives an endpoint representation and a continuous Girsanov density.
- A nonzero curl creates an area-sensitive obstruction; shrinking loops can converge uniformly while retaining nonzero circulation.
- In the step-2 rough-path topology, the signed area is retained, and the Girsanov density is continuous for general bounded C^3 drift fields.

The rotational-drift example is included in the theorem file and in **regularity_criterion.md**.

## Numerical validation

The constant-drift path-KL / relative OM identity was checked with 1,000,000 simulated paths per grid at 10, 100, and 1000 time steps. All estimates were within 1.5 standard errors of the exact value. This validates the constant-drift calculation; the rough-path theorem itself is analytic and requires no numerical simulation.

See **numerical_validation.md**, **numerical_results.json**, and **numerical_check.py**.

## Relation classification

| Pair | Relation | Status |
|---|---|---|
| Drift-controlled diffusion ↔ path-space KL | Exact Girsanov identity | Derived under stated assumptions |
| Path-space KL ↔ stochastic control energy | Exact expected control-cost identity | Derived under stated assumptions |
| Path-space Gibbs tilt ↔ relative entropy minimization | Exact Gibbs variational identity | Proved |
| Euclidean quantum semigroup ↔ Wiener path measure | Feynman–Kac representation | Established theorem; source-grounded |
| Relative OM contrast ↔ path-space KL | Negative log RN density and its expectation | Established under OM reweighting assumptions |
| Rough-path OM ↔ path-space KL | Continuous relative OM contrast | Established for bounded C^3 drift and constant isotropic diffusion |
| Non-gradient drift ↔ second-level area | Area-sensitive Girsanov density | Continuous in step-2 rough-path topology |
| Real-time Feynman path integral ↔ probability measure | No direct probability identity | Oscillatory complex weight; requires separate construction |

## Literature overlap and novelty boundary

Relevant established work includes:

- **Salkeld (2022):** Gaussian rough-path small-ball estimates, Young-translation isometry, and shifted-ball inequalities.
- **Chiusole & Friz (2026):** lifted Cameron–Martin theorem for abstract Wiener model spaces, including Gaussian rough-path lifts.
- **Selk (2025):** OM measure-reweighting theorem.
- **Maayan (2018):** OM functionals for additive fractional noise in supremum and first-level Hölder norms.
- **Carfagnini & Gordina (2026):** OM functional for horizontal Brownian motion on the Heisenberg group under a horizontal sup-semimetric. This is a close predecessor in the two-dimensional step-2 setting; the present construction uses the homogeneous rough-path Hölder metric and adds bounded smooth drift reweighting.

The current result combines established ingredients and derives the stated rough-path OM/KL theorem. The two-dimensional energy normalization agrees with Carfagnini & Gordina's Heisenberg-group OM theorem under a different horizontal semimetric. Priority and novelty remain provisional pending a systematic review of Carnot-group OM theory, rough-path small-ball ratios, fractional-noise OM theory, and lifted measure reweighting.

## Remaining theorem extensions

1. Enlarge the smooth-center domain to the maximal Cameron–Martin class for which the Cameron–Martin linear functional is uniformly small on shrinking rough-path balls.
2. Treat state-dependent diffusion tensors and manifold-valued diffusions.
3. Extend to fractional Brownian and other Gaussian rough drivers.
4. Study degenerate diffusions and jump-process analogues.

## Files

- **formal_results.md** — Girsanov, Gibbs, Feynman–Kac, and relative OM/KL derivations.
- **mapping_matrix.md** — theory mapping and mismatch ledger.
- **worked_examples.md** — constant-drift, Feynman–Kac, and relative OM examples.
- **relation_graph.md** — case-specific relation graph.
- **rough_path_om_kl_theorem.md** — exact shifted-ball ratio and rough-path OM/KL theorem.
- **regularity_criterion.md** — uniform-topology exactness criterion and rotational-drift counterexample.
- **validation_record.md** — source and derivation validation.
- **numerical_validation.md** — Monte Carlo validation and environment.
- **numerical_results.json** — native machine-readable output.
- **numerical_check.py** — reproducible numerical check.
- **research_questions.md** — remaining theorem extensions.
