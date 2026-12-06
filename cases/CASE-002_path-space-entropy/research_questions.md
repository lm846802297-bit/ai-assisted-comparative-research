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
