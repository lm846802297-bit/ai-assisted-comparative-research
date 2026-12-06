# CASE-002 — Path-Space Entropy, Stochastic Action, and Euclidean Path Integrals

**Date:** 2026-12-07  
**Status:** Source-grounded mathematical case study; core identities derived; constant-drift Monte Carlo check completed; comparative AI benchmark not run.  
**Question:** Under what assumptions can action-like functionals on stochastic paths be identified with relative entropy or Gibbs variational objectives?

## Executive result

This comparison reveals three related but mathematically distinct objects:

1. **Path-space relative entropy:** a rigorous KL divergence between probability measures on trajectory space. Under Girsanov assumptions, changing a diffusion drift has a KL cost equal to expected quadratic control energy.
2. **Onsager–Machlup (OM) functional:** a local small-tube / small-ball asymptotic functional used to compare probabilities of neighborhoods of paths. For constant nondegenerate diffusion, its expression contains both a squared drift-mismatch term and a divergence correction. It is not simply the Girsanov log-likelihood ratio.
3. **Euclidean Feynman–Kac path measure:** a Gibbs tilt of a Wiener reference measure by a potential-energy functional. The kinetic part is encoded in the Brownian reference measure; the potential is the Radon–Nikodym weight. This gives an exact path-space Gibbs/KL identity.

## Main mathematical results in this case file

- **Theorem A (Girsanov path-KL identity):** for two diffusion laws with the same nondegenerate diffusion coefficient and initial law, under absolute-continuity and integrability conditions, path-space KL equals one-half the expected squared normalized drift difference.
- **Theorem B (path-space Gibbs variational identity):** tilting a reference path measure by a nonnegative-integrable exponential weight gives an exact free-energy/KL decomposition.
- **Theorem C (Feynman–Kac interpretation):** Euclidean Schrödinger semigroups admit a Wiener-measure representation; the corresponding normalized path ensemble is a Gibbs measure relative to Brownian motion.
- **OM distinction:** small-tube asymptotics involve a divergence/Jacobian term and a chosen path-space geometry. This functional and a Girsanov RN derivative answer different questions.

## Numerical validation

The constant-drift path-KL identity was checked with 1,000,000 simulated paths per grid at 10, 100, and 1000 time steps. All estimates were within 1.5 standard errors of the exact value. See `numerical_validation.md`, `numerical_results.json`, and `numerical_check.py`.

## Relation classification

| Pair | Relation | Status |
|---|---|---|
| Drift-controlled diffusion ↔ path-space KL | Exact Girsanov identity | Derived under stated assumptions |
| Path-space KL ↔ stochastic control energy | Exact expected control-cost identity | Derived under stated assumptions |
| Path-space Gibbs tilt ↔ relative entropy minimization | Exact Gibbs variational identity | Proved |
| Euclidean quantum semigroup ↔ Wiener path measure | Feynman–Kac representation | Established theorem; source-grounded |
| OM functional ↔ Girsanov log RN derivative | Related but distinct | Must not be identified term-by-term |
| Real-time Feynman path integral ↔ probability measure | Not a direct probability identity | Oscillatory complex weight; requires separate construction |

## Main discovery from the comparison

The common mathematical structure is not "all paths minimize an action." It is a more precise architecture:

- choose a reference probability measure on path space;
- define an absolutely continuous change of measure;
- represent the log-density or path cost;
- express the optimization as relative-entropy minimization;
- derive the induced dynamics or semigroup.

This architecture links stochastic control, Schrödinger bridges, large deviations, and Euclidean quantum mechanics while keeping OM small-ball functionals conceptually separate.

## Literature overlap and novelty boundary

These relations are established in stochastic control, Schrödinger bridge theory, Feynman–Kac theory, and rigorous OM analysis. This case does not claim a new general path-space entropy theorem. Its contribution to the project is a structured cross-domain reconstruction, an explicit relation taxonomy, and a validation protocol that prevents conflating different notions of action and probability.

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
