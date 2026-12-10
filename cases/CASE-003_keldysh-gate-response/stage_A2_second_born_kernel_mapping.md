# CASE-003 — Stage A2: Exact Second-Born Kernel Mapping for Gate-Screened Two-Subband QWs

**Status:** Equation-level implementation specification. No second-Born rates or linewidths are claimed as computed.

## 1. Primary equation source

I. Waldmüller, *Intersubband Dynamics in Semiconductor Quantum Wells — Linear and Nonlinear Response of Quantum Confined Electrons*, TU Berlin dissertation (2005), is the detailed equation source for the two-subband carrier-carrier second-order correlation terms.

Relevant sections:
- Sec. III.B.3: carrier-carrier correlation contributions, memory integral, Markov approximation, and Lindhard screening.
- Sec. III.C.4.c: projector-operator derivation and Lindhard screening of Coulomb matrix elements.
- Sec. IV.B: two-subband intersubband coherence equation.
- Sec. IV.D.4: linear absorption with diagonal and non-diagonal correlation terms.
- Appendix A.2: planar quantum-well Coulomb matrix elements.
- Appendix F: explicit diagonal and non-diagonal carrier-carrier scattering coefficients \(\Gamma^{cc}_{d}\), \(\Gamma^{cc}_{nd1}\), \(\Gamma^{cc}_{nd2}\), and \(\Gamma^{cc}_{nd3}\).

The corresponding Li–Ning publication is J. Li and C.-Z. Ning, *Phys. Rev. B* 70, 125309 (2004), DOI 10.1103/PhysRevB.70.125309.

## 2. Two-subband state and interaction conventions

Use the 2D in-plane momentum \(\mathbf k\), subband dispersions
\[
\epsilon_{n\mathbf k}=E_n+\frac{\hbar^2 k^2}{2m_n},\qquad n=1,2,
\]
and equilibrium Fermi functions
\[
f_{n\mathbf k}=\left[1+\exp\left(\frac{\epsilon_{n\mathbf k}-\mu}{k_BT}\right)\right]^{-1}.
\]

The two-subband Coulomb Hamiltonian is
\[
H_{ee}=\frac12\sum_{abcd}V_{abcd}\,
a_a^\dagger a_b^\dagger a_d a_c,
\]
where each compound index includes subband, in-plane momentum, and spin, and momentum/spin conservation is imposed in \(V_{abcd}\).

For a 2D Fourier transfer \(\mathbf q\), the gate-projected interaction is
\[
\mathcal V_{abcd}(q)=
\frac{e^2}{2\epsilon_0\epsilon_{r,s}q}
\int dz\,dz'\,
\varphi_a^*(z)\varphi_c(z)
\left[e^{-q|z-z'|}+r(q)e^{q(z+z')}\right]
\varphi_b^*(z')\varphi_d(z').
\]
The finite-area matrix element entering the Hamiltonian is \(\mathcal V_{abcd}(q)/A\). The existing Stage A1 output stores the projected \(\mathcal V\) in eV nm\(^2\), before division by \(A\).

For the two real infinite-well envelopes, the independent density-channel matrix is stored in channels \(11,22,12\); the \(21\) channel is the Hermitian conjugate. The Appendix-F formulas use the corresponding ordered four-subband elements such as \(V_{1111}\), \(V_{1122}\), \(V_{1221}\), \(V_{1212}\), and their index permutations. The code must reconstruct these ordered elements from the channel matrix with the correct conjugation and index ordering.

## 3. Exact structure of the second-Born polarization equation

In the linear regime, the carrier-carrier correlation term in the intersubband coherence equation has the structure
\[
\left.\frac{d p^{21}_{\mathbf k}}{dt}\right|_{ee,\mathrm{corr}}
=
-\frac{\pi}{\hbar}\,\Xi_d(p^{21}_{\mathbf k})
-\frac{\pi}{\hbar}\sum_{\mathbf q}\Xi_{nd}(p^{21}_{\mathbf k+\mathbf q})
\]
with
\[
\Xi_d(p^{21}_{\mathbf k})
=\frac12\sum_{i=1,2}\Gamma^{cc}_{d,i}(\mathbf k)\,p^{21}_{\mathbf k}.
\]
The non-diagonal part contains the three distinct momentum couplings
\[
\Xi_{nd}\sim
\sum_{i=1,2}\left[
\sum_{\mathbf k',\mathbf q}\Gamma^{cc}_{nd1,i}\,p^{21}_{\mathbf k'-\mathbf q}
+\sum_{\mathbf q}\Gamma^{cc}_{nd2,i}\,p^{21}_{\mathbf k+\mathbf q}
-\sum_{\mathbf k'}\Gamma^{cc}_{nd3,i}\,p^{21}_{\mathbf k'}
\right],
\]
together with the corresponding conjugate-coherence terms shown explicitly in Appendix F of the thesis. The full coefficients contain energy-conserving delta functions, Fermi occupation/Pauli-blocking factors, and direct-minus-exchange combinations of Coulomb matrix elements.

