# CASE-003 — Finite-Bias Keldysh Response with Multilayer Gate Electrostatics

**Version:** 0.1  
**Status:** Model-design case; electrostatic boundary kernel derived and checked; single-subband ballistic Lindhard/Doppler calibration independently verified; full finite-bias Keldysh polarization not yet computed.  
**Domain:** Intra-physics transfer — quantum field theory / non-equilibrium many-body theory to semiconductor quantum transport.

## Research question

How does a finite-bias non-equilibrium electronic distribution modify the dynamic, subband-resolved density response and collective charge modes of a quantum-confined semiconductor channel when its multilayer dielectric gate is represented by a nonlocal electrostatic boundary response?

The target is a mode-resolved retarded polarization

\[
\Pi^R_{pp'}(q,\omega;V_b),
\]

its RPA-screened interaction, and the corresponding collective charge-mode spectrum.

## Why this is a QFT transfer case

The electronic subsystem is described on a Schwinger–Keldysh closed time contour. The contour Green functions encode both spectral propagation and non-equilibrium occupations. The density response is obtained from a Keldysh polarization bubble; Coulomb screening is then treated at RPA level.

The electrostatic gate stack enters through a Dirichlet-to-Neumann (DtN) boundary operator and the associated semiconductor Green function. This is a mathematical boundary-kernel transfer, not a quantum-field interpretation of the dielectric stack.

## Existing result reused

The private HKMG project already contains the equal-EOT planar gate-stack calculation and its finite-wave-number DtN response. The analytic image/reflection coefficient derived from that response is archived in the HKMG repository in the merged gate-screened-kernel PR:

https://github.com/lm846802297-bit/hkmg-gaa-nanosheet-theory/pull/2

The present case reuses that result. It does not repeat the EOT calculation.

## Fixed first-stage scope

- Planar multilayer dielectric stack as the calibrated geometry.
- Quasi-one-dimensional transport channel with transverse subbands.
- Ballistic open-system Green functions with left/right reservoir self-energies.
- Finite-bias Keldysh polarization and RPA screening.
- Dynamic quantum capacitance and collective-mode poles.
- No phonon self-energy, defect-scattering self-energy, inelastic scattering, noise, reliability, or aging calculation in this pilot.

A later finite-width GAA extension must use the full transverse Poisson Green function rather than reusing the planar image kernel.

## Relation to existing work

The Keldysh/NEGF method, structure-aware Coulomb kernels, equilibrium Lindhard screening, and RPA are established. A recent GAA preprint has already developed a structure-aware pair-space Coulomb kernel and equilibrium Lindhard screening, and explicitly notes the extension to frequency-dependent polarization.

The candidate distinction for this case is the finite-bias, non-equilibrium polarization constructed from lead-resolved \(G^<\) and \(G^>\), coupled to the gate-stack-specific subband interaction matrix. Novelty remains provisional pending a full-text prior-art review.

## Current completed result

For a planar Si half-space with \(\epsilon_{r,s}=11.7\), the gate-stack DtN response produces

\[
r(q)=\frac{\epsilon_{r,s}q-y(q)}{\epsilon_{r,s}q+y(q)}.
\]

For the existing equal-EOT benchmark, at \(q=0.5\,{\rm nm}^{-1}\),

\[
r_A=0.0402509489637,\qquad
r_B=0.115857243042.
\]

The difference is an electrostatic image-kernel result. It is not yet a transport or quantum-capacitance prediction.

A separate single-subband ballistic calibration has also been checked by direct numerical quadrature:
- finite-bias direct Lindhard integral versus the exact Doppler-shifted equilibrium integral: absolute difference \(3.33\times10^{-12}\);
- equilibrium direct integral versus the closed-form 1D Lindhard expression: absolute difference \(9.47\times10^{-13}\);
- static compressibility error decreases from \(5.31\times10^{-6}\) at \(q=10^{-2}\) to \(5.30\times10^{-10}\) at \(q=10^{-4}\), in the dimensionless test units.

The native input, script, output, and environment record are archived under data, code, and provenance. This validates the ballistic Lindhard calibration, not the full Keldysh Green-function implementation.

## Files

- formal_model.md — Keldysh action, lead self-energies, polarization bubble, RPA screening, and response observables.
- mapping_matrix.md — typed source-to-target mapping and transfer conditions.
- prior_art_review.md — closest existing methods and provisional novelty boundary.
- validation_plan.md — pre-registered mathematical and numerical acceptance criteria.
- code/case003/validate_ballistic_lindhard.py and data/ — independent single-subband calibration artifacts.
- provenance/CASE-003_lindhard_validation.md — exact run provenance.

## Next task

Derive and independently check the finite-bias Keldysh polarization for a ballistic multi-subband channel. The first benchmark must recover the equilibrium Lindhard response at zero bias before any non-equilibrium numerical result is accepted.
