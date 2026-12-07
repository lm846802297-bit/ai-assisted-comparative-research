# QFT Cross-Disciplinary Method-Transfer Map

**Version:** 1.0.0  
**Date:** 2026-12-08  
**Status:** Source-grounded research map; candidate projects selected; originality of proposed extensions remains to be tested.

## Purpose

Map 15 reusable methods from quantum field theory (QFT), statistical field theory, and non-equilibrium response field theory across:

1. **Intra-physics transfer:** QFT methods applied across particle physics, condensed matter, statistical physics, nuclear physics, atomic/molecular/optical physics, plasma physics, hydrodynamics, turbulence, quantum information, gravity, and cosmology.
2. **Cross-disciplinary transfer:** field-theoretic methods applied to chemistry, biology, ecology, epidemiology, neuroscience, machine learning, complex networks, and climate/earth-system science.

The objective is to identify mathematically precise and independently testable transfers, not to label every shared equation as a QFT equivalence.

## Core distinction

The map distinguishes three levels:

- **Quantum-field transfer:** quantum fields, quantum states, amplitudes, and quantum correlation structures are retained.
- **Statistical-field transfer:** fields and functional integrals represent classical probability distributions or stochastic processes.
- **Mathematical-method transfer:** a tool such as a Green function, spectral representation, RG flow, symmetry constraint, or effective action is reused without transferring the full physical ontology of QFT.

Doi–Peliti and MSRJD are field-theoretic representations of classical stochastic dynamics. Their use does not make the target process a quantum system. Real-time path integrals are oscillatory; the probability interpretation of a Euclidean functional integral requires a positive measure or a justified Feynman–Kac/Gibbs construction.

## Map files

- **method_map.md** — 15 core methods, mathematical kernels, internal-physics uses, external-domain uses, and transfer conditions.
- **physics_internal_map.md** — map of QFT relations among branches of physics.
- **cross_disciplinary_map.md** — map of applications beyond physics and their maturity.
- **research_priorities.md** — ranked first projects, validation plans, and acceptance criteria.
- **references.md** — source register with DOI/arXiv/publisher links.

## Fifteen core methods

| ID | Method | Main structure |
|---|---|---|
| M01 | Functional/path integrals and semiclassical saddles | Functional measures and action weights |
| M02 | Generating functionals and effective actions | Sources, Legendre transforms, 1PI vertices |
| M03 | Green functions and spectral representations | Resolvents, propagators, self-energies |
| M04 | Diagrammatic perturbation and resummation | Wick contractions, loops, vertices |
| M05 | Symmetry, Ward identities, and spontaneous symmetry breaking | Group actions, conserved currents, Goldstone modes |
| M06 | Gauge theory and BRST structure | Redundancy, constraints, gauge fixing |
| M07 | Effective field theory and power counting | Scale separation, matching, operator expansion |
| M08 | Wilsonian renormalization group | Coarse-graining, beta functions, fixed points |
| M09 | Functional renormalization group | Scale-dependent effective action and exact flow |
| M10 | Schwinger–Keldysh / closed-time-path formalism | Real-time non-equilibrium generating functional |
| M11 | MSRJD response-field theory | Response fields for stochastic differential equations |
| M12 | Doi–Peliti field theory | Fock-space representation of master equations |
| M13 | Topological field theory and topological terms | Chern–Simons, BF, Wess–Zumino, topological invariants |
| M14 | Replica methods | Multiple copies, disorder averages, Rényi entropies |
| M15 | Dualities, bosonization, and holography | Maps between distinct theoretical descriptions |

Lattice regularization/Monte Carlo, heat-kernel methods/index theorems, and instanton calculus are treated as cross-cutting computational or analytic toolkits rather than additional core rows.

## Relationship types

Use the project's existing typed relation taxonomy. In particular, distinguish:

- exact identity or isomorphism;
- unitary equivalence of operators;
- representation or interpretation;
- reduction / limiting procedure;
- effective description;
- shared mathematical method;
- structural analogy;
- complementarity;
- competition;
- non-correspondence.

A transfer claim must state the source and target objects, map, domain, assumptions, preserved structures, non-preserved structures, and proof obligations.

## Existing project assets reused

- CASE-001: variational principles across mechanics, statistics, and statistical physics.
- CASE-002: path-space entropy, stochastic action, Feynman–Kac, and Euclidean path integrals.
- Research OS pilot: homogeneous Robin diffusion and the quantum Robin Hamiltonian, with an exact operator/spectral correspondence and an explicit rejection of transfer for real-time capture observables.

These are retained as calibration cases. This map does not repeat their derivations.

## Preliminary conclusions

1. QFT is already a shared mathematical framework across several major areas of theoretical physics; the strongest internal bridges include condensed matter, statistical physics, nuclear EFT, hydrodynamics, and cosmology.
2. The clearest external transfers are Green-function methods in quantum chemistry/materials, Doi–Peliti/MSRJD field theory in stochastic population systems, and statistical-field methods in machine learning.
3. The most useful near-term research opportunities lie at interfaces between mature methods and less completely resolved settings: heterogeneous boundaries, memory, disorder, coupled fields, and non-equilibrium response.
4. A method's established use in a target field is not itself an original contribution. Novelty must reside in a precise new model, theorem, scaling result, computational method, or discriminating prediction.

## Acceptance criteria for v1.0

- All 15 methods have an explicit mathematical kernel and transfer guardrail.
- Internal physics and external disciplines are mapped separately.
- Existing repository cases are reused and not duplicated.
- Candidate projects are ranked by mathematical tractability, independent validation, and fit with existing research assets.
- Bibliographic claims are linked to traceable sources.
- Novelty claims remain provisional until a topic-specific prior-art review is completed.
