# Changelog

## 2026-12-07 — CASE-002 numerical validation added

- Added a one-million-path Monte Carlo check of the constant-drift Girsanov path-space KL identity.
- Tested three time grids (10, 100, and 1000 steps); all estimates were within 1.5 estimated standard errors of the exact value.
- Archived the executable script, native JSON output, environment, and SHA-256 hashes.
- Confirmed no visible timestep bias in this constant-drift test; grid-to-grid variation is consistent with sampling noise.
- No nonlinear-drift, OM small-tube, Feynman–Kac operator, or AI benchmark is claimed as numerically tested.

## 2026-12-07 — CASE-002 added

- Added a source-grounded comparison of Girsanov path measures, path-space KL, stochastic control energy, Schrödinger bridges, Feynman–Kac path measures, and Onsager–Machlup functionals.
- Derived the Girsanov path-KL identity and path-space Gibbs variational identity under explicit assumptions.
- Matched the Euclidean Schrödinger semigroup to Wiener measure through Feynman–Kac.
- Added a relation graph, mapping matrix, mismatch ledger, worked examples, and source-validation record.
- Distinguished path-law KL from OM small-tube functionals and real-time oscillatory path-integral amplitudes.

## 2026-12-07 — CASE-001 added to v0.1 research branch

- Added a source-grounded comparison of Hamilton's principle, variational Bayesian inference, the FEP inference objective, Onsager–Machlup path MAP, and path-space variational inference.
- Derived the KL/free-energy identity and the path-space Gibbs variational identity.
- Added a nonlinear-drift hard-negative example showing that the residual-square functional and the Onsager–Machlup functional yield different Euler–Lagrange equations.
- Independently checked the symbolic equations with SymPy 1.14.0; archived the script, native output, environment, and SHA-256 source hash.
- Refined the theory schema to record the variational object, objective type, admissible domain, and reference measure.
- Marked CASE-001 as a calibration case; no new physical theorem or empirical superiority claim is made.

## 2026-12-07 — v0.1 repository initialization

- Initialized the public GitHub repository.
- Created the review branch `research/v0.1-framework`.
- Added the six core research documents, source log, repository guidance, and provenance manifest.
- Verified bibliographic metadata for Gentner (1983), Swanson (1986), Co-Scientist (2026), and MCDF (2026) against publisher records.
- Kept novelty and empirical-effectiveness claims provisional.

## 2026-12-06 — v0.1 research framework draft

- Established project scope and main research question.
- Drafted the concept schema and comparison protocol.
- Defined a typed relation taxonomy and formal mapping template.
- Conducted an initial prior-art scoping review.
- Drafted research questions, candidate propositions, and a validation protocol.
- Marked empirical superiority and originality as unestablished pending benchmark work and systematic prior-art review.

## 2026-12-07 — CASE-002 relative OM/KL bridge

- Read Selk (2025) on metric-measure reweighting of OM functionals, Grong & Sommer (2024) on anisotropic Brownian motion on manifolds, and Yasuda et al. (2026) on covariant Onsager–Machlup principles.
- Refined the novelty boundary: coordinate-covariant OM principles and general OM measure-reweighting are already established.
- Derived the constant-drift corollary `OM_P - OM_R = -log(dP/dR)` and hence `D_KL(P||R) = -E_P[OM_P - OM_R]`, with compatible normalization and continuous extension of the relative contrast.
- Clarified that this is a relative OM contrast; the individual OM functionals need not be finite on typical Wiener paths.
- Identified the next open problem: regularity and integrability conditions for state-dependent Girsanov densities in the path topology used for OM small-tube limits.

## 2026-12-07 — CASE-002 candidate exactness criterion

- Derived a criterion for uniform-path-topology continuity of the Girsanov log-density for additive isotropic diffusions.
- Exact drift one-forms reduce the Stratonovich line integral to an endpoint potential, giving a continuous path-functional extension and enabling the OM/KL reweighting bridge.
- Nonzero exterior derivative creates area sensitivity; a planar rotational drift with shrinking repeated loops gives an explicit counterexample to uniform-topology continuity.
- Identified enhanced rough-path topology as the natural next setting for retaining the missing iterated-integral information.
- Added the candidate proposition, explicit counterexample, and source review of Gaussian rough-path small-ball estimates and Girsanov results for rough SDEs.


## 2026-12-07 — CASE-002 rough-path OM/KL theorem

- Derived an exact small-ball ratio for smooth Cameron–Martin centers of the Stratonovich Brownian rough-path lift, using Salkeld's Young-translation isometry and the Cameron–Martin formula.
- Proved that the Girsanov log-density is locally Lipschitz in the step-2 rough-path topology for bounded C^3 drift and constant isotropic diffusion.
- Applied the OM measure-reweighting theorem to obtain the explicit drifted OM action and the continuous relative OM contrast.
- Established the relative OM/KL identity for non-gradient drifts under the stated assumptions.
- Added the rotational-drift Lévy-area example and audited prior work by Maayan (2018), Salkeld (2022), Chiusole & Friz (2026), and Selk (2025).
- Marked extension to fractional Gaussian drivers, variable diffusion tensors, manifolds, degenerate diffusion, and jumps as subsequent theorem work.


## 2026-12-07 — Heisenberg-group OM predecessor added to CASE-002 prior-art review

- Inspected Carfagnini & Gordina (2026), DOI 10.3934/cpaa.2026080.
- Recorded its exact OM ratio for horizontal Brownian motion on the Heisenberg group under a horizontal sup-semimetric.
- Refined the novelty boundary: the Heisenberg result is a close predecessor for the two-dimensional step-2 setting; CASE-002 uses a homogeneous rough-path Hölder metric for canonical step-2 Stratonovich Brownian lifts in arbitrary finite dimension, and adds bounded smooth drift reweighting.
