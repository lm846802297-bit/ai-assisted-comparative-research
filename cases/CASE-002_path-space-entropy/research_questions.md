# CASE-002 — Research Questions and Candidate Extensions

## What this case establishes

The comparison reconstructs established bridges between path-space probability, relative entropy, stochastic control, Schrödinger bridges, and Euclidean Feynman–Kac measures. These bridges are sufficiently developed in the literature that this case is a method demonstration, not a claim of a new general theorem.

## Candidate extensions

1. **OM versus path-KL:** formulate a theorem that identifies precisely when the small-tube OM functional can be recovered from a reference-measure RN derivative plus the relevant geometric/Jacobian term.
2. **Coordinate covariance:** determine how the OM functional changes under nonlinear coordinate transformations and identify an invariant formulation on manifolds.
3. **Degenerate diffusions:** characterize the path-KL control cost when the covariance is singular and drift changes are constrained to the range of the diffusion matrix.
4. **Jump processes:** compare jump-path relative entropy, likelihood ratios, and OM small-tube functionals; identify which terms survive finite and infinite activity.
5. **Infinite-dimensional fields:** compare Gibbs measures relative to Gaussian reference measures with OM functionals defined by small-ball ratios, especially in renormalized \(\Phi^4\) models.

## Recommended next research question

The most focused continuation is **OM functional versus path-space relative entropy under coordinate changes**. It directly targets a subtle distinction exposed by this case and can be stated as a precise mathematical problem.

Before claiming novelty, conduct a full-text review of the existing OM literature, including the small-ball formulation and manifold/degenerate diffusion cases. A candidate theorem must specify the reference measure, metric, diffusion tensor, drift, regularity, and the exact limiting object.

## Additional relation discovered: relative OM contrast and path-space KL

The general change-of-measure formula for OM functionals is established in metric-measure theory (Selk, 2025). Combining it with Girsanov gives, under a common path-space metric and suitable continuity/integrability assumptions,
\[
OM_P-OM_R=-\log(dP/dR)+C.
\]
With compatible normalization and an integrable extension of the relative contrast,
\[
D_{KL}(P\Vert R)=-\mathbb E_P[OM_P-OM_R].
\]
The constant-drift Brownian case is derived explicitly and checked by Monte Carlo in this case study.

This makes the comparison more precise: the relative OM contrast can encode the path-space log-likelihood ratio, while the separate OM functionals may each be undefined or infinite on typical paths. The relative contrast, rather than either absolute OM value, is the object that extends to the full path space in the constant-drift example.

## Refined next research question

The most focused open problem is now:

**For which state-dependent diffusion processes does the Girsanov log-density admit a sufficiently regular extension in the path topology defining the OM functional, so that the relative OM contrast represents the path-space KL divergence?**

Relevant subproblems:

1. Determine conditions on drift and diffusion coefficients that make the Girsanov density continuous (or locally uniformly continuous) on the relevant path topology.
2. Treat state-dependent diffusion tensors and coordinate changes, including the geometric volume terms in OM functionals.
3. Identify what changes when the diffusion matrix is degenerate or the path laws are mutually singular.
4. Extend the comparison to jump processes, where absolute continuity may require additional constraints on jump intensities.
5. Distinguish the pathwise log-likelihood ratio from its expectation and from small-tube asymptotics in every theorem statement.

The known constant-drift result is a calibration case. General state-dependent drift is the next theorem target, pending a full literature review.

## Candidate exactness criterion: uniform paths versus enhanced paths

For additive isotropic diffusion, the Girsanov log-density contains the Stratonovich line integral of the drift one-form
\[
\alpha=\frac{1}{2D}b\cdot dx.
\]
The new note `regularity_criterion.md` derives the following candidate criterion on a convex domain:

- If \(d\alpha=0\), then \(\alpha=d\Phi\), the line integral reduces to \(\Phi(X_T)-\Phi(X_0)\), and the Girsanov density admits a continuous extension in the uniform path topology (subject to coefficient and integrability assumptions).
- If \(d\alpha\neq0\) somewhere, small loops with vanishing uniform amplitude but non-vanishing total circulation show that the line-integral functional is not continuous in the uniform topology.
- The natural next step is to lift paths with their iterated integrals and investigate whether the Girsanov density and OM contrast become continuous in a rough-path metric.

This candidate links differential-form exactness, stochastic change of measure, and the topology used in small-tube OM theory. Salkeld (2022) provides small-ball results for Gaussian rough paths; Nilssen (2018) provides a Girsanov-type result for rough SDEs. The enhanced-path OM/KL theorem is now established for bounded C^3 drift and additive isotropic Brownian diffusion; see rough_path_om_kl_theorem.md.


## 5. Completed theorem: enhanced rough-path OM/KL bridge

The open problem from the initial case study has been resolved for bounded \(C^3\) drift fields and additive isotropic Brownian diffusion. See rough_path_om_kl_theorem.md.

The theorem establishes:
- exact small-ball ratios for smooth Cameron–Martin centers in the homogeneous rough-path Hölder metric;
- local Lipschitz continuity of the Girsanov log-density on step-2 rough-path space;
- the explicit drifted OM functional;
- the identity between path-space KL and the negative expected continuous extension of the relative OM contrast.

The exactness condition \(d\alpha=0\) remains the criterion for continuity in the ordinary uniform path topology. In enhanced rough-path topology, the second-level area restores continuity for general smooth bounded drifts.

## 6. Remaining theorem extensions

1. Extend the smooth-center OM ratio from \(C^2\) paths to the maximal Cameron–Martin class for which the linear functional is uniformly small on shrinking rough-path balls.
2. Treat state-dependent diffusion tensors and manifold-valued diffusions.
3. Extend to fractional Brownian and other Gaussian rough drivers, using their enhanced Cameron–Martin structures.
4. Study degenerate diffusion and jump-process analogues.


## 7. Close predecessor and novelty boundary

Carfagnini & Gordina (2026), DOI 10.3934/cpaa.2026080, prove an exact OM ratio for horizontal Brownian motion on the Heisenberg group under a horizontal sup-semimetric. This is a close predecessor in the two-dimensional step-2 setting. Their paper anticipates extension to broader Carnot groups.

The current theorem uses the homogeneous rough-path Hölder metric, treats arbitrary finite-dimensional step-2 geometric lifts, and adds bounded smooth drift reweighting. The novelty boundary must be evaluated against this Heisenberg-group result, Maayan's first-level fractional-noise OM theory, Salkeld's Gaussian rough-path small-ball estimates, and the lifted Cameron–Martin theorem of Chiusole & Friz.
