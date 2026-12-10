# CASE-003 — Three-Subband Keldysh/RPA Pilot Results

**Run date:** 2026-12-10  
**Status:** Executed mathematical and numerical pilot in an illustrative separable rectangular channel. The outputs are not calibrated-device predictions.

## 1. Model

- Longitudinal mass: \(m_x=0.19m_e\).
- Vertical mass: \(m_z=0.916m_e\).
- Vertical infinite well: \(L_z=4\,\mathrm{nm}\), \(z\in[-5,-1]\,\mathrm{nm}\).
- Lateral infinite-well ground state: \(W_y=6\,\mathrm{nm}\).
- Three vertical modes, with edges \((0.02565708,0.10262832,0.23091372)\,\mathrm{eV}\).
- Zero temperature, ideal two-reservoir ballistic injection, no phonon/defect self-energies.
- \(\mu_L=0.50\,\mathrm{eV}\), \(\mu_R=0.40\,\mathrm{eV}\), \(q=0.20\,\mathrm{nm}^{-1}\), \(\Omega=0.12\,\mathrm{eV}\).
- Numerical broadening \(\eta=5\times10^{-4}\,\mathrm{eV}\), reduced by factors of two for mode extrapolation.
- Equal-EOT gate stacks A/B and the planar DtN kernel are reused from the merged HKMG gate-kernel PR #2.

## 2. Multi-subband polarization checks

| Check | Result |
|---|---:|
| Direct integral vs exact relative-drift transform | \(1.43\times10^{-13}\) |
| Adaptive quadrature vs composite Gauss quadrature | \(1.21\times10^{-13}\) |
| Zero-bias Lindhard limit, adaptive vs Gauss | \(1.15\times10^{-13}\) |
| Intraband Doppler identity, maximum relative error | \(1.14\times10^{-14}\) |
| Bias reversal, \(\Pi(q,\Omega;V)=\Pi(-q,\Omega;-V)\) | \(3.97\times10^{-15}\) |
| Ward identity after the finite-\(\eta\) term is included | \(7.48\times10^{-16}\) |

The subband drift momenta are
\[
k_{d,n}=(0.085853,0.094971,0.120069)\,\mathrm{nm}^{-1}.
\]
The pairwise relative drift is nonzero for all distinct subbands. Replacing the two participating drifts by their pair average gives the following relative errors in the selected off-diagonal bubble entries:

| Transition | Relative error |
|---|---:|
| 1→2 | 3.91% |
| 1→3 | 11.63% |
| 2→1 | 30.95% |
| 2→3 | 19.97% |
| 3→1 | 3.16% |
| 3→2 | 5.30% |

These values quantify the selected pair-mean-drift approximation at the stated parameter point; they are not universal error bounds.

## 3. Gate-projected interaction

The 9×9 ordered subband-pair interaction matrix is computed from the planar DtN Green function and the finite transverse profile. Its minimum eigenvalue is at roundoff level (approximately \(-10^{-16}\,\mathrm{eV\,nm}\)), consistent with positive semidefiniteness.

| Gate stack | Reflection coefficient at q | Low/high quadrature relative error |
|---|---:|---:|
| A | -0.2910947604 | \(8.26\times10^{-5}\) |
| B | -0.2714809125 | \(8.19\times10^{-5}\) |

The relative Frobenius difference between the projected A/B interaction matrices is 0.8913%.

## 4. Longitudinal RPA charge mode

The real zero of the dielectric eigenvalue is extrapolated linearly in \(\eta^2\) from \(\eta=(5,2.5,1.25,0.625)\times10^{-4}\,\mathrm{eV}\). At the largest broadening, the spectral-response peak and the real-eigenvalue crossing differ by approximately \(6.0\times10^{-6}\,\mathrm{eV}\). The imaginary part of the eigenvalue at the crossing scales linearly with \(\eta\), consistent with an undamped mode in this collisionless model.

| Stack | Equilibrium mode | Finite-bias mode | Bias-induced shift |
|---|---:|---:|---:|
| A | 0.1551491 eV | 0.1623430 eV | 7.1938 meV (4.637%) |
| B | 0.1554639 eV | 0.1626596 eV | 7.1958 meV (4.629%) |

The A/B stack difference in the zero-broadening mode energy is 0.315 meV in equilibrium and 0.317 meV at finite bias (approximately 0.20%).

At finite bias, the selected charge-mode eigenvector has an intraband-channel norm of 0.9989 and an interband-channel norm of 0.0470. Removing the off-diagonal polarization entries shifts the mode by only 13.8 μeV (stack A) or 12.6 μeV (stack B) in this benchmark. The charge mode is therefore predominantly an intrasubband mode.

## 5. Transverse dipole response

The infinite-well dipole matrix has \(d_{12}=-0.7205\,\mathrm{nm}\), \(d_{23}=-0.7781\,\mathrm{nm}\), with the other entries zero up to quadrature roundoff.

The exact relative-drift RPA dipole spectrum and the pair-mean-drift approximation have peak-energy differences of:

| Spectral feature | Peak-energy difference | Peak-amplitude difference |
|---|---:|---:|
| Low feature | 2.22% | +8.51% |
| Middle feature | 0.161% | -10.25% |
| Upper feature | 0.408% | +2.99% |

At fixed \(\Omega=0.21\,\mathrm{eV}\), the complex dipole response differs by 48.3% between the exact and pair-mean-drift calculations; at \(0.25\,\mathrm{eV}\), it differs by 93.3%. These are spectral-response comparisons, not claims of dielectric poles. The corresponding determinant is not close to zero at those selected frequencies.

## 6. Interpretation and current boundary

1. The multi-subband Keldysh bubble has an exact pair-dependent relative-drift structure.
2. The total longitudinal charge mode in this particular benchmark is dominated by intraband density.
3. The transverse dipole response is more sensitive to the pair-dependent drift approximation near inter-subband spectral features.
4. The equal-EOT gate stacks produce a measurable but comparatively small shift in the illustrative RPA mode.

The calculation uses a rectangular infinite-well basis, a planar gate boundary kernel, zero temperature, ideal ballistic reservoirs, and a numerical broadening. The next physical step is to replace the illustrative transverse states with the actual Schrödinger–Poisson eigenstates and to include the threshold-crossing occupation regime where a higher subband is populated by only one reservoir.
