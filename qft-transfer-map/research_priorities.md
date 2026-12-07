# First Research Priorities: QFT Method Transfer

**Version:** 1.0.0  
**Decision status:** Initial shortlist. No novelty claim is made before topic-specific prior-art review.

## 1. Selection criteria fixed in advance

Each candidate is evaluated on five criteria:

1. **Mapping clarity:** Can the source and target mathematical objects be specified precisely?
2. **Theoretical tractability:** Can a model, action, operator, or flow equation be derived?
3. **Independent validation:** Is there an analytic limit, proof, independent implementation, simulation, or dataset?
4. **Research headroom:** Is there a narrowly defined question beyond established textbook/review results?
5. **Project fit:** Can existing mathematical, computational, and physical work be reused without duplicating completed results?

Ratings are qualitative: high / medium / low. They are a screening device, not a numerical claim of expected publication impact.

## 2. Ranked candidate projects

### P1 — Finite-bias Keldysh response with multilayer gate electrostatics

**Scope:** intra-physics transfer, from non-equilibrium QFT to semiconductor quantum transport.

**Methods:** M02, M03, M05, M10; RPA density screening and the existing planar DtN electrostatic boundary kernel.

**Core construction:** use the closed-time-path Keldysh formalism for a ballistic multi-subband channel coupled to left and right reservoirs. Derive the finite-bias retarded polarization \(\Pi^R_{pp'}(q,\omega;V_b)\) from the reservoir-resolved lesser Green function \(G^<\). Combine it with the gate-screened subband interaction matrix to obtain \(W^R\) and the collective-mode condition.

**Focused research question:** how does a finite-bias non-equilibrium distribution modify the mode-resolved dynamic charge response and collective charge-mode spectrum of a quantum-confined channel when the Coulomb matrix is generated from a multilayer-gate DtN boundary kernel?

**Completed calibration:**
- Existing equal-EOT planar gate-stack DtN data reused.
- Planar Robin Green function and image/reflection coefficient derived and boundary checked.
- Single-subband ballistic Lindhard/Doppler identity independently checked by direct quadrature.
- Equilibrium closed-form Lindhard check and static compressibility limit passed.

**Next deliverables:**
1. A consistent multi-subband Keldysh Green-function implementation with lead self-energies.
2. The finite-bias polarization matrix and its equilibrium Lindhard limit.
3. RPA screened interaction and collective-mode poles.
4. Charge-conservation/Ward-identity checks and convergence analysis.

**Independent validation:** compare the zero-bias result with equilibrium Lindhard screening; compare the single-subband finite-bias result with the exact Doppler-shift identity; verify static compressibility, bias reversal, charge continuity, and RPA pole stability.

**Project fit:** high. The existing HKMG project supplies the equal-EOT and finite-wave-number gate-stack response. The new analytic gate-screened Coulomb kernel is already archived in the HKMG repository. This pilot does not repeat the EOT calculation.

**Originality boundary:** Keldysh/NEGF transport in GAA devices, structure-aware Coulomb kernels, equilibrium Lindhard screening, and RPA are established. A recent GAA preprint also develops a \(k\)-resolved transition basis and discusses frequency-dependent equilibrium Lindhard response. The candidate contribution is the finite-bias, reservoir-resolved \(G^<\)-based polarization coupled to the multilayer-gate subband interaction matrix. This remains provisional pending a full-text review of finite-bias Keldysh-RPA and gated-wire collective-mode literature.

**Fixed first-stage scope:** ballistic channel, linear static dielectric stack, and RPA. Phonon/defect scattering self-energies, noise, reliability, and aging are excluded from this pilot.

**Disposition:** first internal-physics pilot; model design and single-subband calibration completed, full matrix Keldysh calculation pending.

### P2 — Boundary and interface field theory for fluctuating diffusion/hydrodynamics

**Scope:** intra-physics transfer, connecting diffusion, statistical field theory, hydrodynamics, and non-equilibrium QFT.

**Methods:** M02, M03, M07, M08, M10, M11.

**Core construction:** start from a stochastic diffusion or hydrodynamic equation, derive its MSRJD response action, and integrate out bulk fields to obtain an effective action for interface variables. Compare static Robin conditions with dynamic, dissipative, or memory-dependent interface laws.

**Focused research question:** which boundary/interface operators are relevant under coarse-graining, and how do interface memory and noise change the long-time response and spectral structure of a layered medium?

**Possible deliverables:**
1. Bulk-plus-interface stochastic action with a specified noise covariance.
2. Exact Gaussian Green function and boundary response kernel.
3. Boundary effective action obtained by integrating out the bulk.
4. RG or scaling analysis of the leading interface operators.
5. Recovery of known reflecting, absorbing, and static Robin limits.

**Independent validation:** compare the effective boundary kernel with direct solution of the full layered PDE; test conservation and fluctuation-dissipation identities; verify convergence under spatial and temporal refinement.

**Project fit:** high. Existing Robin diffusion and layered Green-function work supplies a calibration base. The new object is the stochastic response action and dynamic interface theory; the already completed homogeneous Robin-to-quantum-operator mapping is not repeated.

**Originality boundary:** boundary field theories and fluctuating hydrodynamics already exist. The target must be a specific new interface law, memory kernel, scaling theorem, or exact reduction.

**Disposition:** second internal-physics pilot; begin after P1's minimal Keldysh benchmark is specified.

### P3 — Doi–Peliti/MSRJD theory of non-Markovian reaction-diffusion populations

**Scope:** cross-disciplinary transfer to ecology, epidemiology, and stochastic population dynamics.

**Methods:** M01, M04, M08, M11, M12.

**Core construction:** begin from a lattice master equation for birth, death, branching, and diffusion. Derive the Doi–Peliti action; add memory or colored-noise structure through an explicitly defined stochastic process; use RG to identify the scaling regime.

**Focused research question:** how do temporal memory and spatially quenched heterogeneity jointly alter extinction/activation transitions and first-passage observables in a specified multi-species population model?

**Possible deliverables:**
1. Microscopic transition rules and master equation.
2. Exact coherent-state functional representation.
3. Continuum action and power-counting analysis.
4. Candidate fixed points and scaling predictions.
5. Gillespie or lattice Monte Carlo validation against finite-size scaling.

**Independent validation:** compare the field-theory predictions with direct stochastic simulations; verify the Markovian and homogeneous limits; perform finite-size, time-step, and ensemble-size convergence checks.

**Project fit:** high. It uses established QFT and stochastic-process knowledge while opening a clearly external research domain.

**Originality boundary:** Doi–Peliti and directed-percolation theory are mature. The candidate contribution must be tied to a specific combination of memory, disorder, boundaries, or multi-species coupling not already resolved in the relevant model class.

**Disposition:** first external-discipline pilot.

### P4 — Stochastic field theory of neural population dynamics

**Scope:** cross-disciplinary transfer to neuroscience.

**Methods:** M02, M03, M08, M11, M14.

**Core construction:** derive a response-field theory for a spatial or network neural population model, then calculate correlation and response functions and test scale dependence.

**Focused research question:** how do heterogeneous connectivity, delays, and adaptation jointly alter the response spectrum and finite-size scaling of neural population activity?

**Independent validation:** compare theory with agent-based simulations first; use open neural time-series data only after defining preprocessing, observables, and null models.

**Main difficulty:** distinguishing a true scale-invariant regime from finite-size, nonstationary, or broad-spectrum behavior.

**Disposition:** second-wave external pilot.

### P5 — Effective statistical field theory of deep-learning dynamics

**Scope:** cross-disciplinary transfer to machine learning and AI.

**Methods:** M02, M08, M09, M14.

**Core construction:** select a tractable model class, derive its statistical-mechanical partition or dynamical description, and identify order parameters and scale-dependent quantities.

**Focused research question:** can a controlled field-theoretic correction quantify departures from a mean-field or infinite-width learning limit for a specified architecture or generative process?

**Independent validation:** compare analytical predictions with exact solvable limits and local numerical experiments across width, depth, data size, and random seeds.

**Main difficulty:** substantial prior art and rapid model evolution. A broad “QFT explains deep learning” claim is not a viable research question.

**Disposition:** third-wave candidate.

### P6 — Quantum kinetic field theory of dense or strongly coupled plasmas

**Scope:** intra-physics transfer to plasma physics.

**Methods:** M03, M04, M05, M10.

**Core construction:** connect Wigner/quantum-kinetic equations to Green-function and response-field descriptions; examine screening, collective modes, and collision terms.

**Focused research question:** which quantum corrections to the response and collision kernels survive in a specified density/temperature regime, and how can their conservation properties be maintained under approximation?

**Independent validation:** recover classical Vlasov or kinetic limits, verify sum rules and conservation, and compare with an independent numerical solver.

**Disposition:** later internal-physics candidate.

## 3. Recommended execution order

| Stage | Work | Output |
|---|---|---|
| 1 | P1: semiconductor Keldysh/Green-function method pilot | One source-grounded transfer case and a minimal validated calculation |
| 2 | P3: Doi–Peliti population model | One complete external-domain field-theory case |
| 3 | P2: dynamic interface response theory | New boundary action and scaling problem |
| 4 | P4: neural population field theory | Data-ready theory and simulation comparison |
| 5 | P5/P6 | Proceed only after the first three pilots establish the best method-transfer pattern |

P1 and P3 should be developed as distinct pilots: one retains quantum many-body physics, while the other transfers field-theoretic structure to classical stochastic dynamics.

## 4. Pre-registered acceptance criteria for each pilot

A pilot is complete when:

1. Source and target theories are separately represented with primary references.
2. The mathematical map, assumptions, and preserved structures are explicit.
3. The relation type is assigned using the existing project taxonomy.
4. At least one concrete equation, theorem, or model consequence is derived.
5. An independent validation is completed at the level appropriate to the claim.
6. Known limiting cases and at least one meaningful negative control are checked.
7. The source version, input hashes, environment, parameters, native outputs, and verification records are archived.
8. A prior-art review defines the narrow novelty boundary.

A pilot that meets these criteria can close even if a separate extension remains open. Future extensions are recorded as next-stage questions rather than added to the acceptance criteria after the fact.

## 5. Immediate next action

Begin with **P1's model specification**, not a large numerical scan:

- define the heterostructure geometry and boundary/interface degrees of freedom;
- identify the electronic, phononic, and defect fields;
- specify the equilibrium/non-equilibrium state and observables;
- write the Keldysh contour action;
- derive the lowest-order Green-function and self-energy equations;
- set limiting-case checks before computation.

In parallel, prepare P3's minimal single-species reaction-diffusion master equation as the first clearly external-domain demonstration.
