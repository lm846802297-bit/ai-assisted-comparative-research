# CASE-003 — Finite-Bias Keldysh Response with Multilayer Gate Electrostatics

**Version:** 0.2  
**Status:** Three-subband zero-temperature ballistic Keldysh bubble, gate-projected interaction, and real-axis RPA features executed and numerically cross-checked for an illustrative separable rectangular channel. A second benchmark covers a subband populated by only one reservoir. Self-consistent Schrödinger–Poisson states and finite-temperature/inelastic transport remain open.  
**Domain:** Intra-physics transfer — non-equilibrium quantum field theory to semiconductor quantum transport.

## Research question

How does a finite-bias non-equilibrium electronic distribution modify the dynamic, subband-resolved density response and collective charge modes of a quantum-confined semiconductor channel when its multilayer dielectric gate is represented by a nonlocal electrostatic boundary response?

The target is a mode-resolved retarded polarization
\[
\Pi^R_{pp'}(q,\omega;V_b),
\]
its RPA-screened interaction, and the corresponding collective charge-mode spectrum.

## Existing results reused

- Equal-EOT planar gate-stack calculation and finite-wave-number DtN response.
- Analytic image/reflection coefficient and gate-screened Coulomb Green function from the merged HKMG repository PR #2:
  https://github.com/lm846802297-bit/hkmg-gaa-nanosheet-theory/pull/2
- CASE-001/002 theory-comparison and validation protocol.

The EOT and planar DtN calculations are reused, not repeated.

## Current completed results

1. Exact multi-subband relative-drift representation of the zero-temperature ballistic polarization bubble.
2. Independent adaptive, Gauss–Legendre, and analytic complex-log integration checks.
3. Generalized longitudinal Ward identity and bias-reversal checks.
4. 9×9 subband-pair Coulomb interaction matrix projected from the existing planar DtN Green function.
5. Baseline and threshold-crossing RPA real-axis charge-mode features.
6. Pair-mean-drift comparison for the transverse dipole response.

The detailed derivation, numerical results, and run provenance are in the multi-subband extension, results, and provenance records in this case directory.

Executable source and native machine-readable inputs/outputs are archived under code/case003/ and data/.

## Fixed first-stage scope

- Planar multilayer dielectric stack as the calibrated geometry.
- Quasi-one-dimensional transport channel with transverse subbands.
- Zero-temperature ballistic two-reservoir occupations.
- Energy-integrated Keldysh bubble and RPA screening.
- No phonon self-energy, defect-scattering self-energy, inelastic scattering, noise, reliability, or aging calculation in this pilot.

A later finite-width GAA extension must use the full transverse Poisson Green function rather than reusing the planar image kernel.

## Next task

Replace the illustrative separable infinite-well transverse states with self-consistent Schrödinger–Poisson subband envelopes, retaining the validated bubble and RPA implementation as the reference calculation.



## Direction A — Stage A1 status

A two-subband GaAs quantum-well electrostatic projection benchmark has been executed for the existing equal-EOT gate stacks A/B. The projected 3×3 interaction matrix in density channels 11, 22, and 12 is archived with source, input, native output, and provenance:

- `code/case003/stage_a1_projected_coulomb.py`
- `data/stage_A1_gate_projection_input.json`
- `data/stage_A1_gate_projection_output.json`
- `provenance/CASE-003_stage_A1_gate_projection.md`

The full-matrix A/B contrast is below 0.4% on the sampled q grid. This is an electrostatic projection only; no second-Born scattering or linewidth has yet been computed. The next allowed step is the equilibrium two-subband second-Born benchmark, using the complete diagonal and non-diagonal terms from the established literature and first reproducing its ungated GaAs reference result.



The exact equilibrium second-Born equation mapping is recorded in `cases/CASE-003_keldysh-gate-response/stage_A2_second_born_kernel_mapping.md`. The next calculation must reproduce the published ungated diagonal/non-diagonal cancellation before testing gate stacks A/B.
