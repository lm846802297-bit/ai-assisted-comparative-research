# Fifteen QFT Methods: Transfer Matrix

**Version:** 1.0.0  
**Evidence status:** Source-grounded map. Domain applications are classified as established, emerging, or exploratory. The classification describes the maturity of the method in that domain, not the originality of any proposed extension.

## How to read this map

The source method is not transferred by name alone. A valid transfer identifies the mathematical object being represented, the map to the target model, and the properties preserved. The term “QFT method” is used broadly for quantum, statistical, and stochastic field theory. Where the target is classical, the interpretation is explicitly statistical or mathematical.

## M01 — Functional/path integrals and semiclassical saddles

\[
Z=\int \mathcal D\phi\,e^{iS[\phi]/\hbar},
\qquad
Z_E=\int \mathcal D\phi\,e^{-S_E[\phi]}
\]

Stationary-phase and saddle-point expansions organize fluctuations around classical solutions. Instantons and other non-perturbative saddles describe transitions that are invisible in a finite-order expansion around a single perturbative vacuum.

**Internal physics:** quantum many-body theory, finite-temperature QFT, semiclassical gravity, tunnelling, instantons, quantum cosmology, cold atoms.

**External domains:** molecular reaction paths and rare-event statistics; stochastic processes; probabilistic generative models when their path measures admit a justified action representation.

**Transfer condition:** specify whether the integral is an oscillatory quantum amplitude or a positive Euclidean/statistical measure. A real-time Feynman weight is not automatically a probability density. For stochastic systems, derive the reference path measure and Radon–Nikodym weight rather than identifying the action by notation.

**Potential research questions:** saddle structure in systems with memory; boundary contributions to rare-event actions; uniform semiclassical approximations near bifurcations.

## M02 — Generating functionals and effective actions

\[
Z[J]=\int\mathcal D\phi\,e^{iS[\phi]+i\int J\phi},
\qquad
W[J]=-i\log Z[J],
\]

with the effective action obtained by a Legendre transform of \(W[J]\), subject to convention-dependent signs and factors. Derivatives of the effective action generate one-particle-irreducible (1PI) vertices.

**Internal physics:** particle physics, condensed matter, superconductivity, nuclear many-body theory, quantum gravity, cosmological perturbations.

**External domains:** continuum population models, neural population fields, coarse-grained ecological dynamics, and collective-variable models.

**Transfer condition:** identify the order parameter or collective field, the source observable, and the meaning of the Legendre transform. An effective action is a generating object for a specified model and measure; it is not automatically a microscopic law.

**Potential research questions:** derive a controlled effective action for coupled order parameters; compare local and nonlocal effective kernels in heterogeneous media.

## M03 — Green functions, propagators, and spectral representations

\[
G(z)=(z-H)^{-1},
\qquad
G^{-1}=G_0^{-1}-\Sigma,
\]

where the resolvent/propagator encodes propagation, the self-energy \(\Sigma\) summarizes interactions, and spectral representations connect poles and continua to excitation data.

**Internal physics:** condensed matter, nuclear many-body theory, AMO, quantum optics, plasma response, scattering, and quantum field theory in curved backgrounds.

**External domains:** quantum chemistry, molecular spectroscopy, electronic structure, charge/excitation transport, and linear response in complex systems.

**Transfer condition:** specify the operator, boundary domain, analytic continuation, normalization, and observable. A diffusion resolvent, a quantum retarded Green function, and a classical response kernel can share operator structure while representing different physical quantities.

**Potential research questions:** interface self-energies; spectral effects of nonlocal boundaries; inverse reconstruction of effective kernels from response data.

## M04 — Diagrammatic perturbation theory and resummation

Wick's theorem converts Gaussian averages into pairings; Feynman diagrams organize perturbative terms into propagators, vertices, loops, and symmetry factors. Dyson, ladder, ring, and other resummations reorganize selected infinite subclasses.

**Internal physics:** QED/QCD, nuclear many-body theory, electron correlations, superconductivity, transport, and quantum optics.

**External domains:** perturbative stochastic field theories, reaction-diffusion systems, polymer models, and selected interacting-agent models.

**Transfer condition:** identify the expansion parameter and its regime. A formal diagram expansion requires convergence, asymptotic control, or a justified resummation prescription. Diagrammatic similarity alone does not establish equal amplitudes or observables.

**Potential research questions:** controlled vertex corrections in heterogeneous systems; resummation of memory-dependent response kernels.

## M05 — Symmetry, Ward identities, and spontaneous symmetry breaking

Group actions constrain the action and correlation functions. Noether identities relate continuous symmetries to conserved currents; Ward–Takahashi identities constrain Green functions; spontaneous symmetry breaking organizes collective modes and order parameters.

