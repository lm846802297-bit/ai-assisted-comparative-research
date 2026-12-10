# CASE-003 — Multi-Subband Keldysh/RPA Pilot Results

**Run date:** 2026-12-10  
**Execution:** local ChatGPT Linux container; no GitHub Actions.  
**Status:** The three-subband zero-temperature ballistic bubble, projected gate interaction, and real-axis RPA response have been executed and independently cross-checked for an illustrative separable rectangular channel. A second run tests a subband populated by only one reservoir. These are model benchmarks, not calibrated-device predictions.

## 1. Model and baseline inputs

- Longitudinal mass: \(m_x=0.19m_e\).
- Vertical mass: \(m_z=0.916m_e\).
- Vertical infinite well: \(L_z=4\,\mathrm{nm}\), \(z\in[-5,-1]\,\mathrm{nm}\).
- Lateral infinite-well ground state: \(W_y=6\,\mathrm{nm}\).
- Three vertical modes, with edges
  \[
  E_n=(0.02565707983,\ 0.10262831934,\ 0.23091371851)\ \mathrm{eV}.
  \]
- Baseline reservoirs: \(\mu_L=0.50\,\mathrm{eV}\), \(\mu_R=0.40\,\mathrm{eV}\).
- Baseline response: \(q=0.20\,\mathrm{nm}^{-1}\), \(\Omega=0.12\,\mathrm{eV}\), \(\eta=0.5\,\mathrm{meV}\).
- Spin degeneracy: \(g_s=2\); zero temperature; ideal ballistic reservoirs.
- No phonon, defect, or other inelastic self-energies.
- Equal-EOT gate stacks A/B and the planar DtN kernel are reused from the merged HKMG gate-kernel PR #2.

The baseline drift momenta are
\[
k_{d,n}=(0.08585281,\ 0.09497115,\ 0.12006934)\ \mathrm{nm}^{-1}.
\]

## 2. Baseline polarization validation

The 9×9 ordered-pair polarization matrix was evaluated using the exact piecewise ballistic occupation. The parabolic-band energy integral also admits an analytic complex-log form, which was compared against two numerical integration schemes.

| Check | Maximum absolute error |
|---|---:|
| Original-k integral vs exact relative-drift transform | \(2.18\times10^{-13}\) |
| Adaptive quadrature vs 512-point composite Gauss | \(2.21\times10^{-12}\) |
| Analytic complex-log integral vs Gauss | \(2.12\times10^{-12}\) |
| Equilibrium adaptive vs Gauss | \(1.81\times10^{-12}\) |
| Intraband Doppler identity | \(2.15\times10^{-13}\) |
| Generalized longitudinal Ward identity | \(8.88\times10^{-16}\) |
| Bias reversal, \(\Pi(q,\Omega;V)=\Pi(-q,\Omega;-V)\) | \(1.83\times10^{-15}\) |

The Ward identity includes the equal-time subband-density commutator term \(g_s(k_{F,n}-k_{F,m})/\pi\) for inter-subband channels.

Replacing the two participating drift momenta by their pair average gives the following relative errors in selected off-diagonal bubble entries:

| Transition | Relative error |
|---|---:|
| 1→2 | 3.91% |
| 1→3 | 11.63% |
| 2→1 | 30.95% |
| 2→3 | 19.97% |
| 3→1 | 3.16% |
| 3→2 | 5.30% |

These are pointwise errors for the specified benchmark, not universal bounds.

## 3. Gate-projected interaction

The 9×9 ordered subband-pair interaction matrix is projected from the planar DtN Green function using the finite transverse wavefunction profile.

| Quantity | Stack A | Stack B |
|---|---:|---:|
| Minimum eigenvalue (eV nm) | \(-2.64\times10^{-16}\) | \(-1.73\times10^{-16}\) |
| Maximum eigenvalue (eV nm) | 0.946162 | 0.954076 |
| Relative change, \(k_y\) cutoff 20→30 nm⁻¹ | \(6.12\times10^{-12}\) | \(6.07\times10^{-12}\) |
| Relative change, cutoff 30→40 nm⁻¹ | \(9.32\times10^{-13}\) | \(9.30\times10^{-13}\) |

The relative Frobenius difference between the two projected interaction matrices is 0.8913%. The matrices are symmetric and positive semidefinite to numerical precision.

## 4. Baseline longitudinal RPA charge mode

