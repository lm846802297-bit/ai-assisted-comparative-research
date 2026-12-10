# CASE-003 — Direction A: Gate-Controlled Correlation Correction to Intersubband Response

**Status:** Candidate physical question after prior-art audit. No originality claim. This is a go/no-go specification for a small calculation, not authorization for a broad device scan.

## 1. Motivation from established results

Three relevant results are already established:

1. Li and Ning (2004), *Phys. Rev. B* 70, 125309, DOI 10.1103/PhysRevB.70.125309, showed that second-Born electron-electron contributions to intersubband linewidth contain diagonal out-scattering and non-diagonal in-scattering terms with strong cancellation. Omitting the non-diagonal term can overestimate the linewidth by several times.
2. Li and Ning (2004), *Physica E* 22, 628–631, DOI 10.1016/j.physe.2003.12.086, included full second-order electron-electron scattering terms in a two-conduction-subband polarization equation and studied the Fermi-edge singularity/repellon and intersubband-plasmon contributions.
3. The HKMG project has already derived a nonlocal gate-screened Coulomb kernel from the multilayer Dirichlet-to-Neumann response. Equal-EOT stacks A/B have distinct finite-q image responses; at q=0.5 nm^-1, the archived values are r_A=0.0402509489637 and r_B=0.115857243042.

These results motivate a concrete question: does the nonlocal gate geometry change the cancellation between the diagonal and non-diagonal second-Born contributions to the intersubband polarization in a way that is not captured by EOT or a static Hartree shift?

## 2. Candidate research question

**At fixed EOT and fixed transverse subband spectrum, how does the finite-q gate-screened Coulomb matrix change the second-Born in-scattering/out-scattering cancellation in the intersubband polarization, and how does this correction evolve under finite-bias reservoir injection?**

The first target is the complex intersubband susceptibility
\[
\chi^R_{12,21}(\omega;V_b,T)
\]
and its resonance position, linewidth, and oscillator strength. The key diagnostic is the separate contribution of the diagonal and non-diagonal second-Born collision/vertex terms.

For two gate stacks A/B with the same EOT, define
\[
\Delta\Gamma_{\rm corr}(V_b,T)
=\Gamma_{\rm corr}^{A}(V_b,T)-\Gamma_{\rm corr}^{B}(V_b,T),
\]
where \(\Gamma_{\rm corr}\) is extracted from the pole or a consistently fitted spectral feature of the vertex-corrected intersubband response. The corresponding Hartree/RPA difference is computed with the same geometry and operating point.

The central test is whether the correlation-induced gate-stack contrast
\[
\Delta\Gamma_{\rm corr}
-\Delta\Gamma_{\rm Hartree/RPA}
\]
is nonzero, converged, and physically interpretable.

## 3. Why this is narrower than the rejected claims

The following are established and are not proposed as contributions:
- second-Born intersubband linewidth corrections;
- cancellation between diagonal and non-diagonal scattering terms;
- intersubband plasmons and Fermi-edge/repellon physics;
- non-equilibrium steady-state RPA screening;
- gate-dependent finite-q Coulomb kernels;
- open-system conserving Kadanoff–Baym/NEGF and AC response.

The candidate is their specific interaction: a gate-geometry-dependent modification of the second-Born vertex/collision cancellation in an open, finite-bias, mode-resolved channel.

This may still be an application of established methods. It becomes paper-worthy only if it produces a robust, previously unreported quantitative effect with a clear device-level observable.

## 4. Minimal model and staged calculation

### Stage A0 — Reuse exact existing inputs

- Reuse the merged HKMG gate-stack A/B layer definitions and DtN solver.
- Reuse the exact Schrödinger–Poisson or transverse-mode data if a validated GAA cross-section is already archived.
- Do not repeat the EOT or planar DtN calculation.
- If no validated transverse wavefunctions exist, use the existing two-subband model only as a code benchmark, not as final device evidence.

### Stage A1 — Equilibrium two-subband benchmark

1. Compute the gate-projected interaction matrix \(V_{nm,n'm'}(q)\) for stacks A/B.
2. Implement the complete second-Born polarization correction, retaining both diagonal and non-diagonal terms.
3. Verify equilibrium detailed balance and the equilibrium intersubband response.
4. Compare the second-Born linewidth with the Li–Ning limiting/model benchmark and verify the in/out cancellation.
5. Test transverse basis, q-grid, frequency-grid, and broadening convergence.

### Stage A2 — Finite-bias open-channel response

1. Introduce lead-resolved lesser/greater Green functions and exact embedding self-energies.
2. Solve the steady-state Dyson/Keldysh equations self-consistently at a fixed bias.
3. Obtain the response kernel from the same interaction functional, \(K=\delta\Sigma/\delta G\).
4. Solve the linear-response BSE with the gate-projected interaction and contact response.
5. Verify contact-inclusive continuity and gauge invariance.
6. Compare A/B at equal EOT and fixed bias, density, and transverse spectrum.

### Stage A3 — AC gate observable

