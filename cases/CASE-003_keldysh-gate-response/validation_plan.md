# CASE-003 — Validation Plan and Acceptance Criteria

**Status:** Pre-registered for the first Keldysh calculation. The criteria are fixed before the finite-bias computation.

## 1. Mathematical acceptance tests

1. **Boundary-kernel test:** recover the planar Robin Green function from the DtN response and verify its boundary condition.
2. **Equilibrium limit:** set \(V_b=0\) and recover the equilibrium Lindhard polarization from the Keldysh bubble.
3. **Single-subband finite-bias calibration:** for a zero-temperature parabolic subband with both reservoir chemical potentials above the band edge, verify the exact shifted-sea identity
   \[
   \Pi^R(q,\omega;V_b)=\Pi^R_{\rm eq}(q,\omega-v_dq;k_F),
   \]
   with \(k_F=(k_{F,L}+k_{F,R})/2\) and \(v_d=\hbar(k_{F,L}-k_{F,R})/(2m_x)\).
4. **Non-interacting limit:** set \(V(q)\to0\) and recover independent-subband response with no collective screening.
5. **Static compressibility:** in equilibrium, verify that the long-wavelength static limit of the response gives \(C_Q=e^2\partial n/\partial\mu\), with the declared sign convention.
6. **Charge conservation:** verify the continuity equation and the corresponding Ward identity for the chosen approximation and density vertex.
7. **Causality:** check the analytic structure of \(\Pi^R\) and \(W^R\), including the retarded pole prescription.
8. **Bias reversal:** verify the transformation under \(V_b\to -V_b\), \(q\to-q\), and exchange of the left/right reservoirs.

## 2. Completed analytical calibration (2026-12-08)

A dimensionless single-subband test was executed with direct numerical quadrature and compared against the closed-form equilibrium Lindhard expression and the exact finite-bias Doppler-shift identity.

| Check | Result |
|---|---:|
| Finite-bias direct integral vs Doppler-shifted equilibrium integral | \(1.67\times10^{-16}\) absolute difference |
| Equilibrium direct integral vs closed-form Lindhard expression | \(1.11\times10^{-16}\) absolute difference |
| Static compressibility error at \(q=10^{-2}\) | \(5.31\times10^{-6}\) |
| Static compressibility error at \(q=10^{-3}\) | \(5.31\times10^{-8}\) |
| Static compressibility error at \(q=10^{-4}\) | \(5.30\times10^{-10}\) |

This validates the single-subband ballistic distribution and Lindhard formulas. It does not yet validate the full matrix Keldysh bubble, the subband-projected Coulomb interaction, or the RPA collective-mode computation. The native artifacts and run manifest are archived in the case directory.

## 3. Numerical acceptance tests

- Convergence in longitudinal momentum \(k\), energy \(E\), external wave number \(q\), and frequency \(\omega\).
- Convergence with subband count.
- Stability under energy-grid and broadening refinement.
- Comparison of the Keldysh equilibrium result against an independently implemented Lindhard expression.
- Comparison of the RPA pole calculation against direct zeros of the dielectric matrix.
- Verify the zero-bias and weak-bias asymptotic limits before scanning a broad bias range.

No finite-bias result is accepted solely from a single discretization or one implementation.

## 4. Physical interpretation tests

- Separate single-particle spectral broadening from collective-mode damping.
- Distinguish a non-equilibrium distribution effect from a change in the electrostatic gate kernel.
- Compare equal-EOT stacks at \(q=0\) and finite \(q\), preserving the existing source inputs.
- Do not interpret the grounded-gate one-port DtN response as the full terminal gate admittance; derive the two-port gate-drive response before making a terminal-capacitance claim.

## 5. Provenance requirements

For each numerical run, archive:

- exact source commit and SHA-256 hashes;
- exact input data and SHA-256 hashes;
- Python/compiler/library versions and operating system;
- hardware and allocated CPU/GPU resources;
- precision, grid, broadening, and solver parameters;
- native machine-readable output;
- convergence and error analysis;
- independent physical/mathematical validation;
- plotting source separately from generated figures.

The existing planar gate-kernel calculation has its own provenance record in the HKMG repository. The Keldysh computation will receive a separate run manifest.

## 6. Completion criteria for the first Keldysh pilot

The pilot is complete when:

1. The finite-bias Keldysh polarization is derived and implemented.
2. The equilibrium Lindhard limit passes.
3. The static compressibility and charge-conservation tests pass.
4. The RPA screened interaction is computed and converged.
5. At least one bias-dependent collective-mode result is independently checked.
6. Prior-art review is updated against the exact derived result.

Extensions to inelastic scattering, phonon modes, defect states, and frequency-dispersive dielectrics are separate projects and do not block closure of this first ballistic pilot.
