# CASE-003 — Validation Plan and Acceptance Criteria

**Status:** Baseline and threshold-crossing three-subband ballistic pilot executed. The criteria below define the completed model-level validation and the next device-level stage.

## 1. Mathematical acceptance tests

1. Boundary-kernel test: recover the planar Robin Green function from the DtN response and verify its boundary condition.
2. Equilibrium limit: set \(V_b=0\) and recover the equilibrium Lindhard polarization.
3. Relative-drift identity: verify the exact change of variables for every ordered subband pair.
4. Threshold crossing: allow either reservoir Fermi momentum to vanish when its chemical potential lies below a subband edge.
5. Non-interacting limit: set \(V(q)\to0\) and recover the bare polarization without collective screening.
6. Static compressibility: recover the thermodynamic compressibility in equilibrium.
7. Charge conservation: verify the generalized Ward identity, including the equal-time subband-density commutator term.
8. Causality: check the retarded analytic structure and pole prescription.
9. Bias reversal: verify the transformation under \(V_b\to -V_b\), \(q\to-q\), and exchange of reservoirs.

## 2. Completed numerical validation

The baseline and threshold-crossing runs are recorded in the multi-subband results and provenance documents.

Baseline maximum errors:
- Relative-drift transformation: \(2.18\times10^{-13}\).
- Adaptive vs Gauss: \(2.21\times10^{-12}\).
- Analytic log vs Gauss: \(2.12\times10^{-12}\).
- Generalized Ward identity: \(8.88\times10^{-16}\).
- Bias reversal: \(1.83\times10^{-15}\).

Threshold-crossing maximum errors:
- Relative-drift transformation: \(1.25\times10^{-14}\).
- Adaptive vs Gauss: \(4.36\times10^{-12}\).
- Analytic log vs Gauss: \(4.36\times10^{-12}\).
- Generalized Ward identity: \(2.22\times10^{-16}\).
- Bias reversal: \(3.79\times10^{-15}\).

The gate-projected interaction matrix is symmetric and positive semidefinite to numerical precision. Its transverse-wave-number cutoff convergence is below \(7.0\times10^{-12}\) in relative Frobenius norm between 20 and 40 nm\(^{-1}\).

## 3. Remaining device-level validation

- Replace the separable infinite-well transverse basis with self-consistent Schrödinger–Poisson eigenstates.
- Compare subband count and transverse-grid convergence.
- Recompute the projected interaction matrix from the self-consistent transverse profiles.
- Repeat the RPA mode calculation with the same three-\(\eta\) extrapolation and an expanded \(q\)-dispersion scan.
- Compare against an independent NEGF implementation or an independently coded response calculation.

## 4. Provenance requirements

For each numerical run, archive exact source and input hashes; software and hardware; precision, grids, broadening, and solver parameters; native machine-readable outputs; convergence and error analysis; and independent mathematical/physical validation.

## 5. Completion criteria for the first ballistic pilot

The illustrative three-subband pilot is complete at the model level when:
1. The finite-bias polarization matrix is evaluated.
2. Equilibrium and threshold-crossing limits pass.
3. The generalized Ward identity and bias-reversal checks pass.
4. The gate-projected interaction is converged and positive semidefinite.
5. At least one baseline and one threshold-crossing RPA feature are independently checked.
6. The exact model, inputs, source, outputs, and provenance are archived.

The self-consistent device calculation is a distinct next stage.