**Internal physics:** particle physics, superconductivity, magnetism, superfluids, nuclear physics, hydrodynamics, and cosmology.

**External domains:** collective synchronization, pattern formation, neural population models, and symmetry-aware machine learning.

**Transfer condition:** specify the group, representation, invariant measure, order parameter, and whether the symmetry is exact, approximate, explicitly broken, or spontaneously broken. A visual resemblance between two order parameters does not establish a common symmetry mechanism.

**Potential research questions:** symmetry constraints on non-equilibrium response functions; emergent conservation laws in coarse-grained models.

## M06 — Gauge theory and BRST structure

Gauge descriptions contain redundant variables. Gauge fixing, constraints, ghosts, and BRST structure organize the physical state space and preserve gauge-independent observables.

**Internal physics:** electromagnetism, electroweak and strong interactions, superconductors, superfluids, topological phases, plasma electrodynamics, and gravity.

**External domains:** constrained field models and geometric formulations in applied mathematics; selected network-flow formulations when a genuine redundancy or gauge symmetry is present.

**Transfer condition:** distinguish physical symmetry from representational redundancy. Conservation constraints or arbitrary rescalings are not automatically gauge symmetries. The gauge group, constraint algebra, and physical observables must be defined.

**Potential research questions:** gauge-invariant effective variables at interfaces; boundary modes and constraint algebras in open systems.

## M07 — Effective field theory and power counting

High-energy or short-distance degrees of freedom are integrated out. The remaining theory is organized by symmetries and an expansion in momenta, gradients, or small ratios of scales:

\[
\mathcal L_{\mathrm{eff}}
=\sum_i c_i(\mu)\,\mathcal O_i.
\]

Matching determines the coefficients \(c_i\); power counting ranks operators.

**Internal physics:** chiral nuclear EFT, condensed matter, cold atoms, hydrodynamics, cosmology, and gravity.

**External domains:** reduced chemical reaction models, ecological coarse-graining, neural population dynamics, and climate/earth-system models.

**Transfer condition:** establish scale separation, retained degrees of freedom, symmetries, matching observables, and truncation error. “Effective theory” must specify what has been integrated out and at what scale.

**Potential research questions:** boundary/interface EFT; nonlocal operators induced by eliminated degrees of freedom; uncertainty estimates for derivative expansions.

## M08 — Wilsonian renormalization group and universality

Integrate out a momentum shell or short-scale degrees of freedom and rescale. Couplings flow according to beta functions; fixed points and relevant/irrelevant directions determine scaling and universality.

**Internal physics:** critical phenomena, condensed matter, QCD, statistical mechanics, turbulence, and quantum gravity.

**External domains:** percolation and epidemic networks, ecological criticality, neural dynamics, and statistical mechanics of learning.

**Transfer condition:** define the coarse-graining map, rescaling, coupling space, and observable scaling. A power law in finite data is not by itself evidence of an RG fixed point or universality class.

**Potential research questions:** boundary criticality in heterogeneous media; crossover between quenched disorder and memory-dominated scaling.

## M09 — Functional renormalization group

A scale-dependent effective action \(\Gamma_k\) obeys an exact functional flow. A standard bosonic form is

\[
\partial_k\Gamma_k
=\frac12\operatorname{Tr}
\left[
(\Gamma_k^{(2)}+R_k)^{-1}\partial_kR_k
\right].
\]

Practical results depend on truncations and regulator choices, which must be tested.

**Internal physics:** strongly correlated matter, QCD, critical phenomena, quantum gravity, and non-perturbative many-body theory.

**External domains:** high-dimensional inference, neural-network mean-field models, and selected statistical-learning problems.

**Transfer condition:** record the truncation ansatz, regulator, projection prescription, convergence under enlargement of the ansatz, and regulator dependence. The exact flow equation does not make a finite truncation exact.

**Potential research questions:** coupled-field truncations with boundaries; controlled error indicators for nonlocal effective actions.

## M10 — Schwinger–Keldysh / closed-time-path formalism

The density-matrix evolution is represented on a forward and backward time contour. The doubled fields separate response and fluctuation sectors and support causal real-time correlation functions, dissipation, noise, and KMS constraints.

**Internal physics:** non-equilibrium quantum many-body systems, transport, relativistic hydrodynamics, heavy-ion dynamics, open quantum systems, and cosmological perturbations.

**External domains:** driven chemical systems, molecular open-system dynamics, and stochastic biophysical systems when the underlying state and environment justify an open-system description.

**Transfer condition:** specify the initial density matrix, contour, causal prescription, environment, and fluctuation-dissipation/KMS assumptions. Equilibrium KMS relations do not apply unchanged to arbitrary driven states.

**Potential research questions:** interface-dependent noise and dissipation; non-Markovian kernels in semiconductor or mesoscopic transport.