The diagonal term alone gives a momentum-dependent out-scattering/dephasing contribution. The non-diagonal terms couple different \(\mathbf k\) coherences and generate the cancellation demonstrated by Li and Ning. The linewidth must therefore be extracted from the full linear integral equation for \(p^{21}_{\mathbf k}\), not from \(\Gamma_d\) alone.

## 4. Gate substitution in every direct and exchange factor

In the Appendix-F expressions, factors such as
\[
V^{abcd}_{q}\left(2V^{efgh}_{q}-V^{rstu}_{\mathbf k'-\mathbf k-\mathbf q}\right)
\]
must be replaced consistently by gate-projected matrix elements at both transfer momenta:
\[
\mathcal V^{abcd}_{\mathrm{gate}}(q)
\left[
2\mathcal V^{efgh}_{\mathrm{gate}}(q)
-\mathcal V^{rstu}_{\mathrm{gate}}(|\mathbf k'-\mathbf k-\mathbf q|)
\right].
\]
It is incorrect to modify only the direct \(q\) factor and leave the exchange transfer unscreened.

The gate kernel must be evaluated at arbitrary transfer magnitude. A sparse q table with linear interpolation is not sufficient for the final collision integral unless interpolation error is independently bounded. The Stage A1 source should be extended to a cached continuous-\(q\) evaluator or a converged tabulation.

## 5. Screening prescription

The dissertation identifies the long-range divergence of bare Coulomb scattering and uses Lindhard screening in its simplest correlation approximation. The gate modification and carrier screening are distinct:
1. The gate Green function changes the bare electrostatic kernel \(\mathcal V_{\mathrm{gate}}(q)\).
2. The electron gas screens that kernel through the chosen Lindhard/RPA prescription.

For the matrix extension, define the equilibrium noninteracting subband-pair polarization \(\boldsymbol\Pi^0(q,0)\) with the same ordered density vertices and use
\[
\mathbf W(q,0)=
\left[\mathbf I-\boldsymbol{\mathcal V}_{\mathrm{gate}}(q)
\boldsymbol\Pi^0(q,0)\right]^{-1}
\boldsymbol{\mathcal V}_{\mathrm{gate}}(q).
\]
The sign convention for \(\Pi^0\) must be matched to the chosen definition of the density response. First reproduce the source's scalar Lindhard-screened reference; then compare the full subband-matrix screening. Static and dynamic screening must be treated as separate models, not mixed in one run.

## 6. Required baseline and numerical strategy

The first second-Born calculation must use the reference GaAs operating point:
- well width 10 nm;
- \(T=300\) K;
- \(n_s=10^{12}\,\mathrm{cm}^{-2}\);
- \(m_1=0.069m_0\), \(m_2=0.078m_0\).

The Stage A1 infinite-well basis is a controlled starting basis. Before a quantitative comparison with Li–Ning, the original confinement wavefunctions/form factors and their screening prescription must be matched closely enough to reproduce their reference absorption spectrum.

Numerical requirements:
1. Evaluate the energy-conserving delta functions by an explicit analytic angular reduction where possible, with a converged radial quadrature; do not replace them by an untested broad Lorentzian.
2. Retain the complete diagonal and all non-diagonal terms from Appendix F.
3. Solve the linear integral equation for \(p^{21}_{\mathbf k}\) and obtain the absorption spectrum.
4. Compare full diagonal-plus-nondiagonal scattering against diagonal-only scattering.
5. Reproduce the published cancellation and linewidth trend before switching on the gate image term.
6. Compare A/B gate stacks at the same EOT, density, temperature, and subband dispersions.
7. Repeat q, radial-momentum, angular, and energy-grid convergence.
8. Keep the principal-value energy-renormalization contribution separate from the delta-function dephasing contribution.

## 7. Stop/go criteria

Proceed to the gate A/B comparison only if the ungated/reference implementation reproduces the established two-subband second-Born cancellation. Proceed to a finite-bias or GAA model only if the gate-induced change in the full spectrum is larger than numerical uncertainty and is not explained by a static Hartree/RPA shift.

This is an implementation of an established second-Born semiconductor-Bloch theory with a modified electrostatic kernel. The method itself is not claimed as new. Any potential contribution must come from a new, converged physical result specific to the gate-controlled interaction.
