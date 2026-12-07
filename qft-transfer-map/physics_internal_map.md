# Intra-Physics Relationship Map

**Version:** 1.0.0  
**Question:** How do QFT methods connect different branches of physics, and what kinds of transfer are licensed by those connections?

## 1. Branch map

| Physics branch | Main QFT methods | Mathematical object transferred or shared | Relation type |
|---|---|---|---|
| Particle / high-energy physics | M01–M09, M13–M15 | Quantum fields, gauge constraints, amplitudes, symmetries, RG flows | Foundational framework |
| Condensed matter | M01–M09, M10, M13–M15 | Many-body fields, Green functions, order parameters, topological terms | Shared formalism; effective descriptions |
| Statistical physics | M01, M02, M04, M07–M09, M11–M14 | Partition functions, order-parameter fields, stochastic actions, scaling operators | Euclidean/statistical representation |
| Non-equilibrium physics | M01, M02, M04, M07–M12, M14 | Real-time response, noise, path measures, master-equation fields | Stochastic or open-system representation |
| Nuclear physics | M02–M09, M15 | Chiral EFT operators, nucleon/pion fields, many-body Green functions | Low-energy reduction and matching |
| Atomic, molecular, and optical physics | M01–M04, M07, M10, M15 | Second-quantized fields, coherent states, propagators, response | Many-body representation |
| Quantum optics and photonics | M02–M06, M10, M13 | Gauge fields, photon Green functions, driven open-system correlators, topological bands | Quantum and effective-field descriptions |
| Plasma physics | M03–M06, M10–M11 | Electromagnetic response, Wigner functions, quantum kinetic correlators, stochastic fields | Kinetic/response representation |
| Fluid mechanics and turbulence | M02, M07–M11 | Hydrodynamic fields, response fields, noise kernels, scale-dependent couplings | Classical stochastic field theory / EFT |
| Gravity and cosmology | M01–M10, M13–M15 | Quantum fields on curved spacetime, metric perturbations, effective operators, anomalies | Curved-spacetime QFT and EFT |
| Quantum information | M01, M02, M13–M15 | Density matrices, replica partition functions, CFT correlators, topological data | Entanglement and duality relations |

## 2. High-value connections among physics branches

### P1. Particle physics to nuclear physics: QCD to chiral EFT

At low energies, nuclear degrees of freedom are described through an EFT organized by the symmetries and low-energy consequences of QCD. Chiral EFT, pionless EFT, and halo/cluster EFT are distinct low-energy descriptions with their own scales and power counting.

**Relation:** reduction and matching, not identity of microscopic and low-energy degrees of freedom.

**Transfer license:** symmetry constraints, operator ordering, and matched low-energy observables transfer under a specified EFT expansion and truncation error.

**Source:** R4 and R5.

### P2. QFT to condensed matter and statistical physics

Many-body quantum systems can be represented through operator fields, coherent-state path integrals, Green functions, and effective actions. Equilibrium statistical systems use Euclidean/statistical functional integrals and share RG structures with QFT.

**Relation:** shared mathematical framework and, in selected cases, exact quantum-to-statistical mappings.

**Transfer license:** the partition function, field content, measure, boundary conditions, and temperature/imaginary-time identification must be specified. Not every classical critical model is a quantum system.

**Source:** R1–R3.

### P3. Statistical physics to non-equilibrium stochastic field theory

Master equations and Langevin equations admit field-theoretic representations. Doi–Peliti starts from discrete reaction events; MSRJD starts from stochastic equations and response fields.

**Relation:** exact representation at the level of a specified master equation or stochastic equation, followed by controlled or approximate continuum and RG analyses.

**Transfer license:** preserve transition rates/noise law, probability normalization, absorbing states, and discretization conventions.

**Source:** R13–R16.

### P4. Non-equilibrium QFT to hydrodynamics and turbulence

Schwinger–Keldysh EFT describes causal real-time fluctuations and dissipation. MSRJD and dynamic RG provide field-theoretic descriptions of stochastic hydrodynamics and Navier–Stokes turbulence.

**Relation:** effective description of long-lived modes; classical stochastic field theory emerges in appropriate limits.

**Transfer license:** specify conserved quantities, constitutive relations, noise covariance, KMS/equilibrium conditions, and the hydrodynamic scale expansion.

**Source:** R7–R10 and R16.

### P5. Condensed matter to quantum information and gravity

CFT correlators, replica partition functions, topological terms, and holographic dualities connect entanglement to quantum many-body and gravitational descriptions.