The real-axis minimum-singular-value feature was calculated at \(\eta=(5,2.5,1.25)\times10^{-4}\,\mathrm{eV}\), then extrapolated linearly in \(\eta^2\).

| Stack | Equilibrium feature | Finite-bias feature | Bias-induced shift |
|---|---:|---:|---:|
| A | 155.1516 meV | 162.3455 meV | 7.1939 meV |
| B | 155.4663 meV | 162.6621 meV | 7.1958 meV |

The A/B stack difference is 0.3147 meV in equilibrium and 0.3167 meV at finite bias.

At the finite-bias feature, the normalized right singular vector of the dielectric matrix has diagonal-pair norm 0.99889 (A) / 0.99894 (B) and off-diagonal-pair norm 0.04703 (A) / 0.04612 (B). Removing the off-diagonal polarization channels shifts the refined feature by 13.77 μeV (A) and 12.61 μeV (B).

## 5. Baseline transverse dipole response

For the infinite-well basis, the global dipole-absorption maximum in the scanned 0.02–0.45 eV interval is at 0.24933 eV under finite bias and 0.24217 eV in equilibrium (stack A; stack B gives the same peak grid point).

At finite bias, comparison with the pair-mean-drift approximation gives:

| Probe energy | Relative complex-response difference |
|---|---:|
| 0.21 eV | 48.23% |
| 0.25 eV | 93.31% |

The exact peak is at 0.24933 eV, while the pair-mean approximation places it at 0.25077 eV on the same frequency grid. The frequency spacing is 1.43 meV, so these peak positions are grid-resolved features.

## 6. Threshold-crossing benchmark

A second input uses \(\mu_L=0.25\,\mathrm{eV}\), \(\mu_R=0.20\,\mathrm{eV}\). The third subband edge lies between the two reservoir chemical potentials:
\[
\mu_R<E_3<\mu_L.
\]
The third subband is therefore populated only by left-reservoir injection. Its endpoints are
\[
k_{F,L,3}=0.30851479\ \mathrm{nm}^{-1},\qquad k_{F,R,3}=0.
\]
The occupied interval is \([0,k_{F,L,3}]\), equivalently a shifted Fermi sea with \(k_{F,3}=k_{d,3}=0.15425740\,\mathrm{nm}^{-1}\).

The same exact relative-drift transformation remains valid. Validation gives:

| Check | Maximum absolute error |
|---|---:|
| Original-k vs relative-drift transform | \(1.25\times10^{-14}\) |
| Adaptive vs Gauss integration | \(4.36\times10^{-12}\) |
| Analytic log vs Gauss integration | \(4.36\times10^{-12}\) |
| Generalized Ward identity | \(2.22\times10^{-16}\) |
| Bias reversal | \(3.79\times10^{-15}\) |

The threshold-crossing RPA features are:

| Stack | Equilibrium | Finite bias | Bias-induced shift |
|---|---:|---:|---:|
| A | 107.7491 meV | 114.1637 meV | 6.4146 meV |
| B | 107.9579 meV | 114.3881 meV | 6.4301 meV |

In this threshold-crossing case, removing the off-diagonal polarization channels shifts the finite-bias charge feature by 0.2707 meV (A) and 0.2669 meV (B), substantially more than in the all-subband-occupied baseline.

The transverse dipole peak moves from 0.19917 eV in equilibrium to 0.20490 eV under finite bias. The pair-mean-drift approximation places the finite-bias peak at 0.20777 eV. At 0.21 eV, the exact and pair-mean complex dipole responses differ by 92.5% (A) and 93.3% (B).

## 7. Interpretation

1. The exact pair-dependent relative-drift structure holds even when one reservoir lies below a subband edge; the corresponding reservoir Fermi momentum is simply zero.
2. The longitudinal charge mode in the all-subband-occupied baseline is dominated by intraband density response.
3. When the highest subband is populated by only one reservoir, inter-subband polarization has a larger effect on the longitudinal RPA feature.
4. The transverse dipole response is substantially more sensitive to the pair-dependent drift approximation than the baseline longitudinal charge mode.
5. The two equal-EOT stacks produce small but resolved differences in the projected interaction and RPA feature.

All results use separable rectangular confinement, a planar gate boundary kernel, zero temperature, ideal ballistic reservoirs, and RPA. Self-consistent Schrödinger–Poisson subband states and finite-temperature/inelastic transport remain subsequent extensions.