Only after A2 passes, solve the driven Poisson/NEGF boundary-value problem for a terminal gate perturbation and compute
\[
Y_{gg}(\omega,V_{DS})=\frac{\delta I_g(\omega)}{\delta V_g(\omega)}.
\]
The gate terminal and displacement current must be included. The grounded one-port DtN interaction kernel is not itself the driven gate-terminal admittance.

## 5. Pre-registered go/no-go criteria

Proceed from A1 to A2 only if:
- the full second-Born in/out cancellation is numerically reproduced;
- the gate A/B difference is stable under q and transverse integration convergence;
- the beyond-Hartree change exceeds numerical uncertainty and is not reducible to a static Hartree shift;
- the result differs meaningfully from a static screened-interaction substitution.

Proceed from A2 to A3 only if:
- the open-system steady state converges;
- the BSE response satisfies the contact-inclusive continuity identity;
- the response is gauge invariant under a common central-region/lead gauge transformation;
- equilibrium, zero-interaction, and bias-reversal limits pass;
- the A/B correlation contrast remains after matching EOT, density, and subband spectrum.

Stop the paper route if the effect is small compared with the numerical uncertainty, is explained by a static Hartree/RPA correction, or is already present in a prior-art calculation.

## 6. Required prior-art comparison before a novelty claim

Compare at the level of equations and observables:
- Li & Ning (2004), PRB 70, 125309: second-Born in/out scattering cancellation in intersubband linewidth;
- Li & Ning (2004), Physica E 22, 628–631: two-subband second-order polarization and collective line shape;
- Kempa et al. (2000), PRB 61, 11083: non-equilibrium steady-state dynamic RPA screening in quantum wells;
- Myöhänen et al. (2009), PRB 80, 115107: open-system conserving 2B/GW dynamics;
- Kienle et al. (2010): self-consistent gate-driven AC-NEGF/plasmon response;
- Deuschle et al. (2025), PRB 111, 195421: self-consistent GW-NEGF in GAA nanowire DC transport;
- Ahn & Hong (2026): small-signal AC-NEGF with Poisson coupling and electron-phonon scattering.

The originality question is specifically whether the gate-geometry-dependent beyond-Hartree correction to intersubband response has already been calculated in an equivalent formulation.

## 7. Current decision

**Conditional go for Stage A1 only.** Do not start finite-bias scans, a full GAA device calculation, or a manuscript. The first deliverable is a converged equilibrium two-subband calculation showing how the exact gate-screened interaction modifies the known second-Born in/out cancellation. Its outcome decides whether finite-bias extension is justified.



## 8. Existing-data inventory and current blocker

The linked HKMG repository was inspected at its merged PR #2 tree. It contains:
- cases/equal_eot.json and results/equal_eot.csv;
- the planar-stack DtN solver and gate-reflection source/output;
- the analytic planar Robin Green-function derivation;
- a Keldysh pilot design note.

It does **not** contain a finite-width GAA cross-sectional Poisson solution, Schrödinger–Poisson eigenstates, transverse envelope functions, or a subband-pair Coulomb matrix for a realistic nanosheet cross-section. Its current electrostatic model is explicitly a planar calibration model.

The CASE-003 three-subband pilot uses separable illustrative infinite-well envelopes and a planar gate kernel. It is suitable for checking algebra and numerical machinery, but it is not the realistic GAA transverse model required for a device-level correlation claim.

The user's other accessible research repositories were also checked for GAA/Schrödinger–Poisson/subband-envelope artifacts; no matching validated transverse-state dataset was identified in the inspected repository trees.

**Current status:** Stage A1 may proceed only as a clearly labelled planar quantum-well benchmark. A realistic GAA result is blocked until the finite-width transverse Poisson and Schrödinger–Poisson data are generated and independently validated. Do not silently substitute the planar DtN kernel for the finite-width GAA Green function.



## 9. Dimensionality and kernel normalization for Stage A1

The Li–Ning benchmark is a two-dimensional quantum well: the subband envelopes depend on the confined coordinate \(z\), while the in-plane momentum is \(\mathbf k=(k_x,k_y)\). The first gate-controlled correlation test should preserve this dimensionality. The earlier CASE-003 three-subband pilot is quasi-one-dimensional with an additional confined lateral envelope; its numerical code and interaction-matrix units must not be reused unchanged for the 2D quantum-well benchmark.

For normalized transverse envelopes \(\varphi_n(z)\), define
\[
\rho_{nm}(z)=\varphi_n^*(z)\varphi_m(z).
\]
For a planar semiconductor half-space with a gate stack represented by \(r(q)\), the 2D Fourier-space subband-pair interaction is
\[
V_{nm,n'm'}(q)=
\frac{e^2}{2\epsilon_0\epsilon_{r,s}q}
\int dz\,dz'\,
\rho_{nm}(z)
\left[e^{-q|z-z'|}+r(q)e^{q(z+z')}\right]
\rho_{n'm'}(z').
\]
With \(q\) in nm\(^{-1}\), this projected interaction has units of eV nm\(^2\). The corresponding 1D quasi-channel matrix used in the earlier pilot has different units after integrating over the second transverse momentum and is a different model.