## M11 — Martin–Siggia–Rose–Janssen–De Dominicis (MSRJD) response-field theory

A stochastic differential equation is converted into a functional integral over physical and response fields. The response field enforces the stochastic equation; noise statistics generate response-field interactions.

**Internal physics:** fluid turbulence, fluctuating hydrodynamics, dynamic critical phenomena, active matter, and stochastic soft matter.

**External domains:** population dynamics, ecology, epidemiology, neural fields, and interacting-agent systems.

**Transfer condition:** derive the functional from the stochastic equation and noise law, including Jacobian/discretization conventions. Additive and multiplicative noise have different action structures.

**Potential research questions:** memory-dependent response actions; boundary conditions for stochastic field theories; rare-event and first-passage observables.

## M12 — Doi–Peliti field theory

A continuous-time master equation is represented in Fock space using creation and annihilation operators. A coherent-state path integral then produces a field theory for reaction, birth, death, branching, and diffusion processes.

**Internal physics:** reaction-diffusion systems, directed percolation, branching-annihilating walks, active matter, and non-equilibrium phase transitions.

**External domains:** ecological populations, epidemic spread, cell populations, and stochastic chemical reaction networks.

**Transfer condition:** begin from the microscopic transition rates and master equation. Check probability normalization, absorbing states, operator ordering, and continuum-limit assumptions. The resulting fields are generally response/coherent-state variables, not literal quantum particles.

**Potential research questions:** multi-species systems with memory; heterogeneous interfaces; nonlocal branching and quenched disorder.

## M13 — Topological field theory and topological terms

Chern–Simons, BF, theta, and Wess–Zumino terms encode global or topological information that may remain robust under local deformations. Defects and topological sectors can organize low-energy behavior.

**Internal physics:** integer and fractional quantum Hall systems, topological insulators, spin liquids, anyons, quantum spin chains, and topological phases.

**External domains:** topological data analysis and geometric models may share mathematical invariants, but this is usually a mathematical-method relation rather than a transfer of physical topological field theory.

**Transfer condition:** define the configuration space, topology, quantization conditions, boundary degrees of freedom, and observables. A topological label or network invariant alone does not establish a Chern–Simons or TQFT description.

**Potential research questions:** boundary/interface modes; topological response in driven or dissipative systems.

## M14 — Replica methods

Multiple copies convert nonlinear quantities into moments. Examples include quenched disorder averages,

\[
\overline{\log Z}
=\lim_{n\to0}\frac{\overline{Z^n}-1}{n},
\]

and Rényi entropies based on \(\operatorname{Tr}\rho_A^n\).

**Internal physics:** spin glasses, disordered systems, random matrices, entanglement entropy, conformal field theory, and holography.

**External domains:** statistical mechanics of deep learning, random optimization landscapes, Bayesian inference, and information theory.

**Transfer condition:** distinguish integer-replica identities from analytic continuation. Specify the disorder ensemble or subsystem trace, order of limits, and conditions supporting continuation.

**Potential research questions:** replica-symmetry breaking in learning models; disorder and entanglement in coupled field systems.

## M15 — Dualities, bosonization, and holography

Two formulations with different variables or degrees of freedom may describe the same observables or partition function under a specified map. Bosonization, particle-vortex duality, gauge dualities, and gauge/gravity duality are examples.

**Internal physics:** one-dimensional many-body systems, 2+1-dimensional condensed matter, QCD, conformal field theory, and quantum gravity.

**External domains:** selected statistical models and inference systems may admit exact dual representations, but these must be established model by model.

**Transfer condition:** state the map of operators, observables, couplings, boundary conditions, and partition functions. A conjectured analogy or matching of critical exponents is weaker than a duality.

**Potential research questions:** dual descriptions of constrained stochastic models; exact mappings between network statistical models and field theories.

## Cross-cutting computational and analytic layer

The following tools support several methods and should be recorded separately:

- **Lattice regularization and Monte Carlo:** discretize field theories and sample measures; document continuum/thermodynamic extrapolation and sign problems.
- **Heat-kernel and index methods:** connect spectra, geometry, ultraviolet structure, and anomalies.
- **Instanton/semiclassical calculus:** analyze non-perturbative saddle sectors.
- **Tensor networks and exact diagonalization:** provide independent many-body benchmarks where applicable.
- **Symbolic algebra and proof assistants:** verify identities, operator mappings, and formal lemmas.

## Source anchors

See the source register. Particularly relevant foundations include the QFT overview (R1), condensed-matter EFT (R2), functional RG (R3), nuclear EFT (R4), dissipative-fluid EFT and Schwinger–Keldysh hydrodynamics (R7–R10), reaction-diffusion field theory (R13–R16), and statistical mechanics of deep learning (R22–R23).
