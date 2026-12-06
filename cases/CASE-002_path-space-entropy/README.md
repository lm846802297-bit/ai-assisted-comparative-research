# CASE-002 — Path-Space Entropy, Stochastic Action, and Euclidean Path Integrals

**Date:** 2026-12-07  
**Status:** Source-grounded mathematical case study; core identities derived; relative OM/KL bridge established for constant drift; Monte Carlo check completed; comparative AI benchmark not run.  
**Question:** Under what assumptions can action-like functionals on stochastic paths be identified with relative entropy or Gibbs variational objectives?

## Executive result

This comparison reveals three related but mathematically distinct objects:

1. **Path-space relative entropy:** a rigorous KL divergence between probability measures on trajectory space. Under Girsanov assumptions, changing a diffusion drift has a KL cost equal to expected quadratic control energy.
2. **Onsager–Machlup (OM) functional:** a local small-tube / small-ball asymptotic functional used to compare probabilities of neighborhoods of paths. For constant nondegenerate diffusion, its expression contains both a squared drift-mismatch term and a divergence correction.
3. **Euclidean Feynman–Kac path measure:** a Gibbs tilt of a Wiener reference measure by a potential-energy functional. The kinetic part is encoded in the Brownian reference measure; the potential is the Radon–Nikodym weight.

## Main mathematical results

- **Girsanov path-KL identity:** path-space KL equals one-half the expected squared normalized drift difference under explicit absolute-continuity and integrability conditions.
- **Path-space Gibbs variational identity:** exponential tilting of a reference path measure gives an exact free-energy/KL decomposition.
- **Feynman–Kac interpretation:** Euclidean Schrödinger semigroups admit a Wiener-measure representation.
- **Relative OM/KL bridge:** the established OM measure-reweighting theorem implies that, under a common path-space metric and suitable continuity assumptions, the relative OM contrast equals the negative log Radon–Nikodym derivative up to normalization. In the constant-drift Brownian case this is explicit and extends continuously to all continuous paths:
  [
  OM_{P^a}(psi)-OM_R(psi)
  =-lograc{dP^a}{dR}(psi).
  ]
  Its negative expectation under (P^a) is the path-space KL divergence.

## Numerical validation

The constant-drift path-KL / relative OM identity was checked with 1,000,000 simulated paths per grid at 10, 100, and 1000 time steps. All estimates were within 1.5 standard errors of the exact value. See `numerical_validation.md`, `numerical_results.json`, and `numerical_check.py`.

## Relation classification

| Pair | Relation | Status |
|---|---|---|
| Drift-controlled diffusion ↔ path-space KL | Exact Girsanov identity | Derived under stated assumptions |
| Path-space KL ↔ stochastic control energy | Exact expected control-cost identity | Derived under stated assumptions |
| Path-space Gibbs tilt ↔ relative entropy minimization | Exact Gibbs variational identity | Proved |
| Euclidean quantum semigroup ↔ Wiener path measure | Feynman–Kac representation | Established theorem; source-grounded |
| Relative OM contrast ↔ path-space KL | Negative log RN density and its expectation | Established under OM reweighting assumptions; explicitly checked for constant drift |
| OM functional ↔ Girsanov log RN derivative | Related but distinct as absolute functionals | Their relative contrast is the appropriate bridge |
| Real-time Feynman path integral ↔ probability measure | Not a direct probability identity | Oscillatory complex weight; requires separate construction |

## Main discovery from the comparison

The common mathematical structure is a reference-measure architecture:

- choose a reference probability measure on path space;
- define an absolutely continuous change of measure;
- represent the log-density or path cost;
- express the optimization as relative-entropy minimization;
- derive the induced dynamics or semigroup.

The relative OM contrast gives a second representation of the path-space log-likelihood ratio when the measure-reweighting theorem applies. This is the precise connection between small-tube path geometry and global path-law information.

## Literature overlap and novelty boundary

These relations are established across stochastic control, Schrödinger bridge theory, Feynman–Kac theory, and metric-measure OM analysis. The general OM reweighting formula is established by Selk (2025), and covariant OM principles for active/inertial systems are developed by Yasuda et al. (2026). This case does not claim a new general OM transformation theorem. Its contribution is the explicit cross-domain reconstruction and the constant-drift OM/KL corollary with an independent Monte Carlo check.

## Open theorem problem

Determine sufficient conditions for state-dependent diffusion drifts under which the Girsanov log-density has the regularity required by the OM measure-reweighting theorem, and the relative OM contrast admits an integrable extension to the full path space. The constant-drift result is the calibration case.

## Files

- `formal_results.md`: assumptions and derivations.
- `mapping_matrix.md`: theory mapping and mismatch ledger.
- `worked_examples.md`: constant-drift and Euclidean Feynman–Kac examples.
- `relation_graph.md`: case-specific relation graph.
- `validation_record.md`: source and derivation validation.
- `numerical_validation.md`: Monte Carlo validation and environment.
- `numerical_results.json`: native machine-readable output.
- `numerical_check.py`: reproducible numerical check.
- `research_questions.md`: next propositions and benchmark tasks.

## Candidate regularity criterion

A further mathematical note, `regularity_criterion.md`, derives a criterion for continuity of the Girsanov path-density functional in the uniform path topology:

- if the drift one-form \(\alpha=b\cdot dx/(2D)\) is exact, its Stratonovich line integral reduces to an endpoint potential and the log-density has a continuous path-functional extension;
- if \(d\alpha\neq0\), small loops with shrinking uniform amplitude but non-vanishing total circulation obstruct continuity in the uniform topology;
- an enhanced rough-path topology is a natural candidate for retaining the missing area information.

This is a candidate regularity result assembled from Girsanov, Itô–Stratonovich conversion, exact differential forms, and Stokes' theorem. Its originality and the full rough-path OM construction remain open.

## Uniform-topology regularity result

The candidate note `regularity_criterion.md` now includes an explicit rotational-drift counterexample. For \(b(x,y)=\kappa(-y,x)\), shrinking loops converge uniformly to a constant path while the Girsanov line integral retains a nonzero circulation. This shows why a rough-path lift is required for non-gradient drifts.


## Rough-path theorem result

The new file rough_path_om_kl_theorem.md establishes the enhanced-path result:
- exact smooth-center OM small-ball ratio;
- continuous Girsanov density for bounded \(C^3\) drift fields;
- explicit drifted OM action;
- relative OM/KL identity, including non-gradient drifts.

The rotational-drift example is now covered because its signed area is part of the second-level rough path.