Stage A1 should therefore use a two-subband 2D quantum-well benchmark with this \(V(q)\), then compare the diagonal and non-diagonal second-Born scattering terms. Only after this benchmark is validated should an open-channel/GAA dimensional reduction be introduced.



## 10. Stage A1 executed: two-subband GaAs gate-projected interaction

The first electrostatic projection benchmark is now executed and archived. It uses the Li–Ning reference operating point (10 nm GaAs well, 300 K, \(n_s=10^{12}\,\mathrm{cm}^{-2}\), \(m_1=0.069m_0\), \(m_2=0.078m_0\)) for the next scattering stage, but uses an explicitly stated infinite-square-well envelope as the present projection basis. It is not a reproduction of the full Li–Ning bandstructure or envelope calculation.

Artifacts:
- Source: code/case003/stage_a1_projected_coulomb.py
- Input: data/stage_A1_gate_projection_input.json
- Native output: data/stage_A1_gate_projection_output.json
- Provenance: provenance/CASE-003_stage_A1_gate_projection.md

The source computes the three independent real density channels \(11,22,12\); \(21\) is their Hermitian conjugate. It projects the exact planar DtN gate Green function onto the two-subband basis.

For the equal-EOT stacks, \(EOT_A=EOT_B=0.985\) nm. The relative Frobenius contrast of the full projected interaction matrix is:
- 0.2254% at \(q=0.1\) nm\(^{-1}\);
- 0.3892% at \(q=0.2\) nm\(^{-1}\);
- 0.1893% at \(q=0.5\) nm\(^{-1}\), close to \(2k_F=0.5013\) nm\(^{-1}\) at the reference density.

The \(V_{11,12}\) cross-channel element changes by -8.18% at \(q=0.2\) nm\(^{-1}\), while its absolute magnitude remains small compared with the diagonal density-channel elements. At \(q=0.5\) nm\(^{-1}\), the cross-channel element is close to zero, so its large relative percentage is not used as a standalone effect.

Numerical checks passed:
- wavefunction orthonormality error \(8.30\times10^{-14}\);
- maximum Hermiticity residual \(2.67\times10^{-15}\);
- all projected matrices positive definite on the sampled q grid;
- 720-to-960 quadrature changes below \(5.0\times10^{-6}\) in relative Frobenius norm.

**Stage A1 conclusion:** the equal-EOT gate-stack contrast is modest at the full-matrix level (below 0.4% on the sampled q grid). The non-diagonal channel shows a larger relative sensitivity at selected q, which motivates retaining the full matrix in the scattering kernel. This calculation has not yet evaluated second-Born scattering, the in/out cancellation, or any linewidth. The proposed correlation effect remains untested.

## 11. Second-Born implementation source identified

The detailed equations needed for the next stage are available in I. Waldmüller, *Intersubband Dynamics in Semiconductor Quantum Wells* (TU Berlin dissertation, 2005), Chapters III–IV and Appendix F. The thesis derives the second-order carrier-carrier correlation contribution, its Markov approximation, the diagonal and non-diagonal terms, and the explicit two-subband scattering-rate expressions. It also derives the planar quantum-well Coulomb matrix element.

For the present gate model, the thesis Coulomb matrix element
\[
V_{abcd}(q)=\frac{e^2}{2\epsilon_0 A q}
\int dz\,dz'\,
\varphi_a^*(z)\varphi_c(z)
e^{-q|z-z'|}
\varphi_b^*(z')\varphi_d(z')
\]
is replaced by
\[
V^{\rm gate}_{abcd}(q)=\frac{e^2}{2\epsilon_0\epsilon_{r,s}Aq}
\int dz\,dz'\,
\varphi_a^*(z)\varphi_c(z)
\left[e^{-q|z-z'|}+r(q)e^{q(z+z')}\right]
\varphi_b^*(z')\varphi_d(z').
\]
The finite-area matrix element is the projected \(V(q)\) in the Stage A1 output divided by the in-plane normalization area \(A\).

This is a direct replacement of the Coulomb kernel inside an established second-Born semiconductor-Bloch framework. It is not a new scattering formalism. The next test must reproduce the published diagonal/non-diagonal cancellation before comparing gate stacks A/B.

## 12. Updated go/no-go

Proceed only to the equilibrium second-Born benchmark, with:
1. the complete diagonal and non-diagonal carrier-carrier correlation terms from the established two-subband theory;
2. the same projected gate kernel for A/B;
3. explicit separation of unscreened, statically screened, or dynamically screened interaction choices;
4. convergence in the two-dimensional momentum integrations and energy-conserving delta-function treatment;
5. reproduction of the known bulk/ungated GaAs linewidth cancellation as a code-validation baseline.

Do not start finite-bias Keldysh, AC terminal admittance, or finite-width GAA calculations until the equilibrium second-Born baseline reproduces the known result. If the A/B difference remains below the numerical and model uncertainty after the complete cancellation is included, close this candidate rather than broadening the project.