**Relation:** exact field-theory identities in specified settings; holographic duality when the dual description is established.

**Transfer license:** specify subsystem geometry, regulator, replica continuation, operator map, and the duality regime.

**Source:** R20–R21.

### P6. Particle physics and curved-spacetime QFT to cosmology

Quantum fields on curved backgrounds require local renormalization and geometric tools such as heat-kernel expansions. Cosmological perturbations can be organized using EFT, with time-translation breaking and Goldstone-mode reasoning.

**Relation:** quantum-field description on a curved background and low-energy EFT of cosmological perturbations.

**Transfer license:** specify background geometry, state, renormalization prescription, gauge choice, and derivative expansion.

**Source:** R6, R11, and R12.

### P7. Many-body theory to plasma physics

Quantum kinetic theory extends classical kinetic descriptions using density matrices and Wigner transforms. Green functions and response functions encode collective excitations and screening.

**Relation:** kinetic/response representation; the full QFT formalism is most useful in quantum or strongly correlated plasma regimes.

**Transfer license:** identify quantum degeneracy, collision approximation, gauge constraints, and the relation between Wigner and phase-space variables.

**Source:** R25.

## 3. Relationship graph

\[
\begin{array}{ccccc}
\mathrm{QCD} &\longrightarrow& \chi\mathrm{EFT} &\longrightarrow& \mathrm{Nuclear\ structure}\\
&&&&\\
\mathrm{QFT} &\longleftrightarrow& \mathrm{Condensed\ matter} &\longleftrightarrow& \mathrm{Statistical\ physics}\\
&&&&\downarrow\\
&&\mathrm{Schwinger\!-\!Keldysh} &\longleftrightarrow& \mathrm{MSRJD/Doi\!-\!Peliti}\\
&&&&\downarrow\\
&&\mathrm{Hydrodynamics} &\longleftrightarrow& \mathrm{Turbulence}\\
&&&&\\
\mathrm{Curved\ spacetime\ QFT} &\longleftrightarrow& \mathrm{Cosmological\ EFT}\\
&&&&\\
\mathrm{CFT/Topological\ QFT} &\longleftrightarrow& \mathrm{Entanglement/Holography}
\end{array}
\]

Arrows indicate a documented method or representation bridge. They do not all mean equivalence of complete theories.

## 4. Where the user's current research can serve as a calibration case

### Robin diffusion and quantum Robin operator

The existing Research OS case establishes an operator-level correspondence between homogeneous Robin diffusion and a real-Robin Schrödinger Hamiltonian, including spectral transfer and an imaginary-time semigroup relation. It also identifies why the real-time quantum capture observable does not follow from that operator mapping.

This is a strong example of a **mathematical/operator correspondence with a restricted transfer license**.

### Layered diffusion and Green functions

The user's layered diffusion work provides a testbed for interface Green functions, spectral determinants, flux matching, and boundary conditions. A future field-theory extension should introduce a genuinely new object—such as a stochastic response action, a dynamic interface degree of freedom, or a memory kernel—rather than repeat the existing Green-function or Robin-operator derivations.

### Semiconductor and heterostructure theory

The user's theoretical semiconductor work can serve as an internal-physics application of many-body Green functions, effective actions, and non-equilibrium Keldysh methods. This should be treated as a method-integration case attached to the existing project, not as a duplicate calculation.

## 5. Internal-physics priorities

1. **Semiconductor heterostructures and transport:** Green functions + Keldysh + EFT; high compatibility with existing work.
2. **Fluctuating hydrodynamics and heterogeneous boundaries:** MSRJD + Keldysh + dynamic RG; strong mathematical connection to diffusion and Green-function research.
3. **Quantum kinetic plasma theory:** Wigner/Keldysh + response functions; useful second-wave direction.
4. **Entanglement and topological field theory:** replica + CFT + topological terms; strong conceptual depth, but a more specialized literature and higher entry cost.
5. **Chiral nuclear EFT:** mature and well documented; useful as a benchmark for EFT transfer rather than a first novelty claim.

## 6. Important distinctions

- A shared differential operator does not imply the same time evolution or observable interpretation.
- Euclidean continuation can relate heat semigroups and quantum imaginary-time evolution; it does not identify them with real-time unitary dynamics.
- Classical stochastic field theories use response fields and probability measures; their field-theoretic form does not make the system quantum.
- Hydrodynamic EFT is a controlled long-wavelength description, not a microscopic theory of all fluid degrees of freedom.
- A duality requires an explicit map of observables and partition functions; matching a few exponents is insufficient.
